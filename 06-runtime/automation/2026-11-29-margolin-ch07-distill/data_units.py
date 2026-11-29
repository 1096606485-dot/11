# -*- coding: utf-8 -*-
"""Aggregate authored units and validate the distillation data set."""

from data_units_a import UNITS_A
from data_units_b import UNITS_B
from data_units_c import UNITS_C
from data_blocks import BLOCKS, RELATIONS, CLAIMS

UNITS = UNITS_A + UNITS_B + UNITS_C
UNIT_BY_SLUG = {u["slug"]: u for u in UNITS}

VALID_TYPES = {"person", "institution", "place", "work", "publication", "term", "procedure", "event"}
TYPE_DIR = {
    "person": "persons", "institution": "institutions", "place": "places", "work": "works",
    "publication": "publications", "term": "terms", "procedure": "procedures", "event": "events",
}


def validate_data() -> None:
    assert len(UNITS) == len(UNIT_BY_SLUG), "duplicate unit slug"
    for u in UNITS:
        assert u["type"] in VALID_TYPES, (u["slug"], u["type"])
        assert all(ch.isalnum() or ch == "-" for ch in u["slug"]), u["slug"]
        assert u["slug"] == u["slug"].lower(), u["slug"]
        assert "name_en" in u and u["name_en"], u["slug"]
        assert u.get("desc"), u["slug"]
        for key in ("title", "type", "core", "lines"):
            assert key in u, (u["slug"], key)
        s, e = u["lines"]
        assert 1 <= s <= e <= 640, (u["slug"], u["lines"])
    # block tiling
    assert BLOCKS[0]["start"] == 1, BLOCKS[0]
    assert BLOCKS[-1]["end"] == 640, BLOCKS[-1]
    for a, b in zip(BLOCKS, BLOCKS[1:]):
        assert b["start"] == a["end"] + 1, (a["id"], b["id"])
    for b in BLOCKS:
        assert b["end"] <= 640
        if b.get("status") == "excluded_with_reason":
            assert b.get("notes"), b["id"]
        if not b.get("cands") and not b.get("claims"):
            assert b.get("no_reason"), b["id"]
        for slug in b.get("cands") or []:
            assert slug in UNIT_BY_SLUG, (b["id"], slug)
    for src, rel, tgt, note, span in RELATIONS:
        assert src in UNIT_BY_SLUG, ("relation source", src)
        assert tgt in UNIT_BY_SLUG, ("relation target", tgt)
        assert note and span, (src, rel, tgt)
    for c in CLAIMS:
        for slug in c["supported_by"]:
            assert slug in UNIT_BY_SLUG, ("claim support", c["slug"], slug)
        assert c["span"] and c["statement"] and c["statement_en"], c["slug"]


if __name__ == "__main__":
    validate_data()
    from collections import Counter
    print("units", len(UNITS), Counter(u["type"] for u in UNITS))
    print("blocks", len(BLOCKS), "relations", len(RELATIONS), "claims", len(CLAIMS))
