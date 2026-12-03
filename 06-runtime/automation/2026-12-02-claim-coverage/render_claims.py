# -*- coding: utf-8 -*-
"""把 claims_extra_chNN.py 的补充 claim 合并进 claim-registry。

只写 claim，不建 KU；supported_by 必须是已存在的知识元 slug。
"""

from __future__ import annotations

import importlib
import json
import re
import sys
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[3]
WP = Path(__file__).resolve().parent
sys.path.insert(0, str(WP))
TODAY = "2026-12-03"
SCOPE = {"factual_claim": "basic_fact", "interpretive_claim": "interpretive_claim",
         "synthetic_claim": "synthetic_claim", "evaluative_claim": "evaluative_claim",
         "contested_claim": "contested_claim", "historiographic_claim": "historiographic_claim"}


def path_of(slug: str) -> str | None:
    hits = list((BASE / "04-knowledge" / "units").glob(f"*/{slug}.md"))
    return hits[0].relative_to(BASE).as_posix() if hits else None


def main(key: str) -> None:
    data = importlib.import_module(f"claims_extra_{key}")
    ch = data.CHAPTER
    registry = BASE / "04-knowledge" / "quality" / "claim-registry.yml"
    text = registry.read_text(encoding="utf-8")
    existing = yaml.safe_load(text) or []
    ids = {row.get("claim_id") for row in existing}
    new_rows = []
    for c in data.CLAIMS:
        cid = f"claim-{ch['tag']}-{c['slug']}"
        if cid in ids:
            continue
        paths = [path_of(s) for s in c["supported_by"]]
        if not all(paths):
            missing = [s for s, p in zip(c["supported_by"], paths) if not p]
            raise SystemExit(f"{cid}: 缺失 KU {missing}")
        new_rows.append({
            "claim_id": cid,
            "statement_zh": c["statement"],
            "statement_en": c["statement_en"],
            "claim_type": c["type"],
            "claim_scope": SCOPE[c["type"]],
            "source": {
                "doc_id": ch["doc_id"], "source_file": ch["source_file"],
                "source_span": c["span"], "citation": ch["citation"],
            },
            "supported_by": paths,
            "supports": [],
            "confidence": "medium",
            "consensus": "tentative",
            "evidence_status": "source_backed",
            "created": TODAY,
            "updated": TODAY,
            "discussion_notes": f"补充 claim（{TODAY} 覆盖补写）；逐条对应来源行号，未逐条做外部核验。",
        })
    if not new_rows:
        print(json.dumps({"chapter": key, "added": 0}, ensure_ascii=False))
        return
    total = len(existing) + len(new_rows)
    text = re.sub(r"^# total: \d+$", f"# total: {total}", text, count=1, flags=re.MULTILINE)
    append = yaml.safe_dump(new_rows, allow_unicode=True, sort_keys=False, width=200)
    if not text.endswith("\n"):
        text += "\n"
    registry.write_text(text + append, encoding="utf-8", newline="\n")
    print(json.dumps({"chapter": key, "added": len(new_rows), "total": total}, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1])
