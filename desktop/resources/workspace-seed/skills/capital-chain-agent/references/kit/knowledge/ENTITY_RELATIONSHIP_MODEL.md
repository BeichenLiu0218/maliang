# 统一实体、事件与关系模型

## 跨链共用对象
- `entity_id`：稳定内部ID；外部注册号/代码作为`external_ids`，不以展示名称作主键。
- `entity_type`：industry_segment、product、enterprise、organization、fund、investor、project、person、team、role、technology、standard、policy等。
- `event_id`：一次可识别的发生/披露事件；记录`event_time`、`published_at`、`retrieved_at`和`status`。
- `relationship_id`：两个或多个实体间的有向/无向关系；记录`relation_type`、`valid_from`、`valid_to`、`evidence_ids`和`confidence`。
- `evidence_id`：支撑主张/关系/指标的证据。
- `assessment_id`：评价结果及指标、权重、方法、数据版本和审批状态。

## 关系类型必须明确
产业：supplies_to、purchases_from、manufactures、distributes、competes_with、licenses_to、co_develops、substitutes_for、invests_in。
资本：invests_in、funds、manages_fund、co_invests_with、acquires、owns_share、finances、exits_from。
人才：works_at、worked_at、founded、co_authors_with、invented_with、member_of_team、leads_project、advises。

关系记录必须标明来源是直接披露、交叉验证还是推断；不允许把推断关系伪装成事实关系。
