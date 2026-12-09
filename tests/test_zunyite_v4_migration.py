"""Zunyite Workspace V4 source-convention migration checks."""

from pathlib import Path

from uyava_gui.ide_file_icons import file_icon_type
from uyava_gui.ide_workspace_preview import workspace_bootstrap
from uyava_gui.ide_workspace_session import WorkspaceSession
from uyava_gui.ide_project_runner import ProjectRunner


def test_canonical_extension_has_language_icon_and_retired_formats_do_not():
    assert file_icon_type("src/main.uy") == "pynix"
    assert file_icon_type("src/main.uny") == "file"
    assert file_icon_type("src/main.pnx") == "file"


def test_workspace_generates_uy_source_actions(tmp_path: Path):
    (tmp_path / "main.uy").write_text("function main()\\n    pass\\n", encoding="utf-8")
    page = workspace_bootstrap(WorkspaceSession(tmp_path))
    assert "new_file.uy" in page
    assert "New .uy" in page
    assert "main.uy" in page


def test_project_runner_constructs_canonical_project_context(tmp_path: Path):
    (tmp_path / "uyava.toml").write_text('[project]\\nname = "demo"\\n', encoding="utf-8")
    (tmp_path / "main.uy").write_text("function main()\\n    pass\\n", encoding="utf-8")
    compiler_python = tmp_path / "python"
    compiler_python.touch()
    runner = ProjectRunner(tmp_path, compiler_python)
    assert runner.root == tmp_path.resolve()
