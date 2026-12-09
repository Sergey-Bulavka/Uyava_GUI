# Uyava GUI identity migration gate

Status: OPEN — macOS-first identity migration, 2026-12-09.

## Scope and evidence

The GUI is an independent toolkit. Preserve its existing architecture, behavior,
145 public exports and 1,653 resource files. The local namespace checkpoint
`b7ebe4e3caeb044368cd0848a05db000a47c69de` passed 969 tests and reduced the two old Python namespaces to one.
The accepted historical parent is `52329573442d40e8a828d263ba83cc2d28e4a1c6`.
No current native Uyava compiler integration or Windows/Linux native acceptance
is inferred from those results.

## Canonical identity

- Repository target: `Sergey-Bulavka/Uyava_GUI`.
- Python distribution: `uyava-gui`; sole import root: `uyava_gui`.
- Native language CLI: `uy`. Historical Python compiler: `Uyava-Legacy`, CLI
  `uy-legacy`.
- Target source files and manifest: `.uy`, `uyava.toml`.
- Target diagnostic prefix: `UY-GUI-`; keep numeric meanings.
- External compiler protocol names must be verified against the actual
  Uyava-Legacy provider; same naming does not establish native compatibility.

## Work sequence

1. Preserve the accepted namespace checkpoint; repair distribution verification
   so it checks the installed wheel and not duplicate imports from the checkout.
2. Migrate diagnostics and coordinated GUI-owned WebView/JS/CSS identifiers,
   updating their producers, consumers, and tests together.
3. Migrate source formats, manifest discovery, tooling/debugger protocols and
   launcher dependencies. Handle old-format negative tests as explicit tests,
   not aliases. Distinguish historical Python and native compiler providers.
4. Audit persistent settings and external credentials. Preserve user data;
   document any explicit migration requirement. Existing secret names are
   configuration, not automatically renamed source strings.
5. Update documentation, examples, filenames and workflow checkout references.
   Keep historical acceptance tied to original commits and preserve third-party
   copyright and resource provenance. Coordinate resource filename changes with
   all callers and verify payload hashes.
6. Verify complete local regression, wheel/sdist structure and installed imports,
   real Uyava-Legacy integration, and the appropriate native macOS smoke checks.
   Linux and Windows require later separate acceptance.
7. Push only the identity branch, then rename the repository and local directory
   after acceptance. Keep historical main and refs unchanged. Do not start CI
   without authorization.

Current phase: GUI diagnostics migration implemented; local acceptance OPEN.
The 14 numeric diagnostic meanings (001–014) are unchanged. The old diagnostic
prefix is replaced in runtime, test expectations and the corresponding
reference documentation. Historical acceptance evidence remains tied to the
original commit; changed reference documents describe the current prefix.
The distribution checker, complete identity migration and package acceptance
remain OPEN.

## Internal bridge identifiers (HIST-4D.4C.1)

Implemented; local acceptance remains OPEN. The JavaScript global/callback
prefix is now `uyava`, internal template markers use `__UYAVA_...__`,
and data attributes are renamed together with their DOM dataset properties.
The editor keyword table uses `UYAVA_KEYWORDS`. All literal WebKit message
registrations and matching call sites are migrated together. The Windows
backend's private Qt dynamic-property keys and selectors follow the same
prefix. No source suffix, manifest, external debugger/tooling protocol,
terminal scope value, persistent settings key, CSS class family, or asset
payload is changed in this batch. The historical docs will be audited
separately. Two static regression checks enforce the internal-name boundary
and registered WebKit handler coverage. Native UI interaction and full
local regression still require acceptance.

## Visual and native identifiers (HIST-4D.4C.2)

Implemented; local acceptance remains OPEN. First-party CSS selectors, DOM
classes and style IDs use the `uyava-` prefix, including dynamically generated
editor token classes. Private AppKit and Qt class/property names and the
internal branded-tool identifiers use Uyava. Call sites and existing test
expectations are updated together. A static regression check rejects retired
visual selectors and native implementation names in first-party sources.

