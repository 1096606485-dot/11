# 系统升级记录

## 工作流复刻初始化

- 原工作流按字节复刻，来源及哈希见 workflow-copy-manifest.json。
- 新增空数据目录与复用说明，不复制源项目知识和历史验收结果。
- 未执行新领域语义适配，未初始化 Git，未启用或验证客户端 Hook。
- 复制与回归验证结果见交付文件夹的 validation-report.json。
- 新项目正式运行后在本文件追加其自身升级记录。

## 设计史 Domain pilot 物化（2026-12-03）

- 新增 Domain `history-of-design`（pilot）与 4 个 Dimension：HD-P 生产与技术、HD-V 视觉形式与传达、HD-I 机构与职业、HD-C 流通与消费。
- 结构节点：domains 1、dimensions 4、themes 0、topics 0；structure_node_coverage 2/4。
- 登记：`01-domain/domain-registry.md`、`01-domain/dimension-registry.md`；`04-knowledge/structure/DOMAIN-PROPOSAL.md` 状态改为已批准 pilot。
- 层级版本：`04-knowledge/structure/hierarchy/index.md` v1.0。
- 未做：Theme/Topic 物化、知识元层级字段回填（0/4516）、外部权威 ID、属性结构化。
- 校验：`structure_node_type_issues=0`、`hierarchy_structure_issues=0`。

## 设计史 Theme pilot 物化（2026-12-03）

- 物化 12 个 pilot Theme（每维度 3 个）：HD-P.1–3、HD-V.1–3、HD-I.1–3、HD-C.1–3。
- 结构节点：domains 1、dimensions 4、themes 12、topics 0；structure_node_coverage 3/4。
- 层级版本：`04-knowledge/structure/hierarchy/index.md` v1.1。
- 未做：Topic 物化、知识元层级字段回填（0/4516）。
- 校验：Theme code 与主维度前缀一致；`structure_node_type_issues=0`、`hierarchy_structure_issues=0`。

## 设计史 Topic pilot 物化（2026-12-03）

- 物化 15 个 pilot Topic，覆盖 HD-P/HD-V/HD-I/HD-C 四个维度，候选材料指向王受之第 1–12 章相关段落。
- 结构节点：domains 1、dimensions 4、themes 12、topics 15；structure_node_coverage 4/4。
- 层级版本：`04-knowledge/structure/hierarchy/index.md` v1.2。
- 未做：`topic_memberships` 与知识元 `primary_domain`/`primary_dimension`/`primary_theme` 回填（0/4516）；Topic 的理论/实证/文献支撑待评估。
- 真实性边界：本批只新增结构节点，不修改任何知识元正文、claim、证据或关系；重建图谱前后单元节点与边哈希一致。

## 结构代码规范化（2026-12-03）

- 为兼容 `scripts/apply_topic_memberships.py` 的 `[A-Z]\.\d+` 约束，设计史域代码由 `HD-P/HD-V/HD-I/HD-C` 规范为 `P/V/O/D`，Theme 为 `P.1`–`D.3`。
- 映射：`HD-P → P`、`HD-V → V`、`HD-I → O`、`HD-C → D`；维度与 Theme 文件同步去掉 `hd-` 前缀。
- 上文历史记录中的 `HD-*` 为规范化前标识；本批不修改任何知识元、claim、证据或关系。
