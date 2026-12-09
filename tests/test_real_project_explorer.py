# Copyright 2026 Sergii V.Bulavka
# SPDX-License-Identifier: Apache-2.0

"""Filesystem contract tests; no native GUI backend required."""

from pathlib import Path
import pytest

from examples.project_explorer import ProjectExplorer, ProjectExplorerError


@pytest.fixture
def project(tmp_path):
    (tmp_path / "src" / "ui").mkdir(parents=True)
    (tmp_path / "tests").mkdir()
    (tmp_path / "src" / "main.uy").write_text("print(1)\n", encoding="utf-8")
    (tmp_path / "src" / "ui" / "view.uy").write_text("print(2)\n", encoding="utf-8")
    (tmp_path / "README.md").write_text("Example", encoding="utf-8")
    return ProjectExplorer(tmp_path)


def test_directory_first_sort_and_direct_children_only(project):
    assert [entry.name for entry in project.entries()] == ["src", "tests", "README.md"]
    assert [entry.name for entry in project.entries("src")] == ["ui", "main.uy"]


def test_single_selection_does_not_navigate(project):
    assert project.select("src")
    assert project.folder == ""
    assert project.open() is None
    assert project.folder == "src"
    assert project.selected is None


def test_folder_navigation_and_open_source_file(project):
    project.open("src")
    assert project.select("src/main.uy")
    assert project.folder == "src"
    assert project.open() == "src/main.uy"
    assert project.folder == "src"
    assert project.last_opened == "src/main.uy"
    assert project.read_source("src/main.uy") == "print(1)\n"
    assert project.up()
    assert project.folder == ""
    assert not project.up()


def test_missing_or_stale_selection_cannot_open(project):
    assert not project.select("src/main.uy")
    assert project.open("src/main.uy") is None
    assert project.last_opened is None
    assert project.folder == ""


def test_recursive_tree_is_bounded(project):
    shallow = ProjectExplorer(project.root, max_depth=1)
    tree = shallow.tree()
    assert len(tree) == 3
    src = next(children for entry, children in tree if entry.name == "src")
    assert src == []
    deep = project.tree()
    src = next(children for entry, children in deep if entry.name == "src")
    assert [entry.name for entry, _ in src] == ["ui", "main.uy"]


def test_symlinks_are_hidden_and_cannot_escape(project, tmp_path):
    outside = tmp_path.parent / (tmp_path.name + "-outside.uy")
    outside.write_text("secret", encoding="utf-8")
    (project.root / "outside.uy").symlink_to(outside)
    (project.root / "loop").symlink_to(project.root, target_is_directory=True)
    assert "outside.uy" not in [entry.name for entry in project.entries()]
    assert "loop" not in [entry.name for entry in project.entries()]
    with pytest.raises(ProjectExplorerError):
        project.read_source("outside.uy")
    with pytest.raises(ProjectExplorerError):
        project.entries("../")


def test_read_source_validations(project):
    with pytest.raises(ProjectExplorerError):
        project.read_source("README.md")
    with pytest.raises(ProjectExplorerError):
        project.read_source("src/main.uy", max_bytes=2)
    (project.root / "src" / "invalid.uy").write_bytes(bytes([0xff, 0xfe]))
    with pytest.raises(ProjectExplorerError):
        project.read_source("src/invalid.uy")


def test_missing_project_is_controlled(tmp_path):
    with pytest.raises(ProjectExplorerError):
        ProjectExplorer(tmp_path / "missing")
    with pytest.raises(ProjectExplorerError):
        ProjectExplorer(tmp_path / "other.uy")


def test_invalid_depth(tmp_path):
    with pytest.raises(ValueError):
        ProjectExplorer(tmp_path, max_depth=0)


def test_canonical_source_is_readable_and_retired_formats_are_rejected(project):
    modern = project.root / "src" / "modern.uy"
    modern.write_text('function main()\n    print("Uyava")\n', encoding="utf-8")
    expected = modern.read_text(encoding="utf-8")
    assert project.read_source("src/modern.uy") == expected
    assert project.read_source("src/main.uy") == "print(1)\n"
    for name in ("retired.pnx", "retired.uny"):
        (project.root / "src" / name).write_text(expected, encoding="utf-8")
        with pytest.raises(ProjectExplorerError, match=r"Only \.uy"):
            project.read_source("src/" + name)
    with pytest.raises(ProjectExplorerError, match=r"Only \.uy"):
        project.read_source("README.md")
