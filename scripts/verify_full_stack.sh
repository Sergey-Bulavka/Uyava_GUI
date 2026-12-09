#!/usr/bin/env bash
# Copyright 2026 Sergii V.Bulavka
# SPDX-License-Identifier: Apache-2.0
# Full acceptance of three sibling checkouts. Safe: no pull/reset or edits to source.
set -euo pipefail

GUI="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
WORKSPACE="$(cd "$GUI/.." && pwd -P)"
COMPILER="${UYAVA_LEGACY_ROOT:-$WORKSPACE/Uyava-Legacy}"
IDE="${UYAVA_IDE_CORE:-$WORKSPACE/Uyava_IDE}"
MODE="${1:-full}"
if [[ "$MODE" != "full" && "$MODE" != "quick" ]]; then
  echo "Usage: bash scripts/verify_full_stack.sh [full|quick]" >&2
  exit 2
fi

for path in "$COMPILER" "$IDE" "$GUI"; do
  if ! git -C "$path" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    echo "Missing Git checkout: $path" >&2
    exit 2
  fi
done

COMPILER_PY="${UYAVA_LEGACY_PYTHON:-$COMPILER/.venv/bin/python}"
GUI_PY="$GUI/.venv/bin/python"
for executable in "$COMPILER_PY" "$GUI_PY"; do
  if [[ ! -x "$executable" ]]; then
    echo "Missing Python environment: $executable" >&2
    exit 2
  fi
done
export UYAVA_LEGACY_ROOT="$COMPILER"
export UYAVA_LEGACY_PYTHON="$COMPILER_PY"
unset PYTHONPATH
export PATH="$(dirname "$COMPILER_PY"):$PATH"

step() {
  echo
  echo "================================================================"
  echo "== $1"
  echo "================================================================"
}
for path in "$COMPILER" "$IDE" "$GUI"; do
  step "Git state: $path"
  git -C "$path" log -1 --format='%h %s'
  git -C "$path" diff --check
  git -C "$path" status --short
done

if [[ "$MODE" == "full" ]]; then
  step "Compiler: full suite"
  (cd "$COMPILER" && "$COMPILER_PY" -m pytest -o addopts="" -q)

  step "Official IDE Core: full suite (isolated test-path overrides)"
  (cd "$IDE" && "$COMPILER_PY" -m pytest -o addopts="" -q)

  step "Workspace V4 GUI: full suite"
  (cd "$GUI" && "$GUI_PY" -m pytest -o addopts="" -q)
else
  step "Compiler: migration and repository contract"
  (cd "$COMPILER" && "$COMPILER_PY" -m pytest -o addopts="" -q \
    tests/test_repository_contract.py tests/test_uyava_examples_migration.py)
  step "GUI: relevant Run/Core/Debug tests"
  (cd "$GUI" && "$GUI_PY" -m pytest -o addopts="" -q \
    tests/test_zunyite_naming_scripts.py \
    tests/test_ide_workspace_launcher.py \
    tests/test_ide_project_runner.py \
    tests/test_ide_workspace_session.py \
    tests/test_ide_core_persistent.py \
    tests/test_ide_debug_process_client.py)
fi

step "Real compiler + official IDE Core integration"
"$COMPILER_PY" "$IDE/scripts/verify_zunyite_integration.py" \
  --compiler "$COMPILER" --python "$COMPILER_PY"

step "Isolated live Core buffer/recovery + Run Current File"
(cd "$GUI" && "$GUI_PY" scripts/smoke_full_stack.py \
  --ide-core "$IDE" --compiler-python "$COMPILER_PY")

step "Live debugger protocol bridge (.uy)"
(cd "$GUI" && "$COMPILER_PY" scripts/test_real_debugger_bridge.py)

step "AUTOMATED CHECKS PASSED"
echo "Native macOS interaction still needs visual/manual acceptance."
echo "No existing project source was edited by the live integration smoke."
