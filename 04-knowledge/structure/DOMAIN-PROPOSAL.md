# 设计史 Domain 提案（已批准 pilot，2026-12-03）

> 状态更新：2026-12-03 已批准为 `pilot`，并物化 Domain `history-of-design` 与 4 个 Dimension
> （P/V/O/D）；12 个 Theme 与 15 个 Topic 已物化。知识元归属尚未回填。
>
> 原始现状：`01-domain/domain-registry.md` 最初只登记了 `information-visualization-history-and-theory`
> 一个 Domain；A–E 维度与 33 个 Theme 都是为该域配置的。库内 4516 个知识元属于设计史
> （马格林 3401 + 王受之 1115），此前没有任何 Domain/Dimension/Theme/Topic 归属。

## 一、为什么不沿用现有 Domain

信息可视化史与设计史的核心问题不同：前者问“数据如何被视觉编码”，后者问“造物与图像如何被
生产、传播与消费”。把设计史 KU 挂到 A–E 维度会造成语义错位，也违反“不伪造层级”。

## 二、提案：新增 Domain `history-of-design`

- slug：`history-of-design`
- 名称：设计史
- 纳入边界：1750 年以来的平面、产品、建筑与展览设计实践，及其机构、人物、作品、出版物、
  术语、程序与事件。
- 排除边界：纯艺术史（绘画、雕塑本体）、纯技术史（无设计决策的工程发明）、当代设计实务操作指南。

## 三、候选分析轴（Dimension，4 条）

| slug | 名称 | 核心问题 |
|---|---|---|
| `production-and-technology` | 生产与技术 | 材料、工艺、印刷/制造技术如何改变设计可能 |
| `visual-form-and-communication` | 视觉形式与传达 | 版面、字体、图像、符号如何组织信息 |
| `institutions-and-professions` | 机构与职业 | 学校、协会、企业、政府项目如何塑造设计职业 |
| `circulation-and-consumption` | 流通与消费 | 广告、杂志、展览、市场如何把设计送达公众 |

## 四、候选 Theme（每维度 2–3 个，首轮）

- 生产与技术：`printing-and-typesetting`、`industrial-production`、`reproduction-technologies`
- 视觉形式与传达：`typography-and-layout`、`image-and-poster`、`information-graphics`
- 机构与职业：`design-education`、`professional-organizations`、`state-and-corporate-patronage`
- 流通与消费：`periodicals-and-publishing`、`advertising-and-marketing`、`exhibitions-and-museums`

## 五、成立门槛与下一步

按 `01-domain/domain-registry.md`，新 Domain 需满足：2 个以上 Dimension、每个 Dimension 有
Theme/Topic/KU 支撑、多来源持续支持。当前证据条件：

- KU：4516（远超门槛）；
- 关系：12934 行索引；
- 证据：710 条逐条记录（见 `04-knowledge/evidence/claim-evidence.yml`）；
- 缺口：尚无 Topic 卡片，Topic 成员需按 `topic_memberships` 角色标注。

建议执行顺序：
1. 审议并批准本 Domain；
2. 先物化 4 个 Dimension（不写 Theme）；
3. 用王受之第 1–12 章（1115 KU，叙事完整）做 Topic 试点，产出 12–16 个 Topic；
4. 试点通过后再扩展到马格林 37 章。

在批准前，不写入 `domains/`、`dimensions/` 目录，避免与信息可视化域的 A–E 配置混用。
