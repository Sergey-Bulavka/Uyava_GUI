# Copyright 2026 Sergii V.Bulavka
# SPDX-License-Identifier: Apache-2.0

from uyava_gui.backends import (
    MacOSGUIBackend,
    WindowsGUIBackend,
    default_backend,
)


def test_default_backend_selects_macos_without_importing_windows_runtime():
    backend = default_backend(platform_name="darwin")
    assert isinstance(backend, MacOSGUIBackend)


def test_default_backend_selects_windows_without_importing_qt_eagerly():
    backend = default_backend(platform_name="win32")
    assert isinstance(backend, WindowsGUIBackend)
    assert backend.platform_name == "win32"


def test_default_backend_returns_none_for_unimplemented_linux_backend():
    assert default_backend(platform_name="linux") is None


def test_windows_backend_is_unavailable_off_windows():
    backend = WindowsGUIBackend(platform_name="darwin")
    assert backend.is_available() is False


def test_windows_dock_transport_accepts_only_current_kind_and_format():
    from types import SimpleNamespace
    from uyava_gui import GUIEvent, dock_target, text

    class Widget:
        def __init__(self, parent=None):
            pass

        def setAcceptDrops(self, value):
            assert value is True

    class Mime:
        def __init__(self, format_type, kind, operations):
            self.format_type = format_type
            self.payload = f"dock-project\n{kind}\nproject\n{operations}".encode()

        def hasFormat(self, format_type):
            return self.format_type == format_type

        def data(self, format_type):
            assert self.hasFormat(format_type)
            return self.payload

    class Event:
        def __init__(self, format_type, kind, operations="move"):
            self.mime = Mime(format_type, kind, operations)
            self.accepted = False

        def mimeData(self):
            return self.mime

        def ignore(self):
            self.accepted = False

        def acceptProposedAction(self):
            self.accepted = True

    qt = SimpleNamespace(QtWidgets=SimpleNamespace(QWidget=Widget))
    backend = WindowsGUIBackend(platform_name="test", qt=qt)
    window = object()
    view = dock_target(text("Dock", "body"), "workspace", "bottom")
    widget = backend._drop_widget(qt, window, view, None)

    valid = Event("application/x-uyava-gui", "uyava/dock-panel")
    widget.dragEnterEvent(valid)
    assert valid.accepted
    widget.dropEvent(valid)
    assert valid.accepted
    assert backend._queue(window).popleft() == GUIEvent(
        "DOCK", target="workspace", item_id="project", region="bottom",
    )

    for event in (
        Event("application/x-pynix-gui", "uyava/dock-panel"),
        Event("application/x-uyava-gui", "pynix/dock-panel"),
        Event("application/x-uyava-gui", "uyava/dock-panel", "copy"),
    ):
        widget.dragEnterEvent(event)
        assert not event.accepted
        widget.dropEvent(event)
        assert not event.accepted
        assert not backend._queue(window)
