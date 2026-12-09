# 五智能体系统（马良 · 2026-11-20 安装 + 同日代码实现）

> 来源：用户上传优化包 maliang-five-agent-upgrade-v1（manifest 1.0.0，specification_package_only）。安装：skills/ 九目录，哈希校验 404/404 与包一致；旧版备份 skills-backup-20261120-153243/。**同日完成运行时「新老结合」代码实现与全量测试（见下）。**

## 运行时实现（2026-11-20 · 全量测试绿）

| 层 | 实现 | 状态 |
|---|---|---|
| 四链老资产 | V3/旧 kit 从备份恢复至各包 `references/kit/`（升级包曾移除）| 4 链 kit 恢复（产业219/资本209/人才209/创新326 文件）|
| 新编号注册 | `agents/<chain>_agent/runtime/registry_v2.py`：产业 I01-I08、资本 C01-C07、人才 T01-T07、创新 S01-S22 × 老实现双向映射 + V2 工作流展开 | 各链测试 T5 绿 |
| 新契约桥接 | `runtime/schema_v2.py`：老信封→chain-analysis（chain 分链）、build_strategy_plan（冲突显式上抛+覆盖审计）| 各链测试 T6 绿 |
| GIE 接口 | `adapters/gie.py`：七维（技术/需求/政策/竞争/产业链/资本/人才）定向搜集+开放探索；输出 source/event 契约形状；未配置如实 TOOL_NOT_CONFIGURED | 各链测试 T7 绿 |
| 创新链 V3 桥接 | `runtime/envelope_v3.py`：V1/V2 信封→V3 13字段信封（status 映射、structured_result、limitations/unresolved_questions）；输入桥接按节点 schema 动态补 required；base.py validate_out 改实例方法带 NODE | 创新链 T4/T5/T7 绿 |
| **四链融合智能体** | four-chain-fusion-agent（已热注册）：`agents/four_chain_fusion_agent/fusion_runtime.py`（fuse/detect_conflicts/coverage_audit/validate_plan）；冲突显式呈现不做平均、存在性与可行性分离、缺链标注不静默 | fusion_tests 8/8 绿 |

**测试矩阵**：产业 22/22、资本 21/21、人才 21/21、创新 7/7（T1-T7 含 V3 注册/桥接/工作流）、融合 8/8。

## 定位与铁则（用户 2026-11-20 指令固化）

- **定位**：全球科技背景（AI 智能体/脑机接口/量子/新材料等），凡能为汽车产业进步提供动能者皆在范围，**不以汽车行业为边界**；五智能体注册描述+身份文件已全部升级。
- **交付铁则**：所有产出均为正式产出，无简化版；结果直接交付用户打开。
- **契约**：按新包 8 个 JSON Schema 为准（Task/Source/Evidence/Entity/Event/Opportunity/ChainAnalysis/StrategyPlan）。

## 架构与调用关系

UTR（统一任务路由器，主入口）→ GIE（全球情报引擎，定向搜集+开放探索）→ 四链专业智能体（创新 V3/产业/资本/人才）→ OIE（机会识别：信号→主题→假设→验证→战略）→ SOPA（战略融合规划：交叉论证/能力匹配/进入路线）→ DRC（动态成果：图谱/矩阵/路线图/地图，按任务选形式）。**四链融合智能体承接 SOPA 融合职责的确定性执行层（纯函数），对话层按其 SKILL.md 委托。**

- 六种任务模式：单项功能 / 单链 / 多链 / 机会发现 / 战略规划 / 持续监测。
- 路由铁则：单项任务最小充分调用（脑机接口图谱→产业链主责，创新链按需，不启动 SOPA）；战略规划必须先外部机会后企业能力；跨链结论保留矛盾，禁止平均分。
- 状态词表：completed / partial / blocked；DATA_NOT_FOUND ≠ TOOL_NOT_CONFIGURED ≠ ACCESS_DENIED。

## 已验证 / 未验证

- 已验证：装包哈希、契约副本 8×4、运行时适配层五套测试全绿（上表）、热注册+描述更新（GET /api/agents 确认 6 成员含 fusion）。
- 未验证（缺口）：真实任务级验收（脑机接口图谱等 A-D 测试）、GIE 真实搜索通道（BOCHA_API_KEY 未配置时如实上报）、Word/PPT/Excel 生成、delegate 并发（实测串行）。

## 关联

[三链智能体](changan-three-chain-agents.md) ｜ [创新链智能体](changan-innovation-chain-agent.md)
