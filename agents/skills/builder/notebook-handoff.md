---
name: notebook-handoff
description: Convert a generative script (map/figure/slides/report builder) into a human-editable Jupyter notebook with a CONFIG cell, and support the human's edit loop. Use for "搞一个notebook我自己改字体/layout", "哪行代码我自己改", turning a script into an editable notebook, or answering which CONFIG variable controls a visual element.
metadata:
  id: skill:builder:notebook-handoff
  category: development
  status: production
  audience: builder
  source_id: skill:development:notebook-handoff
  shared_from: envita-builder
  package_version: 1.1.0
---

# Skill: Notebook Handoff — Script → Human-Editable Notebook

**ID**: `skill:development:notebook-handoff`
**Category**: Development
**Type**: Procedure
**Priority**: High
**Created**: 2026-07-31

---

## Purpose

Convert any generative script (map builder, figure generator, slide builder,
report renderer) into a Jupyter notebook a **human** iterates on without the
agent regenerating every tweak. In the requester's words: "this way, when I
need to change fonts or layout, I don't have to ask you to regenerate it every
time." Domain-independent: applies to matplotlib maps, python-pptx decks,
paper figures, anything parameterizable.

Tooling discipline for the `.ipynb` file itself (size limits, line endings,
clearing outputs before a programmatic edit) belongs to the instance's own
notebook-editing rules: read them before editing any notebook programmatically.

## Cell architecture

| # | Cell | Content |
|---|---|---|
| 1 | markdown | What this builds, where output lands, "Run cells top to bottom" |
| 2 | code | **Imports only** |
| 3 | code | **CONFIG — the whole point of the notebook** (see below) |
| 4 | code | Helper functions (pure, config-free) |
| 5…n-1 | code | Pipeline stages, one concern per cell (load → build → annotate → …) |
| n | code | Save/export + display final artifact |

Interleave short markdown cells naming each stage so a human can navigate.

## CONFIG cell rules

1. **Every tunable is one named variable** — font sizes, positions, colors,
   text strings, canvas size, paths. No magic numbers in stage cells; they
   reference CONFIG names only.
2. **Comment every non-obvious variable** with what it controls and its unit
   (`# [left, bottom, width, height]`, `# axes fraction, 0-1`).
3. **Name by role, not value**: `LEGEND_TITLE_FONTSIZE`, not `FONTSIZE_2`.
4. **Warn about constraint traps in-place** — if raising a value breaks
   layout (e.g. paragraph text clips at a box edge past ~8.6 pt), say so in
   the comment next to that variable.
5. Group related variables with section-divider comments.

## Answering "which line do I change?"

When the human asks how to adjust something, don't edit for them — teach:

1. Quote the exact variable/line in a code block.
2. Explain **each number's meaning and direction** ("the first number is the
   left edge; larger moves it right").
3. State the safe adjustment range and the known trap ("change it by 0.2–0.3
   at a time, then re-run and check that the longest line does not run out of
   its box").
4. Tell them how to see the result (re-run that cell or Run All).

If they instead say "just change it" — edit the notebook directly, re-execute,
and show the rendered result inline.

## Run-order & delivery

- The notebook must reproduce the artifact from **Run All on a fresh kernel**.
  Test exactly that before delivering (`jupyter nbconvert --to notebook
  --execute --inplace`).
- A `NameError` on a CONFIG name almost always means the human ran cells out
  of order after a kernel restart — the fix is "Run All", not a code change.
- **Deliver executed** (outputs embedded) so results show inline on open.
  Trade-off: embedded images can make the file tens of MB — acceptable for
  humans, but clear outputs before any *programmatic* edit.
- Keep the source script alongside the notebook; note in the intro cell which
  one is now canonical (usually the notebook, once the human starts editing).

## Worked example

A publication sea-level-rise map: the build script was converted into a
notebook whose CONFIG cell exposes about 40 tunables, including per-label
positions and every sidebar font size. The requester then adjusted fonts and
layout without asking for a regeneration.

## Related

- Upstream (maps): publication map composition, which ends with this hand-over
- Tooling discipline: the instance's notebook-editing rules

---

**Version**: 1.1.0
**Source**: Envita (extracted from a 2026 publication-map engagement); 1.1.0 made it shareable (no internal paths, behavior references or graph ids in the body)
**Shareable**: Yes
