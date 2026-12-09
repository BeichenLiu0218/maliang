# 创新链智能体总体架构

## 1. 逻辑分层

1. 交互层：接收用户任务、文件和交付要求。
2. 主 Agent 层：意图识别、任务规划、Skill 选择、流程控制和结果综合。
3. Skill 层：12 个专业任务能力。
4. 方法与算法层：文献计量、专利计量、主题聚类、TRL规则、AHP、TOPSIS、S曲线、情景分析等。
5. 工具适配层：外部搜索、网页抓取、专利/论文查询、内部数据库、文档解析、计算和报告导出。
6. 数据与知识层：证据库、技术知识库、企业技术资产库、任务运行记录。
7. 治理层：权限、审计、质量评价、版本管理和人工审核。

## 2. 主 Agent 与 Skill 的职责边界

主 Agent：
- 识别任务目标和约束；
- 将复杂任务拆成子任务；
- 选择和排序 Skills；
- 判断是否并行；
- 处理失败、重试和人工确认；
- 汇总结果、检查质量并生成最终交付物。

Skill：
- 只负责定义明确的专业任务；
- 接受结构化输入；
- 调用声明过的工具；
- 返回结构化输出；
- 不擅自扩大研究范围；
- 不将未经验证的信息作为事实。

算法服务：
- 执行可重复的确定性计算；
- 返回计算参数、版本和结果；
- 不负责替代业务判断。

## 3. 任务 DAG

典型端到端链路：

`需求理解 → 数据搜集 → 文档解析 → 信息抽取分类 → 证据核验 → 专业分析 → 企业诊断 → 评价排序 → 布局规划 → 质量检查 → 报告`

可并行节点：
- 不同来源的信息搜集；
- 多家竞企分析；
- 多条技术路线分析；
- 内部技术资产查询与外部行业查询。

必须串行的典型依赖：
- 文档解析依赖已获取文档；
- 抽取依赖解析结果；
- 证据核验依赖证据记录；
- 技术短板分析依赖企业能力画像和对标结果；
- 布局规划依赖评价和诊断结果。

## 4. 运行状态

每个任务至少维护：
- task_id
- user_request
- normalized_goal
- scope
- plan
- skill_runs
- evidence_records
- tool_calls
- intermediate_artifacts
- approvals
- final_output
- status
- created_at / updated_at

建议状态：
`created → planning → running → waiting_for_tool / waiting_for_human → synthesizing → quality_check → completed`
异常状态：
`failed / partially_completed / cancelled`

## 5. Skill 版本治理

每个 Skill 维护 `skill_id`、`version`、`status`、`owner`、`updated_at`。任务执行时固定记录所用版本，保证结果可复现。修改评价权重或核心流程时提升版本并运行回归测试。
