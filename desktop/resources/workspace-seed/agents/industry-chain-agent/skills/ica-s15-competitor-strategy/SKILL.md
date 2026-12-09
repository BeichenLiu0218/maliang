---
name: ica-s15-competitor-strategy
description: >
  ICA专属·S15｜竞争对手战略研究（竞争对手战略全景分析）：研究竞争对手战略全景：战略定位、业务组合、路线图与重大战略动作（转型/扩张/收缩/联盟），基于公开披露与可信报道，区分事实与推断，标注证据与置信度。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S15"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S15｜竞争对手战略研究（竞争对手战略全景分析）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：competition_research / full_industry_study W05

## 0. Harness 运行时适配（宿主专节，先读）
- 本 Skill 是 **Industry Chain Agent（agent id: `industry-chain-agent`）** 的专属技能，仅由 ICA 会话加载执行；其他智能体不得调用。
- 角色包根目录：`ica/`（相对 ICA 工作区 `agents/industry-chain-agent/`）。
- 数据契约：`ica/05_schemas/*.schema.json`；团队接口：`ica/interfaces/`（team_input / team_output / collaboration_contract）。
- 成果输出目录：ICA 工作区 `artifacts/`；正式 HTML 交付复制/生成到马良工作区 `websites/` 并 send 给用户。
- 证据台账：`ica/knowledge_base/evidence/`；实体库：`ica/knowledge_base/entities/`。
- 状态词表（三态）：`completed` / `partial` / `blocked`；工具缺失输出 `TOOL_NOT_CONFIGURED`，绝不假装执行。
- 边界纪律：技术创新链→innovative-ai-agent；资本链→capital-chain-agent；人才链→talent-chain-agent；跨链融合→four-chain-fusion-agent；机会筛选与投资/进入决策→团队层。超出边界一律产出 collaboration_request。
### 宿主工具映射（Harness 原生）
| 逻辑能力 | 宿主工具 | 缺失时行为 |
|---|---|---|
| web_search | web_search / browser(cn.bing.com?ensearch=1) | 标记覆盖缺口，TOOL_NOT_CONFIGURED |
| web_open | web_fetch / browser(get_text,snapshot) | 换可访问源或标记 source_unavailable |
| workspace_read | read / ls / search_files | blocked（必需源文件不可得时） |
| workspace_write | write / edit | 内容内联返回并标记 artifact_generation_blocked |
| html_render_or_write | write(模板填充产物) + send(交付) | 生成HTML源码内联返回 |
| structured_data_store | write(JSON/CSV 至 ica/knowledge_base/) | 文件持久化替代数据库 |
| clock | time 工具 / bash | 显式声明假定日期 |
| team_message | agent_delegate(经团队层路由) | 协作请求写入产出 collaboration_requests 字段 |
| data_analysis | bash(python) | 降级为定性分析并披露 |


## 1. 职责定位
形成竞争对手战略档案，分析定位、业务、目标、优势短板和战略变化。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
competitors.json、企业公开资料、事件

## 3. 输出契约
competitor_profiles.json；战略全景卡

## 4. 执行流程
按企业逐一分析产品、技术、产业、投资、合作、市场、全球化和财务战略。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
事实与分析分层；战略目标引用公开表述或标注推断。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S15",
  "status": "completed|partial|blocked",
  "scope": {},
  "findings": [],
  "structured_data": {},
  "evidence_refs": [],
  "quality_checks": [],
  "limitations": [],
  "next_actions": []
}
```

## 11. 适用场景与触发条件（ICA 细化）
- competition_research W05 对 priority 竞对的战略深研；
- full_industry_study 竞争端 pillar；
- 竞对发生重大战略动作（转型/大规模扩产/联盟）后的专项研判；
- 任务方点名要求分析特定企业战略。

## 12. 详细执行步骤（ICA 细化）
1. 战略定位提取：官方表述（愿景/定位/口号）+ 实际行为（资源投向）双轨记录，两者背离时显式指出。
2. 业务组合分析：业务板块结构、各板块角色（现金牛/增长引擎/期权型投入）、近 3 年组合变化（进入/退出/加码/收缩）。
3. 战略动作时间线：并购/扩产/合作/组织变革/品牌动作按时间排列（复用 S06 事件），识别战略节奏与方向一致性。
4. 路线图梳理：公开发布的产品/技术/产能路线图（目标+时间表+当前进度对照），标注"言"与"行"的差距（延期/缩水/超预期）。
5. 资源承诺信号：资本开支计划、研发投入、人员扩张（公开口径）、基地投资——用资源承诺验证战略宣称的可信度。
6. 战略意图推断：基于事实链给出 inference 级判断（如"向 X 转型/纵向一体化/区域聚焦"），每条推断列出支撑事实与反例检查。
7. 对我方（长安/团队）含义：竞争压力点、可能的合作面、需要监测的战略触发器——产业竞争视角表述，不做投资决策。
8. 输出 T22（竞争对手战略全景）填充数据；战略档案入竞对 profile。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S15",
  "status": "completed|partial|blocked",
  "competitor_id": "ENT-...",
  "positioning": {"official": [{"statement": "", "source": "", "date": "", "evidence_refs": []}], "revealed": [{"action": "", "evidence_refs": []}], "gap_note": ""},
  "portfolio": [{"segment": "", "role": "cash_cow|growth|option", "trend": "expand|maintain|shrink|exit", "evidence_refs": []}],
  "strategy_timeline": [{"date": "", "action": "", "type": "ma|capacity|partnership|org|brand", "event_id": ""}],
  "roadmap_vs_delivery": [{"item": "", "announced": "", "current": "", "gap": "on_track|delayed|shrunk|exceeded", "evidence_refs": []}],
  "resource_commitment": [{"type": "capex|rd|headcount|site", "amount": "", "period": "", "evidence_refs": []}],
  "intent_inferences": [{"inference": "", "supporting_facts": [], "counter_check": "", "confidence": "high|medium|low", "kind": "inference"}],
  "implications": [{"type": "pressure|cooperation|watch", "note": "", "trigger": ""}],
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 官方宣称与实际行为分栏记录，背离显式化；
- [ ] 每条意图推断 ≥2 支撑事实 + 反例检查（Q03：inference 标注）；
- [ ] 路线图对照有"宣布时点"与"当前状态"两列证据；
- [ ] 无内部信息伪装（全部来源可公开定位）；
- [ ] implications 不含投资建议措辞。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 非上市竞对披露极少 | 依赖工商/招投标/招聘/新闻侧写，全部标 low_confidence+来源性质声明 |
| 战略表述频繁变化 | 时间线呈现变化轨迹本身作为发现，不强行归一 |
| 传闻级战略消息 | unverified 隔离，不入战略档案正文 |
| 需要评估其技术实力深度 | collaboration_request → innovative-ai-agent |
| 竞对档案与资本链档案冲突 | 以各自职责域为界：战略事实归 ICA，估值/股权归资本链，冲突提交融合智能体 |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：层3 竞争格局
- **七步环节**：R5
- **必调框架与用法**：
  - **BCG 增长-份额矩阵**：用于多元化竞对的业务组合分析（该竞对把本链业务当现金牛还是问号，决定其投入意志）。
  - **战略意图-资源承诺一致性检验**：说的（战略表述）与投的钱（扩产/并购/研发/招聘）是否对得上；不一致本身是重要信号。
  - **在位者反应函数**：价格战/锁定/诉讼/标准战的可能反应，供机会卡失效条件。
- **输出落点**：竞对战略全景（T22–T24）。
