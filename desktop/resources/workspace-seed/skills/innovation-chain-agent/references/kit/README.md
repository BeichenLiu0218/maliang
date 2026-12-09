# 长安汽车创新链智能体｜优化构建包
定位：面向企业技术情报、创新机会识别、技术趋势研判、产业影响分析与企业技术决策的 Skill/Agent 规格包。

## 本包是什么
本包包含主 Skill 入口、22个专业 Skill 规范、知识图谱/分类体系、监测矩阵、数据 Schema、路由工作流、Runtime 设计、评测标准和 Codex 构建任务书。它是可供目标平台加载/由 Codex 实施的工程规格包，**不是已经部署的在线服务，也不声称已连接任何未核验工具**。

## V3 主要改动
1. 将能力体系统一为22个专业 Skill，消除 V2 的12 Skill 与22 Skill编号冲突。
2. 原12 Skill 完整保留在 `legacy/v1-12-skills/`，作为历史版本和迁移参考。
3. 每个新 Skill 有独立 SKILL.md、输入/输出 Schema、专属测试用例。
4. 新增 S01 六维覆盖与主体发现机制、15监测方向×9观察角度矩阵。
5. 新增 Agent Runtime 规划-执行-观察-纠错-终止闭环规格。
6. 统一证据对象、来源等级/证据强度、状态和错误码。
7. 移除“所有输出必须HTML”的硬约束，交付格式改为服从用户本次要求。
8. 保留 V2 的企业技术图谱、分类骨架、9份 Excel 源文件及既有工作流/方法资料。

## 目录导航
- `SKILL.md`：主 Skill 入口和调度规则。
- `AGENT.md / USER.md / RULE.md / MEMORY.md`：核心角色与治理文件。
- `skills/`：22个规范化专业 Skill。
- `legacy/v1-12-skills/`：V2原12个 Skill 文件，原样保留。
- `knowledge/`：技术分类、1252点企业图谱、监测矩阵、来源覆盖、事件分类和方法规范。
- `schemas/`：任务、Skill Envelope、证据、技术、主体、事件、关系和评价对象Schema。
- `assets/tech-map-sources/`：用户提供的9份Excel图谱源文件。
- `config/`：Skill注册表、路由矩阵和工作流目录。
- `runtime/`：Agent Runtime 设计规格，不是已部署运行时代码。
- `schemas/`：任务、Skill Envelope 和证据数据结构。
- `evaluation/`：测试和质量评价。
- `implementation/`：分阶段建设计划与待平台确认项。

## 给 Codex 的推荐入口
先阅读 `CODEX_BUILD_INSTRUCTIONS.md`，再检查目标仓库和平台原生 Skill 规范。随后按 `implementation/BUILD_PLAN.md` 分阶段实施。不得假设马良工具已经接通；必须在目标环境逐项验证。

## 重要边界
- V3 规范文件完整，不等于运行时已实现。
- `specification_ready` 只代表 Skill 规范已编写。
- 工具接入状态必须由目标工作区运行时探测并记录。
- 9份Excel的非空数据行合计1252；图谱仅为检索/分类辅助，不是全球技术全集。
- 企业内部能力诊断需要授权数据。
