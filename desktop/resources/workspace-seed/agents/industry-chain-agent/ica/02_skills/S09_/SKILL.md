# S09｜政策内容解析与影响评估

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
