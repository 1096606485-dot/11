#!/usr/bin/env python3
"""Build a deterministic chapter navigation index from KU frontmatter.

Chapter grouping uses explicit ``vol1-chNN``/``vol2-chNN`` tags, or falls back
to the ``doc_id`` suffix ``-chNN``. This is browsing navigation only: it does
not create structure nodes or fake hierarchy assignments.
"""

from __future__ import annotations

import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "04-knowledge" / "units"
OUT = BASE / "05-outputs" / "index" / "chapter-index.md"
CHAPTER_DIR = BASE / "05-outputs" / "index" / "chapters"
TYPE_ORDER = ("person", "institution", "place", "work", "publication", "term", "procedure", "event")
TYPE_ZH = {"person": "人物", "institution": "机构", "place": "地点", "work": "作品",
           "publication": "出版物", "term": "术语", "procedure": "程序", "event": "事件"}
CHAPTER_TITLES = {1: "史前时代", 6: "欧洲文艺复兴与奥斯曼帝国", 7: "文化的交汇", 20: "苏联"}


def chapter_key(fm: dict) -> str | None:
    for tag in fm.get("tags") or []:
        match = re.fullmatch(r"(vol[12])-ch(\d+)", str(tag))
        if match:
            return f"{match.group(1)}-ch{match.group(2)}"
    doc_id = str(fm.get("doc_id") or "")
    # Only the year-prefixed Margolin doc-ids use the doc-id fallback. Other
    # collections (e.g. 王受之《世界平面设计史》 wgd-chNN tags) must not be
    # folded into vol1/vol2 chapter groups.
    if not re.match(r"^\d{4}-", doc_id):
        return None
    match = re.search(r"-ch(\d+)$", doc_id)
    if match:
        number = int(match.group(1))
        return f"vol{1 if number <= 19 else 2}-ch{number:02d}"
    return None


def load_units() -> dict[str, list[dict]]:
    groups: dict[str, list[dict]] = defaultdict(list)
    for path in sorted(UNITS.glob("*/*.md")):
        text = path.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        fm = yaml.safe_load(parts[1]) if len(parts) >= 3 else {}
        if not isinstance(fm, dict):
            continue
        key = chapter_key(fm)
        if not key:
            continue
        groups[key].append({
            "path": path.relative_to(BASE).as_posix(),
            "title": fm.get("title") or path.stem,
            "name_en": fm.get("name_en") or "",
            "type": fm.get("type") or path.parent.name,
            "doc_id": fm.get("doc_id") or "",
        })
    return groups


def chapter_number(key: str) -> int:
    return int(key.rsplit("ch", 1)[1])


def render() -> None:
    groups = load_units()
    keys = sorted(groups, key=chapter_number)
    CHAPTER_DIR.mkdir(parents=True, exist_ok=True)
    OUT.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# 章节索引（Chapter Index）",
        "",
        "> 由 `python scripts/build_chapter_index.py` 生成。仅按章节标签 / doc_id 聚合，"
        "不表示 domain/dimension/theme/topic 层级归属。",
        "> hierarchy: deferred.",
        "",
        "## 总览",
        "",
        "| 章节 | 标签 | doc-id | KUs | 分章页 |",
        "|---|---|---|---:|---|",
    ]
    for key in keys:
        units = groups[key]
        number = chapter_number(key)
        title = CHAPTER_TITLES.get(number, key)
        doc_ids = sorted({u["doc_id"] for u in units if u["doc_id"]})
        lines.append(
            f"| 第{number}章 {title} | `{key}` | `{', '.join(doc_ids) or '来源未载'}` | "
            f"{len(units)} | [ch{number:02d}](chapters/ch{number:02d}.md) |"
        )
    lines += ["| **合计** | | | **%d** | |" % sum(len(v) for v in groups.values()), ""]

    for key in keys:
        units = groups[key]
        number = chapter_number(key)
        title = CHAPTER_TITLES.get(number, key)
        page = [
            f"# 第{number}章 {title}",
            "",
            f"- 标签：`{key}`",
            f"- doc-id：`{', '.join(sorted({u['doc_id'] for u in units if u['doc_id']})) or '来源未载'}`",
            f"- 知识元：{len(units)}",
            "",
        ]
        counts = Counter(u["type"] for u in units)
        for type_name in TYPE_ORDER:
            items = sorted((u for u in units if u["type"] == type_name), key=lambda u: u["title"])
            if not items:
                continue
            page += [f"## {TYPE_ZH.get(type_name, type_name)}（{counts[type_name]}）", ""]
            for item in items:
                rel = "../../../" + item["path"]
                page.append(f"- [{item['title']}]({rel})")
            page.append("")
        (CHAPTER_DIR / f"ch{number:02d}.md").write_text("\n".join(page), encoding="utf-8", newline="\n")

    OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"wrote={OUT} chapters={len(keys)} units={sum(len(v) for v in groups.values())}")


if __name__ == "__main__":
    render()
