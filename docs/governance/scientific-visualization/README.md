# Scientific Visualization and Presentation Domain Pack

**Scope**: Agent-assisted figures, maps, posters, slides and interactive visualizations that
present research results.
**For**: researchers and research-support teams whose agents produce or revise figures and
presentations.
**Status**: seed · independence B0 · portability P0 · three skills from one deployment

---

## What this pack covers

A figure is where a research claim meets its audience. Agents now draft many of them, which raises
questions the core principles leave to a pack: who signs off on a figure that states a result,
which checks on a figure are exact, and what must never appear in one.

- **Every figure carries a provenance record**: its sources, how it was made, what was
  substituted, its caption and methods text.
- **Maps for publication**, composed in code, inspected after every change, and handed over so a
  person can keep editing.
- **Talks and decks from accepted papers**, with every number, name and claim traceable.

Out of scope: the analysis that produces a figure's numbers (see the [GIS pack](https://github.com/Keven1894/co-agenticOS/blob/main/domains/gis/README.md)
for spatial analysis), and interactive dashboards.

## Contents

| File | What it is |
|---|---|
| [governance.md](governance.md) | Where people approve, supervision defaults, exact vs statistical checks, sensitive content; revised against the seed skills |
| [skills/figure-provenance-record](../../../agents/skills/domain/figure-provenance-record.md) | The record that travels with every figure, and the checks before release |
| [skills/publication-map-composition](../../../agents/skills/domain/publication-map-composition.md) | A publication map in code: composition order, area mask, furniture, typography rules, hand-over |
| [skills/results-presentation-prep](../../../agents/skills/domain/results-presentation-prep.md) | A talk deck from an accepted paper: number audit, public names, one claim per slide, scripted builds |

## Inherited principles

Everything in the [core governance principles](https://github.com/Keven1894/co-agenticOS/blob/main/core/governance/README.md) applies. This pack
only says where they apply to figures and presentations.

## Reference agent

Harvested from **EnviStor / Envita**, a research-data platform for environmental data. Its builder
agent produced the source material in 2026:
- a publication sea-level-rise map for a co-authored paper;
- the diagrams for its framework documentation;
- several conference and outreach talks.

The skills were generalized from that agent's own procedures. The original names, places and
internal tools were removed.

## Status

- **Independence: B0.** Only the originating deployment uses these skills.
- **Portability: P0.**
- **Looking for**: a visualization team to run a skill on its own figures and report what had to
  change, and contributions for figure QA and colour-accessibility checks.
