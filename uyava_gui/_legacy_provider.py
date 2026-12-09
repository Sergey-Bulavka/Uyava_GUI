"""Internal environment boundary for the explicitly selected legacy Python."""
from __future__ import annotations

import os
from pathlib import Path
import tomllib


def legacy_process_environment(python: Path) -> dict[str, str]:
    """Preserve the venv executable and select its checkout, not the IDE sibling.

    A standalone installed provider needs no checkout PYTHONPATH. Never inherit
    an unrelated checkout from the launching shell. The CLI within the selected
    environment must take precedence for IDE Core's own subprocesses.
    """
    python = Path(python).expanduser().absolute()
    env = os.environ.copy()
    env.pop("PYTHONPATH", None)
    env["PATH"] = str(python.parent) + os.pathsep + env.get("PATH", "")
    for parent in python.parents:
        if not (parent / "compiler" / "__main__.py").is_file():
            continue
        try:
            metadata = tomllib.loads((parent / "pyproject.toml").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if metadata.get("project", {}).get("name") == "uyava-legacy":
            env["PYTHONPATH"] = str(parent)
            break
    return env


def select_legacy_python(workspace: Path, explicit: Path | None = None) -> Path:
    """Explicit CLI selection, then explicit environment, then canonical sibling.

    Return the selected path even if unavailable so language actions report
    their existing missing-provider errors. Never substitute project or GUI Python.
    """
    if explicit is not None:
        return Path(explicit).expanduser().absolute()
    configured = os.environ.get("UYAVA_LEGACY_PYTHON")
    if configured:
        return Path(configured).expanduser().absolute()
    bindir = "Scripts" if os.name == "nt" else "bin"
    executable = "python.exe" if os.name == "nt" else "python"
    root = Path(os.environ.get("UYAVA_LEGACY_ROOT", str(Path(workspace).absolute() / "Uyava-Legacy"))).expanduser().absolute()
    return root / ".venv" / bindir / executable
