# -*- coding: utf-8 -*-
"""Chapter 20 aggregate: blocks, units, relations, claims."""

from data_ch20_blocks import BLOCKS
from data_ch20_units_a import UNITS_A
from data_ch20_units_b import UNITS_B

CHAPTER = dict(
    key="ch20",
    doc_id="2017-margolin-world-history-design-ch20",
    source_file="02-sources/2017-margolin-world-history-design-ch20/original.md",
    title="第20章 苏联",
    volume="2",
    pages="019–052",
    tag="vol2-ch20",
    total_lines=429,
    image_refs=19,
    citation=("维克多·马格林：《世界设计史》第二卷，王树良等译，南京：江苏凤凰美术出版社，出版年未载，"
              "第20章，pp. 019–052；原文 Victor Margolin, *World History of Design*, vol. 2 "
              "(London: Bloomsbury Academic, 2017)."),
)

UNITS = UNITS_A + UNITS_B
UNIT_BY_SLUG = {u["slug"]: u for u in UNITS}

from data_ch20_relations import RELATIONS, CLAIMS  # noqa: E402
