# -*- coding: utf-8 -*-
"""校验一个章节数据模块（data_chNN.py）是否满足构建与审计契约。

用法: python -I check_data.py ch01

输出 JSON：errors 必须在构建前清零；warnings 为可以接受的提示。
"""

from __future__ import annotations

import importlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[3]
WP = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "scripts"))
sys.path.insert(0, str(WP))
from _relation_schema import INVERSE_MAP, VALID_RELATION_TYPES  # noqa: E402

TYPE_DIRS = {"person": "persons", "institution": "institutions", "place": "places",
             "work": "works", "publication": "publications", "term": "terms",
             "procedure": "procedures", "event": "events"}
CLAIM_TYPES = {"factual_claim", "interpretive_claim", "synthetic_claim",
               "evaluative_claim", "contested_claim", "historiographic_claim"}
BILINGUAL_RE = re.compile(r"[一-鿿].*[（(][^（）)]*[A-Za-zÀ-ÿ][^（）)]*[）)]")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SPAN_RE = re.compile(r"^L\d+(?:\s*[–-]\s*L?\d+)?$")
BLOCK_TYPES = {"title", "body_argument", "figure_caption", "bibliography"}


def repo_units() -> dict[str, dict]:
    result = {}
    for path in (BASE / "04-knowledge" / "units").glob("*/*.md"):
        text = path.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        fm = yaml.safe_load(parts[1]) if len(parts) >= 3 else {}
        if not isinstance(fm, dict):
            fm = {}
        result[path.stem] = {"type": fm.get("type") or path.parent.name,
                             "title": fm.get("title") or path.stem,
                             "name_en": fm.get("name_en") or "",
                             "path": path}
    return result


