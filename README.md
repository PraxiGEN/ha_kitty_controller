# <img src="custom_components/kitty_controller/brand/icon.png" width="64"> 小猫咪控制器 (KittY Controller)

[![Release](https://img.shields.io/github/v/release/PraxiGEN/ha_kitty_controller)](https://github.com/PraxiGEN/ha_kitty_controller/releases)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/PraxiGEN/ha_kitty_controller/blob/main/LICENSE)
[![HACS Custom](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://www.hacs.xyz/docs/use/repository/)
[![Home Assistant 2026.1.0 or newer](https://img.shields.io/badge/Home%20Assistant-2026.1.0%2B-41bdf5.svg)](https://www.home-assistant.io/)

**小猫咪（KittY Controller）** 是专为 Home Assistant 打造的 mihomo 内核管理集成。完全基于内核官方 REST API 构建，提供纯异步、稳定且安全的网络监控与自动化体验。**只支持 mihomo 系内核（Clash.Meta），不支持旧版 Clash。**

## ✨ 核心特性

- 🚀 **纯异步架构**：基于 `aiohttp` 与 `DataUpdateCoordinator`，每轮并发拉取内核各接口数据；流式端点（`/traffic`、`/memory`）按首帧采样，监控刷新无卡顿。
- 🏗️ **多实例支持**：可同时添加多个内核实例，每个实例独立成设备，实体互不干扰；支持重新配置地址与令牌。
- 📊 **深度监控**：
  - **实时速率**：上传 / 下载速度（字节/秒，建议显示 MB/s）。
  - **累计流量**：上传 / 下载总量（单调累计）。
  - **资源状态**：内存占用、活动连接数。
  - **集合统计**：代理集合数量、规则集合数量（诊断类）。
  - **内核更新**：原生 `update` 实体对比当前内核版本与 GitHub 最新正式版（6 小时节流检查），支持一键升级并在内核重启恢复后自动刷新。
- 🎮 **灵活控制**：
  - **代理模式**：规则 / 全局 / 直连 / 脚本一键切换（选项取自内核 `mode-list`）。
  - **代理组选择器**：每个策略组一个动态选择器，秒切节点；组名命中内置关键词（`global`、`自动`、`选择`、`漏网`、`direct`）或选项流自定义关键词时默认启用，其余默认禁用。
  - **缓存清理与 GEO 升级**：清除 FakeIP 缓存、清除 DNS 缓存、升级 GEO 数据库按钮，结果通过持久通知反馈。
- 🔔 **流媒体检测**：可选探测 Netflix 解锁状态（已解锁 / 未解锁 / 仅限原创），附延迟与状态码属性。
- 🧰 **强大服务**：9 个内置服务（重启核心、筛选连接、测延迟、DNS 查询、获取规则、通用 API 调用、更新订阅、更新规则集合、代理集合健康检查），多数支持返回结果，可自由接入自动化。
- 🔒 **诊断脱敏**：诊断导出自动脱敏令牌及运行时快照中的敏感字段（`secret`、`token`、`password` 等）。

## 📦 安装

需要 **Home Assistant 2026.1.0** 或更高版本（为确保品牌图标正确显示，建议 **HA 2026.3+**）。

### 通过 HACS / 市场安装（推荐）

本集成尚未进入市场默认列表，需先添加自定义存储库。

> 自 Home Assistant **2026.11** 起，HACS 已内置为系统自带的 **市场（Marketplace）**，位于 **设置 > 市场**；更早版本请先独立安装 [HACS](https://www.hacs.xyz/)。

1. 打开 Home Assistant，进入 **设置 > 市场**（更早版本为 HACS），点击右上角 **⋮ 菜单 > 自定义存储库**。
2. 仓库地址填入 `https://github.com/PraxiGEN/ha_kitty_controller`，类别选择 **集成（Integration）**，点击 **添加**。
3. 搜索 **“小猫咪”** 或 `KittY Controller`，进入详情页点击 **安装**。

> 安装或更新后仅在 Home Assistant 提示时重启。

### 手动安装（离线 / 无市场环境）

1. 从 [Releases](https://github.com/PraxiGEN/ha_kitty_controller/releases) 下载最新的 `kitty_controller.zip`。
2. 解压并将 `custom_components/kitty_controller` 文件夹放入 Home Assistant 的 `custom_components` 目录。
3. 重启 Home Assistant。
4. 前往 **设置 > 设备与服务 > 添加集成**，搜索 **KittY Controller** 完成配置。

## 🔗 更多

- **文档：** [配置与使用指南](md/DOCS.md) | [更新历史](md/CHANGELOG.md)
- **贡献：** 欢迎提交 Issues 或 Pull Requests，参与前请阅读 [CONTRIBUTING.md](https://github.com/PraxiGEN/.github/blob/main/CONTRIBUTING.md)。
- **AI 协作：** 在 AI 编码助手协助下完成开发。
- **声明：** 本项目与 MetaCubeX / mihomo 官方无隶属关系，请遵守内核的 API 使用协议。
- **许可：** [MIT](LICENSE)。

## ⭐ 支持

如果它帮到了您，欢迎点个 Star，也欢迎分享给需要的朋友。
