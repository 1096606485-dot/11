# -*- coding: utf-8 -*-
"""Render approved KU change-set into 04-knowledge/units and claims into the registry.

Narrow executor: the semantic decisions (type, slug, text, relations, claims)
are authored in data_units*.py / data_blocks.py. This script only assembles
frontmatter/body and refuses to overwrite an existing unit file.
"""

from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[3]
WP = Path(__file__).resolve().parent
sys.path.insert(0, str(WP))
from data_units import UNITS, UNIT_BY_SLUG, TYPE_DIR, RELATIONS, CLAIMS  # noqa: E402

DOC_ID = "2015-margolin-world-history-design-ch07"
SOURCE_REL = f"02-sources/{DOC_ID}/original.md"
CITATION = ("Victor Margolin, *World History of Design*, vol. 1 "
            "(London: Bloomsbury Academic, 2015), ch. 7, 159–188; "
            "Chinese translation OCR, translator/publisher not identified.")
TODAY = "2026-11-29"
NOW = "2026-11-29T00:00:00+08:00"
HIERARCHY_NOTE = ("层级未挂载：当前 domain/dimension/theme/topic 未物化，01-domain 仍为信息可视化域；"
                  "本 KU 的层级归属列入研究债务，待 hierarchy materialization 后回填。")

RELATION_LABEL = {
    "created_by": "创作者", "authored_by": "作者", "published_by": "出版／印制者",
    "commissioned_by": "委托者", "located_at": "所在地", "part_of": "所属",
    "member_of": "成员", "uses_procedure": "使用工艺", "introduced_by": "引入者",
    "associated_institution": "关联机构", "associated_person": "关联人物",
    "associated_work": "关联作品", "instantiates": "实例化", "operationalized_by": "操作化",
    "predecessor_of": "前身", "successor_of": "后继", "influenced": "影响",
}


def rel_target_path(unit: dict, target_slug: str) -> str:
    target = UNIT_BY_SLUG[target_slug]
    return f"../{TYPE_DIR[target['type']]}/{target['slug']}.md"


def outgoing(slug: str) -> list[tuple]:
    return [r for r in RELATIONS if r[0] == slug]


def frontmatter(unit: dict) -> dict:
    fm: dict = {
        "title": unit["title"],
        "name_en": unit["name_en"],
    }
    for key in ("name_original", "language_original", "aliases"):
        if unit.get(key):
            fm[key] = unit[key]
    fm["type"] = unit["type"]
    fm["doc_id"] = DOC_ID
    fm["sub_type"] = unit["sub_type"]
    fm["tags"] = unit["tags"]
    zh_name = unit["title"].split("（")[0]
    if unit["type"] == "person":
        fm["name_zh"] = zh_name
        fm["translation_status"] = "source_provided"
    elif unit["type"] == "institution":
        fm["name_original_language"] = unit.get("language_original") or "en"
        fm["name_zh"] = zh_name
        fm["translation_status"] = "source_provided"
    elif unit["type"] in ("work", "publication"):
        fm["title_original"] = unit.get("name_original") or unit["name_en"]
        fm["title_original_language"] = unit.get("language_original") or "en"
        fm["title_zh"] = zh_name
    elif unit["type"] == "term":
        fm["term_original"] = unit.get("name_original") or unit["name_en"]
        fm["term_zh"] = zh_name
        fm["academic_translation_status"] = "source_provided"
    fm["sources"] = [{
        "citation": CITATION,
        "location": f"ch. 7, pp. 159–188; source L{unit['lines'][0]}–L{unit['lines'][1]}",
        "evidence_ref": {
            "doc_id": DOC_ID,
            "source_file": SOURCE_REL,
            "chapter_id": "ch07",
            "chunk_id": None,
        },
    }]
    if unit.get("translation_note"):
        fm["translation_note"] = unit["translation_note"]
    fm["hierarchy_scope_note"] = HIERARCHY_NOTE
    relations = []
    for src, rel, tgt, note, span in outgoing(unit["slug"]):
        relations.append({
            "relation_type": rel,
            "target": rel_target_path(unit, tgt),
            "target_type": UNIT_BY_SLUG[tgt]["type"],
            "note": note,
            "evidence_ref": {
                "doc_id": DOC_ID,
                "source_file": SOURCE_REL,
                "source_span": span,
            },
            "confidence": "medium",
            "relation_source": "explicit",
            "review_status": "evidence_backed_relation",
        })
    if relations:
        fm["relations"] = relations
    fm.update({
        "created": TODAY,
        "updated": TODAY,
        "confidence": "medium",
        "consensus": "tentative",
        "evidence_status": "source_backed",
        "source_count": 1,
        "last_verified": TODAY,
        "review_due": "2027-05-28",
        "version": 1,
    })
    return fm


