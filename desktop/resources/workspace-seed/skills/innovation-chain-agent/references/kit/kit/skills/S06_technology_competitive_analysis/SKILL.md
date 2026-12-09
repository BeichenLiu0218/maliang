# S06 — 技术竞争分析

## 元数据
- `skill_id`: `technology_competitive_analysis`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `analysis`
- `description`: 比较目标企业在指定技术领域的布局、能力、产品化进展和竞争位置。

## 1. 适用场景与触发条件
竞企技术研究、技术对标、竞争态势分析

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`technology_scope, competitor_list, geography, time_range, comparison_dimensions`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
按任务计划获取前序 Skill 输出；不得假定所有前序 Skill 必须执行。

## 5. 执行步骤
定义技术范围与对标维度；建立企业样本；搜集企业研发、专利、论文、产品、合作和量产证据；按技术路线归类；比较能力与进展；识别领先点、差距和不确定性。

## 6. 专业方法
Benchmarking、专利计量、技术路线对比、能力矩阵、价值链位置分析

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`enterprise_search, patent_search, product_info_search, evidence_verification`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
企业对比矩阵、技术路线图、竞争态势、证据台账、竞争机会与风险。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
专利数量不等同技术实力；企业宣传与已验证量产需区分；样本范围必须披露。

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
  "skill_id": "technology_competitive_analysis",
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
