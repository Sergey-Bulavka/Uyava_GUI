# Uyava GUI Development Rules

These rules apply to the standalone Uyava GUI toolkit.

1. Uyava GUI is a first-class product, not an IDE-specific helper.
2. Preserve the five-layer foundation: Core, Layout, Surfaces, Controls, Design System.
3. Advanced capabilities must reuse accepted geometry/event/theme contracts instead of inventing parallel systems.
4. Never expose AppKit, WinUI, GTK, Qt, or other native handles as public Uyava GUI semantics.
5. Prefer semantic roles and logical events over raw styling or platform events.
6. Commercial-quality defaults are required; applications should look professional without custom styling.
7. Public semantics must remain platform-independent. Backend differences are implementation details.
8. New substantial capabilities require a Design Gate before implementation.
9. Use coherent implementation batches with grouped focused tests, then subsystem regression and native acceptance.
10. Do not weaken the Uyava language surface merely because runtime code now lives in a separate repository.
11. Uyava and Uyava_GUI version independently. Refer to README and package metadata for the current GUI component version.
12. Uyava_IDE integration experiments, including Workspace V4, may proceed as acceptance work. This does not mean the GUI product completion gate or Windows interactive parity is accepted.
13. Project mottos: "Complex ideas. Simple solutions." and "Complex inside. Simple outside."
14. Treat Tree, Table, menus, dialogs, tooltips, docking, drag/drop, Canvas 2D, richer editor/content, vector/raster resources, and cross-platform backend parity as product work, not IDE-specific hacks.
15. GPU/3D, WebView, arbitrary CSS, and raw native handles require separate Design Gates.

16. Use Uyava as the product name, uyava-gui as the Python distribution, and uyava_gui as the sole Python namespace. The native compiler owns the uy CLI; the historical Python compiler is Uyava-Legacy, with the uy-legacy CLI.
17. Preserve the 145 accepted public GUI exports, the five-layer architecture, all third-party resource provenance, and accepted behavior during identity migration. Historical acceptance evidence remains tied to its original commits; renaming cannot establish native compiler or platform parity.
18. Identity changes to a protocol, source format, settings key, or external process contract require a coordinated caller/provider and test update. Do not silently redirect historical project data or credentials. Use local macOS acceptance first; Linux and Windows acceptance remain separate. Do not start remote CI without authorization.
