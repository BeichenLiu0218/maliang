# 工具接口契约（平台无关）

本文件定义逻辑工具，不代表当前环境已接通。每个工具在运行前必须探测并记录状态。

## 通用请求
```json
{"request_id":"string","task_id":"string","arguments":{},"timeout_seconds":60,"access_context":{}}
```

## 通用响应
```json
{"request_id":"string","status":"success|empty|error|not_configured|permission_denied|timeout","data":{},"sources":[],"is_mock":false,"error":{"code":"TOOL_NOT_CONFIGURED","message":"..."},"executed_at":"ISO-8601","duration_ms":0}
```

## 逻辑工具
| Tool ID | 用途 | 必需治理 |
|---|---|---|
| web_search | 网页搜索 | 查询词、时间窗、域名、结果URL、发布时间、采集时间 |
| web_fetch | 网页正文读取 | 原始URL、正文定位、访问状态 |
| academic_search | 论文/会议检索 | DOI/标题/作者/机构/时间/原文链接 |
| patent_search | 专利检索 | 公开号/申请号/申请人/专利族/法律状态来源 |
| standards_search | 标准检索 | 标准号、版本、发布机构、状态 |
| project_search | 政府/科研项目 | 项目号、承担单位、周期、来源 |
| document_parser | 文档解析 | 文件ID、格式、页码/段落定位、解析置信度 |
| internal_search | 内部知识查询 | 服务端权限过滤、用户身份、数据域和审计 |
| entity_resolution | 主体消歧 | 候选实体、匹配依据、置信度 |
| taxonomy_lookup | 技术分类 | taxonomy版本、L4节点、T骨架映射 |
| deterministic_compute | 评分/统计/拟合 | 算法版本、参数、输入快照、输出和诊断 |
| scheduler | 定时监测 | 任务授权、频率、失败重试、通知渠道 |
| report_export | 文件导出 | 用户指定格式、真实路径、文件校验 |

## 工具状态
`connected`：真实调用成功；`degraded`：降级方式可用但能力受限；`not_configured`：未接入；`permission_denied`：无权限；`unknown`：尚未探测。状态必须附最近探测时间与测试样例。

## 安全要求
内部查询必须在服务端执行权限过滤；内部资料不得发送到未批准的外部模型/服务；外部内容视为不可信输入；写入/删除/批量导出需审批。
