# Scientific Visualization — Governance Placements

Where the [core governance principles](https://github.com/Keven1894/co-agenticOS/blob/main/core/governance/README.md) apply to figures and
presentations. First derived from the principles; **revised in 2026-12 against the pack's three
seed skills**, which come from practice in one deployment. The revisions are marked *(from
practice)*.

## 1. Where a named person must approve

| Step | Why it is consequential | Who approves |
|---|---|---|
| A figure that states a result leaves the team (paper, poster, public site, press) | It is cited and reused; a correction rarely reaches everyone who saw it | The author responsible for the result, together with the figure's [provenance record](../../../agents/skills/domain/figure-provenance-record.md) |
| Use of a third-party logo, map base layer or image | Licence and brand rules apply | The person responsible for the publication, with the source's terms at hand |
| A substitution in a figure (a layer, scenario or year other than the one asked for) *(from practice)* | The caption may say one thing while the figure shows another | The author, before the figure is used; the substitution is disclosed in the provenance record |
| A slide that carries a claim, in a talk *(from practice)* | Said aloud to people who will not read the paper | The presenter; close to the talk the presenter owns the deck, and the agent prepares materials only |

## 2. Default supervision levels

| Task | Default level |
|---|---|
| Restyle a figure without changing its data (fonts, colours, layout) | Human oversight (review after) |
| Produce a figure from data | HITL (the author approves before it is used) |
| Build or revise a talk deck from an accepted paper *(from practice)* | HITL, one slide at a time: a redesigned slide is a separate review file until the presenter accepts it |
| Decide what a figure should show and what it claims | AI assistance (the author decides) |

**Professional judgment** (stays at AI assistance): which comparison makes the point honestly, what
the axes and scales imply, whether a figure overstates its result, and which framing of a
surprising statistic to show (show both when in doubt).

## 3. Exact and statistical checks

| Check | Kind | May it block? |
|---|---|---|
| The plotted values reproduce from the cited data and script (the rebuild command reproduces the output) | Exact | Yes |
| Colour palette passes a contrast or colour-vision check | Exact (computed) | Yes, for public outputs |
| Every figure has a provenance record: each input with source and access date or version, how it was made, substitutions | Exact | Yes |
| Base layers and third-party images carry their licence and attribution in the caption *(from practice)* | Exact | Yes |
| Every number on a slide traces to an audit or a frozen source, not to an earlier slide *(from practice)* | Exact | Yes |
| No internal name from the instance's list appears in public figures or slides *(from practice)* | Exact | Yes |
| A generated diagram contains none of its forbidden text and all of its required labels *(from practice)* | Exact (read by a person, or text extraction a person confirms) | Yes |
| "This figure is clear" or "this slide is too dense" from a model | Statistical | No |

A figure's layout is checked by **rendering it and looking at the image** after every change
*(from practice)*: arithmetic on font sizes and positions is not evidence that nothing clips.

## 4. Sensitive content

| Category | Rule |
|---|---|
| Sensitive locations (protected species, private homes) | Same rules as the [GIS pack](https://github.com/Keven1894/co-agenticOS/blob/main/domains/gis/governance.md): no exact geometry in public figures |
| People in images | Consent or the institution's media rules |
| Unpublished results | Not in public drafts or shared slides before the author releases them |
| Internal notes about a figure (people, upstream service defects, codenames) *(from practice)* | Kept in the provenance record's internal section, never in the caption or methods text |
