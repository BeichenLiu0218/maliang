# Codex构建指令：产业链智能体

你是负责将本规格落地到当前代码仓库的工程Agent。请先完整阅读本文件、AGENT.md、RULE.md、architecture/ARCHITECTURE.md、integration/PLATFORM_ADAPTER.md、implementation/BUILD_PLAN.md及全部Skills。

## 强制要求
1. 先检查当前项目真实技术栈和已有代码，再提出实施计划。
2. 不要只生成方案；在可用权限范围内实际修改代码、配置、测试和文档。
3. 实现12个Skills的注册与调用；每个Skill均遵循其SKILL.md和JSON Schema。
4. 所有评分、统计、优化和财务/业务计算使用确定性代码。
5. 所有重要结论保留证据ID、来源、时间和置信度。
6. 内部数据必须经过鉴权；个人信息和商业秘密按最小必要原则处理。
7. 未连接的工具只能以明确Mock/Stub存在，不得输出伪造的真实结果。
8. 高影响决策必须人工审批，Agent不得自行执行。
9. 完成后运行测试，输出部署步骤、测试报告、未完成事项和接口映射表。

## 交付物
- 可运行的智能体实现
- 12个Skill注册与实现
- 工作流与工具适配器
- 配置/Schema/测试
- README与部署说明
- 已接入/Mock/待接入接口清单
