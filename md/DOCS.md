# 使用指南 (Documentation)

适用于 KittY Controller **1.1.0** 及以上版本；最低 Home Assistant 版本 **2026.1.0**（建议 **2026.3+** 以正确显示品牌图标）。

## 📑 目录

- [配置](#配置)
- [服务](#服务)
- [常见问题](#常见问题-faq)

## ⚙️ 配置

### 添加集成

1. 在 mihomo 内核配置中启用外部控制：`external-controller: 0.0.0.0:9090`，并设置 `secret`（即 Bearer Token）。若地址为局域网 IP，请为其设置静态地址或 DHCP 保留。
2. 前往 Home Assistant **设置 → 设备与服务 → 添加集成**，搜索并选择 **KittY Controller**。
3. 填写以下字段：

| 字段 | 说明 |
| :--- | :--- |
| **设备名称** | 仅用于界面展示，默认 `哈基咪`。 |
| **API 地址** | 内核外部控制地址，如 `192.168.1.1:9090` 或 `kitty.mydomain.com`；无需填写协议，协议由「使用 HTTPS」决定。 |
| **令牌** | 内核 `secret`（Bearer Token）。 |
| **使用 HTTPS** | 开启后地址统一为 `https://`，关闭为 `http://`。 |
| **允许不安全的 SSL 证书** | 自签名证书等场景开启。 |

4. 提交时集成会调用内核 `/version` 验证连通性与令牌；通过后创建条目，标题为 `主机:端口`，同一地址不可重复添加。

### 重新配置与选项

- **重新配置**（条目页 ⋮ 菜单）：修改 API 地址、令牌、协议选项与设备名称；地址变更会自动做重复检查并更新条目唯一标识。
- **选项**（保存后条目自动重载）：

| 选项 | 默认 | 说明 |
| :--- | :--- | :--- |
| **扫描间隔（秒）** | 15 | 轮询周期，范围 10–300。 |
| **流媒体可用性检测** | 关 | 开启后探测 Netflix 解锁状态，需 Home Assistant 自身通过同一代理出网。 |
| **额外默认启用的代理组** | 空 | 关键词（逗号分隔，不区分大小写），叠加在内置关键词之上。 |

## 🧰 服务

所有服务均需选择目标实例 `device_id`（必填）。参数中设备筛选关键字支持逗号分隔多个值，不区分大小写，按子串匹配。

| 服务 | 说明 | 主要参数 | 返回 |
| :--- | :--- | :--- | :--- |
| **重启核心**<br>`reboot_core_service` | 重启远程内核实例 | — | 无 |
| **筛选连接**<br>`filter_connection_service` | 筛选活动连接，可选批量关闭 | `host`、`src_hostname`、`des_hostname`、`close_connection`（默认 `false`） | `connection_number`、`connection_closed`、`connections`（前 100 条） |
| **获取延迟**<br>`get_latency_service` | 对策略组或单个节点测速 | `group`、`node`（二选一，同时提供时 `group` 优先）、`url`（默认 `http://www.gstatic.com/generate_204`）、`timeout`（毫秒，默认 5000） | 策略组：`fastest_node` 与各节点延迟映射；节点：`latency` |
| **DNS 查询**<br>`dns_query_service` | 使用内核做 DNS 解析 | `domain_name`（必填）、`record_type`（默认 `A`） | 内核 `/dns/query` 响应 |
| **获取规则**<br>`get_rule_service` | 按类型 / 匹配内容 / 代理方式筛选规则 | `rule_type`、`rule_payload`、`rule_proxy`（均可选，子串匹配） | `rules` 列表 |
| **API 调用**<br>`api_call_service` | 转发任意内核 REST 请求 | `api_endpoint`（必填，相对路径如 `proxies/名称`）、`api_method`（必填）、`api_params`（查询参数 JSON 字符串）、`api_data`（请求体 JSON 字符串） | `response` |
| **更新订阅**<br>`update_proxy_provider_service` | 触发代理集合重新拉取订阅 | `provider_name`（必填） | `provider` |
| **更新规则集合**<br>`update_rule_provider_service` | 触发规则集合重新拉取订阅 | `provider_name`（必填） | `provider` |
| **代理集合健康检查**<br>`healthcheck_provider_service` | 触发集合整体测速并回读各节点结果 | `provider_name`（必填） | `provider`、`total`、`alive`、`nodes`（节点延迟，未知为 `-1`） |

说明：

- `更新订阅`、`更新规则集合`、`代理集合健康检查` 的 `provider_name` 在界面中为下拉选择（汇总所有已配置实例的集合名）；集合列表为空时退回文本输入。`api_params` 与 `api_data` 必须是合法 JSON 对象字符串，否则按空处理。
- `筛选连接` 开启 `close_connection` 时：若提供了任一筛选条件，仅关闭命中的连接（并发 5）；**若未提供任何筛选条件，将关闭全部活动连接**。
- `reboot_core_service` 无响应数据；其余服务支持「返回响应数据」选项（部分服务为仅返回响应）。

示例：筛选并关闭指定主机的连接。

```yaml
action: kitty_controller.filter_connection_service
data:
  device_id: 0123456789abcdef0123456789abcdef
  host: netflix.com, youtube.com
  close_connection: true
```

## 💡 常见问题 (FAQ)

#### Q: 提示「无法连接到 API」或「令牌无效」怎么办？
#### A: 检查内核 `external-controller` 地址从 Home Assistant 可访问、`secret` 与填写的令牌一致；使用 HTTPS 自签证书时需开启「允许不安全的 SSL 证书」。地址协议以「使用 HTTPS」开关为准。

#### Q: 为什么有些代理组没有生成选择器，或修改配置后实体不可用？
#### A: 代理组选择器在集成加载时按当时策略组生成，新增策略组需**重载条目**；且只有组名命中默认启用关键词的组会默认生成可用选择器，其余默认禁用，可在实体注册表中手动启用，或在选项中追加关键词后重载。

#### Q: 流媒体检测没有传感器或状态不准？
#### A: 需在选项中开启「流媒体可用性检测」并重载条目，且 Home Assistant 自身需通过同一代理出网；探测由 HA 直接请求 Netflix，不经过内核代理转发。

#### Q: 内核更新多久检测一次？
#### A: 最新版本来自 GitHub 最新正式版，每 6 小时检查一次（避免超出 GitHub 未鉴权 API 配额）；可在更新实体上手动触发检查。点击安装会调用内核升级接口，内核重启期间集成短暂不可用，约 15 秒后自动刷新。

#### Q: 诊断信息会泄露令牌吗？
#### A: 不会。配置中的 `bearer_token` 以及运行时快照里键名命中 `secret`、`token`、`password`、`authorization` 等敏感片段的字段都会替换为 `**REDACTED**`。
