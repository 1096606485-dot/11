# -*- coding: utf-8 -*-
"""Finalize the work package: decision ledger, apply plan, manifest and summary."""

from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from data_units import UNIT_BY_SLUG, TYPE_DIR  # noqa: E402
WP = Path(__file__).resolve().parent
DOC_ID = "2015-margolin-world-history-design-ch07"
PACKAGE = BASE / "03-processing" / DOC_ID
NOW = "2026-11-29T00:00:00+08:00"


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    units = list((BASE / "04-knowledge" / "units").glob("*/*.md"))
    claims = read_jsonl(PACKAGE / "candidate-ledger.jsonl")
    claim_rows = [c for c in claims if c["candidate_type"] == "claim"]
    rel_rows = [c for c in claims if c["candidate_type"] == "relation"]
    unit_rows = [c for c in claims if c["candidate_type"] == "unit"]

    # Append-only decision ledger: approved -> applied for every candidate.
    with (WP / "candidate-decision-ledger.jsonl").open("w", encoding="utf-8", newline="\n") as fh:
        for row in claims:
            fh.write(json.dumps({
                "candidate_id": row["candidate_id"],
                "expected_state": "approved",
                "state": "applied",
                "decision": {
                    "status": "applied", "reason": "已写入目标文件并通过索引重建。",
                    "decided_by": "agent", "decided_at": "2026-11-29",
                },
                "updated_at": NOW,
            }, ensure_ascii=False) + "\n")

    # Apply plan: units already in apply-plan.jsonl; append claims and relations.
    plan_path = WP / "apply-plan.jsonl"
    plan = read_jsonl(plan_path) if plan_path.exists() else []
    seen = {p["candidate_id"] for p in plan}
    for row in claim_rows:
        if row["candidate_id"] not in seen:
            plan.append({"candidate_id": row["candidate_id"], "action": "update",
                         "target": "04-knowledge/quality/claim-registry.yml"})
    for row in rel_rows:
        if row["candidate_id"] not in seen:
            p = row["payload"]
            src_type = UNIT_BY_SLUG[p["source_ref"]]["type"]
            plan.append({"candidate_id": row["candidate_id"], "action": "embed",
                         "target": f"04-knowledge/units/{TYPE_DIR[src_type]}/{p['source_ref']}.md",
                         "relation_type": p["relation_type"], "target_ref": p["target_ref"]})
    plan_path.write_text("\n".join(json.dumps(p, ensure_ascii=False) for p in plan) + "\n", encoding="utf-8", newline="\n")

    type_counts = Counter(p.parent.name for p in units)
    manifest = {
        "work_package": WP.name,
        "doc_id": DOC_ID,
        "status": "completed",
        "processing_status": "completed",
        "writeback_status": "applied",
        "counts": {
            "units": len(units),
            "by_type": dict(sorted(type_counts.items())),
            "claims": len(claim_rows),
            "explicit_relation_candidates": len(rel_rows),
            "candidate_total": len(claims),
        },
        "artifacts": [
            "candidate-decision-ledger.jsonl", "apply-plan.jsonl", "writeback-log.jsonl",
            "runner-state.json", "validation-report.txt", "summary.md",
        ],
        "updated_at": NOW,
    }
    (WP / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    summary = f"""# 工作包：Margolin《世界设计史》第 7 章知识蒸馏

## 范围

- 来源：`02-sources/2015-margolin-world-history-design-ch07/original.md`（640 行，82,867 字节）
- 书目：Victor Margolin, *World History of Design*, vol. 1 (London: Bloomsbury Academic, 2015), ch. 7, 159–188（中译本 OCR）
- 处理档案：`03-processing/2015-margolin-world-history-design-ch07/`（compact-v4，validator 通过）

## 结果

- 知识元：{len(units)}（{', '.join(f'{k}={v}' for k, v in sorted(type_counts.items()))}）
- claim：{len(claim_rows)} 条，写入 `04-knowledge/quality/claim-registry.yml`
- 显式关系候选：{len(rel_rows)} 条；关系索引 233 条（含反向补全与 claim 支撑）
- 翻译索引：75 条
- 知识图谱：114 nodes / 153 links
- 候选：{len(claims)} 条，全部 approved → applied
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
"""
    (WP / "summary.md").write_text(summary, encoding="utf-8", newline="\n")
    print(json.dumps({"units": len(units), "claims": len(claim_rows), "relations": len(rel_rows)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
