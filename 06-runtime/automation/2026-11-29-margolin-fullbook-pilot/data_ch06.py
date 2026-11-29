# -*- coding: utf-8 -*-
"""Chapter 6 aggregate: blocks, units, relations, claims."""

from data_ch06_blocks import BLOCKS
from data_ch06_units_a import UNITS_A
from data_ch06_units_b import UNITS_B
from data_ch06_units_c import UNITS_C
from data_ch06_units_d import UNITS_D

CHAPTER = dict(
    key="ch06",
    doc_id="2015-margolin-world-history-design-ch06",
    source_file="02-sources/2015-margolin-world-history-design-ch06/original.md",
    title="第6章 欧洲文艺复兴与奥斯曼帝国",
    volume="1",
    pages="115–158",
    tag="vol1-ch06",
    total_lines=736,
    image_refs=37,
    citation=("维克多·马格林：《世界设计史》第一卷，王树良等译，南京：江苏凤凰美术出版社，出版年未载，"
              "第6章，pp. 115–158；原文 Victor Margolin, *World History of Design*, vol. 1 "
              "(London: Bloomsbury Academic, 2015)."),
)

UNITS = UNITS_A + UNITS_B + UNITS_C + UNITS_D
UNIT_BY_SLUG = {u["slug"]: u for u in UNITS}

from data_ch06_relations import RELATIONS, CLAIMS  # noqa: E402
