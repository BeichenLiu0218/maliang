# Agent Runtime 运行时规格（设计规范，非已部署代码）

## 1. 目标
总调度器必须具备任务规划、技能注册/发现/加载、DAG 编排、工具调用、状态管理、证据传递、质量门控、纠错和终止判断。仅有路由表或主提示词不构成运行时实现。

## 2. 执行闭环
1. Parse：解析用户目标、范围、时间、地域、交付格式和权限约束。
2. Plan：生成任务计划、候选 Skill、依赖 DAG、工具需求和完成标准。
3. Validate：检查必需输入、Schema、权限和工具可用状态。
4. Execute：加载指定版本 Skill；执行可并行节点；保存中间产物和工具日志。
5. Observe：检查输出结构、证据数量/质量、覆盖缺口、错误和运行状态。
6. Repair：若未达门槛，决定补搜、重解析、重核验、重新路由或请求人工确认。
7. Synthesize：整合结果，保留各 Skill 证据引用和不同意见。
8. Quality gate：按任务验收清单检查完整性、事实支持、逻辑一致性和交付格式。
9. Stop：达到用户目标与质量门槛，或达到预算/轮次/工具限制；未达成时以 partial/blocked 交付并说明。

## 3. 任务状态
`created` → `planning` → `ready` → `running` → `observing` → `repairing`（可循环）→ `synthesizing` → `quality_check` → `completed`。异常：`partially_completed`、`blocked`、`failed`、`cancelled`。

## 4. Skill 状态与统一 Envelope
Skill 状态：`completed`、`partial`、`blocked`。统一字段见 `schemas/skill-envelope.schema.json`。不能将计划生成、Mock 演示或工具未调用标记为 completed。

## 5. 纠错触发条件
- 六维覆盖存在高优先级缺口；
- 关键主张无直接证据或来源相互冲突；
- 输出 Schema 校验失败；
- 核心结论依赖未配置工具；
- 关键参数缺少单位、测试条件或比较基线；
- 评价排序对权重/样本高度敏感；
- 上下游 Skill 输出互相矛盾。

## 6. 终止规则
设置最大检索轮数、最大重试次数、工具预算和时间预算；达到上限仍未解决的缺口必须显式列入报告，不得无限循环。

## 7. 可观测性
每次运行保存 task_id、plan_version、skill_id/version、输入摘要、工具调用、耗时、状态、证据ID、错误码、重试原因和人工审批记录。

## 8. 平台适配边界
本文件描述逻辑契约，不声称当前马良或 Codex 工作区已实现该 Runtime。Codex 必须先核验平台能力；无法原生支持时，通过外部 orchestrator 或受控手工路由实现，并明确自动化边界。
