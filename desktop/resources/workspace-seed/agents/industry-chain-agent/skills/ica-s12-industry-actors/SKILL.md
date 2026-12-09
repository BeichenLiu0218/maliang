---
name: ica-s12-industry-actors
description: >
  ICA专属·S12｜产业主体与资源研究（产业主体与科研资源研究）：研究产业主体与科研资源：头部/新兴企业、科研机构、创新平台、标准组织、产业联盟的布局与能力画像；科研资源仅作产业要素登记，人才链深度研究移交人才链智能体。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S12"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S12｜产业主体与资源研究（产业主体与科研资源研究）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：industry_research / full_industry_study W04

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
研究企业、科研机构、高校、实验室、园区、协会和服务体系。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
entities.json、industry_chain.json

## 3. 输出契约
ecosystem.json；主体关系图谱

## 4. 执行流程
按产业链环节定位主体；识别科研资源、平台、园区和服务能力；验证主体业务。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
不得由机构名称推断其产业能力；主体归属需证据。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S12",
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
- industry_research / full_industry_study W04 的主体与资源研究；
- 需要"产业里都有谁、各自什么位置"的任务；
- 链结构（S10）环节主体挂接的深化；
- 区域集群与产学研生态研究。

## 12. 详细执行步骤（ICA 细化）
1. 主体清单构建：按链环节（引用 S10 结构）列出企业主体，区分头部/腰部/长尾/新进入者，入选判据写明（份额/产能/技术/融资等公开事实）。
2. 企业画像卡（产业视角）：主营与产业内定位、产能/出货量、基地布局、关键技术方向（事实级登记）、近 3 年重大动作（引用 S06 事件）；财务细节归 S17 竞争研究，融资细节归资本链。
3. 科研机构与创新平台：国家实验室/重点实验室/工程中心/产业创新联盟/新型研发机构，登记方向与代表性成果（事实级）；人才画像→人才链协作请求。
4. 标准组织与联盟：参与的标准制修订（标准号+状态+角色），标准化动态对产业的影响线索。
5. 区域集群：地理集聚特征（园区/城市群）、集群要素（政策/供应链/人才/资本配套）、集群间分工与竞争。
6. 生态位分析：主体间供应/合作/竞争关系（引用 S05 实体+S10 关系），生态位重叠度定性判断。
7. 进入退出观察：近 N 年新进入者与退出者及其背景（产业吸引力信号），事实登记不做投资判断。
8. 输出 T14（产业主体信息卡）与 T15（科研资源与创新平台图谱）填充数据；实体档案增量更新到实体库。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S12",
  "status": "completed|partial|blocked",
  "actors": [{"entity_id": "", "tier": "leading|mid|longtail|new_entrant", "segment_ids": [], "position_note": "", "capacity": {"value": "", "year": "", "evidence_refs": []}, "key_techs_factual": [], "recent_events": ["EVT-..."], "evidence_refs": []}],
  "research_resources": [{"entity_id": "", "type": "national_lab|key_lab|engineering_center|alliance|new_rd_inst", "focus": [], "notable_output": [{"desc": "", "evidence_refs": []}]}],
  "standards_bodies": [{"entity_id": "", "standards": [{"std_no": "", "status": "", "role": ""}]}],
  "clusters": [{"region": "", "features": [], "elements": {"policy": "", "supply_chain": "", "talent": "", "capital": ""}, "evidence_refs": []}],
  "entry_exit": [{"entity_id": "", "direction": "entry|exit", "date": "", "background": "", "evidence_refs": []}],
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 主体 100% 挂 entity_id（S05 消歧后），无裸名；
- [ ] 分层判据明确且一致应用；
- [ ] 技术方向仅事实级登记（来源为披露/报道），未做 TRL 深评（那是创新链职责）；
- [ ] 集群要素描述有证据，无"据说配套完善"式空话；
- [ ] 进入退出记录带日期与来源。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 非上市主体信息稀少 | 最小画像（工商公开信息+定位描述）+minimal_profile 标注 |
| 主体分层证据不足 | 不分层，平铺呈现+说明无法分层的原因 |
| 科研机构成果需技术评估 | 事实登记+collaboration_request → innovative-ai-agent |
| 关键人物信息需求 | 边界外（隐私+人才链职责），只登记机构级事实 |
| 海外主体语言障碍 | 优先英文源，当地语言源标 untranslated_gap |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：层2 产业结构／层5 企业能力
- **七步环节**：R5
- **必调框架与用法**：
  - **创新生态映射**：企业/高校/院所/联盟按链节点与创新角色归位；产学研协作关系须有证据（不得由共现推断）。
  - 边界：技术成熟度/专利深度→协作请求转创新链；人才团队深研→转人才链。本技能只做产业侧主体与科研资源分布。
- **输出落点**：主体与科研资源画像（T17–T18）。
