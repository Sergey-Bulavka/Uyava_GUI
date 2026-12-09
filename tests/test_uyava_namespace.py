# Copyright 2026 Sergii V.Bulavka
# SPDX-License-Identifier: Apache-2.0

"""New canonical GUI Python imports preserve the existing runtime API."""

from pathlib import Path
import tomllib

import uyava_gui
from uyava_gui.backends import default_backend
from uyava_gui.layout import GUIRect


def test_canonical_namespace_exports_runtime():
    from uyava_gui.runtime import GUIRuntime, GUIWindow
    from uyava_gui.core import GUIError, GUIView

    assert uyava_gui.GUIRuntime is GUIRuntime
    assert uyava_gui.GUIWindow is GUIWindow
    assert uyava_gui.GUIError is GUIError
    assert uyava_gui.GUIView is GUIView

    assert len(uyava_gui.__all__) == len(set(uyava_gui.__all__))

    for name in uyava_gui.__all__:
        assert hasattr(uyava_gui, name), name

    assert default_backend.__module__ == "uyava_gui.backends"
    assert GUIRect.__module__ == "uyava_gui.layout"


def test_distribution_declares_single_namespace():
    root = Path(__file__).resolve().parents[1]

    metadata = tomllib.loads(
        (root / "pyproject.toml").read_text()
    )

    assert metadata["project"]["name"] == "uyava-gui"
    assert metadata["project"]["license"] == "Apache-2.0"
    assert metadata["project"]["license-files"] == ["LICENSE"]
    assert not any(c.startswith("License ::") for c in metadata["project"]["classifiers"])

    settings = metadata["tool"]["setuptools"]

    assert settings["packages"]["find"]["include"] == ["uyava_gui*"]
    assert set(settings["package-data"]) == {"uyava_gui"}

    assert Path(uyava_gui.__file__).with_name("py.typed").is_file()


def test_canonical_text_implementation():
    from uyava_gui import text_metrics, wrap_engine

    assert text_metrics.GUITextExtent.__module__ == "uyava_gui.text_metrics"
    assert text_metrics.GUITextMetrics.__module__ == "uyava_gui.text_metrics"
    assert text_metrics.snapshot_text_metrics.__module__ == "uyava_gui.text_metrics"
    assert wrap_engine.GUIWrappedText.__module__ == "uyava_gui.wrap_engine"

    wrapped = wrap_engine.wrap_text(
        "Uyava GUI", 90,
        measure_width=lambda value: len(value) * 5.0,
        line_height=14,
    )

    assert isinstance(wrapped, wrap_engine.GUIWrappedText)
    assert wrapped.lines == ("Uyava GUI",)


def test_ide_services_have_canonical_owners():
    from uyava_gui.ide_workspace_session import WorkspaceSession
    from uyava_gui.ide_core_persistent import PersistentCoreReader
    from uyava_gui.ide_project_runner import ProjectRunner
    from uyava_gui.ide_debug_process_client import DebugProcessClient
    from uyava_gui.ide_workspace_preview import attach_workspace

    for obj, module in (
        (WorkspaceSession, "ide_workspace_session"),
        (PersistentCoreReader, "ide_core_persistent"),
        (ProjectRunner, "ide_project_runner"),
        (DebugProcessClient, "ide_debug_process_client"),
        (attach_workspace, "ide_workspace_preview"),
    ):
        assert obj.__module__ == "uyava_gui." + module


def test_first_party_public_examples_use_canonical_gui_imports():
    examples = Path(__file__).resolve().parents[1] / "examples"
    for filename in (
        "adv_01_commands_smoke.py",
        "adv_02_tree_table_smoke.py",
        "adv_03_drag_dock_smoke.py",
        "adv_04_canvas_smoke.py",
        "adv_05_editor_smoke.py",
        "macos_smoke.py",
        "resources_smoke.py",
        "text_wrap_smoke.py",
        "showcase.py",
        "real_project_app.py",
    ):
        code = (examples / filename).read_text(encoding="utf-8")
        assert "from uyava_gui import" in code, filename
        assert not any(f"from {name} import" in code for name in ("pynix_gui", "zunyite_gui")), filename


def test_native_workspace_entrypoint_routes_core_run_debug_through_canonical_paths():
    root = Path(__file__).resolve().parents[1]
    source = (root / "examples" / "ide_native_v4.py").read_text(encoding="utf-8")
    for name in (
        "ide_workspace_session", "ide_workspace_preview", "ide_core_persistent",
        "ide_core_read_bridge", "ide_project_runner", "ide_debug_process_client",
        "ide_tooling_navigation", "ide_tooling_diagnostics", "ide_tooling_symbols",
    ):
        assert f"from uyava_gui.{name} import" in source, name
        assert not any(f"from {old}.{name} import" in source for old in ("pynix_gui", "zunyite_gui")), name


