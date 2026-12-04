# General Domain Pack

**Scope**: Work practices every field shares when people and their agents collaborate:
communicating with stakeholders, and passing instructions to a person and to the agent that works
with them.
**For**: any team whose members each work with an agent.
**Status**: seed · independence B0 · portability P0

---

## Why a "general" pack

Some practices are not principles (they are procedures, with steps) and do not belong to one field.
A tax team and a GIS lab both need to tell a colleague *and* that colleague's agent about a new task.
Such practices live here, so field packs do not each reinvent them.

What does **not** belong here: skills for building and operating agents themselves (engineering,
evaluation, model selection, software-engineering practice). Those live in the
[AgentLoom](https://github.com/Keven1894/AgentLoom) general skill set.

## Contents

| File | What it is |
|---|---|
| [governance.md](governance.md) | Gates and supervision defaults for communication |
| [skills/notify-person-and-agent](../../../agents/skills/domain/notify-person-and-agent.md) | Two-step notice: the person first, then their agent; both verified |
| [skills/cite-source-between-agents](../../../agents/skills/domain/cite-source-between-agents.md) | When one agent tells another what a rule says, send the source; the receiver checks it |
| [skills/stakeholder-update](../../../agents/skills/domain/stakeholder-update.md) | A periodic progress update for people outside the team |

## Inherited principles

Everything in the [core governance principles](https://github.com/Keven1894/co-agenticOS/blob/main/core/governance/README.md) applies.

## Reference agent

Harvested from **EnviStor / Envita**, whose builder agent coordinates a team of people who each work
with their own agent. The two-step notice and the cite-the-source rule are in daily use there; the
stakeholder update is a written manual procedure.

## Status

- **Independence: B0.**
- **Portability: P0.**
- **Looking for**: any team in another field that uses one of these practices, or found a better one.
