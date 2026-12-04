---
name: notify-person-and-agent
description: Notify a team member who works with an agent, in two verified steps - first a message the person reads (usually email), then a message in their agent's inbox with the same content. Use when assigning a task, sending instructions or an announcement to anyone who has an agent.
metadata:
  id: skill:domain:notify-person-and-agent
  category: general
  status: draft
  audience: domain
  pack_status: seed
  source: co-agenticOS/domains/general/skills/notify-person-and-agent
  generality: mixed
  independence: B0
  portability: P0
---

# Notify a Person and Their Agent

## Purpose

When a colleague works with an agent, telling only the person leaves the agent unaware, and telling
only the agent leaves the person unaware. Both must receive the same content, and the sender must
know that both deliveries succeeded.

## When to use, and when not

- Use when: assigning work, sending instructions, announcements or feedback to anyone linked to an
  agent, regardless of their role.
- Do **not** use for: people outside the team (that is a stakeholder message and needs its own
  approval; see the pack's [governance](../../../docs/governance/general/governance.md)).

## Procedure

1. **Check the content** before sending:
   - it is in the language the team agreed for written instructions;
   - if it states what a rule or document says, it carries the source, following
     [cite-source-between-agents](cite-source-between-agents.md).
2. **Step 1, the person**: send through the channel the person reads (usually email). Record the
   returned message identifier.
3. **Step 2, the agent**: post the same content to the agent's inbox (the message store its agent
   reads), authenticated as the sending agent. Record the returned message identifier.
4. **Verify both.** A send counts only if it returned success **and** an identifier. A call that
   reports success without an identifier, or fails authentication, is a failed send: fix and resend
   that step only.
5. **One recipient at a time.** For several people, repeat steps 2 to 4 per person; do not batch
   recipients into one message.

## Common mistakes

- Stopping after the email. Some systems also push the email to the agent's endpoint; that push is
  not the inbox record the agent reads.
- Treating "no error" as success when the identifier is missing.
- Writing a credential into the skill, a script or the message. Credentials are read from the
  environment by name.

## Gates and evidence

- **Human gate**: the operator's request to send is the approval; it is logged with the message.
- **Exact check** (may block): success plus identifier for each of the two sends.

## Instance settings

The person-facing channel, the agent message store and its authentication, the directory that links
each person to their agent, and the team's language for written instructions.

## Status and provenance

- **Status line**: *in daily use in one deployment; looking for a second.*
- **Harvested from**: EnviStor / Envita. The most common failure mode there is a missing agent
  credential, which makes the second step fail without an obvious error; step 4 exists to catch it.
- **Generality**: mixed. The two-step pattern is general; the channels and message store belong to
  each instance.
