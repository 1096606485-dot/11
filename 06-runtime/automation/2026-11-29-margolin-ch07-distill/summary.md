# 工作包：Margolin《世界设计史》第 7 章知识蒸馏

## 范围

- 来源：`02-sources/2015-margolin-world-history-design-ch07/original.md`（640 行，82,867 字节）
- 书目：Victor Margolin, *World History of Design*, vol. 1 (London: Bloomsbury Academic, 2015), ch. 7, 159–188（中译本 OCR）
- 处理档案：`03-processing/2015-margolin-world-history-design-ch07/`（compact-v4，validator 通过）

## 结果

- 知识元：114（events=14, institutions=8, persons=27, places=18, procedures=7, publications=12, terms=12, works=16）
- claim：14 条，写入 `04-knowledge/quality/claim-registry.yml`
- 显式关系候选：89 条；关系索引 233 条（含反向补全与 claim 支撑）
- 翻译索引：75 条
- 知识图谱：114 nodes / 153 links
- 候选：217 条，全部 approved → applied
- 覆盖：41 source blocks，640/640 行，unread=0，blocks_without_candidate_review=0

## 验证

- `validate_processing_package.py`：`valid: true`
- `audit_repo.py --summary`：必需字段缺失 0、类型不匹配 0、非法枚举 0、断链 0、来源哈希缺失 0
- `audit_content_quality.py --summary`：`total_findings: 0`
- `audit_relation_consistency.py`：broken target 0、非法类型 0、缺失反向 0、弱证据 0、孤立 19（信息性）
- `write_current_health.py`：structural_health=125/130；content_quality_findings=0
- 未运行 Git 依赖门禁（仓库不是 Git 仓库）

## 已知研究债与边界

1. 层级未挂载：`01-domain` 仍为信息可视化域，domain/dimension/theme/topic 未物化；114 个 KU 无层级字段，`complete_assignments=0`。
2. 19 处图片资产缺失（`images/` 目录不存在），未做视觉核验；图 7.06、7.07、7.18 缺图注。
3. 4 段 OCR 影印噪声（L96–162、L186–209、L289–363、L515–527）按 merged/excluded_with_reason 处理。
4. 单一来源、无外部核验：全部 KU `confidence=medium`、`consensus=tentative`、`evidence_status=source_backed`、`source_count=1`。
5. 中译本译者、出版社、版次未在 OCR 中给出；引用按英文原书 + 中译本章节名记录。
6. 参考文献中的现代学者未建 KU；选择性粒度排除了部分边缘人物与地名。
7. 31 项 rule drift 为复用副本既有问题，不是本次写回造成；claim 总数头、runtime index 与 candidate index 已在本次修正。
8. 19 个孤立知识元（仅通过 claim supported_by 或正文链接间接相连）留给后续 enrich 处理。
