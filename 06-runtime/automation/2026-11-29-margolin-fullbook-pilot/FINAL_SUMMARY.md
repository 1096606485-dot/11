# 《世界设计史》全书知识蒸馏 — 最终汇总

## 范围

- 来源：`D:\xwechat_files\wxid_pwolf97fwif022_b5ae\msg\file\2026-11\世界设计史(1)_md`
- 两卷本中文译本，37 章正文 + 卷首/卷尾；全部 37 章均已登记为独立 compact-v4 来源包。
- 第 7 章沿用既有 114 个 KU，未重做、未改动。

## 最终库存

| 项目 | 数量 |
|---|---:|
| 知识元 | **3401** |
| 人物 / 机构 / 地点 | 1275 / 558 / 204 |
| 作品 / 出版物 / 术语 | 513 / 242 / 381 |
| 程序 / 事件 | 74 / 154 |
| claim | **538** |
| 关系索引 | **10110**（显式 7551 + 反向 2559） |
| 知识图谱 | 3401 nodes / 6446 links |
| 翻译索引 | 2969 |
| 章索引 | 37 章 |
| processing packages | 37 / 37 通过 validator |

## 验收结果

- `validate_processing_package.py`：37/37 `valid: true`，全部 100% 行覆盖。
- `audit_repo.py`：知识元 3401，8/8 类型；必需字段缺失 0；frontmatter malformed 0；类型不匹配 0；Markdown 断链 0；来源哈希缺失/漂移 0；证据引用断链 0。
- `audit_content_quality.py`：`total_findings: 0`。
- `audit_relation_consistency.py`：broken target 0；非法类型 0；缺失反向 0；弱证据 0；259 个孤立 KU（信息性）。
- `current-health.json`：结构健康 **123/130**；frontmatter 20/20、验证语义 20/20、可追溯性 15/15、数据流 8/10、工程安全 0/5（复用副本既有 rule drift）。

## 粒度与例外

- 第 1、6、20 章：完整粒度（85 / 250 / 187 KU）。
- 其余 32 章：核心粒度约 60–90 KU/章。
- **第 24、27 章：浅层安全过滤人工蒸馏（30 / 35 KU）**。上游模型对这两章的内容安全过滤反复返回 400，子代理无法完成；改为主模型人工抽取设计对象、机构、人物与出版物，未复制政治宣传、种族主义或极端文本。后续可用本地模型或分段方式补足。
- 第 7 章：既有 114 KU，保持不动。

## 已知研究债

1. 层级仍未挂载：`01-domain` 为信息可视化史配置，A–E 与 33 Themes 未物化；3401 个 KU 均无 domain/dimension/theme/topic 字段。
2. 259 个孤立 KU：仅通过 claim 支撑或正文链接间接相连；留给后续 enrich。
3. 第 24/27 章覆盖深度低于其他章；需要补做时按同一数据模块模板扩充。
4. 未联网核验：全部 `medium / tentative / source_backed / source_count=1`。
5. 图片已按章复制，但未逐张视觉核验；acceptance boundary 已记录。
6. 既有 35 项 rule drift 与 `02-sources/世界设计史I_章节切分` dataflow 告警为复用副本历史问题。

## 关键文件

- 工作包：`06-runtime/automation/2026-11-29-margolin-fullbook-pilot/`
- 分章数据：`data_ch01.py` … `data_ch37.py`
- 处理包：`03-processing/2015-margolin-world-history-design-chNN/`、`03-processing/2017-margolin-world-history-design-chNN/`
- 知识元：`04-knowledge/units/{persons,institutions,places,works,publications,terms,procedures,events}/`
- 章索引：`05-outputs/index/chapter-index.md` + `chapters/`
- 关系/翻译索引：`04-knowledge/quality/{relation-index,translation-index}.yml`
- 图谱：`05-outputs/knowledge-graph-data.json/.js`
- 健康快照：`06-runtime/state/current-health.json`
