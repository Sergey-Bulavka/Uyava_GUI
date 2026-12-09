# Copyright 2026 Sergii V.Bulavka
# SPDX-License-Identifier: Apache-2.0

"""Verify release artifacts without requiring a GUI display server."""

from __future__ import annotations

import pathlib
import subprocess
import sys
import tarfile
import tempfile
import venv
import zipfile


ROOT = pathlib.Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
REQUIRED = {"uyava_gui/__init__.py", "uyava_gui/core.py",
            "uyava_gui/runtime.py", "uyava_gui/py.typed",
            "uyava_gui/__init__.py", "uyava_gui/core.py",
            "uyava_gui/runtime.py", "uyava_gui/py.typed",
            "uyava_gui/wrap_engine.py", "uyava_gui/text_metrics.py",
            "uyava_gui/ide_core_persistent.py",
            "uyava_gui/ide_workspace_session.py",
            "uyava_gui/ide_project_runner.py",
            "uyava_gui/ide_debug_process_client.py",
            "uyava_gui/ide_git_snapshot.py", "uyava_gui/ide_git_log.py",
            "uyava_gui/ide_file_icons.py",
            "uyava_gui/ide_syntax_highlight.py",
            "uyava_gui/ide_editor_lexer.py",
            "uyava_gui/ide_semantic_rename.py",
            "uyava_gui/assets/jetbrains_new_ui/manifest.json"}


def main():
    wheels = list(DIST.glob("uyava_gui-*.whl"))
    sdists = list(DIST.glob("uyava_gui-*.tar.gz"))
    if len(wheels) != 1 or len(sdists) != 1:
        raise SystemExit("Expected exactly one Zunyite GUI wheel and one sdist")
    with zipfile.ZipFile(wheels[0]) as archive:
        missing = REQUIRED - set(archive.namelist())
        if missing:
            raise SystemExit(f"Wheel missing: {sorted(missing)}")
    with tarfile.open(sdists[0], "r:gz") as archive:
        names = archive.getnames()
        for name in REQUIRED:
            if not any(path.endswith("/" + name) for path in names):
                raise SystemExit(f"sdist missing: {name}")
    with tempfile.TemporaryDirectory() as folder:
        # System site-packages allows CI's already-installed platform backend
        # dependencies to remain available without downloading them twice.
        venv.EnvBuilder(with_pip=True, system_site_packages=True).create(folder)
        python = pathlib.Path(folder) / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
        subprocess.run(
            [str(python), "-m", "pip", "install", "--no-deps", str(wheels[0])],
            check=True, stdout=subprocess.DEVNULL,
        )
        subprocess.run(
            [str(python), "-c",
             "import uyava_gui, uyava_gui; "
             "assert uyava_gui.GUIRuntime is uyava_gui.GUIRuntime; "
             "assert uyava_gui.__version__ == uyava_gui.__version__; "
             "from uyava_gui.wrap_engine import GUIWrappedText; "
             "from uyava_gui.wrap_engine import GUIWrappedText as OldWrappedText; "
             "assert GUIWrappedText is OldWrappedText; "
             "from uyava_gui.ide_workspace_session import WorkspaceSession; "
             "from uyava_gui.ide_workspace_session import WorkspaceSession as OldWorkspace; "
             "assert WorkspaceSession is OldWorkspace; "
             "import uyava_gui.ide_debug_process_client as DebugNew; "
             "import uyava_gui.ide_debug_process_client as DebugLegacy; "
             "assert DebugNew is DebugLegacy; "
             "assert DebugNew._Worker is DebugLegacy._Worker"],
            check=True,
        )
    print("Distribution structure and wheel import: PASS")


if __name__ == "__main__":
    main()
