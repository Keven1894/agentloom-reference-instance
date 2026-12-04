# General — Governance Placements

Where the [core governance principles](https://github.com/Keven1894/co-agenticOS/blob/main/core/governance/README.md) apply to communication.

## 1. Where a named person must approve

| Step | Why it is consequential | Who approves |
|---|---|---|
| A message to anyone outside the team (stakeholders, partners, funders, the public) | Cannot be unsent; speaks for the team | The person accountable for that relationship |
| A message inside the team that assigns work or states a rule | People act on it | The operator who asked for it (the request is the approval, and is logged with the message) |
| A scheduled message with no person in the run | Repeats without anyone looking | Whoever set up the schedule; the schedule itself is reviewed like code. With several machines running, only one may send (see AgentLoom's effect gating) |

## 2. Default supervision levels

| Task | Default level |
|---|---|
| Draft a stakeholder update | AI assistance (the person writes the final version) |
| Send an operator-requested notice inside the team | HITL (the request is the approval) |
| Send anything outside the team | HITL, never higher |

## 3. Exact and statistical checks

| Check | Kind | May it block? |
|---|---|---|
| Each send returned success **and** an identifier for the stored message | Exact | Yes: a send without an identifier is treated as not sent |
| "This message duplicates an earlier one" from a similarity score | Statistical | No: flag only (see core principle 2) |

## 4. Sensitive data

Never put credentials, tokens or private paths in a message, a message template, or a skill. Name a
credential by its environment-variable name only.
