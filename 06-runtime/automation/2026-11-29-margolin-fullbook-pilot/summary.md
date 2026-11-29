# 《世界设计史》全书知识蒸馏 — 三章试点

## 进度

| 章 | doc-id | 状态 | KU |
|---|---|---|---:|
| 第1章 史前时代 | `2015-margolin-world-history-design-ch01` | completed | 85 |
| 第6章 欧洲文艺复兴与奥斯曼帝国 | `2015-margolin-world-history-design-ch06` | completed | 250 |
| 第20章 苏联 | `2017-margolin-world-history-design-ch20` | completed | 187 |

- 知识库 KU 总数：636（含第 7 章既有 114）
- claim 总数：91
- 关系索引：1543 条
- 章标签：`vol1-ch01`、`vol1-ch06`、`vol2-ch20`；第 7 章标签由索引派生，不回填旧文件
- 层级：未挂载（hierarchy deferred），不伪造 A–E/Theme 归属

## 第 1 章（已完成）

- 85 个 KU：person 8 / institution 2 / place 24 / work 16 / publication 1 / term 19 / procedure 9 / event 6
- 12 条 claim；77 条显式关系（关系索引含反向补全）
- compact-v4：30 个 block，114/114 行覆盖，validator `valid: true`
- 图片：6 张已复制，未逐张视觉核验（omission_count=6）

## 待办

- 第 6 章：登记、摄入、200–250 KU、claim/关系写回、validator
- 第 20 章：登记（doc-id `2017-margolin-world-history-design-ch20`）、摄入、150–200 KU、claim/关系写回
- 三章完成后：重建全部索引、章索引与健康快照，最终审计

## 已知边界

- 层级 0/N；structure nodes 未物化；不修改 `01-domain/`。
- 第 7 章 114 KU 保留不动；跨来源证据补强待 reconcile 授权。
- 图片未逐张视觉核验；OCR 可能存在字符误差。
- 既有 31 项 rule drift 为复用副本问题；`02-sources/世界设计史I_章节切分` 的 dataflow 告警保持原样。
- 未运行 Git 门禁（仓库不是 Git 仓库）。
