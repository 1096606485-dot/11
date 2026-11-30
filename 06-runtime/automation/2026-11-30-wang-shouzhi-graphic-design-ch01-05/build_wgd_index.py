# -*- coding: utf-8 -*-
"""王受之《世界平面设计史》分章索引。

按 `wgd-chNN` 标签聚合，输出到 05-outputs/index/wgd/。不触碰马格林
《世界设计史》的 05-outputs/index/chapter-index.md。
"""

from __future__ import annotations

import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from chapters import CHAPTERS  # noqa: E402

UNITS = BASE / "04-knowledge" / "units"
OUT_DIR = BASE / "05-outputs" / "index" / "wgd"
TYPE_ORDER = ("person", "institution", "place", "work", "publication", "term", "procedure", "event")
TYPE_ZH = {"person": "人物", "institution": "机构", "place": "地点", "work": "作品",
           "publication": "出版物", "term": "术语", "procedure": "程序", "event": "事件"}


def load() -> dict[str, list[dict]]:
    groups: dict[str, list[dict]] = defaultdict(list)
    tags = {spec["tag"]: key for key, spec in CHAPTERS.items()}
    for path in sorted(UNITS.glob("*/*.md")):
        text = path.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        if len(parts) < 3:
            continue
        fm = yaml.safe_load(parts[1])
        if not isinstance(fm, dict):
            continue
        for tag in fm.get("tags") or []:
            if tag in tags:
                groups[tag].append({
                    "path": path.relative_to(BASE).as_posix(),
                    "title": fm.get("title") or path.stem,
                    "type": fm.get("type") or path.parent.name,
                    "doc_id": fm.get("doc_id") or "",
                })
                break
    return groups


def render() -> None:
    groups = load()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "chapters").mkdir(exist_ok=True)
    lines = [
        "# 世界平面设计史 · 章节索引",
        "",
        "> 由 `06-runtime/automation/2026-11-30-wang-shouzhi-graphic-design-ch01-05/build_wgd_index.py` 生成。",
        "> 仅按 `wgd-chNN` 标签聚合，不表示 domain/dimension/theme/topic 层级归属；hierarchy: deferred.",
        "",
        "| 章节 | 标签 | doc-id | KUs | 分章页 |",
        "|---|---|---|---:|---|",
    ]
    for key in sorted(CHAPTERS):
        spec = CHAPTERS[key]
        units = groups.get(spec["tag"], [])
        lines.append(
            f"| {spec['title']} | `{spec['tag']}` | `{spec['doc_id']}` | {len(units)} | "
            f"[{key}](chapters/{key}.md) |")
    lines += [f"| **合计** | | | **{sum(len(v) for v in groups.values())}** | |", ""]

    for key in sorted(CHAPTERS):
        spec = CHAPTERS[key]
        units = groups.get(spec["tag"], [])
        page = [f"# {spec['title']}", "", f"- 标签：`{spec['tag']}`", f"- doc-id：`{spec['doc_id']}`",
                f"- 知识元：{len(units)}", ""]
        counts = Counter(u["type"] for u in units)
        for type_name in TYPE_ORDER:
            items = sorted((u for u in units if u["type"] == type_name), key=lambda u: u["title"])
            if not items:
                continue
            page += [f"## {TYPE_ZH.get(type_name, type_name)}（{counts[type_name]}）", ""]
            for item in items:
                page.append(f"- [{item['title']}](../../../{item['path']})")
            page.append("")
        (OUT_DIR / "chapters" / f"{key}.md").write_text("\n".join(page), encoding="utf-8", newline="\n")

    (OUT_DIR / "chapter-index.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"chapters={len(CHAPTERS)} units={sum(len(v) for v in groups.values())}")


if __name__ == "__main__":
    render()
