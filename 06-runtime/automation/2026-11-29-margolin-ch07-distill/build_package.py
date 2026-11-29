# -*- coding: utf-8 -*-
"""Build the compact-v4 processing package for Margolin ch.7.

The semantic decisions live in data_units*.py and data_blocks.py; this script
only expands them into the schema required by validate_processing_package.py.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / "scripts"))
from _source_fingerprint import aggregate_input_fingerprint, source_sha256  # noqa: E402

from data_units import UNITS, UNIT_BY_SLUG, TYPE_DIR, BLOCKS, RELATIONS, CLAIMS  # noqa: E402

DOC_ID = "2015-margolin-world-history-design-ch07"
SOURCE_REL = f"02-sources/{DOC_ID}/original.md"
PACKAGE = BASE / "03-processing" / DOC_ID
NOW = "2026-11-29T00:00:00+08:00"
TODAY = "2026-11-29"
ACCEPTANCE_BOUNDARY = (
    "全文 640 行文本、标题、图注文本与参考文献已复读；19 处图片资产缺失未视觉核验；"
    "4 段 OCR 影印噪声区按 excluded_with_reason/merged 处理（实际 5 个排除或合并块）；"
    "不包含外部事实核验、层级挂载与知识写回验收。"
)
NO_MATCH = {
    "status": "novel",
    "target_refs": [],
    "notes": "知识库为本项目首批对象；未命中既有 KU、claim 或 relation，包内无同对象重复。",
}


def block_for_line(line: int) -> dict:
    for block in BLOCKS:
        if block["start"] <= line <= block["end"]:
            return block
    raise ValueError(f"no block for line {line}")


def first_line(span: str) -> int:
    match = re.search(r"L(\d+)", span)
    if not match:
        raise ValueError(span)
    return int(match.group(1))


def su_id(block_id: str) -> str:
    return "su" + block_id[1:]


SEMANTIC_TYPE = {
    "title": "chapter_context",
    "body_argument": "historical_fact",
    "bibliography": "bibliographic_reference",
}


def unit_candidate_id(unit: dict) -> str:
    return f"ku-{unit['type']}-{unit['slug']}"


def claim_candidate_id(claim: dict) -> str:
    return f"claim-{claim['slug']}"


def relation_candidate_id(relation: tuple) -> str:
    src, rel, tgt = relation[0], relation[1], relation[2]
    return f"rel-{src}-{rel}-{tgt}"


def build() -> None:
    PACKAGE.mkdir(parents=True, exist_ok=True)
    unit_by_slug = UNIT_BY_SLUG
    # map every unit/claim/relation to its primary block
    unit_block = {u["slug"]: block_for_line(u["lines"][0]) for u in UNITS}
    claim_block = {c["slug"]: block_for_line(first_line(c["span"])) for c in CLAIMS}
    relation_block = {relation_candidate_id(r): unit_block[r[0]] for r in RELATIONS}

    # ---------- source-map ----------
    blocks_by_slug: dict[str, list[str]] = {u["slug"]: [] for u in UNITS}
    for u in UNITS:
        blocks_by_slug[u["slug"]].append(unit_block[u["slug"]]["id"])
    source_map = []
    for block in BLOCKS:
        refs = [unit_candidate_id(UNIT_BY_SLUG[s]) for s in block.get("cands", [])]
        refs += [claim_candidate_id(c) for c in CLAIMS if claim_block[c["slug"]] is block]
        refs += [relation_candidate_id(r) for r in RELATIONS if unit_block[r[0]] is block]
        refs = list(dict.fromkeys(refs))
        no_reason = None if refs else block.get("no_reason")
        assert refs or no_reason, block["id"]
        source_map.append({
            "block_id": block["id"],
            "source_file": SOURCE_REL,
            "line_start": block["start"],
            "line_end": block["end"],
            "parallel_sources": [],
            "block_type": block["type"],
            "read_status": block.get("status", "read"),
            "continuity_refs": [],
            "semantic_unit_refs": [su_id(block["id"])],
            "candidate_refs": refs,
            "no_candidate_reason": no_reason,
            "notes": block.get("notes"),
        })

    # ---------- semantic-units ----------
    semantic_units = []
    for block in BLOCKS:
        loss = [block["notes"]] if block.get("notes") else []
        semantic_units.append({
            "semantic_unit_id": su_id(block["id"]),
            "source_block_refs": [block["id"]],
            "semantic_type": SEMANTIC_TYPE.get(block["type"], "historical_fact"),
            "summary": block["summary"],
            "continuity": {"type": "single_block", "reason": "段落级 source block；标题、图注与正文按语义边界切分。"},
            "loss_notes": loss,
            "uncertainty": [] if block.get("status") != "excluded_with_reason" else ["OCR 影印文本不可作为叙述事实，仅保留可辨认的书目/事件信息。"],
        })

    # ---------- candidate-ledger ----------
    candidates = []
    for u in UNITS:
        block = unit_block[u["slug"]]
        candidates.append({
            "candidate_id": unit_candidate_id(u),
            "origin_type": "source",
            "origin_ref": su_id(block["id"]),
            "candidate_type": "unit",
            "target_ref": None,
            "payload": {
                "slug": u["slug"], "type": u["type"], "title": u["title"], "name_en": u["name_en"],
                "source_spans": [f"L{u['lines'][0]}–L{u['lines'][1]}"],
                "knowledge_match": dict(NO_MATCH),
            },
            "evidence_refs": [block["id"]],
            "state": "approved",
            "decision": {"status": "approved", "reason": "8 类 KU 中的明确对象，来源描述充分，纳入精选粒度。", "decided_by": "agent", "decided_at": TODAY},
            "created_at": NOW, "updated_at": NOW,
        })
    for c in CLAIMS:
        block = claim_block[c["slug"]]
        candidates.append({
            "candidate_id": claim_candidate_id(c),
            "origin_type": "source",
            "origin_ref": su_id(block["id"]),
            "candidate_type": "claim",
            "target_ref": None,
            "payload": {
                "claim_id": claim_candidate_id(c), "claim_type": c["type"], "source_span": c["span"],
                "statement": c["statement"],
                "knowledge_match": dict(NO_MATCH),
            },
            "evidence_refs": [block["id"]],
            "state": "approved",
            "decision": {"status": "approved", "reason": "有明确来源跨度与 KU 支撑的解释性/史实性断言。", "decided_by": "agent", "decided_at": TODAY},
            "created_at": NOW, "updated_at": NOW,
        })
    for r in RELATIONS:
        src, rel, tgt, note, span = r
        block = unit_block[src]
        candidates.append({
            "candidate_id": relation_candidate_id(r),
            "origin_type": "source",
            "origin_ref": su_id(block["id"]),
            "candidate_type": "relation",
            "target_ref": tgt,
            "payload": {
                "source_ref": src, "target_ref": tgt, "relation_type": rel,
                "note": note, "source_span": span,
                "knowledge_match": dict(NO_MATCH),
            },
            "evidence_refs": [block["id"]],
            "state": "approved",
            "decision": {"status": "approved", "reason": "来源明确给出关系方向与语境，两端均为本包 KU。", "decided_by": "agent", "decided_at": TODAY},
            "created_at": NOW, "updated_at": NOW,
        })

    # ---------- write logical files ----------
    def write_jsonl(name: str, rows: list[dict]) -> None:
        with (PACKAGE / name).open("w", encoding="utf-8", newline="\n") as fh:
            for row in rows:
                fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    write_jsonl("source-map.jsonl", source_map)
    write_jsonl("semantic-units.jsonl", semantic_units)
    write_jsonl("candidate-ledger.jsonl", candidates)

    reviewed = sum(1 for b in source_map if b["read_status"] in {"read", "merged", "excluded_with_reason"})
    unread = len(source_map) - reviewed
    without_review = sum(1 for b in source_map if not b["candidate_refs"] and not b["no_candidate_reason"])
    candidate_counts = dict(Counter(c["candidate_type"] for c in candidates))
    candidate_counts["total"] = len(candidates)
    candidate_counts["by_state"] = dict(Counter(c["state"] for c in candidates))

    summary = f"""# 摄入摘要 — {DOC_ID}

