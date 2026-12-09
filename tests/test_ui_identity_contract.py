# Copyright 2026 Sergii V.Bulavka
# SPDX-License-Identifier: Apache-2.0

"""Source contracts for the coordinated internal UI identity migration."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
# Historical names occur here only as explicit negative acceptance cases.
RETIRED_INTERNAL = re.compile(
    r"\bpynix[A-Z][A-Za-z0-9_]*\b"
    r"|\bdata-pynix(?=-|\b)"
    r"|\b__PYNIX_[A-Z0-9_]+__\b"
    r"|\bZUNYITE_KEYWORDS\b|\bisPynix\b"
)
REGISTRATION = re.compile(
    r'addScriptMessageHandler_name_\(\s*[\w.]+\s*,\s*"(uyava[A-Z]\w*)"'
)
SENDER = re.compile(
    r"messageHandlers(?:\?\.)?\.?(uyava[A-Z]\w*)"
)


def _first_party_sources():
    package = ROOT / "uyava_gui"
    for path in sorted(package.rglob("*.py")):
        if "assets" not in path.relative_to(package).parts:
            yield path, path.read_text(encoding="utf-8")
    for path in sorted((ROOT / "examples").iterdir()):
        if path.is_file() and path.suffix in {".py", ".html"}:
            yield path, path.read_text(encoding="utf-8")


def test_internal_ui_names_have_one_canonical_prefix():
    violations = [
        f"{path.relative_to(ROOT)}:{match.group()}"
        for path, source in _first_party_sources()
        for match in RETIRED_INTERNAL.finditer(source)
    ]
    assert not violations, violations


def test_literal_webkit_senders_have_registered_handlers():
    sources = dict(_first_party_sources())
    host = sources[ROOT / "examples" / "ide_native_v4.py"]
    registered = set(REGISTRATION.findall(host))
    senders = {
        name for source in sources.values() for name in SENDER.findall(source)
    }
    required = {
        "uyavaSettings", "uyavaToolbarDragRegion", "uyavaTerminalSession",
        "uyavaPackages", "uyavaServices", "uyavaIDEWindow",
        "uyavaSemanticRename", "uyavaDebugCommand", "uyavaProjectRun",
        "uyavaProjectFileAction", "uyavaProjectCreate", "uyavaProjectSymbols",
        "uyavaDiagnostics", "uyavaGitLog", "uyavaNavigation", "uyavaFileOpen",
        "uyavaCoreBuffer", "uyavaCoreDiscard", "uyavaCoreClose",
        "uyavaCoreRecover", "uyavaFileSave", "uyavaProjectSearch",
    }
    assert required <= registered, sorted(required - registered)
    assert required - {"uyavaCoreDiscard"} <= senders
    assert senders <= registered, sorted(senders - registered)


# Visual selectors and native implementation names are internal, not provider
# protocol IDs, terminal session IDs, persistent settings or asset filenames.
RETIRED_VISUAL = re.compile(
    r"\.(?:pynix|pnx)-[\w-]+"
    r"|\bpnx-(?:token|keyword|string|number|comment|plain)\b"
    r"|\b(?:PynixGUI(?:NavigationButton|DragSourceView|DropTargetView|CanvasView|EventBridge)"
    r"|PynixMainWindow|_pynix_[A-Za-z_]\w*"
    r"|PYNIX_BRANDED_TOOLS|PYNIX_BRAND_ICON_FILES"
    r"|createPynixTab|paintPynix|isPynixBrand)\b"
)


def test_visual_and_native_names_have_one_canonical_prefix():
    violations = [
        f"{path.relative_to(ROOT)}:{match.group()}"
        for path, source in _first_party_sources()
        for match in RETIRED_VISUAL.finditer(source)
    ]
    assert not violations, violations
