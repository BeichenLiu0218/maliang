---
name: ica-s10-chain-structure
description: >
  ICA专属·S10｜产业链结构拆解（产业链边界与结构拆解）：拆解产业链结构：上游材料/器件/设备、中游制造/集成、下游应用/服务/基础设施，标注环节间投入产出关系、价值量分布与关键节点，输出链结构图谱数据（relationship.schema）。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S10"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S10｜产业链结构拆解（产业链边界与结构拆解）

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
建立适配具体产业的产业链层级、环节、产品、技术和上下游关系。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
research_scope.json、主体/证据数据

## 3. 输出契约
industry_chain.json；产业链结构图谱

## 4. 执行流程
从基础研究、材料、零部件、设备、制造、集成、产品、应用、服务等维度定制拆解。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
每条链路有定义和证据；不强行套用全部环节。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S10",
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
- industry_research / full_industry_study 的 W04 产业端核心环节；
- 需要图谱化呈现"产业链上下游结构"的任何任务；
- 跨产业比较研究（链结构对标）；
- 监测中发现结构性变化（新环节出现/环节价值迁移）需要刷新链图谱。

## 12. 详细执行步骤（ICA 细化）
1. 链端点界定：起点（最上游原材料/基础研究）到终点（最终应用/回收服务），声明界定口径。
2. 环节划分：按"基础研究→核心技术→关键材料/器件→设备→系统/平台→产品→应用→服务→基础设施"适配框架裁剪（并非所有产业都需九段，新兴产业链可合并），每环节命名与定义写明。
3. 投入产出关系：环节间 flow（物料/技术/数据/资金/标准）逐边登记，方向明确，禁止无向模糊边。
4. 关键技术标注：每环节的核心技术点（作为产业事实登记；技术深度评估→创新链协作请求）。
5. 主体映射：每环节挂接代表主体（引用 S05 实体库 entity_id，每环节至少 top 代表或注明证据不足）。
6. 价值量分布：环节毛利率/成本占比/价值量占比，仅采用有据数据（口径+年份+来源）；证据不足时定性分档（高/中/低价值环节）+判据，绝不编造百分比。
7. 卡点识别：供给集中度/替代难度/地理集中/技术垄断四维评估瓶颈环节（chokepoint），每个卡点给事实支撑。
8. 关系持久化：按 `relationship.schema.json` 写入 `ica/knowledge_base/relationships/`（关系须有类型+有效时间+证据，共现不构成关系——Q05）。
9. 输出 T12（产业链结构图谱）填充数据：nodes+edges+bottlenecks+value_notes。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S10",
  "status": "completed|partial|blocked",
  "chain": {
    "boundary": {"start": "", "end": "", "caliber": ""},
    "nodes": [{"segment_id": "SEG-01", "name": "", "level": "upstream|midstream|downstream|support", "definition": "", "key_techs": [{"name": "", "note": "产业事实级"}], "actors": ["ENT-XX-0001"], "value_note": {"tier": "high|mid|low", "data": null, "basis": ""}}],
    "edges": [{"from": "SEG-01", "to": "SEG-02", "flow_type": "material|tech|data|capital|standard", "description": "", "valid_from": "", "evidence_refs": []}],
    "bottlenecks": [{"segment_id": "", "dimensions": {"supply_concentration": "", "substitutability": "", "geo_concentration": "", "tech_monopoly": ""}, "facts": [], "evidence_refs": []}]
  },
  "structural_changes": [{"date": "", "change": "", "evidence_refs": []}],
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 环节划分口径全文一致，与 S02 边界对齐；
- [ ] 每条 edge 有类型+方向+证据（Q05 critical：共现≠关系）；
- [ ] 价值量数字 100% 带口径年份来源，无据处只有定性分档；
- [ ] 卡点判断四维中至少两维有事实支撑；
- [ ] 代表主体挂接 entity_id，无裸名称。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 新兴产业无公认链结构 | 自定义口径+与最近似产业对标说明，标注 custom_caliber |
| 某环节证据严重不足 | 保留环节节点（结构完整性）+ value_note=null + 缺口登记 |
| 不同来源链结构口径冲突 | 双口径并列图谱（caliber_variants），说明差异点 |
| 环节技术评估需求深化 | collaboration_request → innovative-ai-agent（技术链） |
| 关系数据写入失败 | 内联返回结构化数据 + artifact_generation_blocked |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：层2 产业结构
- **七步环节**：R5
- **必调框架与用法**：
  - **价值链节点拆解**：上中下游 8–15 个物理/服务节点，统一 node_id 主键；替代链/互补链显式标注。
  - **波特五力结构扫描**：五力逐力评估，并指认正在变化的那一力及驱动因素（政策/互补品作修正力）——五力是动态工具不是填空表。
- **输出落点**：链结构图谱（entity/relationship，T12）＋五力变化判断。
