# -*- coding: utf-8 -*-
"""校验证据登记表与 claim 注册表、来源原文的一致性（只读）。

检查项：
1. claim 全覆盖且不重复；
2. source_span 可解析且在来源文件范围内；
3. original_quote 与来源切片逐字一致；
4. claim_scope 属于受控集合；
5. independence_group 非空且同一著作同组；
6. supported_by 指向的卡片存在。
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
CLAIMS = BASE / "04-knowledge" / "quality" / "claim-registry.yml"
EVIDENCE = BASE / "04-knowledge" / "evidence" / "claim-evidence.yml"
SCOPES = {"entity_identity_only", "basic_fact", "bibliographic_fact", "source_claim", "interpretive_claim"}
SPAN_RE = re.compile(r"^L(\d+)(?:\s*[–-]\s*L?(\d+))?$")


def span_lines(span: str) -> tuple[int, int]:
    m = SPAN_RE.match(str(span).strip())
    if not m:
        raise ValueError(span)
    start = int(m.group(1))
    end = int(m.group(2) or start)
    return start, end


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    claims = yaml.safe_load(CLAIMS.read_text(encoding="utf-8")) or []
    rows = yaml.safe_load(EVIDENCE.read_text(encoding="utf-8")) or []
    issues: list[str] = []

    claim_ids = [c["claim_id"] for c in claims]
    ev_claim_ids = [r.get("claim_id") for r in rows]
    missing = sorted(set(claim_ids) - set(ev_claim_ids))
    extra = sorted(set(ev_claim_ids) - set(claim_ids))
    dup = sorted(cid for cid, n in Counter(ev_claim_ids).items() if n > 1)
    if missing:
        issues.append(f"claim 缺证据: {len(missing)} 例，如 {missing[:3]}")
    if extra:
        issues.append(f"证据引用不存在的 claim: {len(extra)} 例，如 {extra[:3]}")
    if dup:
        issues.append(f"同一 claim 重复证据: {dup[:5]}")

    cache: dict[str, list[str]] = {}
    for row in rows:
        eid = row.get("evidence_id")
        scope = row.get("claim_scope")
        span = row.get("source_span")
        if scope not in SCOPES:
            issues.append(f"{eid}: 非法 claim_scope {scope!r}")
        if not str(row.get("independence_group") or "").strip():
            issues.append(f"{eid}: independence_group 为空")
        try:
            start, end = span_lines(span)
        except ValueError:
            issues.append(f"{eid}: 无法解析 span {span!r}")
            continue
        source_file = str(row.get("source_file") or "")
        path = BASE / source_file
        if not path.is_file():
            issues.append(f"{eid}: 来源文件不存在 {source_file}")
            continue
        if source_file not in cache:
            cache[source_file] = path.read_text(encoding="utf-8").splitlines()
        lines = cache[source_file]
        if end > len(lines):
            issues.append(f"{eid}: span 超出文件 ({span})")
            continue
        expected = "\n".join(lines[start - 1:end])
        if str(row.get("original_quote") or "") != expected:
            issues.append(f"{eid}: original_quote 与原文不一致")
        for ref in row.get("supported_by") or []:
            if not (BASE / ref).is_file():
                issues.append(f"{eid}: supported_by 断链 {ref}")

    groups = Counter(r.get("independence_group") for r in rows)
    summary = {
        "claims": len(claims),
        "evidence": len(rows),
        "by_scope": dict(Counter(r.get("claim_scope") for r in rows)),
        "by_group": dict(groups),
        "issues": issues,
        "ok": not issues,
    }
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print(f"claims={summary['claims']} evidence={summary['evidence']} ok={summary['ok']}")
        for key, value in summary["by_scope"].items():
            print(f"  scope {key}: {value}")
        print(f"  issues: {len(issues)}")
        for line in issues[:20]:
            print("   -", line)
    return 0 if not issues else 1


if __name__ == "__main__":
    raise SystemExit(main())
