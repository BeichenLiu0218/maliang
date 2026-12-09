# S10 — 技术短板分析

## 元数据
- `skill_id`: `technology_gap_analysis`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `diagnosis`
- `description`: 将企业能力与明确的目标能力、竞企或技术路线要求对比，识别差距及成因。

## 1. 适用场景与触发条件
技术短板诊断、对标分析、技术补强需求

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`enterprise_capability_profile, benchmark_entities, target_capability, technology_scope`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
按任务计划获取前序 Skill 输出；不得假定所有前序 Skill 必须执行。

## 5. 执行步骤
定义目标能力与对标对象；建立同口径指标；整理企业现状证据；整理对标证据；计算/描述差距；分析差距成因；区分关键短板、一般差距和证据缺口；提出补强方向。

## 6. 专业方法
Benchmarking、差距分析、能力成熟度矩阵、根因分析

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`internal_tech_db, competitor_analysis_result, gap_calculator`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
差距矩阵、关键短板、成因假设、影响、证据强度、待补数据和补强方向。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
对比口径必须一致；不可比指标不得强行评分；推断成因需标注假设。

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
  "skill_id": "technology_gap_analysis",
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
