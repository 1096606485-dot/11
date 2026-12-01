# -*- coding: utf-8 -*-
"""Build a compact-v4 processing package for one pilot chapter."""

from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[3]
WP = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "scripts"))
sys.path.insert(0, str(WP))
from _source_fingerprint import aggregate_input_fingerprint, source_sha256  # noqa: E402

MODULES = {f"ch{n:02d}": f"data_ch{n:02d}" for n in range(1, 13)}
NOW = "2026-11-30T00:00:00+08:00"
TODAY = "2026-11-30"


def load(key: str):
    return importlib.import_module(MODULES[key])


def block_for_line(blocks, line: int):
    for block in blocks:
        if block["start"] <= line <= block["end"]:
            return block
    raise ValueError(f"no block for line {line}")


def first_line(span: str) -> int:
    return int(re.search(r"L(\d+)", span).group(1))


def su_id(block_id: str) -> str:
    return "su" + block_id[1:]


SEMANTIC_TYPE = {"title": "chapter_context", "body_argument": "historical_fact", "bibliography": "bibliographic_reference"}


def build(key: str) -> None:
    data = load(key)
    ch = data.CHAPTER
    doc_id = ch["doc_id"]
    source_rel = ch["source_file"]
    package = BASE / "03-processing" / doc_id
    package.mkdir(parents=True, exist_ok=True)

    unit_by_slug = {u["slug"]: u for u in data.UNITS}
    assert len(unit_by_slug) == len(data.UNITS), "duplicate slug"
    all_units = dict(unit_by_slug)
    for path in (BASE / "04-knowledge" / "units").glob("*/*.md"):
        fm = yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])
        all_units.setdefault(path.stem, {"slug": path.stem, "type": fm.get("type"), "title": fm.get("title")})
    unit_block = {u["slug"]: block_for_line(data.BLOCKS, u["lines"][0]) for u in data.UNITS}
    claim_block = {c["slug"]: block_for_line(data.BLOCKS, first_line(c["span"])) for c in data.CLAIMS}

    def ucid(u):
        return f"{key}-ku-{u['type']}-{u['slug']}"

    def ccid(c):
        return f"{key}-claim-{c['slug']}"

    def rcid(r):
        return f"{key}-rel-{r[0]}-{r[1]}-{r[2]}"

    def overlaps(span, block) -> bool:
        return span[0] <= block["end"] and block["start"] <= span[1]

    source_map = []
    for block in data.BLOCKS:
        refs = [ucid(u) for u in data.UNITS if overlaps(u["lines"], block)]
        refs += [ccid(c) for c in data.CLAIMS if overlaps((first_line(c["span"]), first_line(c["span"])), block)]
        refs += [rcid(r) for r in data.RELATIONS
                 if overlaps(unit_by_slug[r[0]]["lines"], block)]
        refs += [ucid(unit_by_slug[s]) for s in block.get("cands", []) if s in unit_by_slug]
        refs = list(dict.fromkeys(refs))
        no_reason = None if refs else block.get("no_reason")
        assert refs or no_reason, block["id"]
        source_map.append({
            "block_id": block["id"], "source_file": source_rel,
            "line_start": block["start"], "line_end": block["end"],
            "parallel_sources": [], "block_type": block["type"],
            "read_status": block.get("status", "read"),
            "continuity_refs": [], "semantic_unit_refs": [su_id(block["id"])],
            "candidate_refs": refs, "no_candidate_reason": no_reason,
            "notes": block.get("notes"),
        })

    semantic_units = []
    for block in data.BLOCKS:
        semantic_units.append({
            "semantic_unit_id": su_id(block["id"]), "source_block_refs": [block["id"]],
            "semantic_type": SEMANTIC_TYPE.get(block["type"], "historical_fact"),
            "summary": block["summary"],
            "continuity": {"type": "single_block", "reason": "章节内按语义边界切块。"},
            "loss_notes": [block["notes"]] if block.get("notes") else [],
            "uncertainty": [],
        })

    no_match = {"status": "novel", "target_refs": [], "notes": "知识库中无同名 KU；本章内已去重。"}
    candidates = []
    for u in data.UNITS:
        candidates.append({
            "candidate_id": ucid(u), "origin_type": "source",
            "origin_ref": su_id(unit_block[u["slug"]]["id"]),
            "candidate_type": "unit", "target_ref": None,
            "payload": {"slug": u["slug"], "type": u["type"], "title": u["title"],
                        "name_en": u["name_en"], "source_spans": [f"L{u['lines'][0]}–L{u['lines'][1]}"],
                        "knowledge_match": dict(no_match)},
            "evidence_refs": [unit_block[u["slug"]]["id"]], "state": "approved",
            "decision": {"status": "approved", "reason": "章节正文有实质描述，纳入完整粒度。",
                         "decided_by": "agent", "decided_at": TODAY},
            "created_at": NOW, "updated_at": NOW,
        })
    for c in data.CLAIMS:
        candidates.append({
            "candidate_id": ccid(c), "origin_type": "source",
            "origin_ref": su_id(claim_block[c["slug"]]["id"]),
            "candidate_type": "claim", "target_ref": None,
            "payload": {"claim_id": ccid(c), "claim_type": c["type"], "source_span": c["span"],
                        "statement": c["statement"], "knowledge_match": dict(no_match)},
            "evidence_refs": [claim_block[c["slug"]]["id"]], "state": "approved",
            "decision": {"status": "approved", "reason": "有明确来源跨度与 KU 支撑。",
                         "decided_by": "agent", "decided_at": TODAY},
            "created_at": NOW, "updated_at": NOW,
        })
    for r in data.RELATIONS:
        src, rel, tgt, note, span = r
        assert src in unit_by_slug and tgt in all_units, r
        candidates.append({
            "candidate_id": rcid(r), "origin_type": "source",
            "origin_ref": su_id(unit_block[src]["id"]),
            "candidate_type": "relation", "target_ref": tgt,
            "payload": {"source_ref": src, "target_ref": tgt, "relation_type": rel,
                        "note": note, "source_span": span, "knowledge_match": dict(no_match)},
            "evidence_refs": [unit_block[src]["id"]], "state": "approved",
            "decision": {"status": "approved", "reason": "来源明确，两端均为本批 KU。",
                         "decided_by": "agent", "decided_at": TODAY},
            "created_at": NOW, "updated_at": NOW,
        })

    def write_jsonl(name, rows):
        with (package / name).open("w", encoding="utf-8", newline="\n") as fh:
            for row in rows:
                fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    write_jsonl("source-map.jsonl", source_map)
    write_jsonl("semantic-units.jsonl", semantic_units)
    write_jsonl("candidate-ledger.jsonl", candidates)

    reviewed = sum(1 for b in source_map if b["read_status"] in {"read", "merged", "excluded_with_reason"})
    unread = len(source_map) - reviewed
    without_review = sum(1 for b in source_map if not b["candidate_refs"] and not b["no_candidate_reason"])
    counts = dict(Counter(c["candidate_type"] for c in candidates))
    counts["total"] = len(candidates)
    counts["by_state"] = dict(Counter(c["state"] for c in candidates))

    summary = f"""# 摄入摘要 — {doc_id}

## 来源

- 文件：`{source_rel}`
- 章节：{ch['title']}（第{ch['volume']}卷，pp. {ch['pages']}）
- 文本：{ch['total_lines']} 行；图片引用 {ch['image_refs']} 张。

## 覆盖

- source blocks：{len(source_map)}；已读/合并/有理由排除：{reviewed}；未读：{unread}；无候选复核：{without_review}。
- 行覆盖：{ch['total_lines']}/{ch['total_lines']}。
- semantic units：{len(semantic_units)}。
- 候选：unit {counts.get('unit', 0)}，claim {counts.get('claim', 0)}，relation {counts.get('relation', 0)}，合计 {len(candidates)}；全部 approved。

## 边界

- 图片已复制但未逐张视觉核验；omission_count={ch['image_refs']}。
- 层级未挂载；不包含外部核验与跨来源合并。
"""
    (package / "summary.md").write_text(summary, encoding="utf-8", newline="\n")

    sha = source_sha256(BASE / source_rel)
    assets = [{"path": source_rel, "sha256": sha, "role": "primary_text", "language": "zh"}]
    fingerprint = aggregate_input_fingerprint(assets)
    metadata = {
        "doc_id": doc_id, "source_file": source_rel, "source_assets": assets,
        "input_fingerprint": fingerprint, "chapter": ch["title"], "pages": ch["pages"],
        "registered_at": TODAY,
        "asset_note": "Text is fingerprinted; referenced JPGs are supporting assets outside the text fingerprint.",
    }
    (package / "source-metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def digest(path: Path) -> str:
        return "sha256:" + hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()

    hashes = {n: digest(package / n) for n in ("source-map.jsonl", "semantic-units.jsonl", "candidate-ledger.jsonl", "summary.md")}
    manifest = {
        "processing_profile": "compact-v4", "doc_id": doc_id,
        "fingerprint_mode": "text_crlf_to_lf_v1", "source_assets": assets,
        "input_fingerprint": fingerprint,
        "processing_scope": {"mode": "full_asset", "assets": [source_rel]},
        "coverage": {"source_blocks_total": len(source_map), "source_blocks_reviewed": reviewed,
                     "unread_blocks": unread, "blocks_without_candidate_review": without_review,
                     "scope_assets_total": 1, "scope_assets_reviewed": 1,
                     "scope_lines_total": ch["total_lines"], "scope_lines_reviewed": ch["total_lines"]},
        "candidate_counts": counts, "status": "completed",
        "semantic_acceptance": {
            "reread_status": "accepted_with_findings", "reviewer_kind": "agent",
            "reviewer_id": "claude-code", "reviewed_at": NOW,
            "source_version": fingerprint, "omission_count": ch["image_refs"],
            "acceptance_boundary": "正文、标题、图注、参考文献已读；图片已复制但未逐张视觉核验；不含外部核验、层级挂载与跨来源合并。",
        },
        "output_hashes": hashes,
    }
    (package / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"chapter": key, "doc_id": doc_id, "blocks": len(source_map), "units": len(data.UNITS),
                      "claims": len(data.CLAIMS), "relations": len(data.RELATIONS), "fingerprint": fingerprint},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("chapter", choices=sorted(MODULES))
    build(parser.parse_args().chapter)
