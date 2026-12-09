# S11｜技术机会评价

## 元数据
- `skill_id`: `technology_opportunity_evaluation`
- `skill_code`: `S11`
- `version`: `2.0.0`
- `layer`: `opportunity`
- `status`: `specification_ready`（仅表示规范已定义，不代表运行时已接通）
- `description`: 综合技术潜力、产业价值、发展窗口、企业相关性、可实现性和风险评价技术机会。

## 1. 核心问题与职责边界
综合技术潜力、产业价值、发展窗口、企业相关性、可实现性和风险评价技术机会。

**边界：** 本技能回答“值得关注/投入的优先级如何”。不代替预算审批或项目立项。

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
- `technology_candidates`
- `evaluation_objective`
- `criteria`
- `weights_or_weight_policy`
- `enterprise_context`
- `evidence_set`

详细字段以同目录 `input.schema.json` 为准。日期采用 ISO 8601；范围、时间窗、技术对象和数据截止日期必须显式表达。

## 5. 标准执行流程
1. 明确评价对象、决策场景和时间窗口
2. 选择指标并定义评分锚点
3. 确认权重来源或标记为建议权重
4. 逐项绑定证据并标记 N/A
5. 执行评分/排序与敏感性分析
6. 分析争议项、风险和信息缺口

## 6. 标准输出
- `criteria_and_weights`
- `scores_with_evidence`
- `rankings`
- `sensitivity_analysis`
- `decision_notes`

输出必须符合同目录 `output.schema.json`，并使用统一 Skill Envelope。

## 7. 质量门槛
不可比数据不得硬评分；无用户/专家确认时不把建议权重包装为正式权重。

所有事实性输出应关联 `evidence_ids`；推断、假设、未核验事项必须单独标注。

## 8. 工具依赖与降级
工具只允许通过平台 Adapter 调用。逻辑工具名称不代表当前平台已经接通。调用前检查工具注册状态；未配置返回 `TOOL_NOT_CONFIGURED`，超时返回 `TOOL_TIMEOUT`，权限不足返回 `PERMISSION_DENIED`。Mock 数据必须显式标记 `is_mock=true`，不得进入正式事实结论。

## 9. 与其他 Skill 的协作
- 接收上游结构化结果及其证据引用，不要求重新检索已核验材料。
- 发现上游输入缺口时，向总调度器返回 `next_skill_candidates` 和缺口说明，不私自假设上游已完成。
- 不覆盖其他 Skill 的专业结论；发现冲突时保留冲突并请求调度器触发复核。

## 10. 测试用例
- **1.** 关键指标缺失时显示 N/A 并说明排序影响。
- **2.** 权重轻微变化导致排序翻转时标记不稳健。
- **3.** 评分无证据支撑时不得输出确定排名。

## 11. 完成状态判定
- `completed`：本技能职责内任务完成，必要字段与证据已输出。
- `partial`：完成部分工作，但存在数据、工具或证据缺口。
- `blocked`：关键依赖/权限/输入导致无法继续。

不得将“生成了计划”标记为 `completed`。
