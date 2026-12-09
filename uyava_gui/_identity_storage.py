"""Read-only historical namespace lookup; writes belong to the canonical store."""
from pathlib import Path


def preferred_read_path(canonical: Path, legacy: tuple[Path, ...]) -> Path:
    """First existing path wins, even if its contents cannot be decoded.

    lstat preserves precedence for a dangling symlink; an unreadable canonical
    entry must not revive an older snapshot. No directories or files are created.
    """
    for candidate in (canonical, *legacy):
        try:
            candidate.lstat()
        except FileNotFoundError:
            continue
        except OSError:
            return candidate
        return candidate
    return canonical
