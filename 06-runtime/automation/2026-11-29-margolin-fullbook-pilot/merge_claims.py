# -*- coding: utf-8 -*-
"""Merge chapter claims into the shared registry, one chapter at a time."""

from __future__ import annotations

import argparse
import importlib
import json
import sys
from pathlib import Path

WP = Path(__file__).resolve().parent
sys.path.insert(0, str(WP))
import render_units  # noqa: E402


def main(keys: list[str]) -> None:
    report = {}
    for key in keys:
        data = importlib.import_module(f"data_{key}")
        total, added = render_units.merge_claims(data)
        report[key] = {"added": added, "total": total}
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("chapters", nargs="+")
    main(parser.parse_args().chapters)