def test_canonical_imports_work_in_fresh_interpreter():
    import subprocess
    import sys

    code = (
        "import uyava_gui; "
        "from uyava_gui import wrap_engine, text_metrics; "
        "from uyava_gui.ide_project_runner import ProjectRunner; "
        "from uyava_gui.ide_debug_process_client import DebugProcessClient; "
        "assert wrap_engine.GUIWrappedText.__module__ == 'uyava_gui.wrap_engine'; "
        "assert text_metrics.GUITextMetrics.__module__ == 'uyava_gui.text_metrics'; "
        "assert ProjectRunner.__module__ == 'uyava_gui.ide_project_runner'; "
        "assert DebugProcessClient.__module__ == 'uyava_gui.ide_debug_process_client'"
    )

    result = subprocess.run(
        [sys.executable, "-c", code],
        cwd=Path(__file__).resolve().parents[1],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr


def test_workspace_session_owns_document_and_error_types():
    from uyava_gui.ide_workspace_session import (
        WorkspaceSession, WorkspaceDocument, WorkspaceError,
    )

    for cls in (WorkspaceSession, WorkspaceDocument, WorkspaceError):
        assert cls.__module__ == "uyava_gui.ide_workspace_session"

    assert issubclass(WorkspaceError, Exception)


def test_run_controller_exposes_error_and_subprocess_hook():
    import subprocess
    from uyava_gui import ide_project_runner

    assert ide_project_runner.ProjectRunner.__module__ == ide_project_runner.__name__
    assert ide_project_runner.RunError.__module__ == ide_project_runner.__name__
    assert issubclass(ide_project_runner.RunError, Exception)
    assert ide_project_runner.subprocess is subprocess


def test_persistent_core_and_snapshot_share_error_type():
    from uyava_gui import ide_core_persistent, ide_core_read_bridge

    assert ide_core_persistent.CoreSnapshotError is ide_core_read_bridge.CoreSnapshotError
    assert ide_core_read_bridge.CoreSnapshotError.__module__ == "uyava_gui.ide_core_read_bridge"
    assert ide_core_persistent.PersistentCoreReader.__module__ == "uyava_gui.ide_core_persistent"


def test_canonical_tooling_module_owners():
    import subprocess
    from uyava_gui import (
        ide_tooling_diagnostics,
        ide_tooling_navigation,
        ide_tooling_symbols,
    )

    for obj, module in (
        (ide_tooling_diagnostics.Problem, ide_tooling_diagnostics),
        (ide_tooling_diagnostics.DiagnosticSnapshot, ide_tooling_diagnostics),
        (ide_tooling_diagnostics.read_diagnostics, ide_tooling_diagnostics),
        (ide_tooling_navigation.query_navigation, ide_tooling_navigation),
        (ide_tooling_symbols.read_symbols, ide_tooling_symbols),
    ):
        assert obj.__module__ == module.__name__

    assert ide_tooling_symbols.subprocess is subprocess


def test_debugger_module_owns_classes_and_worker():
    import sys
    from uyava_gui import ide_debug_process_client as debug

    assert sys.modules[debug.__name__] is debug

    for cls in (debug.DebugProcessClient, debug.DebugClientError, debug._Worker):
        assert cls.__module__ == debug.__name__

    assert debug.DebugProcessClient.launch.__globals__["_Worker"] is debug._Worker


def test_debugger_worker_patch_is_visible_to_launch(tmp_path, monkeypatch):
    import uyava_gui.ide_debug_process_client as debug
    from uyava_gui.ide_debug_process_client import DebugProcessClient

    source = tmp_path / "main.uy"
    source.write_text("function main()\n    print(1)\n", encoding="utf-8")
    used = []

    class FakeWorker:
        def __init__(self, python, root):
            used.append(self)
            self.closed = False

        def start(self):
            pass

        def send(self, packet):
            assert packet["command"] == "launch"

        def receive(self):
            return {"protocol": "pynix-debug", "version": 1,
                    "event": "started", "state": "finished", "output": "1"}

        def close(self):
            self.closed = True

    monkeypatch.setattr(debug, "_Worker", FakeWorker)
    reply = DebugProcessClient(tmp_path, tmp_path / "compiler_python").launch("main.uy")
    assert reply["state"] == "finished"
    assert len(used) == 1 and used[0].closed


def test_debugger_and_workspace_import_order():
    import subprocess
    import sys

    for first, second in (
        ('uyava_gui.ide_debug_process_client', 'uyava_gui.ide_workspace_session'),
        ('uyava_gui.ide_workspace_session', 'uyava_gui.ide_debug_process_client'),
    ):
        code = (
            "import importlib, sys; "
            f"a = importlib.import_module({first!r}); "
            f"b = importlib.import_module({second!r}); "
            "assert a is not b; "
            "assert sys.modules[a.__name__] is a; "
            "assert sys.modules[b.__name__] is b; "
            "from uyava_gui.ide_debug_process_client import DebugProcessClient; assert DebugProcessClient.__module__ == 'uyava_gui.ide_debug_process_client'"
        )

        result = subprocess.run(
            [sys.executable, "-c", code],
            cwd=Path(__file__).resolve().parents[1],
            capture_output=True, text=True,
        )

        assert result.returncode == 0, (first, result.stderr)


def test_git_read_only_services_have_canonical_owners():
    from uyava_gui import ide_git_snapshot, ide_git_log

    for obj, module in (
        (ide_git_snapshot.GitSnapshot, ide_git_snapshot),
        (ide_git_snapshot.read_git_snapshot, ide_git_snapshot),
        (ide_git_log.GitLogError, ide_git_log),
        (ide_git_log.read_git_log, ide_git_log),
    ):
        assert obj.__module__ == module.__name__


def test_native_ide_uses_canonical_read_only_git_adapters():
    source = (Path(__file__).resolve().parents[1] / "examples/ide_native_v4.py").read_text(
        encoding="utf-8"
    )
    for name in ("ide_git_snapshot", "ide_git_log"):
        assert f"from uyava_gui.{name} import" in source
        assert not any(f"from {old}.{name} import" in source for old in ("pynix_gui", "zunyite_gui"))


def test_file_icon_registry_recognizes_source_files():
    from uyava_gui.ide_file_icons import ICON_TINT, file_icon_type

    assert file_icon_type("src/main.uy") in ICON_TINT
    assert file_icon_type("src/main.uy") != "file"
    assert file_icon_type("src/old.pnx") == "file"
    assert file_icon_type("src/old.uny") == "file"
    assert file_icon_type.__module__ == "uyava_gui.ide_file_icons"


def test_editor_lexer_and_preview_highlighting_use_canonical_exports():
    from uyava_gui.ide_syntax_highlight import Token, highlight_document
    from uyava_gui.ide_editor_lexer import EDITOR_LEXER_JS

    assert Token.__module__ == "uyava_gui.ide_syntax_highlight"
    assert highlight_document.__module__ == "uyava_gui.ide_syntax_highlight"

    assert "UYAVA_KEYWORDS" in EDITOR_LEXER_JS
    assert "PYNIX_KEYWORDS" not in EDITOR_LEXER_JS
    assert "window.uyavaHighlightTokens=tokenize;" in EDITOR_LEXER_JS

    preview_source = (
        Path(__file__).resolve().parents[1]
        / "uyava_gui/ide_workspace_preview.py"
    ).read_text(encoding="utf-8")

    assert "from uyava_gui.ide_editor_lexer import EDITOR_LEXER_JS" in preview_source
    assert "from uyava_gui.ide_syntax_highlight import highlight_document" in preview_source


def test_semantic_rename_keeps_compiler_query_patch_hook(monkeypatch):
    from uyava_gui import ide_semantic_rename as rename
    from uyava_gui.ide_tooling_navigation import query_navigation

    assert rename.RenamePlanError.__module__ == rename.__name__
    assert rename.query_navigation is query_navigation

    def replacement(*args, **kwargs):
        raise AssertionError("Test hook must not call the compiler")

    monkeypatch.setattr(rename, "query_navigation", replacement)

    assert rename.plan_semantic_rename.__globals__["query_navigation"] is replacement


def test_semantic_rename_and_navigation_import_order():
    import subprocess
    import sys

    for first, second in (
        ('uyava_gui.ide_semantic_rename', 'uyava_gui.ide_tooling_navigation'),
        ('uyava_gui.ide_tooling_navigation', 'uyava_gui.ide_semantic_rename'),
    ):
        code = (
            "import importlib, sys; "
            f"a = importlib.import_module({first!r}); "
            f"b = importlib.import_module({second!r}); "
            "assert a is not b; "
            "assert sys.modules[a.__name__] is a; "
            "assert sys.modules[b.__name__] is b; "
            'from uyava_gui import ide_semantic_rename, ide_tooling_navigation; assert ide_semantic_rename.query_navigation is ide_tooling_navigation.query_navigation'
        )

        result = subprocess.run(
            [sys.executable, "-c", code],
            cwd=Path(__file__).resolve().parents[1],
            capture_output=True, text=True,
        )

        assert result.returncode == 0, (first, result.stderr)
