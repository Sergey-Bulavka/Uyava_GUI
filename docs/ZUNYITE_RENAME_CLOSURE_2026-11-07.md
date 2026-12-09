# Zunyite rename closure audit — 2026-11-07

## Canonical public names

| Surface | Canonical | Legacy compatibility |
|---|---|---|
| Language | Zunyite | PYNIX historical name |
| Source files | `.uny` | `.pnx` |
| Project manifest | `zunyite.toml` | `pynix.toml` |
| Project lock | `zunyite.lock` | `pynix.lock` |
| CLI | `zuny` (`zu` alias) | `pynix` alias |
| Python GUI distribution | `uyava-gui` | Prior distribution name |
| Python GUI import | `uyava_gui` | `uyava_gui` |
| Compiler / debugger wire protocol | Existing versioned `pynix-*` IDs | Keep stable until a jointly versioned replacement |

## Completed in repository

- Maintained tutorial sources and project manifests use `.uny` / `zunyite.toml`.
- The GUI's interactive editor Block 2/3 and Core recovery acceptance
  scripts now generate canonical projects and discover sibling repositories
  without hard-coded developer usernames or old checkout paths.
- The live Debug bridge verifies both `.uny` and `.pnx` using the actual
  compiler worker.
- The GitHub Action for cross-repository debugger integration is named
  `zunyite-debugger-external.yml`, and its checkout is `zunyite-compiler`.
- Public GUI namespace `uyava_gui` is available and used by the native
  first-party smoke/gallery examples.
- `uyava_gui.wrap_engine`, `uyava_gui.text_metrics`,
  `uyava_gui.ide_workspace_session`, `uyava_gui.ide_project_runner`,
  `uyava_gui.ide_core_read_bridge`, `uyava_gui.ide_core_persistent`,
  the three `uyava_gui.ide_tooling_{diagnostics,navigation,symbols}` modules,
  `uyava_gui.ide_debug_process_client` and both read-only Git services
  (`uyava_gui.ide_git_snapshot`, `uyava_gui.ide_git_log`) and
  `uyava_gui.ide_file_icons`, `uyava_gui.ide_syntax_highlight`, and
  `uyava_gui.ide_editor_lexer` and `uyava_gui.ide_semantic_rename`
  now own their implementations; `uyava_gui` exports the same classes and
  functions through legacy shims, preventing duplicate runtime types.
  Atomic editor saves now use the `.zunyite-save-` temporary prefix;
  IDE Core subprocess workspaces use `zunyite-ide-core-`.
- Canonical `uyava_gui.ide_*` imports expose Workspace Session, Run, IDE Core
  and language tooling through their own implementations; the Debug process
  client and additional UI modules remain compatibility-preserving adapters.
  Native Workspace V4 and the live debugger/IDE Core smoke scripts now consume
  these canonical imports. The real Debug Worker integration passed GitHub
  Actions with this routing. Several native UI integrations are **still housed in** `uyava_gui`;
  exposing canonical imports is not the same as relocating them.

## Explicitly preserved compatibility / history

- `uyava_gui` internal Python package and its WebView script handlers
  (`window.pynix*`): changing names without a simultaneous host/client and
  test migration would break the editor. This remains technical debt and
  **must not** be presented as a completed internal namespace migration.
- Versioned protocol identifiers `pynix-debug` and `pynix-tooling` remain
  unchanged so compiler, IDE Core, and GUI agree. A new wire name requires
  version/capability negotiation and integration tests first.
- Historical design notes and explicit compatibility regression cases may
  retain PYNIX terminology. Compiler `main` now contains **270 tracked `.uny`**
  files and only **5 tracked `.pnx`** files alongside **4 `pynix.toml`**
  manifests, all confined to `tests/conformance/projects/manifest_missing*`.
  The ordinary conformance corpus was migrated in merged PR #45 (173 programs),
  PR #46 (49 project sources, 20 manifests), and PR #47 (temporary source
  generation). All three PRs passed the full compiler GitHub Actions gate.
- GUI native widgets, Hero, file-tree icons, project explorer, current smoke
  examples and Product Gallery now display Zunyite and handle `.uny`; `.pnx`
  remains a supported legacy input. The canonical source-read API is
  `ProjectExplorer.read_source`, with `read_pnx` retained as an alias.
- `Zunyite_GUI` Workspace V4 is still developed on
  `feature/icon-system-v4` rather than released on `main`: as of this audit,
  that branch is **1532 commits ahead and 35 behind** `main`. Its integration
  and consolidation must be reviewed separately; do not claim the branch has
  already been merged or that the native IDE is shipped.
- Existing GitHub Actions secret `PYNIX_CI_READ_TOKEN` is preserved.
  Changing it requires creating/migrating the secret in the repository
  settings first, then updating the workflow in a separate coordinated change.

## Verification and limitations

Compiler PRs #45–#47 passed GitHub Actions including full pytest and CLI smoke.
The GUI's CI passed on Windows, Linux and macOS through commit `392089f3`.
For acceptance on the local macOS installation, rerun:

```bash
cd ~/PycharmProjects/Zunyite_GUI
git pull --ff-only
.venv/bin/python -m pytest -q tests/test_zunyite_naming_scripts.py
bash scripts/verify_full_stack.sh quick
```

Completion should be measured by public user-visible names, working
compatibility, and tests, not by blind elimination of the substring `pynix`.
**Status: compiler source/test-corpus naming is canonical with deliberate
legacy fixtures. Canonical GUI API imports work and sixteen modules now have canonical implementation
ownership; UI internals, wire identifiers, CI secret and
Workspace V4 release consolidation remain open.**
Native GUI visual acceptance and the transfer of internal implementation
ownership into the canonical namespace remain separate release gates.

## Internal icon type compatibility

The `pynix` icon-type key is retained as a private renderer contract for both
`.uny` and `.pnx`, and currently maps to the approved visible `ZU` icon.
Renaming that key requires a synchronized renderer/asset change and is not a
public branding blocker. `uyava_gui.ide_file_icons` owns the icon registry.

## Verified migration checkpoint

The completed GitHub Actions `test` workflow for commit `82d8849c`
passed on **macOS, Windows and Ubuntu**, and the IDE icon parity workflow
also passed. This checkpoint covers canonical Debug, Git, file icons,
editor highlighting and semantic rename module migration, including
identity-preserving legacy aliases, built distribution checks, and the
existing GUI regression suite. The standalone live debugger bridge passed
on the earlier canonical integration checkpoint; it has not been
re-executed manually on macOS against this exact latest commit.

## Editor highlighting compatibility

The editor lexer owns `ZUNYITE_KEYWORDS` in the canonical Python module.
The existing JavaScript hook `window.pynixHighlightTokens` is intentionally
unchanged because WKWebView callers still use it. Both legacy and canonical
Python imports expose the same lexer text and highlighter Token class.

## Semantic rename compatibility

`uyava_gui.ide_semantic_rename` owns the rename planner and imports canonical
Zunyite tooling navigation. Legacy imports reuse the **same module object**,
not only the same function exports, because existing consumers patch its
`query_navigation` hook. The `pynix-tooling` protocol string is intentionally
unchanged pending coordinated version negotiation.
