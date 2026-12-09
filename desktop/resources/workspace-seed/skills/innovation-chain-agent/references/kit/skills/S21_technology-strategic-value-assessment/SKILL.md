# S21｜技术战略价值评价

## 元数据
- `skill_id`: `technology_strategic_value_assessment`
- `skill_code`: `S21`
- `version`: `2.0.0`
- `layer`: `decision`
- `status`: `specification_ready`（仅表示规范已定义，不代表运行时已接通）
- `description`: 评价技术与企业战略、产品规划、竞争优势、长期能力和资源约束的匹配程度。

## 1. 核心问题与职责边界
评价技术与企业战略、产品规划、竞争优势、长期能力和资源约束的匹配程度。

**边界：** 本技能回答“这项技术对企业战略有多重要”。不直接批准投资或预算。

## 2. 适用场景
- 用户任务明确涉及本技能核心问题；
- 上游材料或工具结果足以支持本技能执行；
- 总调度器判断本技能能为任务增加独立价值。

## 3. 不适用场景
- 任务不涉及本技能核心问题；
- 必需输入缺失且无法补齐；
- 依赖工具未配置且无法用授权数据替代；
- 用户要求超出访问权限或本技能职责边界。

## 4. 必需输入
- `technology_opportunity`
- `enterprise_strategy_inputs`
- `capability_profile`
- `risk_profile`
- `evaluation_framework`

详细字段以同目录 `input.schema.json` 为准。日期采用 ISO 8601；范围、时间窗、技术对象和数据截止日期必须显式表达。

## 5. 标准执行流程
1. 确认战略目标与评价周期
2. 建立战略相关性、竞争价值、能力积累、窗口期和风险维度
3. 明确指标定义与权重来源
4. 将评分绑定证据和假设
5. 进行敏感性分析和战略情景对照
6. 形成价值判断、优先级建议和管理层决策问题

## 6. 标准输出
- `strategic_value_assessment`
- `criteria_weights`
- `evidence_linked_scores`
- `sensitivity`
- `decision_questions`

输出必须符合同目录 `output.schema.json`，并使用统一 Skill Envelope。

## 7. 质量门槛
战略价值不等于技术先进性；没有正式战略输入时明确采用假设情景。

所有事实性输出应关联 `evidence_ids`；推断、假设、未核验事项必须单独标注。

## 8. 工具依赖与降级
工具只允许通过平台 Adapter 调用。逻辑工具名称不代表当前平台已经接通。调用前检查工具注册状态；未配置返回 `TOOL_NOT_CONFIGURED`，超时返回 `TOOL_TIMEOUT`，权限不足返回 `PERMISSION_DENIED`。Mock 数据必须显式标记 `is_mock=true`，不得进入正式事实结论。

## 9. 与其他 Skill 的协作
- 接收上游结构化结果及其证据引用，不要求重新检索已核验材料。
- 发现上游输入缺口时，向总调度器返回 `next_skill_candidates` 和缺口说明，不私自假设上游已完成。
- 不覆盖其他 Skill 的专业结论；发现冲突时保留冲突并请求调度器触发复核。

## 10. 测试用例
- **1.** 先进但与企业战略无关的技术不得自动高分。
- **2.** 权重未经确认时标为建议权重。
- **3.** 资源约束信息缺失时不承诺投入规模。

## 11. 完成状态判定
- `completed`：本技能职责内任务完成，必要字段与证据已输出。
- `partial`：完成部分工作，但存在数据、工具或证据缺口。
- `blocked`：关键依赖/权限/输入导致无法继续。

不得将“生成了计划”标记为 `completed`。
