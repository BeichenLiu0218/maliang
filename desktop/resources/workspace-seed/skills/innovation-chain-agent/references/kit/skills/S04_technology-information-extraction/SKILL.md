# S04｜技术信息抽取

## 元数据
- `skill_id`: `technology_information_extraction`
- `skill_code`: `S04`
- `version`: `2.0.0`
- `layer`: `sensing`
- `status`: `specification_ready`（仅表示规范已定义，不代表运行时已接通）
- `description`: 从解析内容中抽取技术实体、参数、路线、主体、应用、事件、阶段和原文证据定位。

## 1. 核心问题与职责边界
从解析内容中抽取技术实体、参数、路线、主体、应用、事件、阶段和原文证据定位。

**边界：** 本技能回答“材料中可结构化抽取哪些信息”。不负责最终分类体系决策或证据强度裁定。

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
- `parsed_documents`
- `extraction_targets`
- `taxonomy_version`
- `entity_dictionary`

详细字段以同目录 `input.schema.json` 为准。日期采用 ISO 8601；范围、时间窗、技术对象和数据截止日期必须显式表达。

## 5. 标准执行流程
1. 按抽取目标拆分原子字段
2. 识别技术名称、别名、原理、组成、参数、单位和测试条件
3. 识别技术路线、关键部件、应用场景和限制
4. 抽取企业/机构/团队/产品/项目等主体
5. 识别技术阶段、时间、地域和事件
6. 为每个字段绑定原文定位与抽取置信度
7. 区分原文明确陈述、模型推断和未提及字段

## 6. 标准输出
- `technology_facts`
- `technical_parameters`
- `entities`
- `relationships_candidates`
- `event_candidates`
- `field_provenance`

输出必须符合同目录 `output.schema.json`，并使用统一 Skill Envelope。

## 7. 质量门槛
未在原文出现的字段必须留空或标 not_stated；单位、测试条件和比较基线不可省略。

所有事实性输出应关联 `evidence_ids`；推断、假设、未核验事项必须单独标注。

## 8. 工具依赖与降级
工具只允许通过平台 Adapter 调用。逻辑工具名称不代表当前平台已经接通。调用前检查工具注册状态；未配置返回 `TOOL_NOT_CONFIGURED`，超时返回 `TOOL_TIMEOUT`，权限不足返回 `PERMISSION_DENIED`。Mock 数据必须显式标记 `is_mock=true`，不得进入正式事实结论。

## 9. 与其他 Skill 的协作
- 接收上游结构化结果及其证据引用，不要求重新检索已核验材料。
- 发现上游输入缺口时，向总调度器返回 `next_skill_candidates` 和缺口说明，不私自假设上游已完成。
- 不覆盖其他 Skill 的专业结论；发现冲突时保留冲突并请求调度器触发复核。

## 10. 测试用例
- **1.** 原文未提供参数时不得补值。
- **2.** 参数有单位但无测试条件时标记 comparability_limited。
- **3.** 同一技术多种别名需保留原文名并提出规范名候选。

## 11. 完成状态判定
- `completed`：本技能职责内任务完成，必要字段与证据已输出。
- `partial`：完成部分工作，但存在数据、工具或证据缺口。
- `blocked`：关键依赖/权限/输入导致无法继续。

不得将“生成了计划”标记为 `completed`。
