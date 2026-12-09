# Repository relocation gate — H.2

Status: repository and local directory rename PASS; environment recovery and post-move verification OPEN. Full manual UI acceptance deferred by owner. No deletion of backups authorized.

## Scope and accepted checkpoints

- Uyava-Legacy: 31857e81484793bc6e1b6fe4c821d581f3294d7b (no directory move).
- IDE: 109b4a8795c6ce96419340035fed601254332f17, current Zunyite_IDE, target Uyava_IDE.
- GUI: de10d1492b8fd952e091ff7eea25f9b525c912f8, current Zunyite_GUI, target Uyava_GUI.
- Work branch: work/uyava-identity. No main merge or native Uyava changes.

## Required safeguards

1. Close IDE/GUI sessions after explicitly saving or exporting dirty buffers. Core recovery within a live host is not durable recovery across application exit. Record clean Git states, exact refs and origin URLs. Keep independent backups of user files outside the repositories.
2. Verify target directory and remote names are free; do not overwrite an existing checkout. Preserve Git history, untracked/ignored user files and repository settings. Rename remote repositories only at the explicit rename gate, verify identity and update remotes; keep historical source references as evidence.
3. Python venv launchers, editable installs, shebangs and package metadata can embed absolute paths. Do not rely on moving an existing venv. Record the interpreter version, base interpreter and installed packages; preserve the original environment, rebuild in the new path and verify imports and installed distributions. Do not silently upgrade dependencies.
4. GUI global preferences read Uyava first, then historical Zunyite/PYNIX only when the canonical file is absent. Do not overwrite global settings or delete fallback files.
5. ProjectServices hashes os.fsencode(Path(project).resolve()) with SHA-256, first 24 hexadecimal digits, for the JSON filename under ~/.config/<brand>/ide-services. Only projects whose absolute paths change need relocation. Inspect all three brands for both old and new project roots. Keep canonical precedence, retain old files, never merge or overwrite a destination automatically; conflicts and invalid JSON require explicit resolution. Back up exact bytes before any authorized copy. Do not print service endpoints or file contents in diagnostic logs.
6. WebKit editor tab options use uyava.ide.tabs.v1:<absolute project path>, with a historical read fallback. The document base URL also depends on GUI checkout location. An unchanged key alone does not prove origin/store continuity. Before moving, inspect/export actual localStorage in the live WKWebView; after moving, verify origin/store availability, restore only explicitly approved keys with no-overwrite policy. Other preferences may share the same origin. If storage cannot be inspected or exported, keep old checkout and defer destructive relocation. Do not edit WebKit database files directly.
7. Verify project-relative paths and any absolute path fields (bookmarks, services, IDE configuration) before copying. Do not replace text globally in user data.

## Acceptance order

- Read-only local inventory and user-data preservation evidence.
- Final pre-move full regression, distribution build and installed import (145 exports, 1653 resource blobs), actual Workspace V4 interaction.
- Coordinated remote and local rename with rollback checkpoints and verified environment recreation.
- Post-move full-stack smoke and actual UI/storage checks; verify Git origins, clean trees and exact accepted source lineage.

The native Rust compiler and native Linux/Windows platform acceptance are not established by this historical migration.


## H.2 owner preflight and read-only WebKit probe

Owner macOS preflight at GUI `eb8bc70625d28e262e0dd23207262f186bd2000a`, IDE `a8739300d7d54a1260472b40bccad5f17aff1e27`, Legacy `31857e81484793bc6e1b6fe4c821d581f3294d7b`: clean worktrees, both target directories absent, no service profiles at any of the old/new project-root hashes in the three brands. Both GUI and IDE old checkout venv directories exist; GUI and Legacy Python report 3.14.4. IDE venv interpreter and dependency inventory still need checking.

Use the optional native preview argument `--export-webkit-preferences /path/to/new-private-backup.json` with a new destination in a private directory. It uses the same workspace WKWebView instance and base URL as normal launch, but a blank document without the workspace's mutating startup scripts. It reads only the known current and historical preference keys (including all project-scoped tab keys), records origin/document URL and count of other keys, writes an exclusive mode-0600 JSON backup and exits before starting the compiler or IDE Core. No values are printed. An unavailable store, timeout or existing destination is a failure, not an empty successful export. Unknown keys are counted, not exported. A successful empty result alone does not prove prior storage was empty: compare with the live workspace if there is any doubt. Do not restore or move until actual storage continuity is established. No native WebKit probe acceptance is claimed from Python unit tests.

The preflight and documented checkpoints do not authorize deleting the old checkout, original venv, local user files or WebKit data. Final distribution and manual UI acceptance remain OPEN.


## H.2 storage and distribution owner acceptance (2026-12-09)

At GUI `87226bfad34171a7c38eb3ba3eef55ee97745261`: 1013 tests passed,
both GUI and IDE Python 3.14.4 environments inventoried, wheel/sdist and
isolated import passed, assets and LICENSE unchanged, clean worktree.
Blank-document native WebKit export succeeded with zero known entries
and zero other keys. This does not establish actual workspace storage
continuity. Manual acceptance remains OPEN.

Use the existing isolated interactive runner with
`--export-live-webkit-preferences /path/to/new-private-backup.json`.
The option snapshots the actual workspace document on navigation
completion, then continues normal interaction without reloading it.
The blank and live options are mutually exclusive. Compare the saved
snapshots locally; unknown keys or mismatches require investigation
before relocation. The live snapshot occurs at startup, not on exit.
Retain all backups and do not treat an empty snapshot as proof of
durable storage. No restore or relocation is performed by this mode.


## H.3 owner rename acceptance (2026-12-09)

GUI at `8683fae6de26d3eb7a8fa113be27b9d3badb67b2`: 1014 tests passed. Actual workspace opened and live export returned zero known and zero other keys, matching the blank probe's counts. This is startup evidence, not full manual interaction or proof of durable storage. Owner explicitly deferred full manual UI acceptance and prioritized rename.

Both GitHub repositories and local directories renamed successfully: `Uyava_GUI` (ID 1410746101), `Uyava_IDE` (ID 1395581302). IDE HEAD `a8739300d7d54a1260472b40bccad5f17aff1e27`. New origin URLs and exact work-branch remote HEADs verified; clean local trees. Original environments remain inside moved checkouts; do not use their launchers until recreated or verified. Preserve original environments and the existing private backup directory. No settings restore, deletion, main merge or remote CI. Post-relocation environment and storage checks OPEN.
