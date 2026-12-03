# -*- coding: utf-8 -*-
"""生成知识库质量诊断报告（只读统计，不做语义判断）。

输出：
  05-outputs/reports/quality-report.md
  05-outputs/reports/quality-report.json
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "04-knowledge" / "units"
CLAIMS = BASE / "04-knowledge" / "quality" / "claim-registry.yml"
EVIDENCE = BASE / "04-knowledge" / "evidence" / "claim-evidence.yml"
REL_INDEX = BASE / "04-knowledge" / "quality" / "relation-index.yml"
OUT_DIR = BASE / "05-outputs" / "reports"
TYPE_ZH = {"person": "人物", "institution": "机构", "place": "地点", "work": "作品",
           "publication": "出版物", "term": "术语", "procedure": "程序", "event": "事件"}


def load_units() -> list[dict]:
    items = []
    for path in sorted(UNITS.glob("*/*.md")):
        text = path.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        if len(parts) < 3:
            continue
        fm = yaml.safe_load(parts[1])
        if not isinstance(fm, dict):
            continue
        if fm.get("status") == "superseded":
            continue
        items.append({
            "path": path.relative_to(BASE).as_posix(),
            "slug": path.stem,
            "type": fm.get("type") or path.parent.name,
            "title": fm.get("title") or path.stem,
            "name_en": str(fm.get("name_en") or "").strip(),
            "doc_id": str(fm.get("doc_id") or ""),
            "tags": list(fm.get("tags") or []),
            "relations": len(fm.get("relations") or []),
        })
    return items


def chapter_key(tags: list[str], doc_id: str) -> str | None:
    for tag in tags:
        if re.fullmatch(r"wgd-ch\d+", tag):
            return tag
        if re.fullmatch(r"vol[12]-ch\d+", tag):
            return tag
    return None


def main() -> None:
    units = load_units()
    claims = yaml.safe_load(CLAIMS.read_text(encoding="utf-8")) or []
    evidence = yaml.safe_load(EVIDENCE.read_text(encoding="utf-8")) or []
    relations = yaml.safe_load(REL_INDEX.read_text(encoding="utf-8")) or []

    degree = Counter()
    for rel in relations:
        if not isinstance(rel, dict):
            continue
        degree[str(rel.get("source") or "")] += 1
        degree[str(rel.get("target") or "")] += 1
    isolated = []
    for unit in units:
        rel_path = unit["path"].removeprefix("04-knowledge/units/")
        if degree.get(rel_path, 0) == 0 and unit["relations"] == 0:
            isolated.append(unit)

    name_map: dict[str, list[dict]] = defaultdict(list)
    for unit in units:
        key = unit["name_en"].casefold().strip()
        if key:
            name_map[key].append(unit)
    duplicate_names = {k: v for k, v in name_map.items() if len(v) > 1}

    chapters: dict[str, Counter] = defaultdict(Counter)
    for unit in units:
        key = chapter_key(unit["tags"], unit["doc_id"])
        if key:
            chapters[key]["total"] += 1
            chapters[key][unit["type"]] += 1

    wgd = [u for u in units if "wang-shouzhi" in u["doc_id"]]
    margolin = [u for u in units if "margolin" in u["doc_id"]]
    tentative = sum(1 for c in claims if c.get("consensus") == "tentative")
    no_evidence = len(claims) - len(evidence)

    report = {
        "units": len(units),
        "units_by_type": dict(Counter(u["type"] for u in units)),
        "units_margolin": len(margolin),
        "units_wgd": len(wgd),
        "claims": len(claims),
        "claims_by_scope": dict(Counter(r.get("claim_scope") for r in evidence)),
        "claims_tentative": tentative,
        "claims_without_evidence": no_evidence,
        "evidence_groups": dict(Counter(r.get("independence_group") for r in evidence)),
        "relations_index_rows": len(relations),
        "isolated_units": len(isolated),
        "isolated_by_type": dict(Counter(u["type"] for u in isolated)),
        "duplicate_name_en_groups": {
            k: [u["path"] for u in v] for k, v in sorted(duplicate_names.items())
        },
        "chapters": {k: dict(v) for k, v in sorted(chapters.items())},
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "quality-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# 知识库质量报告",
        "",
        "> 由 `scripts/build_quality_report.py` 生成；仅统计，不做语义判断。",
        "",
        "## 总量",
        "",
        f"- 知识元 **{report['units']}**（马格林 {report['units_margolin']} + 王受之 {report['units_wgd']}）",
        f"- claim **{report['claims']}**；证据记录 **{len(evidence)}**；关系索引 **{report['relations_index_rows']}** 行",
        f"- 孤立知识元 **{report['isolated_units']}**",
        "",
        "## 类型分布",
        "",
        "| 类型 | 数量 |",
        "|---|---:|",
    ]
    for t, n in sorted(report["units_by_type"].items(), key=lambda kv: -kv[1]):
        lines.append(f"| {TYPE_ZH.get(t, t)} `{t}` | {n} |")

    lines += ["", "## 证据覆盖", "", "| claim_scope | 条数 |", "|---|---:|"]
    for s, n in sorted(report["claims_by_scope"].items()):
        lines.append(f"| `{s}` | {n} |")
    lines += ["", "| 独立性组 | 条数 |", "|---|---:|"]
    for g, n in sorted(report["evidence_groups"].items()):
        lines.append(f"| `{g}` | {n} |")
    lines += ["", f"- 无证据 claim：{report['claims_without_evidence']}",
              f"- `tentative` claim：{report['claims_tentative']}", ""]

    lines += ["## 孤立知识元", "", f"共 {report['isolated_units']} 个，按类型：", "",
              "| 类型 | 数量 |", "|---|---:|"]
    for t, n in sorted(report["isolated_by_type"].items(), key=lambda kv: -kv[1]):
        lines.append(f"| {TYPE_ZH.get(t, t)} | {n} |")

    lines += ["", "## 同名实体（name_en 重复）", ""]
    if duplicate_names:
        for name, items in sorted(duplicate_names.items()):
            lines.append(f"- `{name}`：")
            for item in items:
                lines.append(f"  - {item['path']}（{item['title']}）")
    else:
        lines.append("无。")

    lines += ["", "## 分章密度", "", "| 章节 | 知识元 | 人物 | 机构 | 作品 | 其他 |", "|---|---:|---:|---:|---:|---:|"]
    for key, counter in sorted(chapters.items()):
        other = sum(v for t, v in counter.items() if t not in ("total", "person", "institution", "work"))
        lines.append(f"| `{key}` | {counter['total']} | {counter['person']} | {counter['institution']} | {counter['work']} | {other} |")

    (OUT_DIR / "quality-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"units={report['units']} claims={report['claims']} evidence={len(evidence)} "
          f"isolated={report['isolated_units']} dup_names={len(duplicate_names)} chapters={len(chapters)}")


if __name__ == "__main__":
    main()
