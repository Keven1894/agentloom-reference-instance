---
name: publication-map-composition
description: Compose a publication-quality thematic map in code - basemap, recoloured overlays, an area mask against tile artefacts, labels that read on any background, legend and locator inset - render and inspect every change, and deliver it so the requester can keep editing. Use when a co-author or lead asks for a map figure built from real data, or when map text clips, overlaps or is too small.
metadata:
  id: skill:domain:publication-map-composition
  category: scientific-visualization
  status: draft
  audience: domain
  pack_status: seed
  source: co-agenticOS/domains/scientific-visualization/skills/publication-map-composition
  generality: domain
  independence: B0
  portability: P0
---

# Publication Map Composition

## Purpose

Produce a map a journal will print, built from real and citable layers, and hand it over so a
person can adjust fonts and layout without asking the agent to regenerate every change. The data
work (fetching layers, or computing them, for example with the GIS pack's
[inundation analysis](https://github.com/Keven1894/co-agenticOS/blob/main/domains/gis/skills/dem-bathtub-inundation-analysis/SKILL.md)) comes
before this skill; this skill is the composition.

## When to use, and when not

- Use when: a figure is a map that states a result, or replaces a conceptual figure with real data.
- Do **not** use for: deciding what the map should claim (that stays with the author), or for
  interactive web maps (a different deliverable with different checks).

## Inputs and their checks

| Input | Check before use | If the check fails |
|---|---|---|
| Overlay layers (rasters or vectors) | Source, access date, CRS and extent known; each layer has pixels or features inside the frame | Stop. A layer that returns nothing for the frame is a source problem: record it, and substitute only with the author's consent, disclosed in the [provenance record](figure-provenance-record.md) |
| Basemap | Licence and required attribution known | Choose another basemap |
| Boundaries and labels | Same CRS as the figure; label coordinates are labels only | Reproject; mark them "labels only" |

## Procedure

1. **One figure CRS.** Work in one projected CRS for the whole figure (web tiles usually mean Web
   Mercator); keep configuration in geographic coordinates and convert once.
2. **Composition order.** Create the figure and its axes with explicit rectangles (map, sidebar).
   **Set the map limits to the frame first, then add the basemap**: adding tiles before the limits
   fetches the wrong tiles or none. A transient server error from the tile service needs a retry,
   not a change.
3. **Overlays**: draw single-colour service images in your own colour ramp (keep the source alpha,
   write your colour). Draw the largest extent first so nested scenarios read as rings.
4. **Area mask**: cached tile services can leave rectangular artefacts in open water. Rasterize a
   buffered study-area polygon and drop overlay pixels outside it. Too small a buffer removes real
   coastal data; too large keeps the artefacts. Check both edges on the rendered image.
5. **Furniture last**, above everything: title block, halo labels (light text with a dark stroke
   reads on any basemap), north arrow, scale bar, legend, locator inset over an empty part of the map.
6. **Every tunable is a named setting** (frame, figure size and resolution, axes rectangles, the
   scenario table with colours and labels, each label's position and size, every sidebar font size).
   No numbers inside the drawing code. This is what makes the hand-over cheap.
7. **Render and inspect after every layout change.** Open the image and look at edges, overlaps
   and clipping. Font metrics, padding and halos make arithmetic unreliable; never report a layout
   as done from calculation alone.
8. **Write the [provenance record](figure-provenance-record.md)**: sources with access
   dates, substitutions, the caption with the model's caveats, the methods text, the basemap's
   licence and attribution.
9. **Hand over**: the build as a parameterized notebook that reproduces the exact output from a
   fresh run, and optionally each overlay as a georeferenced raster with a README (layer order,
   CRS, recommended basemap) in the same colours as the figure.

## Typography and layout rules

These come from a map that went through several review rounds.

1. **Font sizes are absolute points.** Enlarging the canvas and the fonts together leaves the text
   looking the same. To make text bigger, raise the point sizes at the same figure size, then fix
   the overflows.
2. **Paragraphs are limited by width, stacked rows by height.** Multi-line text blocks never
   reflow, so long lines clip silently at the box edge; extra height does not help them.
3. **Budget the sidebar** in fractions of its height (header, legend rows, notes, sources). When
   one block grows, shrink another, or a block slides off the canvas without any error.
4. **Labels near the frame edge**: a centred label overflows by half its width. Flip its
   alignment or move it inward instead of shrinking everything.

## Outputs

The figure in the journal's format and resolution, a vector review copy and a preview; the
notebook; optionally the raster package; the provenance record.

## Gates and evidence

- **Human gate**: the author approves the map before it is used (HITL, [governance](../../../docs/governance/scientific-visualization/governance.md) §2).
- **Exact checks** (may block): every layer has a source and an access date; the notebook
  reproduces the output from a fresh run; the basemap's licence and attribution are in the
  caption; substitutions are disclosed.
- **Statistical checks** (may only flag): "the map is readable" from a model. The inspection in
  step 7 is a person's or the agent's own look at the rendered image, not a model's verdict.
- **Sensitive data**: no exact geometry of sensitive locations in a published map
  ([GIS pack governance](https://github.com/Keven1894/co-agenticOS/blob/main/domains/gis/governance.md)).

## Instance settings

The plotting and tile libraries in use, the default basemap and its attribution text, the
journal's output requirements, the notebook template, and where the deliverables are filed.

## Status and provenance

- **Status line**: *used for one publication map in one deployment; looking for a second team.*
- **Harvested from**: EnviStor / Envita, 2026: a sea-level-rise inundation map for a co-authored
  journal paper. It was built from public coastal-management and census layers, delivered as a
  submission figure, an editable notebook and a GIS raster package. One upstream layer returned no
  data, so another scenario was substituted, with the author's consent and disclosed.
