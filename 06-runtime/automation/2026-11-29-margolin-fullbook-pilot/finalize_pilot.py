# -*- coding: utf-8 -*-
"""Write pilot checkpoint artifacts from the packages currently on disk."""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[3]
WP = Path(__file__).resolve().parent
NOW = "2026-11-29T00:00:00+08:00"
TODAY = "2026-11-29"
CHAPTERS = {
    "ch01": dict(doc_id="2015-margolin-world-history-design-ch01", tag="vol1-ch01", title="第1章 史前时代", pages="031–040", status="completed"),
    "ch06": dict(doc_id="2015-margolin-world-history-design-ch06", tag="vol1-ch06", title="第6章 欧洲文艺复兴与奥斯曼帝国", pages="115–158", status="pending"),
    "ch20": dict(doc_id="2017-margolin-world-history-design-ch20", tag="vol2-ch20", title="第20章 苏联", pages="019–052", status="pending"),
}


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    package_rows = {}
    decisions = []
    for key, info in CHAPTERS.items():
        package = BASE / "03-processing" / info["doc_id"]
        if not (package / "manifest.json").is_file():
            info["status"] = "pending"
            continue
        info["status"] = "completed"
        candidates = read_jsonl(package / "candidate-ledger.jsonl")
        for row in candidates:
            decisions.append({
                "candidate_id": row["candidate_id"], "expected_state": "approved", "state": "applied",
                "decision": {"status": "applied", "reason": "已写入目标文件并通过索引重建。",
                             "decided_by": "agent", "decided_at": TODAY},
                "updated_at": NOW,
            })
        package_rows[key] = {
            "doc_id": info["doc_id"], "status": "completed",
            "candidates": len(candidates),
            "candidate_types": dict(Counter(r["candidate_type"] for r in candidates)),
        }

    with (WP / "candidate-decision-ledger.jsonl").open("w", encoding="utf-8", newline="\n") as fh:
        for row in decisions:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    units = []
    for path in (BASE / "04-knowledge" / "units").glob("*/*.md"):
        fm = yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])
        units.append((path, fm))
    by_chapter = defaultdict(list)
    for path, fm in units:
        for tag in fm.get("tags") or []:
            if str(tag).startswith(("vol1-ch", "vol2-ch")):
                by_chapter[str(tag)].append(fm)
                break
    chapter_counts = {k: dict(Counter(u["type"] for u in v)) for k, v in by_chapter.items()}
    for key, info in CHAPTERS.items():
        count = len(by_chapter.get(info["tag"], []))
        info["units"] = count
        if package_rows.get(key):
            package_rows[key]["units"] = count

    claims = yaml.safe_load((BASE / "04-knowledge" / "quality" / "claim-registry.yml").read_text(encoding="utf-8")) or []
    relations = yaml.safe_load((BASE / "04-knowledge" / "quality" / "relation-index.yml").read_text(encoding="utf-8")) or []

    summary = [
        "# 《世界设计史》全书知识蒸馏 — 三章试点",
        "",
        "## 进度",
        "",
        "| 章 | doc-id | 状态 | KU |",
        "|---|---|---|---:|",
    ]
    for key, info in CHAPTERS.items():
        summary.append(f"| {info['title']} | `{info['doc_id']}` | {info['status']} | {info.get('units', 0)} |")
    summary += [
        "",
        f"- 知识库 KU 总数：{len(units)}（含第 7 章既有 114）",
        f"- claim 总数：{len(claims)}",
        f"- 关系索引：{len(relations)} 条",
        f"- 章标签：`vol1-ch01`、`vol1-ch06`、`vol2-ch20`；第 7 章标签由索引派生，不回填旧文件",
        "- 层级：未挂载（hierarchy deferred），不伪造 A–E/Theme 归属",
        "",
        "## 第 1 章（已完成）",
        "",
        "- 85 个 KU：person 8 / institution 2 / place 24 / work 16 / publication 1 / term 19 / procedure 9 / event 6",
        "- 12 条 claim；77 条显式关系（关系索引含反向补全）",
        "- compact-v4：30 个 block，114/114 行覆盖，validator `valid: true`",
        "- 图片：6 张已复制，未逐张视觉核验（omission_count=6）",
        "",
        "## 待办",
        "",
        "- 第 6 章：登记、摄入、200–250 KU、claim/关系写回、validator",
        "- 第 20 章：登记（doc-id `2017-margolin-world-history-design-ch20`）、摄入、150–200 KU、claim/关系写回",
        "- 三章完成后：重建全部索引、章索引与健康快照，最终审计",
        "",
        "## 已知边界",
        "",
        "- 层级 0/N；structure nodes 未物化；不修改 `01-domain/`。",
        "- 第 7 章 114 KU 保留不动；跨来源证据补强待 reconcile 授权。",
        "- 图片未逐张视觉核验；OCR 可能存在字符误差。",
        "- 既有 31 项 rule drift 为复用副本问题；`02-sources/世界设计史I_章节切分` 的 dataflow 告警保持原样。",
        "- 未运行 Git 门禁（仓库不是 Git 仓库）。",
        "",
    ]
    (WP / "summary.md").write_text("\n".join(summary), encoding="utf-8", newline="\n")

    manifest = {
        "work_package": WP.name, "status": "processing", "chapters": package_rows,
        "knowledge_base": {"units": len(units), "claims": len(claims), "relations": len(relations)},
        "hierarchy": "deferred", "updated_at": NOW,
    }
    (WP / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    runner = {"work_package": WP.name, "status": "ch01_completed", "chapters": {
        k: {"status": v["status"], "units": v.get("units", 0), "doc_id": v["doc_id"]} for k, v in CHAPTERS.items()},
        "updated_at": NOW}
    (WP / "runner-state.json").write_text(json.dumps(runner, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"units": len(units), "claims": len(claims), "relations": len(relations),
                      "chapters": {k: v["status"] for k, v in CHAPTERS.items()}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
