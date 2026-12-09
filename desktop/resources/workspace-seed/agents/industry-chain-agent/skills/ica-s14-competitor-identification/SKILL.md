---
name: ica-s14-competitor-identification
description: >
  ICA专属·S14｜产业竞争者识别（竞争者识别与分层）：识别产业竞争者并分层：直接/间接/潜在竞争者，按市场位置、规模、技术路线、区域布局分层建卡，说明入选与排除理由；对象是产业内企业群，不做投资标的筛选。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S14"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S14｜产业竞争者识别（竞争者识别与分层）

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
识别直接、间接、潜在、跨界和替代性竞争者。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
产业范围、主体库、产品和市场证据

## 3. 输出契约
competitors.json；竞争者名单及分层图

## 4. 执行流程
定义竞争维度；识别产品/客户/区域/技术重叠；记录纳入理由和排除理由。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
不得仅凭同行业标签判定竞争关系。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S14",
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
- competition_research / full_industry_study W05 竞争端入口；
- 任务要求"识别该产业的主要玩家/竞争格局"；
- S12 主体清单需要竞争视角重组（谁与谁在同一生态位竞争）；
- 监测发现新进入者需要纳入竞对集。

## 12. 详细执行步骤（ICA 细化）
1. 竞争集定义：以 S02 边界+S10 链结构为基准，确定"在哪些环节/区域/客户群争夺"才算竞争者，写入判定标准。
2. 候选收集：从实体库（S05）、主体研究（S12）、事件流（S06）、检索补充四路收集候选。
3. 三层分类：直接竞争者（同环节同客户群同地域）、间接竞争者（替代品/相邻环节延伸）、潜在竞争者（adjacent 产业可迁移能力者/已公告进入者）；每个候选给分类判据。
4. 分层画像（轻量）：市场位置（份额或位次，有据才写）、规模档（营收/产能/出货，公开口径）、技术路线标签（事实级）、区域重心。
5. 入选/排除登记：每个候选记录 include/exclude 决定与理由——排除理由与入选理由同等重要（防"漏掉大厂"质询）。
6. 竞争格局结构：集中度（CR3/CR5，可算才算）、阵营划分（技术路线阵营/生态阵营/区域阵营）、格局稳定性判据（近 3 年位次变动）。
7. 竞对档案初始化：入选者建档 competitor_profile（为 S15-S17 深研做准备），标注深研优先级。
8. 输出 T21（竞争者识别与分层图谱）填充数据。
9. 边界：竞争者作为投资标的的估值比较→资本链；本 Skill 只做产业竞争视角识别。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S14",
  "status": "completed|partial|blocked",
  "competition_set_criteria": "",
  "competitors": [{"entity_id": "", "layer": "direct|indirect|potential", "criteria_note": "", "segments": ["SEG-01"], "regions": [], "position": {"share": null, "rank": null, "basis": ""}, "scale_tier": "", "tech_route_tags": [], "deep_dive_priority": 1, "evidence_refs": []}],
  "excluded": [{"entity_id": "", "reason": ""}],
  "market_structure": {"cr3": null, "cr5": null, "caliber": "", "camps": [{"name": "", "members": [], "basis": ""}], "stability_note": ""},
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 三层分类判据一致应用，无拍脑袋分层；
- [ ] 排除决定 100% 留痕；
- [ ] 份额/位次仅在有据时填写，null 不臆造；
- [ ] 集中度计算口径明示（按什么算、哪年、含不含哪些主体）；
- [ ] 潜在竞争者有"可迁移能力"事实依据（公告/布局/技术同源）。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 竞争集模糊（产业边界重叠） | 按 S02 口径先行，重叠主体双列并标注 cross_boundary |
| 份额数据互相矛盾 | conflict 并列+口径分析，集中度按可选口径区间给出 |
| 新兴主体信息极少 | potential 层收录+minimal_profile，进入监测名单 |
| 外资主体中文名混乱 | 强制走 S05 消歧后引用 entity_id |
| 竞对深研超出本期资源 | 按 deep_dive_priority 排序执行，其余列入 next_actions（partial） |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：层3 竞争格局
- **七步环节**：R5
- **必调框架与用法**：
  - **战略集团图**：选两个真正决定移动壁垒的维度作轴（技术路线/客户群/垂直整合度等，不随手选规模份额）；集团间移动壁垒必须说清。
  - **竞争分层**：领导者/挑战者/利基者/潜在进入者；公司名单罗列无分层无集团=未穿透。
- **输出落点**：竞对识别分层表＋战略集团图（T21）。
