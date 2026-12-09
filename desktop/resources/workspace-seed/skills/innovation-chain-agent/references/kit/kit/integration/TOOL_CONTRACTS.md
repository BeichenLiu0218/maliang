# 工具接口契约（平台无关版）

所有工具通过 Adapter 暴露给 Agent/Skills。以下是逻辑接口，不代表现有平台已实现。

## 通用请求
```json
{
  "request_id": "string",
  "task_id": "string",
  "user_id": "string",
  "arguments": {},
  "timeout_seconds": 60
}
```

## 通用响应
```json
{
  "request_id": "string",
  "status": "success|empty|error|not_configured|permission_denied",
  "data": {},
  "sources": [],
  "error": {
    "code": "TOOL_NOT_CONFIGURED",
    "message": "Human-readable message"
  },
  "executed_at": "ISO-8601",
  "duration_ms": 0
}
```

## 逻辑工具清单

| Tool ID | 用途 | 主要输入 | 主要输出 |
|---|---|---|---|
| `web_search` | 外部网页搜索 | query, recency, domains | 结果标题、摘要、URL、时间 |
| `web_fetch` | 获取网页正文 | URL | 正文、标题、发布时间 |
| `crawler_fetch` | 授权站点采集 | site_id, query, schedule | 文档记录、采集日志 |
| `patent_search` | 专利检索 | query, applicant, date_range | 专利记录、法律状态 |
| `paper_search` | 论文检索 | query, author, date_range | 论文元数据 |
| `internal_search` | 内部知识查询 | query, filters, access_token | 授权范围内文档/记录 |
| `document_parser` | 文档解析 | file_uri, mime_type | 文本、页码、表格、图片引用 |
| `taxonomy_lookup` | 技术分类映射 | name, aliases | 分类候选 |
| `entity_resolution` | 实体消歧 | entity_candidates | canonical entity |
| `trl_rule_engine` | TRL规则辅助 | evidence, model_version | 等级建议及规则命中 |
| `scoring_engine` | 多指标评分 | criteria, weights, scores | 计算结果 |
| `ahp_engine` | AHP权重 | pairwise_matrix | 权重、一致性指标 |
| `topsis_engine` | TOPSIS排序 | matrix, weights, directions | 排序及距离 |
| `curve_fit_engine` | S曲线拟合 | time_series, model | 参数、拟合优度、诊断 |
| `report_export` | 报告导出 | report_data, format | 文件 URI |

## 工具治理

- 每个工具必须有权限、超时、速率限制和审计。
- 搜索工具要返回来源元数据。
- 内部查询工具必须在服务端实施权限过滤。
- 计算工具返回算法版本和参数。
- 工具失败不能由模型编造结果补齐。
- Mock 工具必须在结果中标记 `is_mock: true`。
