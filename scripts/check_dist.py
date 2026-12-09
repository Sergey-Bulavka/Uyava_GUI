# Copyright 2026 Sergii V.Bulavka
# SPDX-License-Identifier: Apache-2.0

"""Verify canonical release artifacts without requiring a GUI display server."""

from __future__ import annotations

from email.parser import BytesParser
import pathlib
import subprocess
import sys
import tarfile
import tempfile
import venv
import zipfile


ROOT = pathlib.Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
REQUIRED = {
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
    "uyava_gui/assets/jetbrains_new_ui/manifest.json",
    "uyava_gui/assets/icons/uyava-file.png",
    "uyava_gui/assets/icons/uyava-terminal.svg",
    "uyava_gui/assets/icons/uyava-packages.svg",
}
# Retired namespace names are explicit negative acceptance cases, not aliases.
RETIRED_NAMESPACES = {"pynix_gui", "zunyite_gui"}
RETIRED_ASSETS = {
    "uyava_gui/assets/icons/pnx-file.png",
    "uyava_gui/assets/icons/pynix-terminal.svg",
    "uyava_gui/assets/icons/pynix-packages.svg",
}


def verify_paths(names):
    missing = REQUIRED - names
    if missing:
        raise SystemExit(f"Distribution missing: {sorted(missing)}")
    if names & RETIRED_ASSETS:
        raise SystemExit(f"Retired assets shipped: {sorted(names & RETIRED_ASSETS)}")
    roots = {name.split("/", 1)[0] for name in names}
    if roots & RETIRED_NAMESPACES:
        raise SystemExit(f"Retired namespaces shipped: {sorted(roots & RETIRED_NAMESPACES)}")


def verify_license(metadata):
    if metadata["License-Expression"] != "Apache-2.0":
        raise SystemExit("Wrong SPDX license expression")
    if "LICENSE" not in metadata.get_all("License-File", []):
        raise SystemExit("Missing LICENSE metadata")
    if any(c.startswith("License ::") for c in metadata.get_all("Classifier", [])):
        raise SystemExit("Retired license classifier shipped")


def verify_wheel(wheel):
    with zipfile.ZipFile(wheel) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)):
            raise SystemExit("Wheel has duplicate members")
        verify_paths(set(names))
        metadata = [name for name in names if name.endswith(".dist-info/METADATA")]
        if len(metadata) != 1:
            raise SystemExit("Expected one wheel metadata record")
        record = BytesParser().parsebytes(archive.read(metadata[0]))
        if record["Name"] != "uyava-gui":
            raise SystemExit("Wrong wheel distribution identity")
        verify_license(record)
        license_path = metadata[0].rsplit("/", 1)[0] + "/licenses/LICENSE"
        if license_path not in names or archive.read(license_path) != (ROOT / "LICENSE").read_bytes():
            raise SystemExit("Wheel LICENSE missing or changed")


def verify_sdist(sdist):
    with tarfile.open(sdist, "r:gz") as archive:
        files = [member.name for member in archive.getmembers() if member.isfile()]
        roots = {name.split("/", 1)[0] for name in files}
        if len(roots) != 1 or any("/" not in name for name in files):
            raise SystemExit("Expected a single sdist root directory")
        verify_paths({name.split("/", 1)[1] for name in files})
        root = next(iter(roots))
        metadata = archive.extractfile(root + "/PKG-INFO")
        license_file = archive.extractfile(root + "/LICENSE")
        if metadata is None or license_file is None:
            raise SystemExit("Missing sdist metadata or LICENSE")
        verify_license(BytesParser().parsebytes(metadata.read()))
        if license_file.read() != (ROOT / "LICENSE").read_bytes():
            raise SystemExit("Sdist LICENSE changed")


def main():
    wheels = sorted(DIST.glob("uyava_gui-*.whl"))
    sdists = sorted(DIST.glob("uyava_gui-*.tar.gz"))
    if len(wheels) != 1 or len(sdists) != 1:
        raise SystemExit("Expected exactly one Uyava GUI wheel and one sdist")
    verify_wheel(wheels[0])
    verify_sdist(sdists[0])
    with tempfile.TemporaryDirectory() as folder:
        work = pathlib.Path(folder)
        environment = work / "venv"
        # Keep already-installed platform dependencies accessible, but verify
        # that the GUI itself was imported from this new environment.
        venv.EnvBuilder(with_pip=True, system_site_packages=True).create(environment)
        python = environment / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
        subprocess.run(
            [str(python), "-m", "pip", "install", "--no-index", "--no-deps",
             "--force-reinstall", str(wheels[0])],
            cwd=work, check=True, stdout=subprocess.DEVNULL,
        )
        subprocess.run(
            [str(python), "-I", "-c", """
import sys
from pathlib import Path
from importlib.metadata import distribution
import uyava_gui
from uyava_gui.runtime import GUIRuntime, GUIWindow
from uyava_gui.core import GUIError
from uyava_gui.wrap_engine import GUIWrappedText, wrap_text
from uyava_gui.ide_workspace_session import WorkspaceSession
from uyava_gui.ide_debug_process_client import DebugProcessClient, _Worker

prefix = Path(sys.prefix).resolve()
assert Path(uyava_gui.__file__).resolve().is_relative_to(prefix)
package = distribution("uyava-gui")
assert Path(package.locate_file("uyava_gui/__init__.py")).resolve() == Path(uyava_gui.__file__).resolve()
assert package.version == uyava_gui.__version__.replace("-dev", ".dev0")
assert uyava_gui.GUIRuntime is GUIRuntime
assert uyava_gui.GUIWindow is GUIWindow
assert uyava_gui.GUIError is GUIError
assert len(uyava_gui.__all__) == len(set(uyava_gui.__all__)) == 145
assert all(hasattr(uyava_gui, name) for name in uyava_gui.__all__)
assert GUIWrappedText.__module__ == "uyava_gui.wrap_engine"
assert isinstance(wrap_text("Uyava", 100, measure_width=len, line_height=14), GUIWrappedText)
assert WorkspaceSession.__module__ == "uyava_gui.ide_workspace_session"
assert DebugProcessClient.__module__ == "uyava_gui.ide_debug_process_client"
assert DebugProcessClient.launch.__globals__["_Worker"] is _Worker
"""],
            cwd=work, check=True,
        )
    print("Distribution structure and isolated wheel import: PASS")


if __name__ == "__main__":
    main()
