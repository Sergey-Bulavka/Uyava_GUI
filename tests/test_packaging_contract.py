# Copyright 2026 Sergii V.Bulavka
# SPDX-License-Identifier: Apache-2.0

from pathlib import Path
import tomllib

import uyava_gui
from uyava_gui import GUIRuntime
from uyava_gui.backends import default_backend


def test_package_version_matches_pyproject_component_version():
    pyproject = Path(__file__).resolve().parents[1] / "pyproject.toml"
    data = tomllib.loads(pyproject.read_text(encoding="utf-8"))

    package_version = uyava_gui.__version__.replace("-dev", ".dev0")
    assert package_version == data["project"]["version"]


def test_typed_package_marker_is_present():
    marker = Path(uyava_gui.__file__).with_name("py.typed")
    assert marker.is_file()


def test_default_runtime_uses_platform_backend_selector(monkeypatch):
    import uyava_gui.backends

    sentinel = object()
    monkeypatch.setattr(uyava_gui.backends, "default_backend", lambda: sentinel)

    runtime = GUIRuntime.default()

    assert runtime.backend is sentinel


def test_unknown_platform_has_no_native_default_backend():
    assert default_backend(platform_name="unknown") is None


def test_public_export_manifest_is_complete_and_duplicate_free():
    assert len(uyava_gui.__all__) == len(set(uyava_gui.__all__))
    for name in uyava_gui.__all__:
        assert hasattr(uyava_gui, name), name


def test_declared_status_is_not_mistaken_for_stable_release():
    pyproject = Path(__file__).resolve().parents[1] / "pyproject.toml"
    metadata = tomllib.loads(pyproject.read_text(encoding="utf-8"))["project"]
    assert ".dev" in metadata["version"]
    assert uyava_gui.__version__.endswith("-dev")
    assert "Development Status :: 2 - Pre-Alpha" in metadata["classifiers"]
