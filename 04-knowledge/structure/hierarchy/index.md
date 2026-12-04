# 层级索引（Hierarchy Index）

version: 1.5
updated: 2026-12-04
status: pilot
baseline: 4516 个知识元 / 2804 条 claim / 8 类

## 当前结构

- Domain：`history-of-design`（pilot，已物化）；`information-visualization-history-and-theory`（active，仅注册表登记）
- Dimension：`P`、`V`、`O`、`D`（设计史域 pilot）；A–E 属信息可视化域，未在本 checkout 物化
- Theme：12（P.1–D.3，pilot）
- Topic：15（王受之第 1–12 章试点，pilot；V.1 已纳入马格林第 20–21 章核心人物材料）
- 知识元层级挂载：55 / 4516（V.2 试点 26；V.1 构成主义与“新版面” 29；其余待逐对象审查后回填）
- 结构节点覆盖率：4 / 4（Domain、Dimension、Theme、Topic 均已物化）

## 边界说明

本索引只记录当前已批准并物化的层级状态。Theme/Topic 必须先形成可操作议题并通过语义审查，不能按标签或共现自动生成。知识元的 `primary_domain`、`primary_dimension`、`primary_theme`、`topic_memberships` 在逐对象语义决定前保持为空。

## 变更记录

- 2026-12-03：v1.0。批准并物化 `history-of-design` Domain 与 4 个 pilot Dimension（P/V/O/D）；登记于 `01-domain/domain-registry.md` 与 `01-domain/dimension-registry.md`。
- 2026-12-03：v1.1。物化 12 个 pilot Theme（每个维度 3 个）；Topic 与知识元挂载仍未开始。
- 2026-12-03：v1.2。物化 15 个 pilot Topic（王受之第 1–12 章试点）；`topic_memberships` 与知识元层级字段仍未回填。
- 2026-12-03：v1.3。结构代码规范化为单字母（P/V/O/D，Theme 为 P.1–D.3），以兼容批量写回器；维度/Theme 文件同步去 `hd-` 前缀。
- 2026-12-03：v1.4。完成首个层级挂载试点：Topic V.2 挂载 26 个 KU；其余 4490 个单元待逐对象审查。
- 2026-12-04：v1.5。Topic V.1 构成主义与“新版面”挂载 29 个 KU（王受之第 9 章 24 个、马格林第 20–21 章核心人物 5 个）；累计 55 / 4516。修复 V.2 试点 26 个单元的重复 `hierarchy_scope_note`。
