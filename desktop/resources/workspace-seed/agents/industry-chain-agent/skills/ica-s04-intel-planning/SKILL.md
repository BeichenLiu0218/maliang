---
name: ica-s04-intel-planning
description: >
  ICA专属·S04｜产业情报搜集规划（全球情报搜集规划）：制定全球产业情报搜集计划：信源矩阵（官方统计/政策库/行业媒体/公司披露/专利论文/数据库）、检索式、时间窗、语言与地域覆盖、采集优先级；产出可执行搜集计划并登记覆盖缺口。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S04"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S04｜产业情报搜集规划（全球情报搜集规划）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：full_industry_study W02 / industry_monitoring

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
规划来源、关键词、地域、语言、时间范围和覆盖策略。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
research_scope.json、research_plan.json

## 3. 输出契约
collection_plan.json；情报搜集计划

## 4. 执行流程
建立来源分层；拆分政策/产业/竞争主题；制定多语言检索词；记录检索范围和限制。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
检索可复现；来源层级和时间窗明确。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S04",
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
- research_plan 确认后进入情报搜集阶段（W02）时；
- 产业动态监测周期的例行情报刷新；
- 研究中发现证据缺口需要定向补充搜集时；
- 接收其他智能体线索后需要扩面核验搜集时。

## 12. 详细执行步骤（ICA 细化）
1. 信源矩阵设计（七类，按研究问题分配）：
   官方统计（统计局/部委/海关）、政策库（政府官网/政策聚合）、行业媒体与协会、公司披露（年报/官网/发布会）、专利与论文（作为技术格局线索，深研归创新链）、商业数据库（有权限才用）、国际组织（IEA/UN/世界银行等）。
2. 检索式设计：每个研究问题 × 中英双语关键词 × 布尔组合；长中文短语优先用 browser+bing（web_fetch 对长查询易拆词失效——宿主经验）。
3. 时间窗设定：与任务 time_range 对齐；动态类信息加"最近 N 月"过滤；历史口径数据放宽到全窗口。
4. 地域覆盖：按 geography 分配信源语言与本地化来源（如日本产业用日经/官方日语源）。
5. 优先级与配额：关键路径问题优先；设定每问题最少/最多采集条数与停止条件（边际新增<10% 时停止）。
6. 覆盖预审计表：采集前生成"问题×信源类型"矩阵，标出计划盲区（如某问题只有单一信源类型）。
7. 执行采集：每条候选信息立即登记交 S07 核验（来源 URL/标题/日期/摘录），不在本 Skill 做核验结论。委托子代理（agent_delegate）采集时必须拆小分批：每批 ≤3 个并行、每子任务聚焦单一主题 × 8-10 条目标证据（宿主子任务预算约 300s，范围过大会整体超时——量子图谱任务实证）；子代理只读不落盘，主控每批落盘归档后再发下一批；最关键缺口（市场规模/价格/管制条款等）由主控亲自 browser 核验，不依赖子代理兜底。
8. 缺口登记：搜索受限、付费墙、反爬、语言障碍等按实际发生登记 coverage_gaps，区别于"确认不存在"。
9. 输出 `intel_plan.json` + T04（搜集计划）填充数据；采集完成后向 S07 移交证据候选集。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S04",
  "status": "completed|partial|blocked",
  "sources": [{"qid": "Q1", "type": "official_statistics", "name": "", "url": "", "lang": "", "priority": 1}],
  "queries": [{"qid": "Q1", "lang": "zh|en", "query": "", "engine": "", "time_filter": ""}],
  "coverage_matrix": [{"qid": "Q1", "planned_types": 5, "blind_spots": ["patent"]}],
  "collection_log": [{"ts": "", "query": "", "hits": 0, "registered_evidence": 0}],
  "coverage_gaps": [{"qid": "", "type": "search_restricted|paywall|language|not_found", "note": ""}],
  "evidence_refs": [], "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 每个研究问题 ≥2 类独立信源，单一信源问题已标盲区；
- [ ] 中英双语检索式齐备（对象涉及国际时）；
- [ ] 采集日志可复现（查询式+引擎+时间过滤全记录）；
- [ ] coverage_gaps 用词准确：not_found ≠ search_restricted ≠ paywall；
- [ ] 未在采集阶段夹带核验结论（职责分离）。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 检索工具全部不可用 | TOOL_NOT_CONFIGURED，status=blocked，报告可替代的人工信源清单 |
| 单一来源反爬/不可达 | 换 engine/镜像/存档（web.archive.org），仍失败记 source_unavailable |
| 配额用尽仍有缺口 | partial + coverage_gap，缺口进入 S07 审计报告，不无限扩采 |
| 检索结果爆炸（>配额10倍） | 收紧时间窗与关键词，按信源权威度排序截断，记录截断规则 |
| 付费数据库无权限 | permission_denied 记录，寻找公开替代（摘要/新闻稿），标注口径差异 |
| 采集子任务超时/失败 | 范围过大→拆小重发（每批 ≤3 并行 × 每子任务 8-10 条证据）；失败批单独重发不整轮重来；子代理搜索通道失效时关键缺口由主控亲自 browser 补查 |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：跨层盲区防控
- **七步环节**：R4 工作计划与数据采集
- **必调框架与用法**：
  - **PESTEL 盲区扫描**：采集框按政治/经济/社会/技术/环境/法律六维检查盲区，防止只采技术/市场信息漏掉政策与合规变量。
  - **来源独立性设计**：为 S07 三角验证预置至少三类独立来源链（government/company/academic/industry_association/media/database）；同源转载不算独立来源。
- **输出落点**：采集计划（T04–T05）：假设→证据类型→来源→核验方式映射。
