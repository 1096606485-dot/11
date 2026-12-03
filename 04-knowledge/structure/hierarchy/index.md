# 层级索引（Hierarchy Index）

version: 1.2
updated: 2026-12-03
status: pilot
baseline: 4516 个知识元 / 2804 条 claim / 8 类

## 当前结构

- Domain：`history-of-design`（pilot，已物化）；`information-visualization-history-and-theory`（active，仅注册表登记）
- Dimension：`HD-P`、`HD-V`、`HD-I`、`HD-C`（设计史域 pilot）；A–E 属信息可视化域，未在本 checkout 物化
- Theme：12（HD-P.1–HD-C.3，pilot）
- Topic：15（王受之第 1–12 章试点，pilot）
- 知识元层级挂载：0 / 4516（待回填）
- 结构节点覆盖率：4 / 4（Domain、Dimension、Theme、Topic 均已物化）

## 边界说明

本索引只记录当前已批准并物化的层级状态。Theme/Topic 必须先形成可操作议题并通过语义审查，不能按标签或共现自动生成。知识元的 `primary_domain`、`primary_dimension`、`primary_theme`、`topic_memberships` 在逐对象语义决定前保持为空。

## 变更记录

- 2026-12-03：v1.0。批准并物化 `history-of-design` Domain 与 4 个 pilot Dimension（HD-P/HD-V/HD-I/HD-C）；登记于 `01-domain/domain-registry.md` 与 `01-domain/dimension-registry.md`。
- 2026-12-03：v1.1。物化 12 个 pilot Theme（每个维度 3 个）；Topic 与知识元挂载仍未开始。
- 2026-12-03：v1.2。物化 15 个 pilot Topic（王受之第 1–12 章试点）；`topic_memberships` 与知识元层级字段仍未回填。
