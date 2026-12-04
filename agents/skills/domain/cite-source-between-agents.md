---
name: cite-source-between-agents
description: When one agent tells another agent (or its person) what a rule, document or standard says, send the original source with the summary, and have the receiver check the source before acting. Use for every instruction that paraphrases a rule, a guideline or a decision.
metadata:
  id: skill:domain:cite-source-between-agents
  category: general
  status: draft
  audience: domain
  pack_status: seed
  source: co-agenticOS/domains/general/skills/cite-source-between-agents
  generality: general
  independence: B0
  portability: P0
---

# Cite the Source Between Agents

## Purpose

A summary is allowed, but it is not the authority. Paraphrases drift: one agent's reading of a
brand guideline, a policy or a decision becomes another agent's instruction, and the error spreads
with nobody having looked at the original.

## Rules

**When sending:**
1. Write the summary in your own words if it helps, and put the citation next to it.
2. The citation must be something the receiver **can open**: a public URL, a shared resource
   identifier, or a quoted passage with the document and section. A path on the sender's own
   machine is not a citation.
3. Tell the receiver to open the source and compare it with the summary before changing a file, a
   page or a recorded rule.

**When receiving:**
4. Open the citation and compare before acting. If there is no citation, ask for one; do not act on
   the summary alone.
5. If the source and the summary disagree, **the source wins**. Report the disagreement to the
   sender. Do not edit the source to match the summary.

## Why

Checking costs the receiver a minute. Acting on a wrong summary can cost a redesign, and the error
then looks authoritative because it arrived as an instruction. The reference deployment adopted
this rule after a summary of a visual-identity guideline was acted on without the guideline, and
the guideline turned out not to say what the summary claimed.

## Gates and evidence

- **Exact check**: a citation is present and openable by the receiver.
- **Source authority**: see core principle 5, [source authority](https://github.com/Keven1894/co-agenticOS/blob/main/core/governance/05-source-authority.md):
  the original outranks any summary of it.

## Status and provenance

- **Status line**: *a required rule in one deployment; looking for a second.*
- **Harvested from**: EnviStor / Envita.
- **Generality**: general. It applies unchanged to any field where agents relay rules to one another.