The resource tree and public package export surface are unchanged. Asset
filenames and SVG contents, external debugger/tooling protocol IDs, the
terminal session scope/ID contract, native drag payload types, compiler CLI
and source formats, persisted settings and external credentials are separate
migration boundaries. A temporary IDE-read workspace prefix is also unified.
Historical acceptance is not promoted to current native acceptance; full
regression, live macOS UI checks and the remaining identity gates stay OPEN.

## Canonical source formats (HIST-4D.4D)

Implemented; local and cross-repository acceptance remain OPEN. The active
language-specific source contract uses `.uy` and `uyava.toml`. Editor
highlighting, file icons, project execution, navigation, symbols, semantic
rename, debugger launch/breakpoints, IDE Core snapshot/persistent hosts, the
language terminal, first-party examples and acceptance fixtures use the
canonical format. The IDE Core adapter requires canonical .uy host sources
and does not silently fall back to the historical host. General filesystem
operations remain format-agnostic; old source files can be retained as data
or plain text, not treated as canonical language input. Explicit negative
tests cover retired suffixes and manifests. No user project is converted.

The logical icon resource keys and icon filenames, legacy provider protocol
IDs and compiler/IDE checkout discovery remain separate migration boundaries.
The Python adapters still require the appropriate Python compiler provider;
real Uyava-Legacy debugger/tooling integration and migrated IDE Core sources
are prerequisites for full-stack acceptance. Historical main and all asset
payloads are preserved. No current native compiler acceptance is inferred.

## GUI legacy provider wire identity (HIST-4D.4E.1)

Owner macOS ARM64 evidence for `cf55a0df71e480df8b09b1043e5847359f25f52d`
on 2026-12-09: four source-format contract tests and the full GUI regression
completed successfully, with a clean worktree and diff check. This closes
the local regression portion of HIST-4D.4D, not live cross-repository acceptance.

Source inspection at Uyava-Legacy `31857e81484793bc6e1b6fe4c821d581f3294d7b`:
`compiler/tooling.py` emits `uyava-tooling` v1; `compiler/debug_protocol.py`
and `compiler/debug_worker.py` use `uyava-debug` v1. The existing GUI Python
subprocess adapters now match these exact wire names. No schema, transport,
CLI invocation, feature flag, or native compiler compatibility is changed.
Existing positive fixtures are coordinated; negative tests reject both retired
wire names and unsupported versions. The separate historical GUI capability
descriptor is not a provider wire packet and is outside this batch.

Local regression and real-provider integration for this new commit remain OPEN.
The IDE repository still has `.uny` host sources and `zunyite.toml` at
`24dc763efa0907a424964a34957ed99e71e93734`; its tooling consumer still
expects `pynix-tooling`. IDE migration and checkout discovery are separate
dependent work. Do not run full-stack acceptance or claim native parity
until these dependencies have been resolved.

## IDE Core provider environment (HIST-4D.4E.3.1)

Owner evidence: GUI `b2b430d6eb4520b7b29aa66339106082803cc47d` passed
982 tests; IDE Core `a20e1fb93d96c070d783e73b6066cc4ad076f920` passed 199
tests on macOS ARM64 against Uyava-Legacy
`31857e81484793bc6e1b6fe4c821d581f3294d7b`.

The Core subprocess previously resolved the venv executable symlink and
inferred PYTHONPATH from obsolete sibling directory names. Preserve the
explicit venv path, prefer its bin directory for nested CLI commands, and
derive checkout imports only from its own ancestor declaring uyava-legacy.
Do not inherit unrelated PYTHONPATH for Core. Navigation and symbols also
preserve the venv executable path. This is a narrow environment correction,
not provider authentication or a new public API. Other launcher/default
discovery and execution adapters remain separate follow-up work.
Local tests and live Core integration for this commit remain OPEN.

## Selected provider execution and V4 defaults (HIST-4D.4E.3.2A)

Owner macOS ARM64 evidence at GUI `71bb4cfd4cd888b69ea923c3ccfa693da932d8ef`:
984 tests passed; real three-checkout isolated Core buffer/restart/discard,
Run Current File and debugger bridge passed. HIST-4D.4E.3.1 local acceptance
is closed; manual native UI and other platforms remain separate.

