# 王受之《世界平面设计史》第 1–5 章 — 工作包进度

## 范围

- 来源：`D:\刘道静c盘\COPYS\世界平面设计史\世界平面设计史_分卷\`
- 第 1 章由 `第01章_01` + `第01章_02` 按序拼接为一个 `original.md`（1126 行）。
- 只处理第 1–5 章；第 6 章及以后不动。

## 固定决策

| 项 | 决策 |
|---|---|
| doc-id | `wang-shouzhi-world-graphic-design-chNN`（不带年份：原书版权页年份未从 OCR 证实） |
| 标签 | `wgd-chNN`；frontmatter 追加 `world-graphic-design` 系列标签 |
| 层级 | 不写 domain/dimension/theme/topic |
| 外部核验 | 不联网；`medium / tentative / source_backed / source_count=1` |
| 去重 | 命中仓库已有 slug 则不建新 KU，只作为关系目标 |
| 图片来源 | 复制到各 doc 目录 `images/世界平面设计史/`；仅图片链接前缀归一 |

## 章节

| 章 | 行数 | 图片 | doc-id | 状态 |
|---|---:|---:|---|---|
| ch01 | 1126 | 155 | wang-shouzhi-world-graphic-design-ch01 | 完成：103 KU / 16 claim / 111 关系；validator 通过 |
| ch02 | 535 | 50 | wang-shouzhi-world-graphic-design-ch02 | 完成：82 KU / 13 claim / 106 关系；validator 通过 |
| ch03 | 624 | 80 | wang-shouzhi-world-graphic-design-ch03 | 完成：87 KU / 13 claim / 117 关系；validator 通过 |
| ch04 | 572 | 49 | wang-shouzhi-world-graphic-design-ch04 | 完成：81 KU / 13 claim / 98 关系；validator 通过 |
| ch05 | 675 | 79 | wang-shouzhi-world-graphic-design-ch05 | 完成：85 KU / 16 claim / 106 关系；validator 通过 |
| ch06 | 559 | 60 | wang-shouzhi-world-graphic-design-ch06 | 完成：75 KU / 11 claim / 84 关系；validator 通过 |
| ch07 | 443 | 61 | wang-shouzhi-world-graphic-design-ch07 | 完成：70 KU / 10 claim / 85 关系（删除与 ch08 重复的军火库展览）；validator 通过 |
| ch08 | 603 | 87 | wang-shouzhi-world-graphic-design-ch08 | 完成：85 KU / 14 claim / 100 关系；validator 通过 |
| ch09 | 1078 | 118 | wang-shouzhi-world-graphic-design-ch09 | 完成：111 KU / 16 claim / 118 关系；validator 通过 |
| ch10 | 930 | 88 | wang-shouzhi-world-graphic-design-ch10 | 完成：103 KU / 16 claim / 112 关系；validator 通过 |
| ch11 | 1146 | 150 | wang-shouzhi-world-graphic-design-ch11 | 完成：113 KU / 18 claim / 113 关系；validator 通过 |
| ch12 | 1188 | 124 | wang-shouzhi-world-graphic-design-ch12 | 完成：120 KU / 16 claim / 136 关系；validator 通过 |

## 流水线

```bash
cd 06-runtime/automation/2026-11-30-wang-shouzhi-graphic-design-ch01-05
python -I check_data.py ch01          # 语义数据自检
python -I build_package.py ch01       # 生成 03-processing/<doc_id>/
python -I ../../../scripts/validate_processing_package.py ../../../03-processing/<doc_id>
python -I render_units.py ch01 --skip-existing
python -I build_wgd_index.py          # 05-outputs/index/wgd/
```

写回后重建全局索引并审计（关系、翻译、图谱、健康快照）。
