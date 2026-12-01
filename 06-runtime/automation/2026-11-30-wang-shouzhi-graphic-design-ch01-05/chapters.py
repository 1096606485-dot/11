# -*- coding: utf-8 -*-
"""《世界平面设计史》(王受之) 第 1–5 章来源登记规格。

第 1 章在原 OCR 分卷中拆成两个文件，登记时按原顺序直接拼接为一个
original.md；不做任何文本改写，只把图片相对路径从 ``../images/`` 归一
为文档内的 ``images/``（见 register_sources.py）。
"""

from __future__ import annotations

from pathlib import Path

SOURCE_DIR = Path(r"D:\刘道静c盘\COPYS\世界平面设计史\世界平面设计史_分卷")
IMAGE_ROOT = Path(r"D:\刘道静c盘\COPYS\世界平面设计史\images\世界平面设计史")

# key: doc_id, parts, title, pages, tag, series
CHAPTERS = {
    "ch01": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch01",
        parts=[
            "第01章_01_现代设计之前的平面设计状况.md",
            "第01章_02_现代设计之前的平面设计状况.md",
        ],
        title="第1章 现代设计之前的平面设计状况",
        pages="未载",
        tag="wgd-ch01",
        series="world-graphic-design",
    ),
    "ch02": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch02",
        parts=["第02章_工业时代的平面设计.md"],
        title="第2章 工业时代的平面设计",
        pages="未载",
        tag="wgd-ch02",
        series="world-graphic-design",
    ),
    "ch03": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch03",
        parts=["第03章_维多利亚时期的平面设计.md"],
        title="第3章 维多利亚时期的平面设计",
        pages="未载",
        tag="wgd-ch03",
        series="world-graphic-design",
    ),
    "ch04": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch04",
        parts=["第04章_“工艺美术”运动的平面设计.md"],
        title="第4章 “工艺美术”运动的平面设计",
        pages="未载",
        tag="wgd-ch04",
        series="world-graphic-design",
    ),
    "ch05": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch05",
        parts=["第05章_“新艺术”运动的平面设计.md"],
        title="第5章 “新艺术”运动的平面设计",
        pages="未载",
        tag="wgd-ch05",
        series="world-graphic-design",
    ),
    "ch06": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch06",
        parts=["第06章_现代平面设计的源起.md"],
        title="第6章 现代平面设计的源起",
        pages="未载",
        tag="wgd-ch06",
        series="world-graphic-design",
    ),
    "ch07": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch07",
        parts=["第07章_现代艺术对平面设计的影响.md"],
        title="第7章 现代艺术对平面设计的影响",
        pages="未载",
        tag="wgd-ch07",
        series="world-graphic-design",
    ),
    "ch08": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch08",
        parts=["第08章_“装饰艺术”运动和 “图画现代主义”平面设计.md"],
        title="第8章 “装饰艺术”运动和 “图画现代主义”平面设计",
        pages="未载",
        tag="wgd-ch08",
        series="world-graphic-design",
    ),
    "ch09": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch09",
        parts=[
            "第09章_01_构成主义、风格派和 包豪斯时期的平面设计.md",
            "第09章_02_构成主义、风格派和 包豪斯时期的平面设计.md",
        ],
        title="第9章 构成主义、风格派和包豪斯时期的平面设计",
        pages="未载",
        tag="wgd-ch09",
        series="world-graphic-design",
    ),
    "ch10": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch10",
        parts=["第10章_“新版面设计”运动及其他运动.md"],
        title="第10章 “新版面设计”运动及其他运动",
        pages="未载",
        tag="wgd-ch10",
        series="world-graphic-design",
    ),
    "ch11": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch11",
        parts=[
            "第11章_01_美国现代平面设计的发展.md",
            "第11章_02_美国现代平面设计的发展.md",
        ],
        title="第11章 美国现代平面设计的发展",
        pages="未载",
        tag="wgd-ch11",
        series="world-graphic-design",
    ),
    "ch12": dict(
        doc_id="wang-shouzhi-world-graphic-design-ch12",
        parts=[
            "第12章_01_国际主义平面设计运动.md",
            "第12章_02_国际主义平面设计运动.md",
            "第12章_03_国际主义平面设计运动.md",
        ],
        title="第12章 国际主义平面设计运动",
        pages="未载",
        tag="wgd-ch12",
        series="world-graphic-design",
    ),
}


def spec(key: str) -> dict:
    item = dict(CHAPTERS[key])
    item["key"] = key
    item["source_paths"] = [SOURCE_DIR / name for name in item["parts"]]
    return item
