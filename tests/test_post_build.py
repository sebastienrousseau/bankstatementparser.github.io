# SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/post-build.py helpers."""

import importlib.util
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "post_build", Path(__file__).resolve().parents[1] / "scripts" / "post-build.py"
)
post_build = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(post_build)

REGION = 'role="region" aria-label="Table, scrollable horizontally"'


def test_single_table_keeps_its_label():
    html = f"<h2>A</h2><div {REGION}></div>"
    assert post_build.label_table_regions(html) == html


def test_tables_are_named_after_the_heading_above_them():
    html = (
        f'<h2 id="x">Input <a href="#x">#</a></h2><div {REGION}></div>'
        f"<h3>Output &amp; more</h3><div {REGION}></div><div {REGION}></div>"
    )
    labels = [
        part.split('"')[0]
        for part in post_build.label_table_regions(html).split('aria-label="')[1:]
    ]
    assert labels == [
        "Input #, table, scrollable horizontally",
        "Output &amp; more, table, scrollable horizontally",
        "Output &amp; more 2, table, scrollable horizontally",
    ]


def test_tables_before_any_heading_are_named_table():
    html = f"<div {REGION}></div><div {REGION}></div>"
    out = post_build.label_table_regions(html)
    assert 'aria-label="Table, table' in out and 'aria-label="Table 2, table' in out
