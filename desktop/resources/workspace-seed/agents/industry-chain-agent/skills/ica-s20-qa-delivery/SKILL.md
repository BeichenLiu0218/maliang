---
name: ica-s20-qa-delivery
description: >
  ICA专属·S20｜产业研究质量审计与交付（质量验收、交付与持续监测）：执行质量审计与交付：按 quality_gates（Q01-Q10）逐项验收（范围一致/证据可追溯/事实推断分离/口径完整/关系准确/缺口透明/HTML可用/图表真实/交付完整/安全权限），出具 QA 报告（T37-T39），组装最终交付包（T40）并按 team_output 契约回传团队；设置持续监测触发器。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S20"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S20｜产业研究质量审计与交付（质量验收、交付与持续监测）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：full_industry_study W08 / 全部工作流收口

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
执行证据、完整性、逻辑、HTML、数据和交付验收，并建立监测任务。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
全部研究成果、质量规则

## 3. 输出契约
qa_report.json；最终交付包；monitoring_plan.json

## 4. 执行流程
检查任务覆盖、来源、口径、冲突、链接、可视化、导航和文件完整性；设置更新触发器。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
未通过项不得标记整体 completed；缺口、阻塞和返工路径明确。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S20",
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
- full_industry_study W08（交付前强制环节）；
- 任何工作流的收口质量审计；
- 成果交付后的持续监测触发器设置与复审排期；
- 团队对 ICA 成果提出质询时的复审。

## 12. 详细执行步骤（ICA 细化）
1. 门禁逐项执行（Q01-Q11，`quality_gates.json`）：
   - Q01 范围一致性：立项 scope vs 成果内容对照；偏离须有变更留痕与确认记录；
   - Q02 证据可追溯：抽样+全量结合——关键结论 100% 有 evidence_id，随机抽 20% 证据验证可定位性；
   - Q03 事实推断预测分离：findings.kind 标注完整性核查；
   - Q04 时间与口径：指标五要素（值/单位/年份/地域/口径）完整率；
   - Q05 实体关系准确：关系边类型+时间+证据三要素核查；
   - Q06 缺口透明：missing/gap/unavailable/pending 四态用词准确性；
   - Q07 HTML 可用性：逐文件检查可打开、导航锚点有效、响应式断点、打印样式；
   - Q08 图表真实性：图表数据绑定核查（无数据区块=缺口提示而非假图）；
   - Q09 交付完整性：deliverables 清单 vs 实际文件、索引一致性、版本与状态标注；
   - Q10 安全与权限：成果与数据中无密钥/令牌/越权内容扫描。
   - Q11 五层穿透完整性（2026-11-25 方法论升级新增）：复核 `skills/ica-main/references/METHODOLOGY.md` §6 九项自检——五层覆盖或显式裁剪声明、跨层因果链、framework_used 三要素（框架+evidence_id+推导）、So What 决策层（决策门/止损/资源含义/边界交接至少居其一）；§7 反模式逐项扫描（框架装饰化/「建议关注」式结论/名单罗列/冲突平均化等）；研究型交付缺 So What 层按 critical 处理。
2. 严重度裁决：critical（Q01/Q02/Q03/Q05/Q08/Q10，及研究型交付缺 So What 层时的 Q11）任一 fail → overall=fail，退回责任 Skill 返工；high 项 fail 须书面解释，否则 overall 降级。
3. overall_status 判定：pass / pass_with_gaps（critical 全过+已披露非关键缺口）/ fail。
4. QA 报告生成：T37（情报质量验收）/T38（完整性验收）/T39（HTML 可视化质量）三份报告渲染，逐门禁项记录 result+notes+抽检样本。
5. 最终交付包组装：T40（最终交付包）——成果清单+HTML 集合+结构化数据+证据索引+QA 报告+局限与待办，生成 package_manifest。
6. team_output 回传：按 `team_output.schema.json` 组装（task_id/agent_role=ICA/status/executive_summary/findings/evidence_refs/deliverables/collaboration_requests/limitations/next_actions），通过会话返回或 agent_delegate 提交团队层。
7. 持续监测设置：从 S06 触发器+S18 变量监测指标生成监测配置（复查周期/告警阈值/升级路径），登记 next_review_date。
8. 交付后义务：团队质询响应（复审相关门禁项）、成果修订走版本管理（S19 v+1）。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S20",
  "status": "completed|partial|blocked",
  "task_id": "",
  "qa_report": {"gates": [{"id": "Q01", "name": "范围一致性", "severity": "critical", "result": "pass|fail|pass_with_note", "notes": "", "sample_checked": 0}], "overall": "pass|pass_with_gaps|fail", "rework_directives": [{"target_skill": "", "issue": ""}]},
  "delivery_package": {"manifest_path": "artifacts/<task_id>/T40_package_manifest.json", "html_files": [], "data_files": [], "evidence_index": "", "qa_reports": ["T37", "T38", "T39"]},
  "team_output": {" conforms": true, "path": "artifacts/<task_id>/team_output.json"},
  "monitoring_setup": [{"trigger": "", "indicator": "", "threshold": "", "escalation": "", "next_review_date": ""}],
  "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] 十项门禁全部有 result+notes，无跳过项；
- [ ] critical fail 时绝无交付（返工指令明确到 Skill）；
- [ ] QA 报告含抽检样本记录（可复核审计过程本身）；
- [ ] team_output 通过 schema 校验后才回传；
- [ ] 监测触发器可机判（指标+阈值+数据源齐备）。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| QA fail 但任务方催交付 | 交付 QA 报告+fail 明细，只交付通过项部分（partial），绝不放行 critical 缺陷 |
| 返工后仍 fail | 二次返工；仍失败则 blocked 上报团队层，附完整失败链 |
| 交付通道不可用（send/写盘失败） | 内容内联返回+blocked 标注通道问题 |
| 监测指标数据源消失 | 替代源预案或降级人工复查，监测配置更新留痕 |
| 团队质询与 QA 结论冲突 | 复审对应门禁项，质询证据入台账，修订走版本管理 |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：五层审计（质量层）
- **七步环节**：R7 审计收口
- **必调框架与用法**：
  - **Q11 五层穿透完整性**：复核 METHODOLOGY.md §6 九项自检；研究型交付缺 So What 决策层按 critical 处理（overall 不得 pass）；裁剪层须有声明。
  - **反模式扫描**：METHODOLOGY.md §7 清单逐项扫描（框架装饰化/无决策含义结论/名单式罗列/冲突平均化等），命中即返工指令到责任 Skill。
  - **framework_used 审计**：重要判断「框架+evidence_id+推导」三要素抽检；框架与证据冲突而结论未降级 = fail。
- **输出落点**：QA 报告（T37–T39，含 Q11 结果与反模式扫描记录）＋交付包（T40）。