## 来源

- 文件：`{SOURCE_REL}`
- 书目：Victor Margolin, *World History of Design*, vol. 1 (London: Bloomsbury Academic, 2015), ch. 7 "Cross-Cultural Encounters, 1200–1750"；中译本第 7 章「文化的交汇（1200—1750）」。
- 范围：pp. 159–188（外部目录）；文本 1–640 行。
- 语言：zh；含英/西/葡/拉丁/日文夹注。
- 图片：`images/` 缺失，19 处图片链接悬空。

## 覆盖

- source blocks：{len(source_map)}；已读/合并/有理由排除：{reviewed}；未读：{unread}；无候选复核：{without_review}。
- 行覆盖：640/640。
- semantic units：{len(semantic_units)}。
- 候选：unit {candidate_counts.get('unit', 0)}，claim {candidate_counts.get('claim', 0)}，relation {candidate_counts.get('relation', 0)}，合计 {len(candidates)}；全部 approved，写回后另记 applied。

## OCR 与排除

- L96–L162：古阿曼·波马段落夹西班牙文/拉丁文/克丘亚文影印残片（merged）。
- L186–L209：拉丁文《Lintrium conficiendorum ratio》残片（merged）。
- L289–L363：《独立宣言》整页影印 OCR（excluded_with_reason）。
- L515–L527：竖排日文 OCR 片段（merged）。
- `## 11070` 为伪标题；L482 焊接页码 `165`；`座` 被 OCR 为 `$^{2}$`。
- 图 7.06、7.07、7.18 缺图注；19 处图片资产缺失。