The V4 language provider is now selected once: explicit --compiler-python,
then UYAVA_LEGACY_PYTHON, then the canonical Uyava-Legacy sibling venv.
No fallback to the opened project's Python or GUI Python for language actions.
Run, Check, tooling, console, debugger and Core use the selected environment;
ordinary .py execution and system terminals retain their separate semantics.
An absent provider remains unavailable. Checkout detection is metadata-based,
not authentication or isolation against hostile project code. The shell
launcher, integration scripts and IDE Core test configuration remain follow-up
work (HIST-4D.4E.3.2B). Local acceptance of this commit is OPEN.

## Launcher and integration configuration (HIST-4D.4E.3.2B)

Owner acceptance at `9f3052e2d7cdfc9fde397ce76de7852bc013633c`: 986 GUI tests passed; real Core recovery, Run Current File, debugger, diagnostics, symbols and console passed without manually supplied PYTHONPATH. HIST-4D.4E.3.2A CLOSED.

Canonical environment: UYAVA_LEGACY_ROOT, UYAVA_LEGACY_PYTHON, UYAVA_IDE_CORE. Default sibling IDE directory is Uyava_IDE; set the latter explicitly while the historical directory still exists. The quick stack gate uses the actual migrated compiler test filename, removes ambient PYTHONPATH and binds the IDE test interpreter explicitly. The external debugger workflow points at Uyava-Legacy identity branch; secret name and trigger are preserved; no CI run is requested. Internal/historical filenames remain for later naming cleanup. Local acceptance OPEN.


## Persistent file identity (HIST-4D.4F.1)

Owner evidence at GUI `6512e892922d81293ceaf1c5a2b74f1a5c8e7032`:
988 GUI tests, 199 IDE Core tests at `c2681b5d9c7c3399fe5b99ab13df99e62c80c0c7`,
12 compiler contract tests at `31857e81484793bc6e1b6fe4c821d581f3294d7b`,
6 shell syntax checks, 142 GUI integration selectors, 114 IDE integration
selectors, real buffer recovery, run and debugger passed on macOS ARM64.
HIST-4D.4E.3.2B CLOSED; manual native UI and other platforms are OPEN.

Settings file: Library/Application Support/Uyava/ide-settings-v1.json.
Services: ~/.config/uyava/ide-services/<existing-project-digest>.json.
Read precedence is Uyava, Zunyite, PYNIX. Read has no side effects.
Explicit mutation writes only the canonical path; legacy files remain
unchanged. Existing canonical empty/corrupt files are authoritative for
selection (normal validation/default behavior); do not revive older data.
Explicit caller-provided paths remain isolated. Never merge distinct
historical profiles silently. Settings keys, JSON schema, project digest,
service IDs, endpoints and connection policy are unchanged. Directory moves
change the existing path-based project digest; transferring those profiles
is a separate explicit relocation task, not an implicit identity migration.
Browser storage keys and transient event names are a separate gate.
Local acceptance of this commit is OPEN.


## WebKit preference keys (HIST-4D.4F.2)

Owner evidence: GUI `6e7aab257514baddb9aed0add6bc60168c395bd3`,
51 storage contract tests, 993 full GUI tests passed, assets unchanged,
clean worktree. HIST-4D.4F.1 CLOSED on macOS ARM64.

Five persisted keys in the V4 workspace use canonical uyava prefixes:
editor tab options/bookmarks (project-scoped), default shell, services
run types, services options, and services unpinned. Both services pin
readers use identical precedence. Read old pynix keys only when the
canonical key is absent (nullish selection, not truthiness); empty or
malformed canonical data must not revive historical values. Existing
validation/default behavior is preserved, and mutations write canonical
keys only. No eager storage copy, deletion or automatic network action.
No new public API. Transient CustomEvent identifiers are deferred to
HIST-4D.4G; they are not persistent data. Actual WKWebView origin/storage
availability and project-path relocation remain explicit manual acceptance
boundaries; no cross-origin or directory-move migration is claimed.
Local acceptance OPEN.


