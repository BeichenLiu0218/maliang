# 人才引进与外部合作建议

- Skill ID: `talent_acquisition_collaboration`
- 编号：T09
- 所属智能体：人才链智能体
- 类型：专业分析/决策支持
- 版本：1.0.0

## 目标与边界
形成招聘、校企合作、专家顾问、联合实验室和项目合作等补充方案。
本Skill负责形成可追溯的分析结果，不直接执行招聘、资金拨付、投资交易、采购定点、供应商准入或合同签署。

## 触发条件
当用户请求涉及“人才引进与外部合作建议”对应的对象、问题或决策时调用。若任务不涉及该主题，或输入数据未经授权，不调用。

## 输入要求
- 明确分析对象、业务场景、组织/产品/项目范围。
- 明确时间范围、地域范围和数据截止时间。
- 提供可用内部数据源与外部信息权限。
- 说明约束条件、评价目标和期望输出。
- 必填字段见 `input.schema.json`。

## 前置依赖
根据任务DAG确定；若输入已完整可跳过上游Skill。

## 执行步骤
1. **任务界定**：确认对象、范围、口径、目标和决策用途；识别关键缺失参数。
2. **数据准备**：检索授权内部数据与适用外部来源；记录数据时间、口径和覆盖范围。
3. **清洗与结构化**：实体消歧、字段标准化、去重；保留原始记录和处理日志。
4. **专业分析**：采用Make-or-Buy-Partner、人才寻访漏斗；仅在数据条件满足时使用相应方法。
5. **交叉核验**：对关键事实进行多源核验；标注冲突、缺失、推断和假设。
6. **形成结论**：给出发现、差距/机会/风险、备选方案和建议。
7. **质量检查**：验证Schema、证据引用、计算结果、权限和不确定性披露。

## 方法适用规则
- 定性方法用于结构化问题识别，不替代可量化计算。
- 量化评分必须定义指标方向、量纲、标准化方法、权重和缺失值规则。
- 样本不足或口径不一致时，不进行伪精确排名。
- 预测和情景结果必须标明假设，不得表述为确定事实。

## 工具接口（建议适配器）
- `search_external_sources(query, filters)`
- `query_authorized_internal_data(dataset, filters)`
- `parse_documents(file_refs, extraction_profile)`
- `resolve_entities(records, entity_type)`
- `run_deterministic_analysis(method, dataset, parameters)`
- `write_analysis_artifact(task_id, artifact)`（须经权限校验）
以上为接口契约建议，Codex需检查目标平台已有接口，不得假定已实现。

## 输出
遵循 `output.schema.json`，至少包括：
- task_id、skill_id、status、scope、as_of
- findings、recommendations、evidence、assumptions
- data_gaps、risks、confidence、human_review_required
- execution_log、skill_version

## 失败与降级
- 数据源不可用：返回部分结果和不可用数据源清单。
- 关键字段缺失：请求补充或标注无法判断，不猜测。
- 数据冲突：并列呈现来源及差异，升级人工核验。
- 算法失败：保留原始数据和错误信息，不用模型口算替代。

## 验收标准
- 输入输出Schema校验通过；
- 重要结论可追溯到证据；
- 计算由确定性服务完成并可复算；
- 对缺失、冲突和不确定性有明确处理；
- 不触发未授权的高影响动作。
