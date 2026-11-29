# -*- coding: utf-8 -*-
"""Register one chapter markdown from the untrusted external OCR folder.

Copies the chapter md byte-for-byte and only the images it references,
preserving the relative `images/<folder>/<file>` paths. Never writes to the
external source.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parents[3]
CATALOG = BASE / "02-sources" / "_catalog.md"

CHAPTERS = {
    "ch01": {
        "source": r"D:\xwechat_files\wxid_pwolf97fwif022_b5ae\msg\file\2026-11\世界设计史(1)_md\世界设计史I_章节切分\5第1章史前时代.md",
        "doc_id": "2015-margolin-world-history-design-ch01",
        "volume": "1",
        "pages": "031–040",
        "title": "第1章 史前时代",
    },
    "ch06": {
        "source": r"D:\xwechat_files\wxid_pwolf97fwif022_b5ae\msg\file\2026-11\世界设计史(1)_md\世界设计史I_章节切分\第6章 欧洲文艺复兴与奥斯曼帝国.md",
        "doc_id": "2015-margolin-world-history-design-ch06",
        "volume": "1",
        "pages": "115–158",
        "title": "第6章 欧洲文艺复兴与奥斯曼帝国",
    },
    "ch20": {
        "source": r"D:\xwechat_files\wxid_pwolf97fwif022_b5ae\msg\file\2026-11\世界设计史(1)_md\世界设计史II_章节切分\第20章苏联.md",
        "doc_id": "2017-margolin-world-history-design-ch20",
        "volume": "2",
        "pages": "019–052",
        "title": "第20章 苏联",
    },
}

IMAGE_RE = re.compile(r"!\[\]\((images/[^)]+)\)")

# Extend the three pilot entries to every chapter in the OCR set.
from chapters import spec as chapter_spec  # noqa: E402

for _n in range(1, 38):
    _key = f"ch{_n:02d}"
    if _key in CHAPTERS:
        continue
    _s = chapter_spec(_n)
    CHAPTERS[_key] = {
        "source": _s["source"],
        "doc_id": _s["doc_id"],
        "volume": str(_s["volume"]),
        "pages": _s["pages"],
        "title": f"第{_n}章 {_s['title']}",
    }


def canonical_sha(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def register(key: str) -> dict:
    spec = CHAPTERS[key]
    src = Path(spec["source"])
    if not src.is_file():
        raise SystemExit(f"source not found: {src}")
    doc_id = spec["doc_id"]
    dest_dir = BASE / "02-sources" / doc_id
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest_md = dest_dir / "original.md"
    if dest_md.exists():
        raise SystemExit(f"refusing to overwrite existing source: {dest_md}")
    shutil.copy2(src, dest_md)

    text = src.read_text(encoding="utf-8")
    refs = sorted(set(IMAGE_RE.findall(text)))
    copied, missing = 0, []
    for rel in refs:
        image_src = src.parent / rel
        image_dst = dest_dir / rel
        if not image_src.is_file():
            missing.append(rel)
            continue
        image_dst.parent.mkdir(parents=True, exist_ok=True)
        if not image_dst.exists():
            shutil.copy2(image_src, image_dst)
        copied += 1

    metadata = {
        "doc_id": doc_id,
        "source_file": f"02-sources/{doc_id}/original.md",
        "original_path": spec["source"],
        "source_sha256": canonical_sha(dest_md),
        "fingerprint_mode": "text_crlf_to_lf_v1",
        "language": "zh",
        "volume": spec["volume"],
        "chapter": spec["title"],
        "pages": spec["pages"],
        "registered_at": "2026-11-29",
        "image_refs": len(refs),
        "images_copied": copied,
        "images_missing": missing,
        "asset_note": "Text is fingerprinted; referenced JPGs are copied as supporting assets and are not part of the text fingerprint.",
    }
    (dest_dir / "intake-metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    entry = (
        f"\n## {doc_id}\n\n"
        f"- 来源文件: `02-sources/{doc_id}/original.md`（由外部 MinerU 目录复制，原文件保留）\n"
        f"- 书目: 维克多·马格林《世界设计史》第{spec['volume']}卷，王树良等译，南京：江苏凤凰美术出版社，出版年未载；第 {spec['title']}，pp. {spec['pages']}；原文 Victor Margolin, *World History of Design*, vol. {spec['volume']} (London: Bloomsbury Academic, 2015).\n"
        f"- SHA-256 (`text_crlf_to_lf_v1`): `{metadata['source_sha256']}`\n"
        f"- 图片: 引用 {len(refs)} 张，复制 {copied} 张，缺失 {len(missing)} 张；仅文本参与指纹\n"
        f"- 登记日期: 2026-11-29\n"
    )
    with CATALOG.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(entry)
    return metadata


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("chapter", choices=sorted(CHAPTERS))
    args = parser.parse_args()
    print(json.dumps(register(args.chapter), ensure_ascii=False, indent=2))
