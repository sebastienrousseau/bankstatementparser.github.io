# SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/post-build.py helpers."""

import importlib.util
import json
from pathlib import Path

import pytest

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


def test_redirects_file_lists_both_forms_with_a_301(tmp_path, monkeypatch):
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / "redirects.json").write_text(json.dumps({"/old/": "/new/"}))
    (tmp_path / "out").mkdir()
    monkeypatch.chdir(tmp_path)
    assert post_build.write_redirects("out") == 1
    assert (tmp_path / "out" / "_redirects").read_text().splitlines() == [
        "/old /new/ 301",
        "/old/ /new/ 301",
    ]


def test_redirect_from_a_built_page_is_refused(tmp_path, monkeypatch):
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / "redirects.json").write_text(json.dumps({"/old/": "/new/"}))
    (tmp_path / "out" / "old").mkdir(parents=True)
    (tmp_path / "out" / "old" / "index.html").write_text("page")
    monkeypatch.chdir(tmp_path)
    with pytest.raises(SystemExit):
        post_build.write_redirects("out")


def test_remove_unserved_drops_generator_files_and_ignores_repo_docs(tmp_path):
    out = tmp_path / "out"
    (out / ".ssg").mkdir(parents=True)
    for name in ("CNAME", "_headers", ".ssg-plugin-cache.json", "index.html"):
        (out / name).write_text("x")
    post_build.remove_unserved(str(out))
    assert sorted(p.name for p in out.iterdir()) == [".assetsignore", "index.html"]
    assert (out / ".assetsignore").read_text().split() == [
        "ARCHITECTURE.md",
        "adr",
        "packaging.md",
        "releases",
    ]
