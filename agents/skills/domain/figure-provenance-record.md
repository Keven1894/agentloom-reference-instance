---
name: figure-provenance-record
description: Write the provenance record that travels with every figure leaving the team - data sources with access dates or versions, the script or spec that produced it, substitutions, caveats, the caption and methods text, and the output files - and check it before release. Use whenever a figure, map or diagram will appear in a paper, poster, slide deck or public site.
metadata:
  id: skill:domain:figure-provenance-record
  category: scientific-visualization
  status: draft
  audience: domain
  pack_status: seed
  source: co-agenticOS/domains/scientific-visualization/skills/figure-provenance-record
  generality: domain
  independence: B0
  portability: P0
---

# Figure Provenance Record

## Purpose

A published figure is cited and reused long after its maker has moved on. The provenance record
answers, for anyone who later asks: what data, which version, produced by what, changed how, and
with which caveats. It is the pack's exact check "every figure has a provenance record"
([governance](../../../docs/governance/scientific-visualization/governance.md) §3), written down as a procedure.

## When to use, and when not

- Use when: a figure leaves the team (paper, poster, slides, public site, press), or is handed to a
  co-author who will keep editing it.
- Do **not** use for: throwaway exploratory plots that never leave the analysis notebook. Write
  the record when such a plot is promoted to a figure.

## Two kinds of figure

| Kind | Produced by | The record must name |
|---|---|---|
| **Data figure** (plot, map) | A script or notebook run on data | Every input with its source and **access date** or version; the script and its parameters; the render date |
| **Generated diagram** (concept figure, architecture) | A specification file given to a drawing tool or an image model | The spec file; the tool or model and its settings; the **required labels** and the **forbidden text**; who reviewed the result |

## Procedure

1. **Create the record beside the figure** (`<figure>-provenance.md`), before the first draft goes
   to anyone.
2. **Data provenance table**: one row per input, with the layer or variable, the source (service,
   dataset DOI, file), and the access date or version. Inputs used only as labels (for example
   place-name coordinates) are listed too, marked "labels only, not analytical inputs".
3. **How it was made**: the script or notebook and its path, the parameters that change the
   picture, and the command that rebuilds the output. For a generated diagram, the spec file and
   the model or tool with its settings.
4. **Substitutions**: anything that differs from what was asked for or from the caption's wording
   (a scenario replaced because a source returned no data, a different year, a resampled grid).
   Write what was replaced, why, when it was last re-checked, and what would let it be undone.
   **A substitution not written here is an error in the figure.**
5. **Caption and methods text**: a caption a journal can print, including the model's caveats,
   and a methods paragraph that names every source. Keep internal notes (people, defects in
   upstream services, internal codenames) in a separate "internal" section that never goes into
   the manuscript.
6. **Outputs**: every file and its purpose (for example a submission TIFF at the journal's
   resolution, a vector PDF for review, a PNG preview), all rebuilt by the same command.
7. **Before release, run the checks** below and record the date and the result in the record.

## Outputs

`<figure>-provenance.md` beside the figure files, holding the provenance table, how it was made,
substitutions, the caption and methods text, the outputs, and the check results.

## Gates and evidence

- **Human gate**: the author responsible for the result approves the record together with the
  figure, before it leaves the team.
- **Exact checks** (may block):
  - every input row has a source and an access date or version;
  - the rebuild command reproduces the output (same file, or the same plotted values);
  - every substitution is disclosed;
  - for a generated diagram, none of the forbidden text appears and every required label is
    present (read by a person, or by text extraction that a person confirms);
  - third-party base layers and images carry their licence and attribution in the caption.
- **Statistical checks** (may only flag): a model's opinion that the caption is clear or that the
  figure is readable.
- **Sensitive data**: sensitive locations follow the [GIS pack](https://github.com/Keven1894/co-agenticOS/blob/main/domains/gis/governance.md); the
  internal section of the record never goes into public material.

## Instance settings

Where records are kept (beside the figure, or in a figures folder), the journal's output
requirements (format, resolution), the list of internal names that must not appear in public
figures, and who approves release.

## Status and provenance

- **Status line**: *a practice in one deployment, now written as a procedure; looking for a
  second team to keep records this way and report what they had to add.*
- **Harvested from**: EnviStor / Envita in 2026. It combines two practices from that deployment:
  - the caption-and-methods note kept for a publication sea-level-rise map (a provenance table
    with access dates, a disclosed scenario substitution, and caption and methods text);
  - the specification files kept for every framework diagram (purpose, required labels,
    forbidden text, the model and its settings).
