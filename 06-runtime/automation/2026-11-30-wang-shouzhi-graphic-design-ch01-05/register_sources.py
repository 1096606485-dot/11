# -*- coding: utf-8 -*-
"""把《世界平面设计史》第 1–5 章的 md 与引用图片登记进 02-sources。

只读外部 OCR 目录，不写回。第 1 章由两个分文件按原顺序直接拼接；图片链接
由 ``../images/世界平面设计史/`` 归一为 ``images/世界平面设计史/``，图片复制
到对应 doc 目录下。指纹对登记后的 original.md 计算。
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chapters import IMAGE_ROOT, CHAPTERS, spec  # noqa: E402

BASE = Path(__file__).resolve().parents[3]
CATALOG = BASE / "02-sources" / "_catalog.md"
TODAY = "2026-11-30"
IMAGE_RE = re.compile(r"!\[\]\((\.\./images/[^)]+)\)")
LINK_FIX = re.compile(r"!\[\]\(\.\./images/世界平面设计史/([^)]+)\)")


def canonical_sha(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def register(key: str) -> dict:
    chapter = spec(key)
    doc_id = chapter["doc_id"]
    dest_dir = BASE / "02-sources" / doc_id
    dest_md = dest_dir / "original.md"
    if dest_md.exists():
        raise SystemExit(f"refusing to overwrite existing source: {dest_md}")
    dest_dir.mkdir(parents=True, exist_ok=True)

    texts = []
    refs: set[str] = set()
    for src in chapter["source_paths"]:
        if not src.is_file():
            raise SystemExit(f"source not found: {src}")
        text = src.read_text(encoding="utf-8")
        refs.update(IMAGE_RE.findall(text))
        texts.append(text)
    merged = "".join(texts)
    merged = LINK_FIX.sub(lambda m: f"](images/世界平面设计史/{m.group(1)})", merged)
    dest_md.write_text(merged, encoding="utf-8", newline="\n")

    copied, missing = 0, []
    for rel in sorted(refs):
        name = Path(rel).name
        image_src = IMAGE_ROOT / name
        image_dst = dest_dir / "images" / "世界平面设计史" / name
        if not image_src.is_file():
            missing.append(rel)
            continue
        image_dst.parent.mkdir(parents=True, exist_ok=True)
        if not image_dst.exists():
            shutil.copy2(image_src, image_dst)
        copied += 1

    total_lines = len(dest_md.read_text(encoding="utf-8").splitlines())
    metadata = {
        "doc_id": doc_id,
        "source_file": f"02-sources/{doc_id}/original.md",
        "original_path": [str(p) for p in chapter["source_paths"]],
        "source_sha256": canonical_sha(dest_md),
        "fingerprint_mode": "text_crlf_to_lf_v1",
        "language": "zh",
        "volume": "1",
        "chapter": chapter["title"],
        "pages": chapter["pages"],
        "registered_at": TODAY,
        "image_refs": len(refs),
        "images_copied": copied,
        "images_missing": missing,
        "line_count": total_lines,
        "link_normalization": "../images/世界平面设计史/ -> images/世界平面设计史/ (same-file copy of OCR text; only image link prefix rewritten)",
        "asset_note": "Text is fingerprinted; referenced JPGs are copied as supporting assets and are not part of the text fingerprint.",
    }
    (dest_dir / "intake-metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    entry = (
        f"\n## {doc_id}\n\n"
        f"- 来源文件: `02-sources/{doc_id}/original.md`（由 `世界平面设计史_分卷` 复制；第 1 章为两个分文件按序拼接；仅图片链接前缀归一）\n"
        f"- 书目: 王受之《世界平面设计史》，北京：中国青年出版社，出版年未载；{chapter['title']}\n"
        f"- SHA-256 (`text_crlf_to_lf_v1`): `{metadata['source_sha256']}`\n"
        f"- 图片: 引用 {len(refs)} 张，复制 {copied} 张，缺失 {len(missing)} 张；仅文本参与指纹\n"
        f"- 登记日期: {TODAY}\n"
    )
    with CATALOG.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(entry)
    return metadata


if __name__ == "__main__":
    import sys

    keys = sys.argv[1:] or sorted(CHAPTERS)
    for key in keys:
        print(json.dumps(register(key), ensure_ascii=False, indent=2))
