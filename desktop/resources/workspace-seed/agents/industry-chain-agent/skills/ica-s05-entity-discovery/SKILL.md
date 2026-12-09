---
name: ica-s05-entity-discovery
description: >
  ICA专属·S05｜产业主体识别与消歧（产业主体发现与消歧）：发现产业主体（企业/科研机构/标准组织/园区/投资机构等）并消歧：统一法定名称/别名/母子关系/同名异体，建立实体档案（entity.schema），维护实体ID供全角色共享引用。 仅产业链智能体（industry-chain-agent）加载；不供团队其他角色调用，不替代技术/资本/人才链智能体的深度研究。
metadata:
  owner: "Industry Chain Agent  · 长安汽车产业研究体系"
  skill_code: "S05"
  role_package: "ICA（ica/）"
  disable_team_exposure: true
---

# S05｜产业主体识别与消歧（产业主体发现与消歧）

> ICA 专属 Skill · 角色包原文十节完整保留 · 本节以下为 Harness 宿主适配
> 工作流引用：full_industry_study W02 / topic_research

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
发现企业、政府、科研机构、高校、协会、园区、资本和服务机构并进行实体消歧。


## ICA 专属边界
本Skill仅服务于 ICA 的产业研究职责。不得扩展为团队级通用能力，不得代替其他专业角色的深度工作。若输入任务超出产业研究边界，应形成 `collaboration_request`，由 Harness 团队层决定是否派发给其他角色。

## 2. 输入契约
搜集结果、主体线索

## 3. 输出契约
entities.json；主体发现图谱

## 4. 执行流程
抽取名称、别名、注册地、官网、业务；合并重复实体；保留消歧依据。

## 5. 工具依赖
按需使用宿主 Harness 已授权的搜索、网页浏览、文件读写、结构化数据处理、HTML生成和可选数据库工具。工具不存在或无权限时，不得假装已执行；输出能力缺口及状态。

## 6. 证据与数据规则
- 关键事实必须关联 evidence_id。
- 事实、推断、预测分别标注。
- 记录来源、发布日期、事件日期、统计年份、地域、单位、口径。
- 冲突信息保留各自来源和差异，不擅自平均或择一。
- 对未找到、无权限、源不可用、待核验使用不同状态。

## 7. 质量门槛
实体唯一标识稳定；同名实体不得仅凭名称合并。

## 8. 标准状态
输出 `status`：`completed`、`partial` 或 `blocked`；同时提供 `limitations`、`missing_inputs`、`evidence_refs`、`next_actions`。

## 9. 与其他 Skill 的关系
由 ICA 主控 Agent 按 `03_workflows/` 调度；不得越权替代其他专业 Skill。共享实体、证据和事件ID，避免重复建档。

## 10. 标准输出骨架
```json
{
  "skill_id": "S05",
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
- 情报采集产生主体线索（企业/机构/组织名）需要建档时；
- 研究文本中出现同名异体、别名、母子品牌混用需要消歧时；
- 竞争研究（S14）建立竞对清单前的实体统一；
- 知识库合并、跨任务实体对齐时。

## 12. 详细执行步骤（ICA 细化）
1. 候选抽取：从采集结果中抽取主体候选（公司/科研机构/标准组织/园区/联盟/投资机构类型）。
2. 名称规范化：法定注册名、常用名、中英文对照、历史曾用名；确定 canonical_name 与 aliases。
3. 同名消歧：以注册地、主营业务、成立时间、统一社会信用代码/LEI（可得时）区分同名异体；每个消歧决定记录判据。
4. 母子关系判定：集团-子公司-事业部-品牌层级，持股比例与并表关系仅在公开披露时记录（深度股权穿透归资本链）。
5. 分配 entity_id：规则 `ENT-<产业代码>-<序号>`，一经分配不复用不改写；别名全部挂到同一 entity_id。
6. 档案登记：按 `entity.schema.json` 写入 `ica/knowledge_base/entities/`；已有档案则增量更新并记录 updated_at。
7. 冲突挂起：无法确证是否同一主体的，状态 pending，两侧档案互相引用，不强行合并。
8. 输出实体发现图谱（T05）填充数据：主体×类型×层级×区域分布。

## 13. 输出结构详解（ICA 细化）
```json
{
  "skill_id": "S05",
  "status": "completed|partial|blocked",
  "entities": [{
    "entity_id": "ENT-XX-0001",
    "canonical_name": "", "aliases": [{"name": "", "type": "abbr|former|brand|translation"}],
    "type": "company|research_institute|standard_body|park|alliance|investor|other",
    "parent": "ENT-XX-0000|null", "region": "", "business_scope": "",
    "disambiguation_note": "同名区分判据", "merge_status": "merged|pending|distinct",
    "evidence_refs": [], "created_at": "", "updated_at": ""
  }],
  "conflicts": [{"a": "", "b": "", "issue": "", "status": "pending"}],
  "evidence_refs": [], "limitations": [], "next_actions": []
}
```

## 14. 质量标准清单（ICA 细化）
- [ ] entity_id 全局唯一且不复用；别名 100% 挂靠；
- [ ] 每个消歧/合并决定有判据与证据引用；
- [ ] 母子关系仅采用公开披露，未做推断性穿透；
- [ ] pending 冲突不被静默合并；
- [ ] 实体档案字段通过 entity.schema 校验。

## 15. 异常处理机制（ICA 细化）
| 异常 | 处理策略 |
|---|---|
| 无法确认两个名称是否同一主体 | merge_status=pending，双侧档案互引，结论中显式标注不确定性 |
| 主体信息严重不足（仅名称） | 建最小档案（name+type+evidence），标注 minimal_profile |
| 发现档案与既有知识库冲突 | 保留两版本+来源，提交 S07 冲突核验，不覆盖 |
| 实体库写入失败 | 结构化数据内联返回 + artifact_generation_blocked，不丢失结果 |
| 需要自然人画像 | 停止——人才链边界，转 collaboration_request（talent-chain-agent） |

## 16. 方法论绑定（METHODOLOGY LAYER，2026-11-25 升级）

> 必读总纲：`skills/ica-main/references/METHODOLOGY.md`（五层穿透框架×七步研究流程×S01–S20 绑定）。
> 纪律：重要判断写明「所用框架+输入证据 evidence_id+推导过程+分析员修正及理由」；框架与证据冲突时以证据为准；结论必须穿透到 So What 决策层。

- **主穿透层**：层2 产业结构／层3 竞争格局
- **七步环节**：R4 采集
- **必调框架与用法**：
  - **产业链节点坐标消歧**：实体先归位到链节点（统一 node_id），再消歧（同名/别名/母子/合资）；节点归位是后续利润池与竞争分层的地基。
  - **战略集团预分组**：发现阶段即按业务模式/技术路线/客户群预分组，供 S14 战略集团图深化。
- **输出落点**：实体库（entity.schema）＋节点归位表（T06）。