## Transient V4 event identity (HIST-4D.4G.1)

Owner macOS ARM64 acceptance of `134a781749c9fb5678b52f6da1744c94fbb734aa`:
64 selected WebKit preference tests and 999 full GUI tests passed;
retired storage write audit and asset diff were empty, worktree clean.
HIST-4D.4F is CLOSED for local automated acceptance.

Coordinate seven existing internal CustomEvent identifiers under the
`uyava:` namespace: navigate, file-opened, file-ready, file-saved,
services-pin, terminal-change, updates-available. Preserve existing
payloads, event targets, callbacks and behavior. Do not introduce
dispatchers for listener-only events in an identity migration.
Legacy persistent keys remain read-only fallback; public protocol
identifiers and assets are not part of this change.
Local full regression and a complete event-name audit remain OPEN.


## Host diagnostics and settings/console labels (HIST-4D.4G.2A)

Owner evidence at `cb577e8600076c46d2a7a859aadcd3fd2ae4fbeb`:
999 GUI tests passed on macOS ARM64; retired transient event audit and
asset diff empty; clean worktree. HIST-4D.4G.1 CLOSED.
Remaining active-source inventory: 94 PYNIX and 294 Zunyite matches,
including intentional historical references.

This bounded change canonicalizes host-facing diagnostics, temporary Core
project names, settings window titles/content, and language console labels.
Provider-specific interpreter messages identify Uyava-Legacy, not the
native compiler. No change to source schemas, wire protocols, execution
logic, public Python symbols, terminal scope tokens, storage fallback keys,
copyright notices, or icon artwork. The debug capabilities descriptor,
terminal scope/host environment identifiers and coordinated remaining
workspace/edge/menu branding are separate follow-up work.
Local acceptance OPEN.


## Workspace labels and menu identity (HIST-4D.4G.2B)

Owner macOS ARM64 acceptance at `2b9f2385e332aac2097d5a8e724096fedd8b3153`:
999 GUI tests, real Core recovery/run and debugger bridge passed, assets
unchanged and clean worktree. HIST-4D.4G.2A CLOSED.

Coordinate the V4 workspace labels, menu/title, editor/diagnostics,
terminal/packages tool labels, edge action lookup and preview template
with Uyava. Tooltip cleanup follows the new disabled-tool wording.
Service client display/initialize name and package metadata User-Agent
use the new brand; transport and operations are unchanged. Retain
historical copyright, resource keys and SVGs, terminal scope tokens,
persistent fallbacks and compiler protocol names. Examples outside this
workspace and remaining internal names belong to subsequent batches.
Local automated and manual visual acceptance OPEN.


## Terminal route and internal capability identity (HIST-4D.4G.2C.1)

Owner evidence: `0fbb5a8b0b138965675c21b287851cea81d7d5a0` —
999 GUI tests passed on macOS ARM64, resource diff empty and worktree
clean. HIST-4D.4G.2B CLOSED. Inventory: 235 matches (94 PYNIX,
141 Zunyite), including intentionally retained references.

Language console route is now terminal:uyava, with scope uyava across
the JS dock, edge actions and native host. Console tab IDs use uyava- and prompt is uyava>;
the private module's console class is UyavaCommandConsole. This does
not change the public package export list. System PTY sessions expose
UYAVA_PROJECT_ROOT instead of the historical generated variable.
The local debugger capability descriptor is uyava-debug-capabilities
v1; feature flags stay unchanged. It is not the compiler's uyava-debug
wire protocol. Historical localStorage read fallback, icon semantic
keys/artwork, and service profile paths are unchanged. Local acceptance
OPEN. External scripts using retired class or shell variable must
adopt the new names; no compatibility alias is added.


## Semantic icon identity (HIST-4D.4G.2C.2)

Owner macOS ARM64 evidence at `d601ab970e95baa8dfca20ea675e4b1d8ab2eaaa`:
30 terminal/debugger contract tests and 999 GUI tests passed, retired
terminal audit empty, asset diff empty, clean worktree.
HIST-4D.4G.2C.1 CLOSED.

