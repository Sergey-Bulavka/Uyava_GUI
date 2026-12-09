"""Reject retired provider identities and unsupported protocol versions."""
import json
from types import SimpleNamespace

import pytest

from uyava_gui.ide_debug_process_client import DebugClientError, _Worker
from uyava_gui.ide_semantic_rename import RenamePlanError, plan_semantic_rename
from uyava_gui.ide_tooling_diagnostics import read_diagnostics
from uyava_gui.ide_tooling_navigation import query_navigation
from uyava_gui.ide_tooling_symbols import read_symbols


@pytest.mark.parametrize("protocol,version", [
    ("pynix-tooling", 1), ("zunyite-tooling", 1), ("uyava-tooling", 2),
])
def test_tooling_rejects_incompatible_provider(tmp_path, monkeypatch, protocol, version):
    (tmp_path / "uyava.toml").write_text("[project]\n", encoding="utf-8")
    (tmp_path / "main.uy").write_text("function main()\n", encoding="utf-8")
    python = tmp_path / "python"
    python.touch()

    def run(cmd, **kwargs):
        kind = cmd[4]
        payload = {"protocol": protocol, "version": version, "kind": kind,
                   "diagnostics": [], "symbols": []}
        return SimpleNamespace(returncode=0, stdout=json.dumps(payload))

    monkeypatch.setattr("subprocess.run", run)
    diagnostics = read_diagnostics(tmp_path, python)
    assert not diagnostics.problems and "protocol" in diagnostics.error
    symbols = read_symbols(tmp_path, python)
    assert symbols["symbols"] == [] and "protocol" in symbols["error"]
    navigation = query_navigation(tmp_path, python, "definition", "main.uy", 1, 1)
    assert "protocol" in navigation["error"]

    monkeypatch.setattr("uyava_gui.ide_semantic_rename.query_navigation",
                        lambda *args, **kwargs: {"protocol": protocol,
                                                "version": version,
                                                "kind": "references"})
    with pytest.raises(RenamePlanError, match="protocol"):
        plan_semantic_rename(tmp_path, python, "main.uy", 1, 1, "renamed")


@pytest.mark.parametrize("protocol,version", [
    ("pynix-debug", 1), ("zunyite-debug", 1), ("uyava-debug", 2),
])
def test_debugger_rejects_incompatible_provider(tmp_path, protocol, version):
    worker = _Worker(tmp_path / "python", tmp_path)
    packet = {"protocol": protocol, "version": version, "event": "ready"}
    worker._pending.extend(json.dumps(packet).encode("utf-8") + b"\n")
    with pytest.raises(DebugClientError, match="Unexpected debugger protocol"):
        worker.receive()
