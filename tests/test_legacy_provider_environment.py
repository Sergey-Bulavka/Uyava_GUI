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
