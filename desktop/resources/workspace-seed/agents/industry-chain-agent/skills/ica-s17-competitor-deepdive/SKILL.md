---
name: ica-s17-competitor-deepdive
description: >
  ICA专属·S17｜竞争对手合作、技术、财务与全球化研究（竞争者合作、技术、财务与全球化分析）：研究竞争对手合资合作网络、技术研发方向与投入、经营财务表现（营收/利润/毛利/研发费用，仅公开披露口径）、全球化布局与出海动作；财务仅做产业竞争力解读，资本运作深度研究移交资本链智能体。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S17"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S17｜竞争对手合作、技术、财务与全球化研究（竞争者合作、技术、财务与全球化分析）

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
研究合资合作、研发专利、经营财务和海外布局。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
企业公告、年报、专利、合作与海外资料

## 3. 输出契约
alliances.json、technology.json、financials.json、globalization.json

## 4. 执行流程
记录合作形式和进展；技术路线与专利；财务口径；海外实体、基地、认证和市场。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
财务标注年度/币种/合并口径；未披露字段不推算填充。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S17",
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
- competition_research W05 竞对合作/技术/财务/全球化深研；
- full_industry_study 竞争端收口；
- 竞对重大合作、财报发布、出海动作后的专项更新；
- S15/S16 需要资源与网络证据支撑时。

## 12. 详细执行步骤（ICA 细化）
1. 合资合作网络：合作方/形式（合资/联盟/供应/技术授权/产学研）/领域/时间/持股或规模（仅公开披露）/进展状态；网络图谱数据（节点=主体，边=合作类型）。
2. 技术研发面（产业事实级）：研发组织（研究院/实验室布局）、研发投入（金额/占比，公开口径）、技术方向标签、代表性成果（发布/量产级）；TRL 与路线深评→创新链协作请求。
3. 经营财务面（公开披露口径）：营收/利润/毛利率/研发费用/资本开支，多期序列（≥3 年可得时），口径注明（准则/合并范围/币种）；财务健康度只做产业竞争力解读（如"研发投入强度高于行业均值"），不做估值与投资评级（资本链职责）。
4. 全球化布局：海外市场进入序列（时间×区域×模式：出口/KD/本地建厂/并购）、海外营收占比、区域重心迁移；地缘风险暴露事实（关税/制裁/合规事件，公开记录）。
5. 综合竞争力量化（可选，证据充分时）：构建多维评分卡（规模/技术/财务/全球化/合作网络），每维得分绑定事实与权重说明——权重与算法公示，结果标 computed+可复算。
6. 横向对比：与同层竞对（S14 分层）关键指标并排表，口径对齐声明。
7. 输出 T25（合资合作图谱）/T26（技术研发图谱）/T27（经营财务分析）/T28（全球化布局地图）填充数据。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S17",
  "status": "completed|partial|blocked",
  "competitor_id": "ENT-...",
  "partnerships": [{"partner": "ENT-...", "form": "jv|alliance|supply|tech_license|research", "domain": "", "announced": "", "status": "active|ended|announced_only", "scale_note": "", "evidence_refs": []}],
  "rd_posture": {"orgs": [{"name": "", "location": "", "focus": ""}], "spend": [{"year": "", "amount": "", "unit": "", "ratio": "", "caliber": "", "evidence_refs": []}], "directions": [], "notable_outputs": [{"desc": "", "kind": "fact", "evidence_refs": []}]},
  "financials": [{"year": "", "revenue": null, "profit": null, "gross_margin": null, "rd_expense": null, "capex": null, "currency": "", "standard": "", "evidence_refs": []}],
  "globalization": [{"region": "", "entry_year": "", "mode": "export|kd|local_plant|ma", "status": "", "evidence_refs": []}],
  "geo_risk_exposure": [{"risk": "", "fact": "", "evidence_refs": []}],
  "scorecard": {"weights": {}, "scores": {}, "method_note": "computed，可复算", "kind": "inference"},
  "peer_comparison": [{"metric": "", "values": [{"entity_id": "", "value": "", "year": "", "caliber": ""}]}],
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 财务数字全部来自披露/权威数据源，准则+币种+合并范围注明；
- [ ] 合作网络每条边有类型+时间+状态+证据（Q05）；
- [ ] 评分卡权重算法公示、可复算、标 inference；
- [ ] 无估值/评级/买卖建议类表述（资本链边界）；
- [ ] 技术成果仅登记发布/量产事实，深评已转协作请求。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 非上市无财报 | 工商年报/债券募集书/权威估算并列，标 caliber+confidence，缺口披露 |
| 合作仅公告未落地 | announced_only 状态+进展监测触发器，不当作既成事实 |
| 财务口径变更（准则切换） | 序列断点标注，跨口径不直接比较 |
| 海外信息不可及 | 区域矩阵留白+gap 登记，不用国内报道脑补 |
| 需要股权穿透/估值 | collaboration_request → capital-chain-agent |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：层3 竞争格局／层5 企业能力
- **七步环节**：R5
- **必调框架与用法**：
  - **供应链绑定关系分析**：独供/合资/股权/长协的锁定结构，找出尚未被排他锁死的二供/新场景空位（双源核验）。
  - **财务质量验证**：毛利率/经营现金流/研发强度/产能利用率用于验证能力与投入可持续性——不做个股估值评级（越界转资本链）。
- **输出落点**：竞对合作/技术/财务/全球化深档（T27–T28）。
