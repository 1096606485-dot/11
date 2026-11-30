# 王受之《世界平面设计史》第 1–5 章 — 蒸馏汇总

## 范围

- 来源：`D:\刘道静c盘\COPYS\世界平面设计史\世界平面设计史_分卷\`
- 第 1 章由 `第01章_01`（640 行）与 `第01章_02`（486 行）按原顺序拼接为一个 1126 行的 `original.md`。
- 第 2–5 章各为一个来源文件；全部 5 章已登记为独立 compact-v4 来源包。

## 最终库存（本次新增）

| 项目 | 数量 |
|---|---:|
| 知识元 | **438** |
| 人物 / 机构 / 地点 | 213 / 39 / 20 |
| 作品 / 出版物 / 术语 | 58 / 45 / 46 |
| 程序 / 事件 | 15 / 2 |
| claim | **71** |
| 显式关系 | **538** |
| processing packages | 5 / 5 通过 validator |

分章：

| 章 | 行数 | KU | claim | 关系 | 主要去重实体 |
|---|---:|---:|---:|---:|---|
| ch01 | 1126 | 103 | 16 | 111 | 古腾堡、卡克斯顿、丢勒、卡斯隆、巴斯克维尔、波多尼、曼尼修斯等 |
| ch02 | 535 | 82 | 13 | 106 | 瓦特、卡斯隆、索恩、菲金斯、默根特勒、柯达等 |
| ch03 | 624 | 87 | 13 | 117 | 阿尔伯特亲王、普金、欧文·琼斯、帕克斯顿、谢雷特、克兰、纳斯特、哈珀兄弟等 |
| ch04 | 572 | 81 | 13 | 98 | 莫里斯、拉斯金、凯姆斯科特、阿什比、马金托什、斯蒂克利、莱特、高迪等 |
| ch05 | 675 | 85 | 16 | 106 | 威尔德、比亚兹莱、罗特列克、谢雷特、穆夏、葛饰北斋、布拉德利、平菲尔德等 |

全库：**3839 个知识元**（原 3401 + 新增 438）；claim 609；图谱 3839 nodes / 7238 links。

## 验收

- `validate_processing_package.py`：5/5 `valid: true`，行覆盖 100%。
- `audit_repo.py`：必需字段缺失 0；frontmatter malformed 0；类型不匹配 0；Markdown 断链 0；来源哈希缺失/漂移 0；证据引用断链 0。
- `audit_content_quality.py`：`total_findings: 0`（3839 个文件）。
- `audit_relation_consistency.py`：broken 0；非法类型 0；缺失反向 0；弱证据 0；未归档泛化关系 0；276 个孤立 KU（信息性）。
- `current-health.json`：结构健康 **123/130**；engineering_safety 0/5 与 rule drift 40 项为既有治理债。

## 已知债务

1. 层级未挂载：3839 个 KU 均无 domain/dimension/theme/topic 字段。
2. 276 个孤立 KU（含本次新增的少量只由 claim 支撑的条目）。
3. 图片已复制（ch01 155、ch02 50、ch03 80、ch04 49、ch05 79），未逐张视觉核验。
4. 未联网核验；全部 `medium / tentative / source_backed / source_count=1`。
5. 出版年未从 OCR 证实，doc-id 不带年份（`wang-shouzhi-world-graphic-design-chNN`）。
6. 第 4 章新增人物 26 个，低于初设 45–55：本章约 36 位具名人物已以不同 slug 存在于马格林库中，按“不重复建实体”原则跳过。
7. 第 5 章原稿把 5 位仅见于参考文献的现代学者写成 KU，已删除；保留《阿拉伯之夜》英译本两位编者（依据封面署名）。

## 关键文件

- 工作包：`06-runtime/automation/2026-11-30-wang-shouzhi-graphic-design-ch01-05/`
- 数据模块：`data_ch01.py` … `data_ch05.py`
- 处理包：`03-processing/wang-shouzhi-world-graphic-design-chNN/`
- 章索引：`05-outputs/index/wgd/chapter-index.md`
- 来源：`02-sources/wang-shouzhi-world-graphic-design-chNN/`