def body(unit: dict) -> str:
    lines = []
    heading = "## 描述"
    lines += [heading, "", unit["desc"], "", "## 核心内容", ""]
    for key, value in unit["core"]:
        lines.append(f"- **{key}**: {value}")
    lines += [
        "", "## 在层级体系中的位置", "",
        "- primary_domain: 未挂载（hierarchy deferred）",
        "- primary_dimension: 未挂载",
        "- primary_theme: 未挂载",
        "- topic_memberships: 未挂载",
        "- role_in_theme: 未挂载",
        f"- scope_note: {HIERARCHY_NOTE}",
        "", "## 相关知识元", "",
    ]
    rels = outgoing(unit["slug"])
    if rels:
        for _, rel, tgt, note, _ in rels:
            target = UNIT_BY_SLUG[tgt]
            lines.append(f"- [{target['title']}]({rel_target_path(unit, tgt)})（{RELATION_LABEL.get(rel, rel)}：{note}）")
    else:
        lines.append("暂无已建立的正式关系。")
    lines += [
        "", "## 验证状态", "",
        "- evidence_status: source_backed",
        "- verification_level: 未设定（consensus=tentative，未做外部核验）",
        f"- last_verified: {TODAY}",
        "- no-data / external_lookup: 未执行外部核验；单一 OCR 来源。",
        "- limits: OCR 可能存在字符误差；19 处图片资产缺失；层级未挂载。",
        "", "## 参考文献", "",
        f"1. {CITATION}（第 7 章，L{unit['lines'][0]}–L{unit['lines'][1]}）",
        "",
    ]
    return "\n".join(lines)


def render_units() -> list[dict]:
    records = []
    for unit in UNITS:
        path = BASE / "04-knowledge" / "units" / TYPE_DIR[unit["type"]] / f"{unit['slug']}.md"
        if path.exists():
            raise SystemExit(f"refusing to overwrite existing unit: {path}")
        fm = frontmatter(unit)
        yaml_text = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=1000, default_flow_style=False)
        text = f"---\n{yaml_text}---\n\n{body(unit)}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        records.append({
            "candidate_id": f"ku-{unit['type']}-{unit['slug']}",
            "action": "create",
            "target": path.relative_to(BASE).as_posix(),
            "sha256": "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest(),
        })
    return records


def render_claims() -> list[dict]:
    claim_scope = {
        "factual_claim": "basic_fact",
        "interpretive_claim": "interpretive_claim",
        "synthetic_claim": "synthetic_claim",
        "evaluative_claim": "evaluative_claim",
        "contested_claim": "contested_claim",
        "historiographic_claim": "historiographic_claim",
    }
    rows = []
    for c in CLAIMS:
        rows.append({
            "claim_id": f"claim-{c['slug']}",
            "statement_zh": c["statement"],
            "statement_en": c["statement_en"],
            "claim_type": c["type"],
            "claim_scope": claim_scope[c["type"]],
            "source": {
                "doc_id": DOC_ID,
                "source_file": SOURCE_REL,
                "source_span": c["span"],
                "citation": CITATION,
            },
            "supported_by": [
                f"04-knowledge/units/{TYPE_DIR[UNIT_BY_SLUG[s]['type']]}/{s}.md"
                for s in c["supported_by"]
            ],
            "supports": [],
            "confidence": "medium",
            "consensus": "tentative",
            "evidence_status": "source_backed",
            "created": TODAY,
            "updated": TODAY,
            "discussion_notes": "单一 OCR 来源；未做外部核验；consensus 保持 tentative。",
        })
    path = BASE / "04-knowledge" / "quality" / "claim-registry.yml"
    header = "# 世界设计史第7章来源断言；2026-11-29 摄入。\n"
    path.write_text(header + yaml.safe_dump(rows, allow_unicode=True, sort_keys=False, width=200),
                    encoding="utf-8", newline="\n")
    return rows


def main() -> None:
    records = render_units()
    claims = render_claims()
    (WP / "apply-plan.jsonl").write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n", encoding="utf-8", newline="\n")
    (WP / "writeback-log.jsonl").write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n", encoding="utf-8", newline="\n")
    runner = {
        "work_package": WP.name,
        "status": "units_and_claims_written",
        "units": len(records),
        "claims": len(claims),
        "updated_at": NOW,
    }
    (WP / "runner-state.json").write_text(json.dumps(runner, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"units": len(records), "claims": len(claims)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
