---
name: ica-s18-three-end-fusion
description: >
  ICA专属·S18｜产业三端融合与综合研判（三端融合与产业综合研判）：融合政策端-产业端-竞争端研究结果：交叉验证、冲突显式呈现（不平均不择一）、提取产业关键变量、形成产业综合研判与机会线索（opportunity_signal）及风险信号（risk_signal）；机会是否存在与团队是否进入分开表述，最终筛选归团队层。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S18"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S18｜产业三端融合与综合研判（三端融合与产业综合研判）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：full_industry_study W06 / topic_research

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
融合政策、产业、竞争信息，识别变量、机会风险和情景。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
政策、产业、竞争研究结果

## 3. 输出契约
synthesis.json；关联图、变量看板、机会风险和综合研判

## 4. 执行流程
构建政策-产业、产业-竞争、政策-竞争关联；分析驱动、约束、反证和情景。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
结论可追溯至三端证据；情景必须写明条件与反证指标。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S18",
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
- full_industry_study W06（三端研究全部完成后，强制环节）；
- topic_research 跨端专题收口；
- 监测中多信号汇聚需要综合研判；
- 任务方直接要求"政策+产业+竞争综合判断"。

## 12. 详细执行步骤（ICA 细化）
1. 三端输入清点：政策端（S08/S09）、产业端（S10-S13）、竞争端（S14-S17）产出完整性核对；缺端显式声明（缺政策端≠政策不存在）。
2. 交叉验证：同一事实跨端出现时核对一致性（如政策目标 vs 实际产能 vs 竞对扩产），矛盾点全部列出。
3. 冲突显式呈现：跨端结论冲突时并列各方证据与口径，分析冲突成因（时点/口径/立场/数据质量），不平均、不裁决掩盖——这是 Q 门禁 critical 项。
4. 关键变量提取：从三端证据中提炼影响产业走向的关键变量（5-9 个），每个变量：当前状态/驱动因素/不确定性/观测指标与数据源（可监测化）。
5. 情景骨架（仅产业层面）：对关键变量组合给出 2-3 个产业演进情景（乐观/基准/保守），每情景标注前提条件与支撑证据；不做概率化预测（团队层推演职责），情景仅作结构化假设呈现。
6. 机会线索生成：opportunity_signal——产业层面的结构性机会事实组合（如"政策窗口+供给缺口+技术成熟"三证据链），逐条挂 evidence_ids+kind 标注；机会是否存在与团队是否适合进入严格分离（后者归团队层/SOPA）。
7. 风险信号生成：risk_signal——供给过剩/政策退坡/技术替代/地缘/巨头挤压等，同样证据链挂接。
8. 综合研判报告：产业阶段判断+结构演变方向+竞争格局趋势+对我方（产业视角）战略含义素材，作为 T32 主体内容。
9. 输出 T29（三端关联图）/T30（关键变量分析）/T31（机会风险地图）/T32（综合研判报告）填充数据。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S18",
  "status": "completed|partial|blocked",
  "input_completeness": {"policy": "complete|partial|missing", "industry": "", "competition": ""},
  "cross_checks": [{"topic": "", "policy_view": "", "industry_view": "", "competition_view": "", "verdict": "consistent|conflict", "conflict_analysis": "", "evidence_refs": []}],
  "key_variables": [{"var_id": "KV-01", "name": "", "current_state": "", "drivers": [], "uncertainty": "", "monitor_indicator": {"metric": "", "source": ""}, "evidence_refs": []}],
  "scenarios": [{"name": "基准", "preconditions": [], "narrative": "", "supporting_evidence": [], "kind": "inference"}],
  "opportunity_signals": [{"signal": "", "evidence_chain": ["EV-..."], "existence_basis": "", "kind": "opportunity_signal", "confidence": "", "note": "存在性判断；进入适配性归团队层"}],
  "risk_signals": [{"signal": "", "evidence_chain": [], "kind": "risk_signal", "confidence": ""}],
  "synthesis_report_ref": "T32 data",
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 缺端 100% 显式声明，无静默降级；
- [ ] 冲突全部显式呈现并归因（Q 门禁 critical，不做平均）；
- [ ] 每条机会/风险信号 ≥2 环节证据链，kind 标注正确；
- [ ] 机会"存在性"与"进入可行性"表述严格分离；
- [ ] 关键变量全部可监测化（有指标+数据源）。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 某一端研究缺失/失败 | 按 failure_policy 继续其余端融合，产出标 partial+缺端影响评估 |
| 跨端冲突无法归因 | 冲突原样呈现+标注 unresolved_conflict，不强行叙事 |
| 证据不足以支撑任何情景 | 不编情景，输出变量清单+证据缺口（宁缺毋滥） |
| 机会信号涉及技术/资本深判 | 信号保留在产业证据层，深判发 collaboration_request |
| 团队要求 ICA 直接给进入决策 | 拒绝并引用 ROLE_BOUNDARY：输出决策素材，决策归团队层 |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：五层全穿（综合层）
- **七步环节**：R6 综合洞察＋R7 可执行建议
- **必调框架与用法**：
  - **金字塔原理**：结论先行，跨层因果链（政策→结构→竞争→价值→能力）贯通；三端矛盾显式呈现不平均不择一。
  - **五层穿透自检**：执行 METHODOLOGY.md §6 九项清单；缺层须有裁剪声明。
  - **机会原型分类＋可证伪化**：机会按五大原型（卡脖子替代/增量卖水人/过渡放量/合规变现/价格悬崖导入）与两大排雷原型归类；每条机会=可证伪命题+成立条件+失效条件+付费方。
  - **决策门与止损**：建议必须含触发条件+时点+资源含义（Stage-Gate）与 Kill Criteria；最终决策交团队层/融合智能体，ICA 只交产业侧证据与姿态选项。
- **输出落点**：综合研判（T29–T32）＋机会/建议卡＋决策门表。
