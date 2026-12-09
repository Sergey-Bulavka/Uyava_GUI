"""Canonical naming guard for active macOS IDE acceptance launchers.

Retired format literals are retained only as negative acceptance cases.
"""
from pathlib import Path
import shutil
import subprocess

import pytest


ROOT = Path(__file__).resolve().parents[1]
CANONICAL_SCRIPTS = (
    "test_editor_block2.sh",
    "test_editor_block3.sh",
    "test_m4_core_recovery.sh",
    "accept_workspace_interactive.sh",
    "run_ide_workspace.sh",
)


@pytest.mark.parametrize("script_name", CANONICAL_SCRIPTS)
def test_active_launcher_uses_canonical_uyava_names(script_name):
    source = (ROOT / "scripts" / script_name).read_text(encoding="utf-8")
    assert "/Users/morphey/" not in source
    assert "/PYNIX/" not in source and "/PYNIX_IDE" not in source
    assert "/Zunyite/" not in source and "/Zunyite_IDE" not in source
    assert "ZUNYITE_COMPILER_" not in source and "ZUNYITE_IDE_" not in source
    assert "pynix.toml" not in source and "zunyite.toml" not in source
    assert ".pnx" not in source and ".uny" not in source
    if script_name.startswith("test_"):
        assert "uyava.toml" in source
        assert ".uy" in source
        assert 'UYAVA_LEGACY_PYTHON' in source
        assert 'UYAVA_IDE_CORE' in source


@pytest.mark.parametrize("script_name", CANONICAL_SCRIPTS)
def test_active_launcher_has_valid_bash_syntax(script_name):
    bash = shutil.which("bash")
    if bash is None:
        pytest.skip("Bash not installed on this test host")
    result = subprocess.run(
        [bash, "-n", str(ROOT / "scripts" / script_name)],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stderr


def test_public_package_name_remains_canonical():
    import ast
    import tomllib

    config = tomllib.loads(
        (ROOT / "pyproject.toml").read_text()
    )

    assert config["project"]["name"] == "uyava-gui"

    settings = config["tool"]["setuptools"]

    assert settings["packages"]["find"]["include"] == ["uyava_gui*"]

    package = ROOT / "uyava_gui" / "__init__.py"
    tree = ast.parse(package.read_text())

    assert any(
        isinstance(node, ast.ImportFrom)
        and node.level == 1
        and node.module == "core"
        for node in tree.body
    )

    assert not any(
        isinstance(node, ast.ImportFrom)
        and node.module == "uyava_gui"
        and any(alias.name == "*" for alias in node.names)
        for node in tree.body
    )

    for retired in ("pynix_gui", "zunyite_gui"):
        assert not (ROOT / retired / "__init__.py").exists()


def test_active_debugger_workflow_uses_canonical_checkout_path():
    active = ROOT / ".github" / "workflows" / "uyava-debugger-external.yml"
    assert active.is_file()
    for retired in ("pynix-debugger-external.yml", "zunyite-debugger-external.yml"):
        assert not (active.parent / retired).exists()
    assert ".github/workflows/uyava-debugger-external.yml" in active.read_text(encoding="utf-8")
    workflow = active.read_text(encoding="utf-8")
    assert "path: uyava-legacy" in workflow
    assert "repository: Sergey-Bulavka/Uyava-Legacy" in workflow
    assert "ref: work/uyava-identity" in workflow
    assert "pynix-compiler" not in workflow
    # The secret is a GitHub setting, not an in-repo filename; leave it stable.
    assert "secrets.PYNIX_CI_READ_TOKEN" in workflow


def test_user_facing_navigation_errors_name_uyava():
    navigation = (ROOT / "uyava_gui" / "ide_tooling_navigation.py").read_text(
        encoding="utf-8"
    )
    snapshot = (ROOT / "uyava_gui" / "ide_core_read_bridge.py").read_text(
        encoding="utf-8"
    )
    assert "Select a Uyava source (.uy)" in navigation
    assert "separate Uyava project manifest" in navigation
    assert "Snapshot project must have a uyava.toml" in snapshot
    # Match the verified Uyava-Legacy v1 provider, not retired wire names.
    assert '"uyava-tooling"' in navigation
    assert '"pynix-tooling"' not in navigation
    assert '"zunyite-tooling"' not in navigation