def main(key: str) -> int:
    data = importlib.import_module(f"data_{key}")
    errors: list[str] = []
    warnings: list[str] = []
    ch = data.CHAPTER

    for field in ("key", "doc_id", "source_file", "title", "volume", "pages", "tag",
                  "series", "total_lines", "image_refs", "citation"):
        if field not in ch:
            errors.append(f"CHAPTER 缺少字段 {field}")
    if ch.get("key") != key:
        errors.append(f"CHAPTER.key={ch.get('key')} 与模块 {key} 不一致")
    source = BASE / str(ch.get("source_file", ""))
    if not source.is_file():
        errors.append(f"来源文件不存在: {source}")
        print(json.dumps({"errors": errors, "warnings": warnings}, ensure_ascii=False, indent=2))
        return 1
    actual_lines = len(source.read_text(encoding="utf-8").splitlines())
    if actual_lines != ch.get("total_lines"):
        errors.append(f"total_lines={ch.get('total_lines')} 实际={actual_lines}")

    blocks = sorted(data.BLOCKS, key=lambda b: b["start"])
    ids = [b["id"] for b in blocks]
    if len(ids) != len(set(ids)):
        errors.append("block id 重复")
    if blocks and blocks[0]["start"] != 1:
        errors.append(f"首个 block 从 L{blocks[0]['start']} 开始，应为 L1")
    for prev, cur in zip(blocks, blocks[1:]):
        if cur["start"] != prev["end"] + 1:
            errors.append(f"block {prev['id']}→{cur['id']} 不连续: {prev['end']} → {cur['start']}")
    if blocks and blocks[-1]["end"] != actual_lines:
        errors.append(f"末个 block 结束于 L{blocks[-1]['end']}，应为 L{actual_lines}")
    for b in blocks:
        if b["type"] not in BLOCK_TYPES:
            errors.append(f"block {b['id']} 非法 type {b['type']}")
        if not str(b.get("summary") or "").strip():
            errors.append(f"block {b['id']} 缺少 summary")
        if not b.get("cands") and not str(b.get("no_reason") or "").strip():
            errors.append(f"block {b['id']} 既无 cands 也无 no_reason")

    units = data.UNITS
    slugs = [u["slug"] for u in units]
    dup = [s for s, c in Counter(slugs).items() if c > 1]
    if dup:
        errors.append(f"UNITS slug 重复: {dup}")
    by_slug = {u["slug"]: u for u in units}
    repo = repo_units()
    titles = Counter(str(u.get("title")) for u in units)
    name_en_seen: dict[str, str] = {}

    def block_of(line: int):
        for b in blocks:
            if b["start"] <= line <= b["end"]:
                return b
        return None

    for u in units:
        slug = u.get("slug", "")
        if not SLUG_RE.match(slug):
            errors.append(f"{slug}: slug 不是 kebab-case")
        if u.get("type") not in TYPE_DIRS:
            errors.append(f"{slug}: 非法 type {u.get('type')}")
        if slug in repo:
            errors.append(f"{slug}: 已存在于仓库（{repo[slug]['type']}/{repo[slug]['title']}），"
                          "应从 UNITS 删除，只作为 relation target 使用")
        if not str(u.get("desc") or "").strip():
            errors.append(f"{slug}: desc 为空")
        core = u.get("core")
        if not isinstance(core, list) or len(core) < 2:
            errors.append(f"{slug}: core 至少 2 项")
        else:
            for item in core:
                if not (isinstance(item, tuple) and len(item) == 2 and all(str(x).strip() for x in item)):
                    errors.append(f"{slug}: core 项不是 (字段, 值)：{item!r}")
        lines = u.get("lines")
        if not (isinstance(lines, tuple) and len(lines) == 2 and isinstance(lines[0], int)
                and isinstance(lines[1], int) and 1 <= lines[0] <= lines[1] <= actual_lines):
            errors.append(f"{slug}: lines 非法 {lines!r}")
            continue
        b1, b2 = block_of(lines[0]), block_of(lines[1])
        if b1 is None or b2 is None:
            errors.append(f"{slug}: lines 超出 block 覆盖")
        elif b1["id"] != b2["id"]:
            errors.append(f"{slug}: lines {lines} 跨 block {b1['id']}/{b2['id']}")
        title = str(u.get("title") or "")
        if not BILINGUAL_RE.search(title):
            errors.append(f"{slug}: title 不符合“中文（English）”格式: {title}")
        if titles[title] > 1:
            errors.append(f"{slug}: 本章内 title 重复: {title}")
        ne = str(u.get("name_en") or "")
        if not ne:
            errors.append(f"{slug}: name_en 为空")
        elif ne in name_en_seen:
            errors.append(f"{slug}: name_en 与 {name_en_seen[ne]} 重复: {ne}")
        else:
            name_en_seen[ne] = slug
        for other in repo.values():
            if other["title"] == title:
                errors.append(f"{slug}: title 与仓库 KU {other['path'].stem} 重复: {title}")
                break
        if ne:
            cross = [s for s, o in repo.items() if o["name_en"] == ne and o["type"] != u.get("type")]
            if cross:
                warnings.append(f"{slug}: name_en {ne} 在仓库其他类型出现: {cross[:3]}")

    for b in blocks:
        for cand in b.get("cands") or []:
            if cand not in by_slug:
                errors.append(f"block {b['id']}: cands 引用不存在的 KU {cand}")

    seen_rel = set()
    for r in data.RELATIONS:
        if not (isinstance(r, tuple) and len(r) == 5):
            errors.append(f"relation 不是 5 元组: {r!r}")
            continue
        src, rel, tgt, note, span = r
        if src not in by_slug:
            errors.append(f"relation 源 {src} 不是本章 KU")
        if rel not in VALID_RELATION_TYPES:
            errors.append(f"relation 类型非法 {rel}")
        if rel == "part_of":
            errors.append(f"禁止使用 part_of（inverse 链不闭合），改用 member_of: {src}->{tgt}")
        if tgt not in by_slug and tgt not in repo:
            errors.append(f"relation 目标不存在 {src} -{rel}-> {tgt}")
        if not str(note or "").strip():
            errors.append(f"relation 缺少 note: {src}->{tgt}")
        if not SPAN_RE.match(str(span or "")):
            errors.append(f"relation span 非法 {span!r}: {src}->{tgt}")
        key3 = (src, rel, tgt)
        if key3 in seen_rel:
            errors.append(f"relation 重复 {key3}")
        seen_rel.add(key3)

    claim_slugs = set()
    for c in data.CLAIMS:
        slug = c.get("slug")
        if slug in claim_slugs:
            errors.append(f"claim slug 重复 {slug}")
        claim_slugs.add(slug)
        if c.get("type") not in CLAIM_TYPES:
            errors.append(f"claim {slug}: 非法 type {c.get('type')}")
        if not SPAN_RE.match(str(c.get("span") or "")):
            errors.append(f"claim {slug}: span 非法 {c.get('span')!r}")
        for field in ("statement", "statement_en"):
            if not str(c.get(field) or "").strip():
                errors.append(f"claim {slug}: {field} 为空")
        sup = c.get("supported_by") or []
        if not sup:
            errors.append(f"claim {slug}: supported_by 为空")
        for s in sup:
            if s not in by_slug:
                errors.append(f"claim {slug}: supported_by 引用非本章 KU {s}")

    counts = Counter(u["type"] for u in units)
    summary = {
        "chapter": key,
        "source_lines": actual_lines,
        "blocks": len(blocks),
        "units": len(units),
        "by_type": dict(counts),
        "relations": len(data.RELATIONS),
        "claims": len(data.CLAIMS),
        "errors": errors,
        "warnings": warnings,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
