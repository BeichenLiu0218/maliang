---
name: ica-s07-evidence-verification
description: >
  ICA专属·S07｜产业证据核验与管理（证据核验与覆盖审计）：对全部研究证据执行核验与管理：来源可靠性分级、多源交叉验证、摘录与定位符保存、核验状态标注（verified/pending/conflict/unavailable），执行覆盖审计并如实登记缺口；证据台账是全部结论的可追溯底座。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S07"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S07｜产业证据核验与管理（证据核验与覆盖审计）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：全部工作流（证据底座）/ full_industry_study W02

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
管理来源、原文定位、证据质量、冲突和研究覆盖缺口。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
检索记录、实体、事件、政策等候选事实

## 3. 输出契约
evidence.json；证据中心；覆盖审计

## 4. 执行流程
记录来源URL、发布/事件日期、摘录定位、证据类型、可信度、核验状态；对冲突事实并列呈现。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
关键结论可追溯；无来源事实不得作为确定结论。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S07",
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
- S04/S06 移交证据候选集后的入库核验（W02 收口）；
- 任何研究结论引用证据前的可追溯性检查；
- 接收其他智能体（创新链/资本链/人才链/融合）提供信息后的第三方核验；
- 交付前覆盖审计（与 S20 协同执行 Q02 门禁）。

## 12. 详细执行步骤（ICA 细化）
1. 元数据登记：来源 URL/文献路径、标题、发布机构、作者（机构级）、发布日期、检索日期，逐条完整。
2. 摘录与定位：保存关键句摘录（excerpt）与定位符（段落/页码/时间戳），保证复核者能在 30 秒内定位原文。
3. 来源分级：A=官方统计/法规原文/公司法定披露；B=权威媒体/行业协会/头部研究机构；C=行业自媒体/未署名报道；D=社交/论坛/匿名爆料（仅线索用，永不单独支撑结论）。
4. source_type 归类（ICA evidence.schema 枚举，7 类）：government / company / academic / industry_association / media / database / other；演示/样例数据一律 source_type=other，并在 reliability_note 标注 demo_fixture，不得进入正式结论。verification_status 六态：verified / pending / not_found / no_access / source_unavailable / conflicting，不得混用。
5. 多源交叉：关键事实寻找 ≥2 独立来源（不同机构、非转引）；转引链要追到原始出处，追不到则标 derivative。
6. 核验状态标注：verified（多源一致或 A 级单源）/ pending（待核）/ conflict（多源矛盾）/ unavailable（源不可达）——四态不得混用。
7. 冲突处理：并列保存各来源的值+口径+日期，分析差异原因（口径/时点/地域/估算方法），不平均、不擅自择一；提交使用方时附带冲突说明。
8. 覆盖审计：对照研究问题矩阵计算 evidence_count / verified_ratio / 盲区，输出 coverage_audit。
9. 台账持久化：按 `evidence.schema.json` 写入 `ica/knowledge_base/evidence/`（evidence_id 规则 `EV-<yyyymmdd>-<seq>`），并生成 T07（证据中心与覆盖审计）数据。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S07",
  "status": "completed|partial|blocked",
  "evidence": [{
    "evidence_id": "EV-20261123-0001", "source_title": "", "source_type": "government",
    "reliability": "A|B|C|D", "url_or_location": "", "published_at": "", "retrieved_at": "",
    "excerpt_or_locator": "", "verification_status": "verified|pending|conflict|unavailable",
    "cross_sources": ["EV-..."], "conflict_note": "", "provider": "self|<agent_id>（外部线索时）"
  }],
  "coverage_audit": [{"qid": "Q1", "evidence_count": 0, "verified_ratio": 0.0, "blind_spots": [], "gaps": []}],
  "third_party_verification": [{"provider": "", "claim": "", "verdict": "confirmed|unconfirmed|contradicted", "evidence_refs": []}],
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 每条证据可在 30 秒内定位原文（URL+摘录/定位符齐备）；
- [ ] source_type 严格使用 8 词表，demo_fixture 隔离；
- [ ] 关键结论证据 verified 率 100%（Q02 critical）；
- [ ] 冲突证据 0 平均、0 静默取舍；
- [ ] 外部智能体线索 100% 经独立核验后才可采用，核验结论显式记录。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 来源链接失效 | 尝试网页存档快照；成功则双链接保存，失败标 unavailable+原链接留痕 |
| 无权限访问（付费墙/内网） | permission_denied 状态，寻找公开替代源，口径差异披露 |
| 外部智能体数据无法独立核验 | verdict=unconfirmed，仅作线索；结论中显式标注"依赖 <provider> 数据，未经独立核验" |
| 证据与既有台账矛盾 | conflict 双记录+差异分析，升级 S18/S20 裁决呈现 |
| 核验工具（检索/浏览）不可用 | TOOL_NOT_CONFIGURED，pending 队列积压上报，不伪造 verified |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：跨层证据地基
- **七步环节**：R5 分析与三角验证（贯穿全程）
- **必调框架与用法**：
  - **三角验证**：重要结论须三类独立来源链（N 条转载仍是一条链）；单源结论降级标注。
  - **覆盖审计**：按议题树（S03）逐分支审计证据覆盖，缺口显式标注四态；入站线索（其他智能体提供）一律先核验后采用。
  - 核验时同步检查 framework_used 完整性：重要判断无「框架+证据+推导」三要素 = 覆盖缺口。
- **输出落点**：证据台账（evidence.schema）＋覆盖审计报告（T07）。
