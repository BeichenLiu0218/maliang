# S08 — 技术成熟度评价

## 元数据
- `skill_id`: `technology_readiness_assessment`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `analysis`
- `description`: 依据技术验证证据评价技术成熟度，指出证据覆盖和待验证环节。

## 1. 适用场景与触发条件
需要判断技术从研究到工程化/应用的成熟程度

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`technology_name, assessment_unit, evidence_set, applicable_trl_model`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
按任务计划获取前序 Skill 输出；不得假定所有前序 Skill 必须执行。

## 5. 执行步骤
确定评价对象和适用成熟度模型；收集原理验证、实验室测试、样机、环境测试、系统验证、示范和规模化证据；逐项映射等级；检查证据充分性；给出等级区间和差距。

## 6. 专业方法
TRL分级、制造成熟度辅助维度、证据门槛矩阵

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`evidence_query, trl_rule_engine, expert_review_form`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
成熟度等级/区间、各等级证据、缺失验证、置信度、下一阶段门槛。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
不能仅凭企业发布或媒体报道直接判高TRL；模型不适用时说明并改用适配框架。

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
  "skill_id": "technology_readiness_assessment",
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
