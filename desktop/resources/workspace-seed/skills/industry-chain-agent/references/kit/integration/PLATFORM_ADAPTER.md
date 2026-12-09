# 平台适配说明

本包保持平台中立。目标平台适配时需要实现以下能力：
- Skill加载与注册表读取。
- 工具探测：返回tool_id、available、permission、input_schema、output_schema、limits。
- 外部检索/文档解析/实体消歧/确定性计算。
- 授权内部数据查询和字段级权限。
- 状态持久化、重试、超时、审计日志和断点续跑。
- HTML文件写入、预览和下载。

每次执行将适配结果写入运行日志；不存在的接口标记not_configured。
