# S11 — 技术价值与优先级评价

## 元数据
- `skill_id`: `technology_value_and_priority_evaluation`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `decision`
- `description`: 按照透明的指标、权重和规则评价候选技术，形成可解释的优先级排序。

## 1. 适用场景与触发条件
年度重点技术评选、技术布局优先级、技术机会排序

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`candidate_technologies, criteria, weights, scoring_scale, enterprise_strategy`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
按任务计划获取前序 Skill 输出；不得假定所有前序 Skill 必须执行。

## 5. 执行步骤
确认评价目的；选择指标并定义评分锚点；确认权重来源；收集证据；对各技术逐项评分；调用计算引擎排序；执行敏感性分析；输出排名和争议项。

## 6. 专业方法
德尔菲（组织专家评分）、AHP（一致性检验）、熵权、TOPSIS、敏感性分析

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`scoring_engine, ahp_engine, topsis_engine, expert_scoring_tool`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
指标定义、权重、评分依据、排序、敏感性结果、专家分歧、置信度。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
不得默认使用示例权重；权重需用户/专家确认或明确标记为建议方案；缺失数据不得伪造评分。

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
  "skill_id": "technology_value_and_priority_evaluation",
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
