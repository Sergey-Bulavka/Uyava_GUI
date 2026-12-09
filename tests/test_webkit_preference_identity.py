"""Exercise actual V4 storage expressions without touching user WebKit data."""
import json
import re
import shutil
import subprocess

import pytest

from uyava_gui.ide_editor_tab_advanced import TAB_ADVANCED_JS
from uyava_gui.ide_services_dock import SERVICES_DOCK_JS
from uyava_gui.ide_terminal_dock import TERMINAL_DOCK_JS
from uyava_gui.ide_edge_profile import EDGE_PROFILE_SCRIPT


CASES = [
    (TAB_ADVANCED_JS, "ide.tabs.v1:", True, True),
    (TERMINAL_DOCK_JS, "ide.defaultShell", False, True),
    (SERVICES_DOCK_JS, "services.run-types", False, True),
    (SERVICES_DOCK_JS, "services.options", False, True),
    (SERVICES_DOCK_JS, "services.unpinned", False, True),
    (EDGE_PROFILE_SCRIPT, "services.unpinned", False, False),
]


@pytest.mark.parametrize("source,suffix,scoped,writer", CASES,
                         ids=["tabs", "shell", "run-types", "options", "pin", "sidebar-pin"])
def test_preference_read_precedence_and_canonical_write(source, suffix, scoped, writer):
    if scoped:
        old = "'pynix." + suffix + "'+PROJECT_PATH"
        new = "optionsKey"
        assert "const optionsKey='uyava." + suffix + "'+PROJECT_PATH;" in source
    else:
        old = "'pynix." + suffix + "'"
        new = "'uyava." + suffix + "'"
    expression = "(localStorage.getItem(" + new + ")??localStorage.getItem(" + old + "))"
    assert expression in source
    if writer:
        assert "localStorage.setItem(" + new + "," in source
    assert not re.search(r"localStorage\.(?:setItem|removeItem)\('pynix\.", source)
    assert "localStorage.clear(" not in source

    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js unavailable")
    # Execute the exact read expression in a controlled in-memory storage.
    project = "/isolated/project" if scoped else ""
    canonical = "uyava." + suffix + project
    retired = "pynix." + suffix + project
    script = """
const assert=require('node:assert/strict');
const PROJECT_PATH=__PROJECT__;
const canonical=__CANONICAL__, retired=__RETIRED__;
const optionsKey=canonical;
const data=new Map();
const localStorage={
 getItem:key=>data.has(key)?data.get(key):null,
 setItem:()=>{throw Error('Read must not write');}
};
const read=()=>__EXPRESSION__;
assert.equal(read(),null);
data.set(retired,'old value');
assert.equal(read(),'old value');
for(const value of ['new value','','false','[]','{}','{broken']){
 data.set(canonical,value);
 assert.equal(read(),value);
 assert.equal(data.get(retired),'old value');
}
"""
    script = (script.replace("__PROJECT__", json.dumps(project))
              .replace("__CANONICAL__", json.dumps(canonical))
              .replace("__RETIRED__", json.dumps(retired))
              .replace("__EXPRESSION__", expression))
    result = subprocess.run([node, "-e", script], capture_output=True,
                            text=True, timeout=10)
    assert result.returncode == 0, result.stderr
