"""Safe project file operations: no data loss or path escape."""
import pytest

from uyava_gui.ide_workspace_session import WorkspaceError, WorkspaceSession


def test_create_rename_delete_preserves_document_and_active_tab(tmp_path):
    (tmp_path / "src").mkdir()
    session = WorkspaceSession(tmp_path)
    doc = session.create_file("src/main.uy", content="function main()\n    pass\n")
    assert doc.text.startswith("function main")
    assert session.active == "src/main.uy"
    session.rename_file("src/main.uy", "src/start.uy")
    assert session.active == "src/start.uy"
    assert session.documents["src/start.uy"] is doc
    assert doc.path == "src/start.uy"
    assert not (tmp_path / "src/main.uy").exists()
    session.delete_file("src/start.uy")
    assert not (tmp_path / "src/start.uy").exists()
    assert session.active is None


def test_create_never_overwrites_existing_file(tmp_path):
    session = WorkspaceSession(tmp_path)
    session.create_file("hello.uy", content="original")
    with pytest.raises(WorkspaceError, match="already exists"):
        session.create_file("hello.uy", content="replacement")
    assert (tmp_path / "hello.uy").read_text() == "original"


def test_dirty_document_rejects_rename_and_delete(tmp_path):
    session = WorkspaceSession(tmp_path)
    session.create_file("a.uy", content="original")
    session.update("a.uy", "modified")
    with pytest.raises(WorkspaceError, match="unsaved"):
        session.rename_file("a.uy", "b.uy")
    with pytest.raises(WorkspaceError, match="unsaved"):
        session.delete_file("a.uy")
    assert (tmp_path / "a.uy").read_text() == "original"
    assert not (tmp_path / "b.uy").exists()


def test_project_file_operations_reject_escape_and_symlinks(tmp_path):
    session = WorkspaceSession(tmp_path)
    for path in ("../outside.uy", "/tmp/unsafe.uy", ".git/config"):
        with pytest.raises(WorkspaceError):
            session.create_file(path, content="nope")
    outside = tmp_path.parent / "pynix_workspace_test_outside.uy"
    outside.write_text("unchanged", encoding="utf-8")
    (tmp_path / "link.uy").symlink_to(outside)
    with pytest.raises(WorkspaceError):
        session.create_file("link.uy", content="changed")
    with pytest.raises(WorkspaceError):
        session.rename_file("link.uy", "renamed.uy")
    assert outside.read_text(encoding="utf-8") == "unchanged"
    outside.unlink()


def test_rename_preserves_destination_and_refuses_collisions(tmp_path):
    session = WorkspaceSession(tmp_path)
    session.create_file("a.uy", content="a")
    session.create_file("b.uy", content="b")
    with pytest.raises(WorkspaceError, match="Destination exists"):
        session.rename_file("a.uy", "b.uy")
    assert (tmp_path / "a.uy").read_text() == "a"
    assert (tmp_path / "b.uy").read_text() == "b"


def test_create_directory_requires_existing_parent(tmp_path):
    session = WorkspaceSession(tmp_path)
    session.create_directory("src")
    assert (tmp_path / "src").is_dir()
    with pytest.raises(WorkspaceError):
        session.create_directory("src")
    with pytest.raises(WorkspaceError, match="parent"):
        session.create_directory("missing/nested")
    with pytest.raises(WorkspaceError):
        session.create_directory("../escaped")


def test_native_project_create_is_bound_to_workspace_and_updates_file_index():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    native = (root / "examples/ide_native_v4.py").read_text(encoding="utf-8")
    preview = (root / "uyava_gui/ide_workspace_preview.py").read_text(encoding="utf-8")
    assert "class ProjectCreateHandler(NSObject)" in native
    assert "doc = session.create_file(relative)" in native
    assert "available_sources.add(relative)" in native
    assert 'controller.addScriptMessageHandler_name_(project_create_handler, "uyavaProjectCreate")' in native
    assert "window.uyavaProjectCreateResult=result=>" in preview
    assert "window.uyavaIndexedSources=files.map(entry=>entry.name)" in preview
    assert "show(name);" in preview


def test_native_project_rename_delete_guard_core_and_refresh_explorer():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    native = (root / "examples/ide_native_v4.py").read_text(encoding="utf-8")
    preview = (root / "uyava_gui/ide_workspace_preview.py").read_text(encoding="utf-8")
    assert "class ProjectFileActionHandler(NSObject)" in native
    assert 'core_reader.close_source(source)' in native
    assert 'state["dirty"]' in native
    assert 'session.rename_file(source, destination)' in native
    assert 'session.delete_file(source)' in native
    assert 'controller.addScriptMessageHandler_name_(project_file_action_handler, "uyavaProjectFileAction")' in native
    assert "window.uyavaProjectFileActionResult=result=>" in preview
    assert "if(openTabs.includes(source))" in preview
    assert "window.confirm('Permanently delete '" in preview
    assert "renameFileButton.textContent='Rename File'" in preview
    assert "deleteFileButton.textContent='Delete File'" in preview
