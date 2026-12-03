# -*- coding: utf-8 -*-
"""列出某来源 doc_id 下尚未被 claim 覆盖的知识元，供 claim 补写使用。"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "04-knowledge" / "units"
CLAIMS = BASE / "04-knowledge" / "quality" / "claim-registry.yml"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("doc_id", nargs="?")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--out-dir")
    args = parser.parse_args()

    claims = yaml.safe_load(CLAIMS.read_text(encoding="utf-8")) or []
    covered = set()
    for claim in claims:
        covered.update(claim.get("supported_by") or [])

    rows_by_doc = {}
    for path in sorted(UNITS.glob("*/*.md")):
        text = path.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        if len(parts) < 3:
            continue
        fm = yaml.safe_load(parts[1])
        if not isinstance(fm, dict):
            continue
        doc = str(fm.get("doc_id"))
        if fm.get("status") == "superseded":
            continue
        if not args.all and doc != args.doc_id:
            continue
        if path.relative_to(BASE).as_posix() in covered:
            continue
        desc = ""
        body = parts[2]
        marker = "## 描述"
        if marker in body:
            desc = body.split(marker, 1)[1].split("##", 1)[0].strip().replace("\n", " ")[:160]
        first = (fm.get("sources") or [{}])[0]
        span = ""
        location = str(first.get("location") or "")
        if "source " in location:
            span = location.split("source ", 1)[1]
        rows_by_doc.setdefault(doc, []).append({
            "slug": path.stem,
            "type": fm.get("type"),
            "title": fm.get("title"),
            "name_en": fm.get("name_en"),
            "lines": span,
            "desc": desc,
        })
    if args.all:
        out = Path(args.out_dir) if args.out_dir else BASE / "06-runtime" / "automation" / "2026-12-02-claim-coverage" / "lists"
        out.mkdir(parents=True, exist_ok=True)
        for doc, rows in rows_by_doc.items():
            num = doc.split("-ch")[-1] if "-ch" in doc else doc
            name = f"wgd-ch{num}" if doc.startswith("wang-shouzhi") else f"margolin-ch{num}"
            payload = json.dumps(rows, ensure_ascii=False, indent=1) + "\n"
            (out / f"{name}.json").write_text(payload, encoding="utf-8")
        print(f"docs={len(rows_by_doc)} out={out}")
        return
    rows = rows_by_doc.get(args.doc_id, [])
    if args.limit:
        rows = rows[: args.limit]
    print(json.dumps(rows, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
