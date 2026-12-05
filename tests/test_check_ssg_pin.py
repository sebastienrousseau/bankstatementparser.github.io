# SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""scripts/check_ssg_pin.py: mise.toml, the workflows and docs/ agree."""

import json

import check_ssg_pin
import pytest


def make_repo(root, pin="0.0.77", workflow="SSG_VERSION: 0.0.77", built="0.0.77"):
    (root / "mise.toml").write_text(f'[tools]\n"cargo:ssg" = "{pin}"\n')
    (root / ".github" / "workflows").mkdir(parents=True)
    (root / ".github" / "workflows" / "release.yml").write_text(f"env:\n  {workflow}\n")
    if built:
        (root / "docs").mkdir()
        sbom = {"metadata": {"tools": [{"name": "ssg", "version": built}]}}
        (root / "docs" / "sbom.cdx.json").write_text(json.dumps(sbom))


@pytest.mark.parametrize("workflow", ["SSG_VERSION: 0.0.77", 'SSG_VERSION: "0.0.77"'])
def test_agreeing_pins_pass(tmp_path, monkeypatch, workflow):
    make_repo(tmp_path, workflow=workflow)
    monkeypatch.chdir(tmp_path)
    assert check_ssg_pin.main(["--offline"]) == 0


def test_workflow_installing_another_version_fails(tmp_path, monkeypatch, capsys):
    make_repo(tmp_path, workflow="SSG_VERSION: 0.0.76")
    monkeypatch.chdir(tmp_path)
    assert check_ssg_pin.main(["--offline"]) == 1
    assert "release.yml installs ssg 0.0.76" in capsys.readouterr().out


def test_docs_built_by_another_version_fails(tmp_path, monkeypatch):
    make_repo(tmp_path, built="0.0.76")
    monkeypatch.chdir(tmp_path)
    assert check_ssg_pin.main(["--offline"]) == 1


def test_unbuilt_docs_are_skipped(tmp_path, monkeypatch):
    make_repo(tmp_path, built=None)
    monkeypatch.chdir(tmp_path)
    assert check_ssg_pin.main(["--offline"]) == 0


def test_pin_behind_the_latest_release_fails(tmp_path, monkeypatch):
    make_repo(tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(check_ssg_pin, "latest", lambda: "0.0.78")
    assert check_ssg_pin.main([]) == 1
