# Uyava GUI

Desktop GUI toolkit for the Uyava programming language.

> **Status:** historical macOS reference-backend and Python-compiler acceptance through
> 0.1.6-dev is retained at its original commits. Text Layout V1–V4, Product Gallery,
> Responsive Workspace V2, Responsive Content V1 and Advanced Components Quality V1
> have historical macOS acceptance. The current identity migration is being verified
> on macOS ARM64 first. Native Uyava compiler integration and current Linux/Windows
> native acceptance are not established by the namespace migration.
>
> Component version: **0.1.6-dev**

Uyava GUI is a first-class product of the Uyava ecosystem. It owns the platform-independent
GUI model, deterministic layout engine, Uyava Standard design system, advanced desktop
controls, platform backends, examples/showcase, documentation, and GUI-specific tests.

The language-level integration targets the simple public surface:

```uyava
GUI.button(...)
GUI.table(...)
GUI.canvas(...)
```

Repository separation is an internal engineering boundary. It must not make Uyava source
code more complicated.

> **Identity migration (2026-12-09):** `uyava-gui` is the distribution name and `uyava_gui` is the sole Python source namespace on `work/uyava-identity`. The namespace checkpoint `b7ebe4e3caeb044368cd0848a05db000a47c69de` passed 969 local tests and retained 145 public exports and 1,653 resource files. The target source format is `.uy` with `uyava.toml`. External protocol, launcher, settings and format migration is still open; do not assume that the current workspace prototype can consume the renamed compiler. Historical integration evidence is not current native Uyava acceptance. See [identity migration gate](docs/UYAVA_IDENTITY_GATE.md).

## Product principles

- **Complex ideas. Simple solutions.**
- **Complex inside. Simple outside.**
- Predictable geometry before decoration.
- Semantic styling before arbitrary per-widget paint.
- Native accessibility and platform integration without leaking native handles.
- Commercial-quality defaults without requiring application-authored styling.

## Architecture

The accepted foundation has five layers:

1. Window / Core
2. Layout
3. Containers / Surfaces
4. Controls
5. Visual / Design System

Advanced desktop capabilities are built on top of that foundation:

- Tree and Table
- MenuBar / Menu / ContextMenu
- Dialog and Tooltip
- advanced Toolbar / StatusBar
- Dock / ToolPanel
- Drag & Drop
- Canvas 2D
- richer editor/content controls
- commercial composition components (card, hero, metrics, badge, alert, navigation, forms)
- Product Gallery for capability discovery and visual acceptance

## Platform direction

- macOS / AppKit — reference backend
- Windows / Qt (PySide6) — parity backend implemented, native verification pending
- Linux — core/layout regression target; native backend planned after Windows parity acceptance

## Repository extraction

The GUI implementation was extracted from the historical Python compiler, now maintained
as [Uyava-Legacy](https://github.com/Sergey-Bulavka/Uyava-Legacy). The independent GUI
package and the native [Uyava](https://github.com/Sergey-Bulavka/Uyava) compiler require
separate integration acceptance.

The accepted macOS reference-backend component version is **0.1.6-dev**:
ADV-04 Canvas 2D, ADV-05 Rich Editor, logical resources, macOS product polish and real
historical Python-language integration were accepted. The historical Commercial Product Pass adds Design
System 2, a high-level composition layer and the Product Gallery before the final Windows
native parity gate.

## Active IDE workspace and prototype boundaries (2026-10-13)

The interactive **Workspace V4** currently lives on
`feature/icon-system-v4` and its identity-migration descendant, in `examples/ide_native_v4.py`. It is a macOS
WKWebView-based **integration/acceptance prototype**, not the shipped Uyava IDE
application or the public cross-platform GUI widget API. It uses
`examples/icon_direction_preview.html`, `uyava_gui/ide_workspace_session.py`,
`uyava_gui/ide_workspace_preview.py`, and the existing navigation/diagnostics
bridges. Opened files, editing, saving and compiler navigation have real
integrations, but remaining workspace panels may still be previews.

The native File/Edit/Navigate menu is installed by
`uyava_gui/ide_native_menu.py`; selections dispatch to the *existing* WebView
actions. The menu foundation in `uyava_gui/commands.py` remains the general
GUI toolkit contract and must not be replaced by an IDE-specific version.

The active workspace preview launcher is `scripts/run_ide_workspace.sh`. Its compiler
and IDE Core discovery contracts are being migrated. A verified command for the renamed
compiler and IDE will be documented after cross-repository acceptance; the old launch
command is not valid evidence for the current identity branch. The preview is not the
official IDE application entry point.

The old `examples/ide_native_visual_shell.py` is a historical visual
prototype; `examples/adv_01_commands_smoke.py` is an essential menu regression
smoke, **not** an IDE window. The historical IDE's standalone Desktop frontend is retained for its own migration and
acceptance; it is not the current GUI package's public entry point.

**Next engineering work:** verify the new V4 menu on macOS; preserve its
existing shortcuts and command behavior; add tests for enabled/disabled states,
menu/shortcut parity and save conflicts; then graduate V4 from prototype to a
single officially launched IDE application using the public GUI contract.
Do not delete historical branches or prototypes until unique commits,
dependency references and tests are audited.

See `docs/IDE_WORKSPACE_CONSOLIDATION_2026-10-13.md`.

## License

Apache-2.0.


## Verification

Prepared runners:

```bash
bash scripts/verify_macos.sh tests
bash scripts/verify_macos.sh smokes
```

Windows:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\verify_windows.ps1 -Mode All
```

See `docs/VERIFICATION_PLAN.md`, `docs/PRODUCT_COMPLETION_GATE.md`, and
`docs/STABILITY_RELEASE_READINESS_2026-10-10.md` for evidence and release blockers.