Canonical .uy file classification and native vector kind are uyava.
Project metadata, editor/tree renderer, dedicated semantic marker,
edge brand resource keys, native preview and matching CSS use the same
identity. The compact text fallback changes from ZU to UY; existing
vector coordinates, palette values and asset bytes are unchanged.
Historical .pnx/.uny extensions remain ordinary files. Icon helpers are
not top-level package exports; module-level consumers must use new keys.
No aliases for retired semantic kinds. Existing SVG filenames remain
unchanged until the separate resource rename gate. Persistent legacy
read fallbacks and historical notices are not part of this change.
Local acceptance OPEN.


## Branded SVG filenames (HIST-4D.4G.3A)

Owner macOS ARM64 acceptance at `8976c1181c0bfdb325caed23e2752d19000b15b5`:
1000 GUI tests passed, retired semantic identity audit empty, asset
diff empty, clean worktree. HIST-4D.4G.2C.2 CLOSED. The prior targeted
icon run passed 105 tests.

Move only the two first-party branded SVG filenames to uyava-terminal.svg
and uyava-packages.svg. Preserve their existing Git blob identities
(terminal 3b12312e7891949754f5a98fdd9773d1d9835fc9, packages
e693cc98f2a0dda270912b6d2082e17d392c6631), all other assets, licenses
and existing geometry. Update the runtime lookup and regression checks.
Distribution verification requires both new paths and rejects the
retired paths. Package-data wildcard is unchanged. Historical test
filenames and workflow filenames are deferred to the coordinated naming
cleanup. Local regression and distribution acceptance OPEN.


## Test filenames and distribution license metadata (HIST-4D.4G.3B.1)

Owner macOS ARM64 evidence at `05e8836f867ae0172cea09e032e550f0fdf382e7`:
1001 GUI tests passed, 1653/1653 resource blobs preserved, both SVG
renames exact. Isolated wheel/sdist build and installed wheel import
passed, 145 exports verified, clean worktree. HIST-4D.4G.3A CLOSED.

Rename four active test modules to Uyava filenames and update the
full-stack selector. Historical negative cases remain intentional.
Use SPDX Apache-2.0 metadata and explicit LICENSE file, with
Setuptools >=77.0.0 for PEP 639 support, addressing the deprecation
reported by the owner build. The distribution gate validates license
metadata and exact LICENSE bytes in wheel and sdist. No license change,
resource change, runtime dependency change or release publication.
Workflow filenames/triggers and external secrets are not changed in
this batch. Local acceptance OPEN.


## Active examples and smoke labels (HIST-4D.4G.3B.2)

The owner filename audit at `ede548527c3c1a511662b5b8e8d079a2e9489c44`
passed but the subsequent active-reference audit stopped on the old
diagnostics test function name. G.3B.1 remains OPEN; do not claim its
regression or SPDX packaging acceptance until the combined local run.

Rename the diagnostics test function and canonicalize remaining first-party
example titles, visual preview labels, sample output, temporary smoke-project
names and smoke completion messages. Update the corresponding product gallery
and native preview test expectations. Preserve the legacy compiler selection,
shell commands, resource bytes, public GUI exports and explicit negative
compatibility fixtures. The visual-only shell remains visual-only.
The dock drag payload kind and native pasteboard/MIME formats are intentionally
unchanged pending a coordinated backend contract review; external IDE script
names and CI workflow/secret identities also remain unchanged in this batch.
Combined G.3B.1/G.3B.2 local acceptance OPEN.


## Native drag transport and backend identity (HIST-4D.4G.3C)

Owner acceptance at `e4022ba0059a4f300fc584f6217dac1a6116ee41`:
1001 GUI tests passed, shell syntax, live Core recovery and run, debugger
bridge, wheel/sdist and SPDX/license validation passed. No license
deprecation warning; resources and worktree unchanged. G.3B CLOSED.

