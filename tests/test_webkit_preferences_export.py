import json
import os

import pytest

from uyava_gui._webkit_preferences_export import SNAPSHOT_JS, validate_snapshot, write_snapshot


def snapshot(entries=(), other=0):
    return {"version": 1, "origin": "null", "documentURL": "file:///workspace/",
            "entries": list(entries), "otherCount": other}


def test_preference_backup_is_exact_private_and_exclusive(tmp_path):
    data = snapshot([["uyava.ide.tabs.v1:/test", '{"icons":false}'],
                     ["pynix.ide.defaultShell", ""]], 2)
    assert validate_snapshot(json.dumps(data)) == data
    path = tmp_path / "backup.json"
    write_snapshot(path, data)
    assert json.loads(path.read_text()) == data
    if os.name == "posix":
        assert path.stat().st_mode & 0o777 == 0o600
    with pytest.raises(FileExistsError):
        write_snapshot(path, snapshot())
    assert json.loads(path.read_text()) == data


@pytest.mark.parametrize("entries", [
    [["unknown", "value"]],
    [["uyava.ide.defaultShell", "a"], ["uyava.ide.defaultShell", "b"]],
    [["uyava.services.options", 1]],
])
def test_preference_snapshot_rejects_unexpected_data(entries):
    with pytest.raises(ValueError):
        validate_snapshot(json.dumps(snapshot(entries)))


def test_probe_contains_no_storage_mutation():
    for method in ("setItem(", "removeItem(", ".clear("):
        assert method not in SNAPSHOT_JS
    with pytest.raises(ValueError):
        validate_snapshot('{"error":"localStorage unavailable"}')


def test_probe_reads_exact_known_keys_and_counts_others():
    import shutil
    import subprocess

    node = shutil.which("node")
    if node is None:
        pytest.skip("Node not installed")
    values = {
        "uyava.ide.tabs.v1:/project": '{"bookmarked":["src/main.uy"]}',
        "pynix.ide.defaultShell": "",
        "uyava.services.options": "{}",
        "unrelated": "not exported",
        "uyavaXideXdefaultShell": "not exported",
    }
    js = """
const data = new Map(Object.entries(VALUES));
const window = {localStorage: {
    get length(){return data.size;},
    key(i){return [...data.keys()][i];},
    getItem(k){return data.get(k) ?? null;}
}};
const location = {origin:"null",href:"file:///workspace/"};
console.log(SNAPSHOT);
""".replace("VALUES", json.dumps(values)).replace("SNAPSHOT", SNAPSHOT_JS)
    result = subprocess.run([node, "-e", js], capture_output=True,
                            text=True, timeout=10, check=True)
    parsed = validate_snapshot(result.stdout)
    assert dict(parsed["entries"]) == dict(list(values.items())[:3])
    assert parsed["otherCount"] == 2
