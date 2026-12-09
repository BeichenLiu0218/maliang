---
name: ica-s19-knowledge-assembly
description: >
  ICA专属·S19｜产业知识库与研究成果组装（产业知识资产与成果组装）：组装产业知识资产与研究成果：沉淀实体/关系/事件/指标/政策到 ica 知识库（JSON+CSV），按模板注册表选择 T01-T40 模板填充生成 HTML5 成果与结构化数据导出，维护成果索引与版本。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S19"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S19｜产业知识库与研究成果组装（产业知识资产与成果组装）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：full_industry_study W07 / 全部工作流交付段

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
将实体、关系、事件、指标、证据和研究成果组织为可更新知识资产及交付中心。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
各 Skill 结构化结果

## 3. 输出契约
knowledge_package.json；成果中心及数据包

## 4. 执行流程
统一ID、别名、版本、有效时间；组装目录、索引、导航、数据导出。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
实体关系不丢来源；保留历史版本和更新时间。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S19",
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
- full_industry_study W07（融合研判后强制环节）；
- 任何工作流交付段：需要把结构化结果组装为 HTML 成果与数据导出；
- 研究收官时知识资产沉淀（实体/关系/事件/指标/政策入库）；
- 历史成果更新（监测触发的增量刷新）。

## 12. 详细执行步骤（ICA 细化）
1. 模板选择：对照 `ica/04_templates/template_registry.json`（** 共 42 套**：L1 全域组合 ICA_PORTFOLIO、L2 单链深潜 ICA_FINAL、L3 原子专项 T01-T40），按任务 deliverables 与阶段产物匹配模板集；读取对应 `specs/*.md` 了解字段与数据要求。** 活模板范式（2026-11-24）**：L1/L2 总纲与跨行业深潜交付优先采用「活模板仿写」——读 `04_templates/DESIGN_SYSTEM_LIVING_GUIDE.md` + 对应 specs + html 样板，借鉴蓝白视觉基因与 14 类原生 SVG 图表语法，按真实行业自由组织章节直接生成自包含零 CDN 的 HTML5（严禁机械套壳/截断深度/残留示范行业名词）；证据索引与 QA 日志后台留痕于 `output/<task_id>/evidence/` 与 `qa/`（证据台账仍强制）。L3 原子专项可选仿写或下述 report-data 注入兼容管线。
2. 数据装配（契约，2026-11-23 模板优化版）：从各 Skill 输出（task_intent/scope/plan/evidence/entities/events/policies/chain/metrics/competitors/fusion）抽取字段，构建 **`report_data` 原生 payload**：T02–T39 通用 schema `{meta, hero{title/en_title/subtitle/tags/chips/score/grade}, telemetry[{label/value/delta/sub}], bands[{layout: band-100|band-50-50|band-60-40|band-40-60|band-35-65|band-65-35, blocks[]}]}`；16 种区块类型：network/gantt/heatmap/quadrant/radar/area/bar/grouped_bar/world_hubs/chain_flow/harvey_table/filter_table/cards/bars/scope_split/timeline（字段规范见模板内渲染 JS 与 specs）。T01 为独立契约（entity/scurve/momentum/value_chain/route_matrix/tech_stack/regions/motives/boundary）；T40 为静态交付门户无需数据。旧平铺格式（research_subject+sections+evidence_rows）仍兼容（渲染器自动映射），但正式成果优先原生 payload 以发挥出版级可视化。
3. 渲染执行：调用 `ica_runtime/render.py`（宿主适配层）：`render(template_id, {'report_data': payload, 'research_subject': ..., 'data_cutoff': ..., 'status': ..., 'evidence_rows': [...]}, ica_dir, out_path)`；渲染器将 payload 注入模板底部 `<script id="report-data" type="application/json">` 数据块（绝不改模板 HTML/CSS/JS 结构），并校验 JSON 可解析、无 {{...}} 残留、证据附录在位。
4. 图表数据绑定：全部图表由注入 JSON 驱动（模板内置原生 SVG 渲染 JS，零 CDN 依赖）；数据不足的区块保留显式「数据缺口」卡片，禁止模拟事实图（Q08 critical）；未提供评分时渲染器置 0 并标注「未评级」（不得沿用模板默认分冒充评级）。
5. 证据索引注入：v4 模板本体无统一证据区，渲染器自动在页尾**追加**标准化「证据索引与口径局限」附录（证据ID/来源/日期/核验状态/关联结论 + 缺口披露 + 口径元信息），纯增量不破坏模板结构。
6. 知识库沉淀：新实体/关系/事件/指标/政策按 schema 写入 `ica/knowledge_base/` 对应目录；已有记录增量更新（updated_at）；写入前 schema 校验。
7. 数据导出：结构化结果同步导出 JSON+CSV 到 `artifacts/<task_id>/data/`；更新 `deliverables_index.json`（成果清单+版本+时间+模板+状态）。
8. 交付副本：正式 HTML 复制到马良工作区 `websites/`（团队共享可见），ICA 工作区 `artifacts/` 留档。
9. 成果留痕：同一任务成果更新时保留更新时间与快照，旧版归档不删除。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S19",
  "status": "completed|partial|blocked",
  "task_id": "",
  "deliverables": [{"template_id": "T32", "title": "", "path": "artifacts/<task_id>/T32.html", "websites_copy": "websites/...", "format": "HTML5", "data_files": ["data/fusion.json", "data/fusion.csv"], "version": "v1", "render_validation": {"placeholders_filled": true, "evidence_table": true, "charts_bound": true}}],
  "knowledge_updates": {"entities": 0, "relationships": 0, "events": 0, "metrics": 0, "policies": 0, "evidence": 0},
  "deliverables_index": "ica/knowledge_base/deliverables_index.json",
  "evidence_refs": [], "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] report_data 注入后 JSON 可解析、无 {{...}} 残留；缺数据区块为显式缺口标注（契约）；
- [ ] 每份成果带证据索引表且 evidence_id 可解析回台账；
- [ ] 图表数据与结构化 JSON 同源一致（图数一致性）；
- [ ] 知识库写入全部通过 schema 校验；
- [ ] deliverables_index 与实际文件一一对应（无幽灵条目/无漏登）。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 渲染器/模板缺失 | 报告缺失项，降级为手写等效 HTML（结构遵循 spec），标注 manual_render |
| 数据不足以填充模板必备区块 | 区块保留缺口提示+gap 标注，status=partial，绝不用示例数据冒充 |
| 知识库 schema 校验失败 | 拒绝写入+返回校验错误，修正后重试；坏数据不入库 |
| websites/ 复制失败（权限） | ICA 工作区留档+内联交付路径，artifact_generation_blocked 上报 |
| 版本冲突（并发更新） | 时间戳后缀并行保存+登记冲突，人工/下次任务合并 |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：载体层（五层内容的交付形态）
- **七步环节**：R7 可执行建议（载体）
- **必调框架与用法**：
  - **结论先行交付结构**：BLUF——五层洞察以决策含义领衔，不是资料顺序堆叠；章节组织服从真实行业因果结构，严禁把五层机械做成五个等长章节凑数。
  - **建议卡可视化**：决策门/止损条件/资源含义在 HTML 中显式呈现；framework_used 与证据链后台留痕（台账+evidence 附录），前台纯净呈现。
- **输出落点**：成果包（T33–T36/T40）＋知识资产入库（全部经 schema 校验）。
