# Copyright 2026 Sergii V.Bulavka
# SPDX-License-Identifier: Apache-2.0

"""Reject unclassified historical identity in active first-party GUI sources."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
RETIRED = re.compile(r"pynix|zunyite|uyavir|pnx|zuny>", re.IGNORECASE)
SUFFIXES = {".py", ".html", ".js", ".css", ".sh", ".ps1", ".yml", ".yaml", ".toml"}

# Exact contextual exceptions, not unrestricted file-level exclusions.
# Historical license notices, vendor assets, docs and negative tests are
# outside the active source scope.
ALLOWED = {
    "uyava_gui/_webkit_preferences_export.py": (
        "(?:uyava|pynix)",
        "(?:uyava|pynix)",
        'for brand in ("uyava", "pynix")',
    ),
    ".github/workflows/uyava-debugger-external.yml": (
        "secrets.PYNIX_CI_READ_TOKEN",
    ),
    ".github/workflows/vendor-jetbrains-icons.yml": (
        "pynix-full-icon-vendor-",
    ),
    "scripts/check_dist.py": (
        'RETIRED_NAMESPACES = {"pynix_gui", "zunyite_gui"}',
        '"uyava_gui/assets/icons/pnx-file.png"',
        '"uyava_gui/assets/icons/pynix-terminal.svg"',
        '"uyava_gui/assets/icons/pynix-packages.svg"',
    ),
    "uyava_gui/ide_edge_profile.py": (
        "localStorage.getItem('pynix.services.unpinned')",
    ),
    "uyava_gui/ide_editor_tab_advanced.py": (
        "localStorage.getItem('pynix.ide.tabs.v1:'+PROJECT_PATH)",
    ),
    "uyava_gui/ide_local_jetbrains_icons.py": (
        'os.environ.get("PYNIX_JETBRAINS_APP_PATH", "")',
    ),
    "uyava_gui/ide_project_services.py": (
        "# Copyright 2026 Zunyite contributors",
        'for brand in ("zunyite", "pynix")',
    ),
    "uyava_gui/ide_services_dock.py": (
        "localStorage.getItem('pynix.services.run-types')",
        "localStorage.getItem('pynix.services.options')",
        "localStorage.getItem('pynix.services.unpinned')",
    ),
    "uyava_gui/ide_settings_window.py": (
        'support / "Zunyite" / "ide-settings-v1.json"',
        'support / "PYNIX" / "ide-settings-v1.json"',
    ),
    "uyava_gui/ide_terminal_dock.py": (
        "localStorage.getItem('pynix.ide.defaultShell')",
    ),
}


def test_active_identity_has_no_unclassified_historical_names():
    violations = []
    for folder in ("uyava_gui", "examples", "scripts", ".github"):
        for path in sorted((ROOT / folder).rglob("*")):
            if not path.is_file() or path.suffix not in SUFFIXES:
                continue
            relative = path.relative_to(ROOT).as_posix()
            if relative.startswith("uyava_gui/assets/"):
                continue
            source = path.read_text(encoding="utf-8")
            for fragment in ALLOWED.get(relative, ()):
                # Consume at most one occurrence. Duplicating an exception
                # elsewhere is therefore not silently accepted.
                source = source.replace(fragment, "", 1)
            for match in RETIRED.finditer(source):
                line = source.count("\n", 0, match.start()) + 1
                violations.append(f"{relative}:{line}: {match.group()}")
    assert not violations, violations
