"""Kitty Controller 更新实体平台。"""
from __future__ import annotations

import asyncio
import logging
from dataclasses import dataclass
from typing import Any, Callable, Final

from homeassistant.components.update import (
    UpdateDeviceClass,
    UpdateEntity,
    UpdateEntityDescription,
    UpdateEntityFeature,
)
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .api import RESTART_BODY
from .base import BaseEntity
from .coordinator import KittyControllerCoordinator, KittyData
from .types import KittyConfigEntry

_LOGGER = logging.getLogger(__name__)

# 升级触发内核重启、集成短暂失联；等待窗口后再刷新，避免立刻刷新必失败
UPGRADE_SETTLE_DELAY: Final = 15

@dataclass(frozen=True, kw_only=True)
class KittyUpdateEntityDescription(UpdateEntityDescription):
    """更新实体描述符。"""

    installed_fn: Callable[[KittyData], str | None]
    latest_fn: Callable[[KittyData], str | None]
    release_url_fn: Callable[[KittyData], str | None] | None = None

UPDATE_DESCRIPTIONS: Final = (
    KittyUpdateEntityDescription(
        key="core_update",
        translation_key="core_update",
        icon="mdi:update",
        device_class=UpdateDeviceClass.FIRMWARE,
        installed_fn=lambda d: d.version,
        latest_fn=lambda d: (d.release or {}).get("tag_name"),
        release_url_fn=lambda d: (d.release or {}).get("html_url") or None,
    ),
)

async def async_setup_entry(
    hass: HomeAssistant,
    entry: KittyConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """建立更新实体。"""
    coordinator = entry.runtime_data.coordinator
    async_add_entities(
        [
            KittyUpdateEntity(coordinator, entry.entry_id, description)
            for description in UPDATE_DESCRIPTIONS
        ]
    )

class KittyUpdateEntity(BaseEntity, UpdateEntity):
    """内核更新实体：展示版本对比并触发内核升级。"""

    entity_description: KittyUpdateEntityDescription
    _attr_supported_features = UpdateEntityFeature.INSTALL

    def __init__(
        self,
        coordinator: KittyControllerCoordinator,
        entry_id: str,
        description: KittyUpdateEntityDescription,
    ) -> None:
        """初始化更新实体。"""
        super().__init__(coordinator, entry_id)
        self.entity_description = description
        self._attr_unique_id = f"{entry_id}_{description.key}"

    @property
    def installed_version(self) -> str | None:
        """当前内核版本。"""
        return self.entity_description.installed_fn(self.coordinator.data)

    @property
    def latest_version(self) -> str | None:
        """GitHub 最新正式版。"""
        return self.entity_description.latest_fn(self.coordinator.data)

    @property
    def release_url(self) -> str | None:
        """最新版本的发布说明链接。"""
        fn = self.entity_description.release_url_fn
        return fn(self.coordinator.data) if fn else None

    async def async_install(
        self, version: str | None, backup: bool, **kwargs: Any
    ) -> None:
        """触发内核升级，等待内核重启恢复后刷新。"""
        try:
            await self.coordinator.api.async_request(
                "POST", "upgrade", json_data=RESTART_BODY
            )
        except Exception as err:
            raise HomeAssistantError(f"内核升级失败: {err}") from err

        await asyncio.sleep(UPGRADE_SETTLE_DELAY)
        await self.coordinator.async_request_refresh()