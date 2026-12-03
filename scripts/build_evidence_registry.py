# -*- coding: utf-8 -*-
"""从 claim-registry 机械生成逐条证据记录（9 列）。

证据是派生物，不是手填物：
- original_quote 直接取 source_span 覆盖的原文行，逐字不改写；
- claim_scope 由 claim_type 机械映射；
- independence_group 按著作（work）而非章节聚合，同一本书不同章节同组。

用法:
  python scripts/build_evidence_registry.py            # 生成
  python scripts/build_evidence_registry.py --check    # 只校验现有文件是否最新
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
CLAIMS = BASE / "04-knowledge" / "quality" / "claim-registry.yml"
OUT = BASE / "04-knowledge" / "evidence" / "claim-evidence.yml"

SPAN_RE = re.compile(r"^L(\d+)(?:\s*[–-]\s*L?(\d+))?$")

# claim_scope 的语义是「这条证据能证明到哪一级」，不是 claim 自身的类型。
SCOPE = {
    "factual_claim": "basic_fact",
    "interpretive_claim": "interpretive_claim",
    "evaluative_claim": "interpretive_claim",
    "synthetic_claim": "source_claim",
    "historiographic_claim": "source_claim",
    "contested_claim": "source_claim",
}

# 同一著作共用独立性组；单章来源按书归组。
WORK_GROUP = {
    "2015-margolin": "book_world_design_history",
    "2017-margolin": "book_world_design_history",
    "wang-shouzhi": "book_world_graphic_design",
}


def work_group(doc_id: str) -> str:
    for prefix, group in WORK_GROUP.items():
        if doc_id.startswith(prefix):
            return group
    return f"book_{doc_id}"


def parse_span(span: str) -> tuple[int, int]:
    match = SPAN_RE.match(span.strip())
    if not match:
        raise ValueError(f"无法解析 span: {span!r}")
    start = int(match.group(1))
    end = int(match.group(2) or start)
    if end < start:
        raise ValueError(f"span 逆序: {span!r}")
    return start, end


def evidence_id(claim_id: str, taken: set[str]) -> str:
    slug = claim_id.removeprefix("claim-")
    slug = re.sub(r"[^a-zA-Z0-9\-]+", "-", slug).strip("-").lower() or "claim"
    base = f"evd-{slug[:80]}"
    candidate, n = base, 1
    while candidate in taken:
        n += 1
        candidate = f"{base}-{n:02d}"
    taken.add(candidate)
    return candidate


def build_rows() -> list[dict]:
    claims = yaml.safe_load(CLAIMS.read_text(encoding="utf-8")) or []
    cache: dict[str, list[str]] = {}
    taken: set[str] = set()
    rows = []
    for claim in claims:
        src = claim.get("source") or {}
        doc_id = str(src.get("doc_id") or "")
        source_file = str(src.get("source_file") or "")
        span = str(src.get("source_span") or "")
        path = BASE / source_file
        if not path.is_file():
            raise SystemExit(f"来源文件不存在: {source_file}（{claim.get('claim_id')}）")
        if source_file not in cache:
            cache[source_file] = path.read_text(encoding="utf-8").splitlines()
        lines = cache[source_file]
        start, end = parse_span(span)
        if end > len(lines):
            raise SystemExit(f"span 超出文件: {source_file} {span}")
        quote = "\n".join(lines[start - 1:end])
        rows.append({
            "evidence_id": evidence_id(str(claim["claim_id"]), taken),
            "claim_id": claim["claim_id"],
            "claim_type": claim["claim_type"],
            "supported_by": list(claim.get("supported_by") or []),
            "source_id": doc_id,
            "source_file": source_file,
            "source_span": span,
            "original_quote": quote,
            "claim_scope": SCOPE.get(claim["claim_type"], "source_claim"),
            "independence_group": work_group(doc_id),
            "accessed_date": None,
        })
    return rows


def dump(rows: list[dict]) -> str:
    header = (
        "# 逐条证据记录（9 列，派生文件，由 scripts/build_evidence_registry.py 生成）\n"
        f"# total: {len(rows)}\n"
        "# 字段: evidence_id | claim_id | claim_type | supported_by | source_id |\n"
        "#       source_file | source_span | original_quote | claim_scope |\n"
        "#       independence_group | accessed_date\n"
    )
    return header + yaml.safe_dump(rows, allow_unicode=True, sort_keys=False, width=1000)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = build_rows()
    text = dump(rows)
    if args.check:
        if not OUT.is_file():
            print(f"missing {OUT}")
            return 1
        current = OUT.read_text(encoding="utf-8")
        if current != text:
            print("evidence registry is stale; rerun without --check")
            return 1
        print(f"ok evidence={len(rows)}")
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8", newline="\n")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
    print(f"wrote {OUT.relative_to(BASE).as_posix()} entries={len(rows)} sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
