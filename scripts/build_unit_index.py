# -*- coding: utf-8 -*-
"""生成知识元总索引（按类型分页 + CSV）。

输出：
  05-outputs/index/unit-index.md
  05-outputs/index/units/<type>.md
  05-outputs/index/unit-index.csv

只读现有卡片，不改知识元。
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "04-knowledge" / "units"
OUT = BASE / "05-outputs" / "index"
TYPE_ORDER = ("person", "institution", "place", "work", "publication", "term", "procedure", "event")
TYPE_ZH = {"person": "人物", "institution": "机构", "place": "地点", "work": "作品",
           "publication": "出版物", "term": "术语", "procedure": "程序", "event": "事件"}


def load() -> list[dict]:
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
            "title": str(fm.get("title") or path.stem),
            "name_en": str(fm.get("name_en") or ""),
            "type": fm.get("type") or path.parent.name,
            "doc_id": str(fm.get("doc_id") or ""),
            "relations": len(fm.get("relations") or []),
        })
    return items


def source_label(doc_id: str) -> str:
    if doc_id.startswith("wang-shouzhi"):
        return "王受之《世界平面设计史》"
    if "margolin" in doc_id:
        return "马格林《世界设计史》"
    return doc_id or "未载来源"


def main() -> None:
    units = load()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "units").mkdir(exist_ok=True)

    by_type: dict[str, list[dict]] = defaultdict(list)
    for unit in units:
        by_type[unit["type"]].append(unit)
    for items in by_type.values():
        items.sort(key=lambda u: (u["title"], u["slug"]))

    # CSV
    with (OUT / "unit-index.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["slug", "title", "name_en", "type", "doc_id", "relations", "path"])
        for unit in sorted(units, key=lambda u: (u["type"], u["title"])):
            writer.writerow([unit["slug"], unit["title"], unit["name_en"], unit["type"],
                             unit["doc_id"], unit["relations"], unit["path"]])

    # 分类型页
    for type_name in TYPE_ORDER:
        items = by_type.get(type_name, [])
        lines = [f"# {TYPE_ZH.get(type_name, type_name)}（{len(items)}）", "",
                 f"> 类型 `{type_name}`；按标题排序。", ""]
        for unit in items:
            rel = "../../../" + unit["path"]
            extra = f" · {unit['name_en']}" if unit["name_en"] else ""
            src = "王受之" if unit["doc_id"].startswith("wang-shouzhi") else "马格林"
            lines.append(f"- [{unit['title']}]({rel}){extra} — {src} · {unit['relations']} 关系")
        (OUT / "units" / f"{type_name}.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    # 总览
    total_rel = sum(u["relations"] for u in units)
    lines = [
        "# 知识元总索引",
        "",
        "> 由 `scripts/build_unit_index.py` 生成；只读统计，不修改知识元。",
        f"> 合计 **{len(units)}** 个知识元，显式出边 {total_rel} 条。",
        "",
        "## 按类型",
        "",
        "| 类型 | 数量 | 索引页 |",
        "|---|---:|---|",
    ]
    for type_name in TYPE_ORDER:
        count = len(by_type.get(type_name, []))
        lines.append(f"| {TYPE_ZH.get(type_name, type_name)} `{type_name}` | {count} | [查看](units/{type_name}.md) |")
    lines += ["", "## 按来源", "", "| 来源 | 知识元 |", "|---|---:|"]
    source_counts = Counter(source_label(u["doc_id"]) for u in units)
    for label, count in source_counts.most_common():
        lines.append(f"| {label} | {count} |")
    lines += ["", "## 按来源 doc-id", "", "| doc-id | 知识元 |", "|---|---:|"]
    chapter_counts: Counter = Counter()
    for unit in units:
        tag = next((t for t in (unit["doc_id"][-5:] if unit["doc_id"] else "",) if t), "")
        chapter_counts[unit["doc_id"]] += 1
    for doc_id, count in sorted(chapter_counts.items()):
        lines.append(f"| `{doc_id}` | {count} |")
    lines += ["", "## 其他格式", "",
              "- [CSV（可用 Excel 打开）](unit-index.csv)",
              "- [马格林分章索引](chapter-index.md)",
              "- [王受之分章索引](wgd/chapter-index.md)", ""]
    (OUT / "unit-index.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"units={len(units)} types={len(by_type)} csv=unit-index.csv")


if __name__ == "__main__":
    main()
