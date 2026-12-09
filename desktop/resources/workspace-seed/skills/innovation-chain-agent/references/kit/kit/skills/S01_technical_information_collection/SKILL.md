# S01 — 技术信息搜集

## 元数据
- `skill_id`: `technical_information_collection`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `data_acquisition`
- `description`: 从指定主题、技术方向、企业或机构获取多源技术情报，形成来源可追溯的候选信息集。

## 1. 适用场景与触发条件
信息搜集、情报监测、技术专题研究启动

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`technology_query, scope, geography, time_range, source_types, enterprise_names`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
S01→S02→S03→S04 的数据流水线

## 5. 执行步骤
明确检索问题与技术同义词；制定来源策略；分别检索论文、专利、企业发布、产品、政策和产业信息；分页采集；去重；记录原始来源和时间；输出候选证据。

## 6. 专业方法
多源检索策略、布尔检索、滚雪球检索、来源分层、时间窗控制

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`web_search, patent_search, paper_search, news_search, internal_search, crawler_fetch`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
候选文献/网页/专利记录、来源元数据、检索日志、覆盖缺口。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
不得把搜索摘要当作原始事实；检索范围和时间窗必须披露；无工具时不得伪造结果。

## 10. 失败处理
- 输入缺失：返回 `SCHEMA_VALIDATION_FAILED` 并指出字段。
- 工具未接入：返回 `TOOL_NOT_CONFIGURED`。
- 数据为空：返回 `DATA_NOT_FOUND`，并说明检索范围。
- 证据不足：返回 `INSUFFICIENT_EVIDENCE`，输出可确认部分。
- 来源冲突：返回 `SOURCE_CONFLICT`，并列展示冲突证据。
- 权限不足：返回 `PERMISSION_DENIED`，不得尝试绕过权限。

## 11. 标准输出 envelope
```json
{
  "task_id": "string",
  "skill_id": "technical_information_collection",
  "skill_version": "-",
  "status": "completed|partially_completed|failed|waiting_for_human",
  "summary": "string",
  "result": {},
  "evidence_ids": [],
  "assumptions": [],
  "uncertainties": [],
  "errors": []
}
```

## 12. 示例与测试
见本目录 `examples.md` 和 `test_cases.json`。