## 边界

- processing `completed` 只表示覆盖证明闭合，不表示知识写回或外部核验完成。
- 层级未挂载：`01-domain` 仍为信息可视化域，structure nodes 未物化；本批 KU 的层级归属记为研究债。
- 不包含外部事实核验；不修改 `02-sources/` 原文件。
"""
    (PACKAGE / "summary.md").write_text(summary, encoding="utf-8", newline="\n")

    # ---------- source metadata (legacy hash audit) ----------
    sha = source_sha256(BASE / SOURCE_REL)
    metadata = {
        "doc_id": DOC_ID,
        "source_file": SOURCE_REL,
        "original_path": "02-sources/MinerU_markdown_202611111106931_c415b5a9.md",
        "source_sha256": sha,
        "fingerprint_mode": "text_crlf_to_lf_v1",
        "language": "zh",
        "registered_at": TODAY,
        "asset_note": "Text-only scope; 19 image links unresolved because 02-sources/images/ is missing.",
    }
    (PACKAGE / "source-metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (BASE / "02-sources" / DOC_ID / "intake-metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # ---------- manifest ----------
    assets = [{"path": SOURCE_REL, "sha256": sha, "role": "primary_text", "language": "zh"}]
    fingerprint = aggregate_input_fingerprint(assets)

    def digest(path: Path) -> str:
        return "sha256:" + hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()

    output_hashes = {name: digest(PACKAGE / name) for name in
                     ("source-map.jsonl", "semantic-units.jsonl", "candidate-ledger.jsonl", "summary.md")}
    manifest = {
        "processing_profile": "compact-v4",
        "doc_id": DOC_ID,
        "fingerprint_mode": "text_crlf_to_lf_v1",
        "source_assets": assets,
        "input_fingerprint": fingerprint,
        "processing_scope": {"mode": "full_asset", "assets": [SOURCE_REL]},
        "coverage": {
            "source_blocks_total": len(source_map),
            "source_blocks_reviewed": reviewed,
            "unread_blocks": unread,
            "blocks_without_candidate_review": without_review,
            "scope_assets_total": 1,
            "scope_assets_reviewed": 1,
            "scope_lines_total": 640,
            "scope_lines_reviewed": 640,
        },
        "candidate_counts": candidate_counts,
        "status": "completed",
        "semantic_acceptance": {
            "reread_status": "accepted_with_findings",
            "reviewer_kind": "agent",
            "reviewer_id": "claude-code",
            "reviewed_at": NOW,
            "source_version": fingerprint,
            "omission_count": 19,
            "acceptance_boundary": ACCEPTANCE_BOUNDARY,
        },
        "output_hashes": output_hashes,
    }
    (PACKAGE / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"package": PACKAGE.as_posix(), "blocks": len(source_map), "units": len(UNITS),
                      "claims": len(CLAIMS), "relations": len(RELATIONS), "fingerprint": fingerprint}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    build()
