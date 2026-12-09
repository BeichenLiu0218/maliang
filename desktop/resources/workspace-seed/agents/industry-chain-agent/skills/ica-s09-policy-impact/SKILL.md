---
name: ica-s09-policy-impact
description: >
  ICA专属·S09｜产业政策解读与影响分析（政策内容解析与影响评估）：解析政策核心条款（支持类/约束类/量化指标），评估对产业链各环节、主体与竞争格局的影响路径与强度，形成政策-产业关联图谱；只作产业影响分析，不替代团队政策智能体的政策合规判定。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S09"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S09｜产业政策解读与影响分析（政策内容解析与影响评估）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：policy_research / full_industry_study W03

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
解析政策目标、工具、重点领域、产业链环节和潜在影响。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
policy_catalog.json、产业结构初稿

## 3. 输出契约
policy_analysis.json；政策解读及影响图

## 4. 执行流程
区分原文规定与模型推导；分析财政金融、准入监管、标准、人才、科研、市场应用等。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
每条影响判断标注证据和推理链，不把推断伪装成原文。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S09",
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
- S08 政策档案建立后的影响评估（policy_research W03 收口）；
- full_industry_study 中政策端与产业端/竞争端的联动分析；
- 重大政策发布后的快速影响研判（监测升级）；
- 任务方要求评估"政策对产业链各环节的影响"时。

## 12. 详细执行步骤（ICA 细化）
1. 条款提取：从政策档案提取三类条款——支持类（补贴/税收优惠/基金/采购）、约束类（准入/限值/淘汰/合规义务）、量化指标类（目标值/时间表/适用范围）。
2. 量化指标表：目标值+单位+基准年+目标年+适用地域+考核层级，逐项对应原文条款定位符。
3. 影响路径分析：条款 → 受影响产业链环节（引用 S10 结构）→ 受影响主体类型（引用 S05/S12）→ 传导变量（成本/需求/供给/价格/技术路线/进入退出）。
4. 强度与时滞评估：影响强度 {strong, moderate, weak, uncertain} × 时滞 {immediate, short(<1y), medium(1-3y), long(>3y)}，每项给出判据（资金规模/强制力/历史类似政策效果）。
5. 受益/受限主体清单：按主体类型列出（不点名预测个股涨跌——那是投资建议，越界）。
6. 跨地域政策比较：同一政策域不同地域的力度差异与套利/迁移含义（产业转移方向）。
7. 关联图谱构建：政策×环节×主体×变量四类节点关联，输出 T11（政策影响分析及关联图谱）数据。
8. 不确定性标注：政策执行细则未出、地方配套未知、 interpretations 分歧等逐项标注；预测性判断标 forecast+置信度。
9. 历史校验（可得时）：同类政策的历史执行效果作为推断依据，注明"历史不保证重演"。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S09",
  "status": "completed|partial|blocked",
  "provisions": [{"policy_id": "", "clause": "", "type": "support|constraint|quantitative", "text_excerpt": ""}],
  "quant_targets": [{"metric": "", "target_value": "", "unit": "", "base_year": "", "target_year": "", "region": "", "clause": ""}],
  "impact_chains": [{"provision": "", "chain_segments": [], "actor_types": [], "variable": "", "intensity": "strong|moderate|weak|uncertain", "time_lag": "", "rationale": "", "kind": "fact|inference|forecast", "confidence": "high|medium|low", "evidence_refs": []}],
  "beneficiaries": [{"actor_type": "", "channel": ""}], "constrained": [{"actor_type": "", "obligation": ""}],
  "geo_comparison": [{"domain": "", "regions": [], "diff_note": ""}],
  "uncertainties": [{"item": "", "reason": "", "watch_trigger": ""}],
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 每条影响链可回溯到具体条款（locator 齐备）；
- [ ] fact/inference/forecast 三类判断 100% 标注（Q03 critical）；
- [ ] 量化指标带单位/基准年/目标年/地域，无裸数字；
- [ ] 无"必然利好/利空某公司"式投资建议表述；
- [ ] 强度评级附判据，uncertain 不伪装成确定。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 条款语义模糊（多解释空间） | 并列 ≥2 种合理解释+各自影响，标注 interpretation_risk |
| 实施细则未出台 | 影响评估标 conditional，设置细则发布监测触发器 |
| 影响无法量化 | 定性等级+类比案例判据，明示"无量化依据" |
| 与其他政策冲突 | 冲突并列呈现+位阶分析（上位法优先仅作事实陈述），最终解释权属官方 |
| 需要评估对特定企业投资影响 | 越界——collaboration_request（资本链/团队层），ICA 只出产业影响 |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：层1 宏观政策
- **七步环节**：R5
- **必调框架与用法**：
  - **政策传导链**：条款→受影响链节点（node_id）→现金流/准入/技术路线/供应链的量化影响→生效时点；只罗列政策名称=未穿透。
  - **跨辖区合规成本**：关税/碳边境/出口管制/数据跨境成本量化；政策可持续性的政治经济动因分析。
- **输出落点**：政策影响矩阵（T10–T11）：每条传导链关联 evidence_id＋framework_used。
