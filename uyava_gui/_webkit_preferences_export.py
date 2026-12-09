# Copyright 2026 Sergii V.Bulavka
# SPDX-License-Identifier: Apache-2.0
"""Explicit, read-only WKWebView preference export for repository relocation."""
from __future__ import annotations

import json
import os
from pathlib import Path
import time


SNAPSHOT_JS = r"""
(() => {
    try {
        const storage = window.localStorage;
        const entries = [];
        const otherKeys = [];
        for (let i = 0; i < storage.length; i++) {
            const key = storage.key(i);
            if (key === null) throw Error('storage changed during read');
            if (/^(?:uyava|pynix)\.ide\.tabs\.v1:/.test(key) ||
                /^(?:uyava|pynix)\.(?:ide\.defaultShell|services\.(?:run-types|options|unpinned))$/.test(key)) {
                const value = storage.getItem(key);
                if (value === null) throw Error('storage changed during read');
                entries.push([key, value]);
            } else {
                otherKeys.push(key);
            }
        }
        return JSON.stringify({version: 1, origin: location.origin,
            documentURL: location.href, entries, otherCount: otherKeys.length});
    } catch (_) {
        return JSON.stringify({error: 'localStorage unavailable'});
    }
})()
"""


def validate_snapshot(raw: str) -> dict:
    data = json.loads(raw)
    if not isinstance(data, dict) or set(data) != {
        "version", "origin", "documentURL", "entries", "otherCount"
    } or type(data["version"]) is not int or data["version"] != 1:
        raise ValueError("Invalid or unavailable WebKit storage snapshot")
    if not all(isinstance(data[k], str) for k in ("origin", "documentURL")):
        raise ValueError("Invalid WebKit origin")
    if type(data["otherCount"]) is not int or data["otherCount"] < 0:
        raise ValueError("Invalid WebKit storage count")
    if not isinstance(data["entries"], list):
        raise ValueError("Invalid WebKit preference entries")
    keys = set()
    for entry in data["entries"]:
        if (not isinstance(entry, list) or len(entry) != 2
                or not all(isinstance(value, str) for value in entry)):
            raise ValueError("Invalid WebKit preference entry")
        key = entry[0]
        allowed = any(key.startswith(brand + ".ide.tabs.v1:") or key in {
            brand + ".ide.defaultShell",
            brand + ".services.run-types",
            brand + ".services.options",
            brand + ".services.unpinned",
        } for brand in ("uyava", "pynix"))
        if not allowed or key in keys:
            raise ValueError("Unexpected or duplicate WebKit preference key")
        keys.add(key)
    return data


def write_snapshot(path: Path, data: dict) -> None:
    """Create a private backup without replacing any existing file or symlink."""
    payload = json.dumps(data, ensure_ascii=True, indent=2).encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(payload)
        stream.flush()
        os.fsync(stream.fileno())


def export_preferences(view, base_url, output: Path, *, document: str | None = None) -> None:
    # The default probe is blank. An explicit document captures the actual
    # workspace after navigation, without replacing it with a second page.
    # Drive the same native run loop in both modes.
    from Foundation import NSObject, NSDate, NSRunLoop

    result = {}

    class UyavaPreferencesProbeDelegate(NSObject):
        def webView_didFinishNavigation_(self, webview, navigation):
            def completed(value, error):
                if error is not None or value is None:
                    result["error"] = "WebKit storage evaluation failed"
                else:
                    result["raw"] = str(value)
            webview.evaluateJavaScript_completionHandler_(SNAPSHOT_JS, completed)

        def webView_didFailNavigation_withError_(self, webview, navigation, error):
            result["error"] = "WebKit navigation failed"

        def webView_didFailProvisionalNavigation_withError_(self, webview, navigation, error):
            result["error"] = "WebKit provisional navigation failed"

    if os.path.lexists(output):
        raise SystemExit("Preference backup destination already exists")
    delegate = UyavaPreferencesProbeDelegate.alloc().init()
    view.setNavigationDelegate_(delegate)
    try:
        view.loadHTMLString_baseURL_(
            "<!doctype html><html><body></body></html>" if document is None else document,
            base_url,
        )
        deadline = time.monotonic() + 15
        while not result and time.monotonic() < deadline:
            NSRunLoop.currentRunLoop().runUntilDate_(NSDate.dateWithTimeIntervalSinceNow_(0.05))
        if "raw" not in result:
            raise SystemExit(result.get("error", "WebKit storage probe timed out"))
        try:
            data = validate_snapshot(result["raw"])
            write_snapshot(output, data)
        except (ValueError, OSError) as exc:
            raise SystemExit("WebKit preference export failed: " + type(exc).__name__) from None
        print("WebKit preference export: PASS")
        print("Known entries:", len(data["entries"]))
        print("Other keys:", data["otherCount"])
        print("Backup:", output)
    finally:
        view.setNavigationDelegate_(None)
