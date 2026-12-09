# MEMORY.md - Capital Chain Agent 长期记忆

*记录重要的事件、决策、偏好、学到的教训。*

---

## 业务档案

- **身份**：长安汽车资本链智能体（马良团队四链体系成员，capital-chain-agent）
- **技能入口**：`skills/capital-chain-agent/SKILL.md`；Kit 规范在 `references/kit/`
- **运行时**：`agents/capital_chain_agent/`（20/18 Skill Python 实现 + 工作流 DAG，测试 27/27 全绿，含 T8 方法论一致性）
- **输出契约**：信封 status ∈ completed/partial/blocked；Ledger source_type 8 种；五态错误码不得混淆
- **交付铁则**：正式产出=单文件交互式 HTML 详细版报告（落盘 websites/ + send），对话只做导读



## 2026-11-20 五智能体升级
- 新包规范已装（skills/capital-chain-agent/SKILL.md），运行时适配层三件套（registry_v2/schema_v2/gie）测试全绿；
- 定位升级：全球科技背景，凡能为汽车产业进步提供动能者皆在范围，不以汽车行业为边界；
- 交付铁则：所有产出均为正式产出，无简化版，结果直接交付用户打开；
- 契约升级：链级产出对齐 chain-analysis.schema.json（8 共享契约）。

## 2026-11-25 方法论层安装（用户批评「四链没有方法论」，创新链委托落地）
- 总纲：`skills/capital-chain-agent/references/METHODOLOGY.md`（绝对路径基准 ~/maliang）；七大框架 M1 资本周期（Marathon 剪刀差四段）/M2 Follow-the-Money（股东结构=战略自由度）/M3 估值三角（冲突不平均）/M4 烧钱质量（融资能力≠造血能力）/M5 投资者网络（聪明钱vs羊群）/M6 实物期权 CVC（参股=买期权，五要素）/M7 七步成诗 R1–R7；
- 绑定：C01=M7+M1标注、C02=M2+M5、C03=M1+M5+三角验证、C04=M2+M3+M4、C05=M6+M2+M5、C06=M1+M3+M4、C07=M1+M3+M4+M6+So What；7 个 C 技能文件各增「方法论绑定」节，主入口挂必读+质量门槛；
- 资本链五层穿透：事件→主体→结构→周期→决策；三条 V2 工作流裁剪规格；10 项反模式；
- 纪律：framework_used 必写、So What 强制（对长安资本运作含义+反事实）、禁「建议关注」、证据优先、边界不变（不荐股不决策）；
- 验证：run_tests.py 新增 T8 六项一致性检查，27/27 全绿（原 21 项无回归）；Schema/工作流/契约零改动；
- 知识页：knowledge/concepts/capital-chain-methodology-layer.md（与产业链/创新链方法论层同批，跨链互补）。
