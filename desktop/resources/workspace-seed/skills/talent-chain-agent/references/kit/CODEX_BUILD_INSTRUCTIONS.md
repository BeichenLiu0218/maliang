# Codex构建说明｜人才链智能体

## 目标
把本包转化为目标平台可运行的Agent/Skill系统。不能仅复制Prompt后宣称完成。

## 强制执行顺序
1. **环境盘点**：检查仓库、语言/框架、Agent入口、Skill加载规则、数据库、权限、日志、部署目标；形成`environment_inventory.md`。
2. **缺口确认**：将`integration/TOOL_CONTRACTS.md`与实际工具逐项比对，标记available/partial/not_configured/access_denied。
3. **骨架实现**：主Agent、Skill Registry、任务Envelope、DAG调度、状态持久化、审计日志和停止策略。
4. **知识底座**：实体消歧、事件/关系/evidence ID、来源配置、知识版本和权限元数据。
5. **Skill实现**：按注册表实现18个Skill；每个Skill使用专属schema和测试，不允许用同一段泛化Prompt代替全部Skill。
6. **数据接入**：逐一接外部来源/授权内部数据；无接口时返回`TOOL_NOT_CONFIGURED`，不得使用伪造数据。
7. **工作流实现**：实现`workflows/WORKFLOW_CATALOG.md`中的端到端流程，保留中间结果、断点续跑和人工审批。
8. **HTML报告**：实现自包含HTML渲染；可视化类型按`REPORT_VISUALIZATION_SPEC.md`选择，数据表可展开，来源可追溯。
9. **测试与验收**：JSON Schema校验、全部Skill测试、数据缺失/冲突/权限/提示注入/高影响决策、安全与性能测试。
10. **交付**：输出测试报告、工具连接矩阵、未完成项、部署说明和版本号。

## 不允许
- 不得假定历史示例工具名已在平台中存在。
- 不得在没有证据/数据源时生成看似真实的投资、供应商、人才或市场数据。
- 不得让LLM直接心算复杂指标或伪造图表序列。
- 不得自动执行投资、融资、采购、录用、合同或数据导出等高影响动作。
