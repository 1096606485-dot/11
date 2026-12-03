# -*- coding: utf-8 -*-
"""合并同名知识元：保留 canonical，alias 标记 superseded 并加 merged_into。

不做内容删除；alias 卡片保留可回访。默认 dry-run，需 --apply 才写入。

用法:
  python scripts/merge_units.py            # 预览
  python scripts/merge_units.py --apply    # 执行
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "04-knowledge" / "units"
CLAIMS = BASE / "04-knowledge" / "quality" / "claim-registry.yml"
TYPE_DIR = {"person": "persons", "institution": "institutions", "place": "places", "work": "works",
            "publication": "publications", "term": "terms", "procedure": "procedures", "event": "events"}

# alias -> canonical（同名重复，保留内容更全/命名更规范的一张）
MERGES = {
    "roycrafters": "roycrofters",
    "jc-leyendecker": "j-c-leyendecker",
    "e-mcknight-kauffer": "edward-mcknight-kauffer",
    "avisa-relation": "avis-relation-oder-zeitung",
    "beat-the-whites-with-the-red-wedge-1920": "beat-the-whites-1920",
    "lner": "london-and-north-eastern-railway",
    "general-motors-1908": "general-motors",
    "achille-mauzan": "achille-mauzan-argentina",
    "caras-y-caretas": "caras-y-caretas-rioplatense",
}


def unit_files() -> dict[str, Path]:
    return {p.stem: p for p in UNITS.glob("*/*.md")}


def split(text: str) -> tuple[dict, str]:
    parts = text.split("---", 2)
    fm = yaml.safe_load(parts[1])
    return fm, parts[2]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    files = unit_files()
    plan = []
    for alias, canonical in MERGES.items():
        a, c = files.get(alias), files.get(canonical)
        if not a or not c:
            print(f"skip {alias}: missing file")
            continue
        afm, abody = split(a.read_text(encoding="utf-8"))
        cfm, _ = split(c.read_text(encoding="utf-8"))
        if afm.get("type") != cfm.get("type"):
            print(f"skip {alias}: type mismatch {afm.get('type')} vs {cfm.get('type')}")
            continue
        plan.append((alias, canonical, a, c, afm))

    for alias, canonical, a, c, afm in plan:
        print(f"{alias} -> {canonical} ({afm.get('type')})")
    if not plan:
        return 0
    if not args.apply:
        print(f"\ndry-run: {len(plan)} merges pending; rerun with --apply")
        return 0

    rewritten = 0
    for alias, canonical, a, c, afm in plan:
        unit_type = afm.get("type")
        directory = TYPE_DIR[unit_type]
        old_rel = f"../{directory}/{alias}.md"
        new_rel = f"../{directory}/{canonical}.md"
        for path in UNITS.glob("*/*.md"):
            if path == a:
                continue
            text = path.read_text(encoding="utf-8")
            if old_rel in text:
                path.write_text(text.replace(old_rel, new_rel), encoding="utf-8", newline="\n")
                rewritten += 1
        text = CLAIMS.read_text(encoding="utf-8")
        old_abs = f"04-knowledge/units/{directory}/{alias}.md"
        new_abs = f"04-knowledge/units/{directory}/{canonical}.md"
        if old_abs in text:
            CLAIMS.write_text(text.replace(old_abs, new_abs), encoding="utf-8", newline="\n")

        source = (afm.get("sources") or [{}])[0]
        relation = {
            "relation_type": "merged_into",
            "target": new_rel,
            "target_type": unit_type,
            "note": f"与 {canonical} 为同一实体的重复卡片；内容保留，引用统一到 {canonical}。",
            "evidence_ref": {
                "doc_id": source.get("evidence_ref", {}).get("doc_id") or afm.get("doc_id"),
                "source_file": source.get("evidence_ref", {}).get("source_file"),
                "source_span": "—",
            },
            "confidence": "medium",
            "relation_source": "explicit",
            "review_status": "evidence_backed_relation",
        }
        raw = a.read_text(encoding="utf-8")
        fm, body = split(raw)
        if fm.get("status") == "superseded":
            continue
        fm["status"] = "superseded"
        fm.setdefault("relations", []).append(relation)
        a.write_text(
            "---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=1000) + "---\n\n" + body,
            encoding="utf-8", newline="\n")

    print(f"applied={len(plan)} files_repointed={rewritten}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
