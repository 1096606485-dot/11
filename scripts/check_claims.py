# -*- coding: utf-8 -*-
"""校验 claims_extra_chNN.py：claim 结构、span、supported_by 是否存在。"""

from __future__ import annotations

import importlib
import re
import sys
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
WP = BASE / "06-runtime" / "automation" / "2026-12-02-claim-coverage"
sys.path.insert(0, str(WP))
SPAN_RE = re.compile(r"^L\d+(?:\s*[–-]\s*L?\d+)?$")
TYPES = {"factual_claim", "interpretive_claim", "synthetic_claim",
         "evaluative_claim", "contested_claim", "historiographic_claim"}


def main(key: str) -> int:
    data = importlib.import_module(f"claims_extra_{key}")
    ch = data.CHAPTER
    source = BASE / ch["source_file"]
    total = len(source.read_text(encoding="utf-8").splitlines())
    slugs = {p.stem: p for p in (BASE / "04-knowledge" / "units").glob("*/*.md")}
    errors = []
    seen = set()
    for c in data.CLAIMS:
        slug = c.get("slug")
        if slug in seen:
            errors.append(f"claim slug 重复 {slug}")
        seen.add(slug)
        if c.get("type") not in TYPES:
            errors.append(f"{slug}: 非法 type")
        span = str(c.get("span") or "")
        m = SPAN_RE.match(span)
        if not m:
            errors.append(f"{slug}: 非法 span {span!r}")
        else:
            nums = [int(x) for x in re.findall(r"\d+", span)]
            if max(nums) > total:
                errors.append(f"{slug}: span 超出 {total} 行")
        for field in ("statement", "statement_en"):
            if not str(c.get(field) or "").strip():
                errors.append(f"{slug}: {field} 为空")
        sup = c.get("supported_by") or []
        if not sup:
            errors.append(f"{slug}: supported_by 为空")
        for s in sup:
            if s not in slugs:
                errors.append(f"{slug}: 不存在的 KU {s}")
            elif slugs[s].parent.name == "units":
                errors.append(f"{slug}: KU 路径异常 {s}")
    summary = {"chapter": key, "claims": len(data.CLAIMS),
               "covered_units": len({s for c in data.CLAIMS for s in c.get("supported_by") or []}),
               "errors": errors}
    import json
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
