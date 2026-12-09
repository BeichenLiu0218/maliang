# S07｜技术分类识别

## 元数据
- `skill_id`: `technology_classification`
- `skill_code`: `S07`
- `version`: `2.0.0`
- `layer`: `cognition`
- `status`: `specification_ready`（仅表示规范已定义，不代表运行时已接通）
- `description`: 将技术对象映射到受控分类体系，维护主分类、关联标签、别名和版本。

## 1. 核心问题与职责边界
将技术对象映射到受控分类体系，维护主分类、关联标签、别名和版本。

**边界：** 本技能回答“技术应归到哪里”。不负责发明新分类体系或把应用场景当技术本体。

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
- `technology_facts`
- `taxonomy_version`
- `enterprise_tech_map_version`
- `classification_policy`

详细字段以同目录 `input.schema.json` 为准。日期采用 ISO 8601；范围、时间窗、技术对象和数据截止日期必须显式表达。

## 5. 标准执行流程
1. 优先匹配企业技术图谱 L4 叶子节点
2. 再映射至 TECHNOLOGY_TAXONOMY 骨架层 T1-T10
3. 保留主分类与多关联标签
4. 区分技术、路线、产品、材料、工艺、应用场景
5. 无合适节点时进入 T0.pending 并说明原因
6. 记录映射置信度、候选路径和版本

## 6. 标准输出
- `canonical_technology_id`
- `l4_node`
- `taxonomy_path`
- `aliases`
- `related_tags`
- `pending_items`

输出必须符合同目录 `output.schema.json`，并使用统一 Skill Envelope。

## 7. 质量门槛
遵循两段式归类；不得为了归类强行塞入不适合节点；分类变化必须版本化。

所有事实性输出应关联 `evidence_ids`；推断、假设、未核验事项必须单独标注。

## 8. 工具依赖与降级
工具只允许通过平台 Adapter 调用。逻辑工具名称不代表当前平台已经接通。调用前检查工具注册状态；未配置返回 `TOOL_NOT_CONFIGURED`，超时返回 `TOOL_TIMEOUT`，权限不足返回 `PERMISSION_DENIED`。Mock 数据必须显式标记 `is_mock=true`，不得进入正式事实结论。

## 9. 与其他 Skill 的协作
- 接收上游结构化结果及其证据引用，不要求重新检索已核验材料。
- 发现上游输入缺口时，向总调度器返回 `next_skill_candidates` 和缺口说明，不私自假设上游已完成。
- 不覆盖其他 Skill 的专业结论；发现冲突时保留冲突并请求调度器触发复核。

## 10. 测试用例
- **1.** 精确匹配 L4 时输出节点ID/名称及骨架映射。
- **2.** 跨领域技术可有一个主分类和多个关联标签。
- **3.** 找不到适配节点时进入 T0.pending，不创建隐性新分支。

## 11. 完成状态判定
- `completed`：本技能职责内任务完成，必要字段与证据已输出。
- `partial`：完成部分工作，但存在数据、工具或证据缺口。
- `blocked`：关键依赖/权限/输入导致无法继续。

不得将“生成了计划”标记为 `completed`。
