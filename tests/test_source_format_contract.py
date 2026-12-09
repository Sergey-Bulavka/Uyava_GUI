"""Canonical language format boundaries; retired names are negative fixtures."""

from pathlib import Path

import pytest

from uyava_gui.ide_project_runner import ProjectRunner, RunError
from uyava_gui.ide_tooling_navigation import query_navigation
from uyava_gui.ide_tooling_diagnostics import read_diagnostics
from uyava_gui.ide_tooling_symbols import read_symbols
from uyava_gui.ide_debug_process_client import DebugProcessClient, DebugClientError
from uyava_gui.ide_file_icons import file_icon_type


@pytest.mark.parametrize("manifest", ["pynix.toml", "zunyite.toml"])
def test_retired_manifests_are_not_project_discovery_candidates(tmp_path, manifest):
    (tmp_path / manifest).write_text("[project]\nname='old'\n", encoding="utf-8")
    python = tmp_path / "python"
    python.touch()
    with pytest.raises(RunError, match="uyava.toml"):
        ProjectRunner(tmp_path, python).start()
    assert "uyava.toml" in read_diagnostics(tmp_path, python).error
    assert read_symbols(tmp_path, python)["symbols"] == []
    assert read_symbols(tmp_path, python)["error"]


@pytest.mark.parametrize("suffix", [".pnx", ".uny"])
def test_existing_retired_source_does_not_launch_language_actions(tmp_path, suffix):
    source = tmp_path / ("old" + suffix)
    source.write_text("function main()\n    pass\n", encoding="utf-8")
    python = tmp_path / "python"
    python.touch()
    with pytest.raises(RunError, match=r"\.uy"):
        ProjectRunner(tmp_path, python).start(source=source.name)
    with pytest.raises(ValueError, match=r"\.uy"):
        query_navigation(tmp_path, python, "definition", source.name, 1, 1)
    with pytest.raises(DebugClientError):
        DebugProcessClient(tmp_path, python).launch(source.name)
    assert file_icon_type(source.name) == "file"