Canonical dock payload is uyava/dock-panel. macOS pasteboard uses
org.uyava.gui.drag-payload and Windows MIME uses application/x-uyava-gui.
Update producers, core construction/validation and receivers together.
Generic caller-defined drag kinds and event field layout are unchanged.
Retired built-in dock kinds and transport identifiers are not accepted
by the canonical dock target. Windows dropEvent now rechecks the same
kind/operation admission as dragEnterEvent before emitting an event.
Test the Mac pasteboard receiver and Windows receiver using native API
doubles, including rejection of retired identifiers and invalid operations.
This is not native Windows acceptance. Update backend branding, save
temporary prefix and MCP thread name; preserve storage read fallbacks,
historical copyright and resources. External drag producers must migrate
their built-in dock kind; no compatibility alias is added.
Local acceptance OPEN.


## Remaining active GUI identity (HIST-4D.4G.4A)

Owner acceptance at `0e03ac83cd22886a8e8c49e4ee7bb50853ee79f7`:
1004 tests passed on macOS ARM64, retired drag transport audit empty,
resources and LICENSE unchanged, clean worktree. G.3C CLOSED for the
automated local contract, not native Windows or manual interaction.

Canonicalize icon catalog descriptions, static console prompt, IDE
version-document reference and workflow labels. Rename the external
debugger workflow and its own path filter, keeping branch filters,
jobs, secrets and execution unchanged. Preserve the existing vendor
concurrency group so old and new branches cannot run the vendor job
concurrently under different group identities.

UYAVA_JETBRAINS_APP_PATH is the canonical local icon discovery override.
Read PYNIX_JETBRAINS_APP_PATH only when the canonical key is absent;
an explicitly empty canonical value suppresses the old override.
No resource or license bytes are changed. Historical notices,
persistent-setting fallback keys, negative distribution checks, existing
CI secret and vendor concurrency group remain intentional exceptions.
The cross-repository IDE integration script filename still requires
coordinated migration in the IDE repository. External workflow callers
must use the new workflow filename. Local acceptance OPEN.


## Native tree icons and active identity guard (HIST-4D.4G.4B)

Owner acceptance at `0c10d3974eaa3020e764d1ed10f6663226f81b00`:
1005 tests passed on macOS ARM64, resource and license preservation,
clean worktree. G.4A CLOSED. Inventory: 25 historical occurrences
including six native tree icon matches.

Canonicalize the native tree/table icon kind, private module helper
and PNG filename across both platform backends. Preserve the exact
Git blob d5735a3955ae38c25c50046721e7350eeb80aab7.
Require the canonical PNG and reject the old filename in distribution
verification. The public package exports and file classification
behavior remain unchanged; historical extensions are ordinary files.
Add an active source audit with bounded, contextual exceptions for
persistent read fallback, external CI configuration, historical
copyright, negative packaging checks and the pending IDE integration
script rename. No changes to third-party assets or license notices.
Local acceptance OPEN. Native Windows and visual acceptance remain OPEN.


## Coordinated IDE integration script (HIST-4D.4H.1)

Owner macOS acceptance at `eb55423e7c9512fc3abe560732235d149017c40c`: 1007 GUI tests passed, 1653 resource blobs preserved, LICENSE unchanged and clean worktree. G.4B CLOSED.

The IDE Core integration script is now scripts/verify_uyava_integration.py at IDE checkpoint `109b4a8795c6ce96419340035fed601254332f17`. Update the sole active full-stack selector and remove its temporary exception from the identity guard. Coordinated local acceptance OPEN. No changes to GUI runtime or resources.

## H.1 owner acceptance (2026-12-09)

CLOSED at GUI `de10d1492b8fd952e091ff7eea25f9b525c912f8` and IDE `109b4a8795c6ce96419340035fed601254332f17`: 1007 GUI and 199 IDE tests passed, compiler contract 12, GUI focused 142, IDE integration 114 (overlapping). Actual compiler/Core integration, buffer recovery, run and debugger smoke passed. All three worktrees clean. Provider `31857e81484793bc6e1b6fe4c821d581f3294d7b` unchanged. Documentation and relocation gate H.2 follow; manual interaction remains OPEN.
