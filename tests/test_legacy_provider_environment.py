"""Selected provider environment must not drift to a sibling or global Python."""
import os
from pathlib import Path

import pytest

from uyava_gui._legacy_provider import legacy_process_environment
from uyava_gui.ide_core_persistent import PersistentCoreReader


def test_explicit_venv_checkout_wins_over_ambient_pythonpath(tmp_path, monkeypatch):
    root = tmp_path / "custom-legacy"
    python = root / ".venv" / "bin" / "python"
    python.parent.mkdir(parents=True)
    (root / "compiler").mkdir()
    (root / "compiler" / "__main__.py").touch()
    (root / "pyproject.toml").write_text('[project]\nname = "uyava-legacy"\n')
    base = tmp_path / "global-python"
    base.touch()
    try:
        python.symlink_to(base)
    except OSError:
        pytest.skip("Symlinks unavailable")
    monkeypatch.setenv("PYTHONPATH", str(tmp_path / "old-checkout"))
    monkeypatch.setenv("PATH", "/original")
    env = legacy_process_environment(python)
    assert env["PYTHONPATH"] == str(root)
    assert env["PATH"].split(os.pathsep)[0] == str(python.parent)
    assert os.environ["PYTHONPATH"] == str(tmp_path / "old-checkout")
    reader = PersistentCoreReader(tmp_path, tmp_path, python)
    assert reader.compiler_python == python
    assert reader.compiler_python != base


def test_unrelated_checkout_not_added_to_provider_environment(tmp_path, monkeypatch):
    (tmp_path / "compiler").mkdir()
    (tmp_path / "compiler" / "__main__.py").touch()
    (tmp_path / "pyproject.toml").write_text('[project]\nname = "not-the-legacy-provider"\n')
    monkeypatch.setenv("PYTHONPATH", "/old")
    env = legacy_process_environment(tmp_path / ".venv" / "bin" / "python")
    assert "PYTHONPATH" not in env


def test_legacy_interpreter_selection_is_explicit_and_never_uses_native(tmp_path, monkeypatch):
    from uyava_gui._legacy_provider import select_legacy_python

    monkeypatch.delenv("UYAVA_LEGACY_PYTHON", raising=False)
    monkeypatch.delenv("UYAVA_LEGACY_ROOT", raising=False)
    bindir = "Scripts" if os.name == "nt" else "bin"
    executable = "python.exe" if os.name == "nt" else "python"
    for name in ("Uyava", "PYNIX", "Zunyite", "project"):
        candidate = tmp_path / name / ".venv" / bindir / executable
        candidate.parent.mkdir(parents=True)
        candidate.touch()
    expected = tmp_path / "Uyava-Legacy" / ".venv" / bindir / executable
    assert select_legacy_python(tmp_path) == expected
    assert not expected.exists()
    custom_root = tmp_path / "custom-legacy"
    monkeypatch.setenv("UYAVA_LEGACY_ROOT", str(custom_root))
    assert select_legacy_python(tmp_path) == custom_root / ".venv" / bindir / executable
    configured = tmp_path / "configured-python"
    monkeypatch.setenv("UYAVA_LEGACY_PYTHON", str(configured))
    assert select_legacy_python(tmp_path) == configured
    explicit = tmp_path / "explicit-python"
    assert select_legacy_python(tmp_path, explicit) == explicit


def test_all_language_adapters_use_selected_environment(tmp_path, monkeypatch):
    import json
    from types import SimpleNamespace
    from uyava_gui.ide_tooling_diagnostics import read_diagnostics
    from uyava_gui.ide_tooling_navigation import query_navigation
    from uyava_gui.ide_tooling_symbols import read_symbols
    from uyava_gui.ide_terminal_sessions import PynixCommandConsole
    from uyava_gui.ide_project_runner import ProjectRunner

    root = tmp_path / "legacy"
    python = root / ".venv" / "bin" / "python"
    python.parent.mkdir(parents=True)
    python.touch()
    (root / "compiler").mkdir()
    (root / "compiler" / "__main__.py").touch()
    (root / "pyproject.toml").write_text('[project]\nname = "uyava-legacy"\n')
    project = tmp_path / "project"
    project.mkdir()
    (project / "uyava.toml").touch()
    (project / "main.uy").touch()
    monkeypatch.setenv("PYTHONPATH", "/unrelated")
    calls = []

    def verify(command, **kwargs):
        assert command[0] == str(python)
        assert kwargs["env"]["PYTHONPATH"] == str(root)
        assert kwargs["env"]["PATH"].split(os.pathsep)[0] == str(python.parent)
        calls.append(command)

    def run(command, **kwargs):
        verify(command, **kwargs)
        kind = command[4] if command[3] == "tooling" else None
        packet = {"protocol": "uyava-tooling", "version": 1, "kind": kind,
                  "diagnostics": [], "symbols": []}
        return SimpleNamespace(returncode=0, stdout=json.dumps(packet), stderr="")

    monkeypatch.setattr("subprocess.run", run)
    assert not read_diagnostics(project, python).error
    assert not query_navigation(project, python, "definition", "main.uy", 1, 1).get("error")
    assert not read_symbols(project, python).get("error")
    assert "uyava-tooling" in PynixCommandConsole(project, python).execute("run main.uy")

    def popen(command, **kwargs):
        verify(command, **kwargs)
        return SimpleNamespace(poll=lambda: 0)

    monkeypatch.setattr("subprocess.Popen", popen)
    ProjectRunner(project, python).start()
    assert len(calls) == 5
