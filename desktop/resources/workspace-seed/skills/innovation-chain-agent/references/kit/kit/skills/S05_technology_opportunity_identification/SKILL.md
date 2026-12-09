# S05 — 技术机会识别

## 元数据
- `skill_id`: `technology_opportunity_identification`
- `version`: `1.0.0`
- `status`: `proposed`
- `type`: `analysis`
- `description`: 从技术、产业、政策、需求和竞争变化中识别值得关注的技术机会，并形成机会假设。

## 1. 适用场景与触发条件
前沿技术扫描、技术机会清单、战略技术识别

## 2. 不适用场景
- 用户问题不涉及本 Skill 的专业范围；
- 关键输入缺失且无法通过前序 Skill 或澄清补齐；
- 需要的工具未配置且无法用已授权数据完成；
- 用户要求的操作超出当前权限。

## 3. 输入
字段摘要：`industry, technology_scope, geography, horizon, enterprise_context, evidence_set`

详细字段以本目录 `input.schema.json` 为准。所有日期使用 ISO 8601；地域、时间范围和技术分类应显式表达。

## 4. 前置依赖
按任务计划获取前序 Skill 输出；不得假定所有前序 Skill 必须执行。

## 5. 执行步骤
定义机会边界；识别驱动变化；构建候选技术池；分析新颖性和潜在影响；识别需求场景与产业条件；评估不确定性；形成机会假设和待验证问题。

## 6. 专业方法
PEST/PESTEL、弱信号识别、技术雷达、技术-需求匹配、情景分析

方法选择必须解释“为什么适用”。样本不足、数据质量不满足或方法假设不成立时，应降级使用定性分析并说明限制。

## 7. 工具依赖
建议接口：`trend_data_query, patent_topic_analysis, market_signal_search`

工具接口仅为逻辑契约。Codex 必须先检查现有平台能力，再通过 Adapter 实现。工具未接入时返回 `TOOL_NOT_CONFIGURED`，不得伪造结果。

## 8. 输出
机会清单、机会描述、驱动因素、潜在应用、机会窗口、证据和不确定性。

输出结构遵循 `output.schema.json`。重要结论必须关联 evidence_ids。

## 9. 质量门槛
机会识别不等于成熟度判断；不得仅凭热度认定颠覆性；明确假设与证据。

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
  "skill_id": "technology_opportunity_identification",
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
