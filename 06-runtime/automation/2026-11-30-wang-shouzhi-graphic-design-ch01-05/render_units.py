# -*- coding: utf-8 -*-
"""Render one pilot chapter's approved change-set into KU files and claims.

Narrow executor: semantic decisions live in data_chNN.py. Refuses to overwrite
any existing KU file, including the 114 chapter-7 units.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import re
import sys
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[3]
WP = Path(__file__).resolve().parent
sys.path.insert(0, str(WP))
MODULES = {f"ch{n:02d}": f"data_ch{n:02d}" for n in range(1, 13)}
TYPE_DIR = {"person": "persons", "institution": "institutions", "place": "places", "work": "works",
            "publication": "publications", "term": "terms", "procedure": "procedures", "event": "events"}
TODAY = "2026-11-30"
NOW = "2026-11-30T00:00:00+08:00"
RELATION_LABEL = {
    "created_by": "创作者", "authored_by": "作者", "published_by": "出版／印制者",
    "commissioned_by": "委托者", "located_at": "所在地", "part_of": "所属",
    "member_of": "成员", "uses_procedure": "使用工艺", "introduced_by": "引入者",
    "associated_institution": "关联机构", "associated_person": "关联人物",
    "associated_work": "关联作品", "instantiates": "实例化", "operationalized_by": "操作化",
    "predecessor_of": "前身", "successor_of": "后继", "influenced": "影响",
}


def load(key: str):
    return importlib.import_module(MODULES[key])


def existing_slugs() -> dict[str, Path]:
    result = {}
    for path in (BASE / "04-knowledge" / "units").glob("*/*.md"):
        result[path.stem] = path
    return result


def all_unit_info(data) -> dict[str, dict]:
    info = {u["slug"]: {"type": u["type"], "title": u["title"]} for u in data.UNITS}
    for path in (BASE / "04-knowledge" / "units").glob("*/*.md"):
        if path.stem in info:
            continue
        fm = yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])
        info[path.stem] = {"type": fm.get("type"), "title": fm.get("title") or path.stem}
    return info


def rel_path(target_type: str, target_slug: str) -> str:
    return f"../{TYPE_DIR[target_type]}/{target_slug}.md"


def frontmatter(data, unit, by_slug):
    ch = data.CHAPTER
    fm = {
        "title": unit["title"], "name_en": unit["name_en"],
    }
    for key in ("name_original", "language_original", "aliases"):
        if unit.get(key):
            fm[key] = unit[key]
    fm["type"] = unit["type"]
    fm["doc_id"] = ch["doc_id"]
    fm["sub_type"] = unit["sub_type"]
    fm["tags"] = [ch["tag"], ch.get("series", "world-design-history")] + list(unit["tags"])
    zh = unit["title"].split("（")[0]
    if unit["type"] == "person":
        fm["name_zh"] = zh
        fm["translation_status"] = "source_provided"
    elif unit["type"] == "institution":
        fm["name_original_language"] = unit.get("language_original") or "en"
        fm["name_zh"] = zh
        fm["translation_status"] = "source_provided"
    elif unit["type"] in ("work", "publication"):
        fm["title_original"] = unit.get("name_original") or unit["name_en"]
        fm["title_original_language"] = unit.get("language_original") or "en"
        fm["title_zh"] = zh
    elif unit["type"] == "term":
        fm["term_original"] = unit.get("name_original") or unit["name_en"]
        fm["term_zh"] = zh
        fm["academic_translation_status"] = "source_provided"
    fm["sources"] = [{
        "citation": ch["citation"],
        "location": f"第{ch['title'].split('章')[0].replace('第', '')}章, pp. {ch['pages']}; source L{unit['lines'][0]}–L{unit['lines'][1]}",
        "evidence_ref": {"doc_id": ch["doc_id"], "source_file": ch["source_file"],
                         "chapter_id": ch["key"], "chunk_id": None},
    }]
    fm["hierarchy_scope_note"] = (
        f"章节标签 {ch['tag']}；层级未挂载：domain/dimension/theme/topic 尚未物化，"
        "不伪造 A–E/Theme 归属；待 hierarchy materialization 后按证据回填。")
    relations = []
    for src, rel, tgt, note, span in data.RELATIONS:
        if src != unit["slug"]:
            continue
        relations.append({
            "relation_type": rel, "target": rel_path(by_slug[tgt]["type"], tgt),
            "target_type": by_slug[tgt]["type"], "note": note,
            "evidence_ref": {"doc_id": ch["doc_id"], "source_file": ch["source_file"], "source_span": span},
            "confidence": "medium", "relation_source": "explicit",
            "review_status": "evidence_backed_relation",
        })
    if relations:
        fm["relations"] = relations
    fm.update({"created": TODAY, "updated": TODAY, "confidence": "medium", "consensus": "tentative",
               "evidence_status": "source_backed", "source_count": 1,
               "last_verified": TODAY, "review_due": "2027-05-28", "version": 1})
    return fm


def body(data, unit, by_slug):
    ch = data.CHAPTER
    lines = ["## 描述", "", unit["desc"], "", "## 核心内容", ""]
    for k, v in unit["core"]:
        lines.append(f"- **{k}**: {v}")
    lines += ["", "## 在层级体系中的位置", "",
              "- primary_domain: 未挂载（hierarchy deferred）",
              "- primary_dimension: 未挂载",
              "- primary_theme: 未挂载",
              "- topic_memberships: 未挂载",
              "- role_in_theme: 未挂载",
              f"- scope_note: 本书{ch['title']}；层级未挂载，归属列入研究债。",
              "", "## 相关知识元", ""]
    rels = [r for r in data.RELATIONS if r[0] == unit["slug"]]
    if rels:
        for _, rel, tgt, note, _ in rels:
            lines.append(f"- [{by_slug[tgt]['title']}]({rel_path(by_slug[tgt]['type'], tgt)})（{RELATION_LABEL.get(rel, rel)}：{note}）")
    else:
        lines.append("暂无已建立的正式关系。")
    lines += ["", "## 验证状态", "",
              "- evidence_status: source_backed",
              "- verification_level: 未设定（consensus=tentative，未做外部核验）",
              f"- last_verified: {TODAY}",
              "- no-data / external_lookup: 未执行外部核验；单一 OCR 来源。",
              f"- limits: OCR 可能存在字符误差；{ch['image_refs']} 张图片未逐张视觉核验；层级未挂载。",
              "", "## 参考文献", "",
              f"1. {ch['citation']}（第 {ch['title']}，L{unit['lines'][0]}–L{unit['lines'][1]}）", ""]
    return "\n".join(lines)


def merge_claims(data) -> tuple[int, int]:
    ch = data.CHAPTER
    path = BASE / "04-knowledge" / "quality" / "claim-registry.yml"
    text = path.read_text(encoding="utf-8")
    existing = yaml.safe_load(text) or []
    existing_ids = {row.get("claim_id") for row in existing if isinstance(row, dict)}
    scope = {"factual_claim": "basic_fact", "interpretive_claim": "interpretive_claim",
             "synthetic_claim": "synthetic_claim", "evaluative_claim": "evaluative_claim",
             "contested_claim": "contested_claim", "historiographic_claim": "historiographic_claim"}
    new_rows = []
    for c in data.CLAIMS:
        cid = f"claim-{ch['tag']}-{c['slug']}"
        if cid in existing_ids:
            continue
        new_rows.append({
            "claim_id": cid, "statement_zh": c["statement"], "statement_en": c["statement_en"],
            "claim_type": c["type"], "claim_scope": scope[c["type"]],
            "source": {"doc_id": ch["doc_id"], "source_file": ch["source_file"],
                       "source_span": c["span"], "citation": ch["citation"]},
            "supported_by": [f"04-knowledge/units/{TYPE_DIR[u['type']]}/{u['slug']}.md"
                             for u in data.UNITS if u["slug"] in c["supported_by"]],
            "supports": [], "confidence": "medium", "consensus": "tentative",
            "evidence_status": "source_backed", "created": TODAY, "updated": TODAY,
            "discussion_notes": f"单一 OCR 来源（{ch['doc_id']}）；未做外部核验；consensus 保持 tentative。",
        })
    if not new_rows:
        return len(existing), 0
    append_text = yaml.safe_dump(new_rows, allow_unicode=True, sort_keys=False, width=200)
    total = len(existing) + len(new_rows)
    text = re.sub(r"^# total: \d+$", f"# total: {total}", text, count=1, flags=re.MULTILINE)
    if "# total:" not in text:
        first_nl = text.find("\n")
        text = text[:first_nl + 1] + f"# total: {total}\n" + text[first_nl + 1:]
    if not text.endswith("\n"):
        text += "\n"
    tmp = path.with_suffix(".yml.tmp")
    tmp.write_text(text + append_text, encoding="utf-8", newline="\n")
    tmp.replace(path)
    return total, len(new_rows)


def main(key: str, write_claims: bool = True, skip_existing: bool = False) -> None:
    data = load(key)
    slugs = existing_slugs()
    collisions = [u["slug"] for u in data.UNITS if u["slug"] in slugs]
    if collisions:
        if skip_existing and all((BASE / "04-knowledge" / "units" / TYPE_DIR[u["type"]] / f"{u['slug']}.md").exists()
                                 for u in data.UNITS if u["slug"] in collisions):
            collisions = []
        if collisions:
            raise SystemExit(f"refusing to overwrite existing KU slugs: {collisions}")
    by_slug = all_unit_info(data)
    records = []
    for unit in data.UNITS:
        path = BASE / "04-knowledge" / "units" / TYPE_DIR[unit["type"]] / f"{unit['slug']}.md"
        if path.exists():
            if skip_existing:
                continue
            raise SystemExit(f"refusing to overwrite: {path}")
        fm = frontmatter(data, unit, by_slug)
        text = f"---\n{yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=1000, default_flow_style=False)}---\n\n{body(data, unit, by_slug)}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        records.append({"candidate_id": f"{key}-ku-{unit['type']}-{unit['slug']}", "action": "create",
                        "target": path.relative_to(BASE).as_posix(),
                        "sha256": "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()})
    if write_claims:
        total, added = merge_claims(data)
    else:
        total, added = len(yaml.safe_load((BASE / "04-knowledge" / "quality" / "claim-registry.yml").read_text(encoding="utf-8")) or []), 0
    (WP / "apply-plan.jsonl").write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in records) +
        "\n" + json.dumps({"action": "append_claims", "target": "04-knowledge/quality/claim-registry.yml",
                           "added": added, "total": total}, ensure_ascii=False) + "\n",
        encoding="utf-8", newline="\n")
    (WP / "writeback-log.jsonl").write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n", encoding="utf-8", newline="\n")
    (WP / "runner-state.json").write_text(json.dumps({
        "work_package": WP.name, "chapter": key, "status": "written",
        "units": len(records), "claims_added": added, "claims_total": total, "updated_at": NOW,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"chapter": key, "units": len(records), "claims_added": added, "claims_total": total},
                     ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("chapter", choices=sorted(MODULES))
    parser.add_argument("--no-claims", action="store_true", help="render KUs only; merge claims later")
    parser.add_argument("--skip-existing", action="store_true", help="resume: skip already-written KU files")
    args = parser.parse_args()
    main(args.chapter, write_claims=not args.no_claims, skip_existing=args.skip_existing)
