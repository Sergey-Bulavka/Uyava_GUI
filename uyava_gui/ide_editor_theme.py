# Copyright 2026 Sergii V. Bulavka
# SPDX-License-Identifier: Apache-2.0
"""V4 editor-specific JetBrains New UI (Darcula) inspired palette.

CSS-only layer: no editor geometry, selection, caret or source ownership changes.
"""

EDITOR_THEME_STYLE = """<style id="uyava-v4-editor-darcula">
/* Matching the subdued neutral typography seen in the PyCharm reference. */
.workspace-mode .tree .project-entry .project-label{
 color:#adafb6!important;font-weight:400!important;
}
.workspace-mode .tree .project-entry.project-root .project-label{
 color:#c7c9ce!important;font-weight:600!important;
}
.workspace-mode .tree .project-entry.workspace-selected .project-label{
 color:#c7c9cf!important;
}
.workspace-mode .uyava-editor-tab .uyava-editor-tab-label{
 color:#aeb0b7!important;font-weight:400!important;
}
.workspace-mode .uyava-editor-tab.active .uyava-editor-tab-label{
 color:#c9cbd1!important;font-weight:500!important;
}
/* Match PyCharm's quieter source text without disturbing the transparent
   textarea, caret alignment, gutter widths, scroll offsets or selections. */
.workspace-mode .uyava-edit-layer .uyava-edit-highlight{
 color:#bcbec4!important;
}
.workspace-mode .uyava-edit-plain,
.workspace-mode .uyava-edit-python-plain{color:#bcbec4!important}
.workspace-mode .uyava-edit-python-comment,
.workspace-mode .uyava-edit-comment{color:#7a7e85!important}
.workspace-mode .uyava-edit-python-keyword{color:#cf8e6d!important}
.workspace-mode .uyava-edit-python-string{color:#6aab73!important}
.workspace-mode .uyava-edit-python-number{color:#2aacb8!important}
.workspace-mode .uyava-edit-python-constant{color:#cf8e6d!important}
.workspace-mode .uyava-edit-python-decorator{color:#b3ae60!important}
.workspace-mode .uyava-edit-python-definition,
.workspace-mode .uyava-edit-python-class{color:#56a8f5!important}
.workspace-mode .uyava-edit-python-call{color:#a8bde1!important}
.workspace-mode .uyava-edit-python-builtin{color:#c6a8d6!important}
/* Zunyite has its own syntax, with the same reduced-intensity visual hierarchy.
   Language identity and highlighting categories are separate from Python. */
.workspace-mode .uyava-edit-keyword{color:#cf8e6d!important}
.workspace-mode .uyava-edit-definition{color:#56a8f5!important}
.workspace-mode .uyava-edit-string{color:#6aab73!important}
.workspace-mode .uyava-edit-number{color:#2aacb8!important}
.workspace-mode .uyava-edit-constant{color:#cf8e6d!important}
.workspace-mode .uyava-edit-type{color:#a8c1da!important}
.workspace-mode .uyava-edit-call{color:#a8bde1!important}
.workspace-mode .uyava-edit-builtin{color:#c6a8d6!important}
/* The read-only Zunyite preview uses Python-produced tokens, not the live
   textarea layer. Keep both views visually consistent. */
.workspace-mode .uyava-token.uyava-plain{color:#bcbec4!important}
.workspace-mode .uyava-token.uyava-keyword{color:#cf8e6d!important}
.workspace-mode .uyava-token.uyava-string{color:#6aab73!important}
.workspace-mode .uyava-token.uyava-number{color:#2aacb8!important}
.workspace-mode .uyava-token.uyava-comment{color:#7a7e85!important}
.workspace-mode .editor .code .source-text{color:#bcbec4!important}
</style>"""


def apply_editor_darcula(document: str) -> str:
    """Add subdued source/tree palette after existing V4 presentation rules."""
    if "</body>" not in document or 'id="uyava-v4-editor-darcula"' in document:
        return document
    return document.replace("</body>", EDITOR_THEME_STYLE + "</body>", 1)
