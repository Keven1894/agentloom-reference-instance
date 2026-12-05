# AgentLoom reference instance

A minimal, working [AgentLoom](https://github.com/Keven1894/AgentLoom) agent instance. Clone it,
and in about 15 minutes your coding agent has a governed knowledge graph, a checked skill set and
its own working-session memory, ending with its **first checkpoint**: the resume point an agent
reads at the start of its next session, on this machine or another.

It is built from the three current releases:

| Release | What it gives this instance |
|---|---|
| [co-agenticOS 1.2.0](https://github.com/Keven1894/co-agenticOS/releases/tag/v1.2.0) ([DOI](https://doi.org/10.5281/zenodo.24815414)) | The governance: two domain packs, `general` and `scientific-visualization`, with their rules and skills |
| [AgentLoom 3.7.0](https://github.com/Keven1894/AgentLoom/releases/tag/v3.7.0) ([DOI](https://doi.org/10.5281/zenodo.24853417)) | The framework: knowledge graphs, validators, the skill contract, editor rule files, the workbench (`agentloom ui`), skill sharing |
| [agentloom-runtime 0.7.1](https://github.com/Keven1894/agentloom-runtime/releases/tag/v0.7.1) ([DOI](https://doi.org/10.5281/zenodo.24846592)) | The runtime: working-session memory in a local SQLite file, no server needed |

**You need** Python 3.11 or newer and git. Nothing else: no database, no account, no API key.

---

## 15 minutes: from clone to the first checkpoint

**1. Clone**

```bash
git clone https://github.com/Keven1894/agentloom-reference-instance.git
cd agentloom-reference-instance
```

**2. Install** AgentLoom and the runtime into a virtual environment (about 1–2 minutes)

<!-- quickstart:posix -->
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

<!-- quickstart:windows -->
```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

> **Install exactly this way. Do not run `pip install agentloom`**: that name on PyPI is an unrelated
> project, and it would install the wrong software. `requirements.txt` points at the AgentLoom release archive.
> Keep this instance in its own virtual environment, and keep `AGENTLOOM_*` and `DATABASE_URL` out of your
> system environment (they would override this instance's `.env`). More in
> [AgentLoom's guide to several instances on one machine](https://github.com/Keven1894/AgentLoom/blob/main/docs/guides/START_HERE.md#6-running-more-than-one-instance-on-a-machine).

**3. Create the agent's memory store**: a local SQLite file, `.agentloom/local.db`

<!-- quickstart:posix -->
```bash
cp .env.example .env
.venv/bin/agentloom-session init
```

<!-- quickstart:windows -->
```powershell
Copy-Item .env.example .env
.venv\Scripts\agentloom-session init
```

Expected: `applied: 1`. `.env` names the agent (`reference-agent`) and the local store; it is
git-ignored, so each clone has its own.

**4. Check the instance**

<!-- quickstart:posix -->
```bash
.venv/bin/agentloom doctor
```

<!-- quickstart:windows -->
```powershell
.venv\Scripts\agentloom doctor
```

Expected: every line `[ok  ]`, including `PASS — all 8 Tier-A validator(s) succeeded.` and
`Checked 11 skill file(s) … 0 violation(s).` The `packs` line says the two packs were `checked against
co-agenticOS v1.2.0`. The first time, `doctor` downloads that release from GitHub (about 300 KB), checks it
against a hash and keeps a copy in a cache, so this step needs internet once. With no internet it prints
`[warn] packs … not checked`, which is harmless here.

**5. The agent's first session**

<!-- quickstart:posix -->
```bash
.venv/bin/agentloom-session resume
.venv/bin/agentloom-session checkpoint --next "Read AGENTS.md, then add the first skill of my own"
.venv/bin/agentloom-session resume
```

<!-- quickstart:windows -->
```powershell
.venv\Scripts\agentloom-session resume
.venv\Scripts\agentloom-session checkpoint --next "Read AGENTS.md, then add the first skill of my own"
.venv\Scripts\agentloom-session resume
```

Expected:
- the first `resume` says `No previous session found for this identity. Starting fresh.`;
- `checkpoint` saves the resume point;
- the second `resume` shows it under `NEXT ACTION`.

This is what an agent does at the start and end of every session. **That is the first checkpoint.**

**6. Look at it**

```bash
.venv/bin/agentloom ui        # Windows: .venv\Scripts\agentloom ui
```

A read-only page opens at http://127.0.0.1:8760:
- the knowledge graph, as a graph and as a table;
- the 11 skills;
- the governance documents;
- the session you just checkpointed, under **Sessions**.

It listens on this machine only. Stop it with Ctrl+C.

> **Shorter commands**: activate the environment once per terminal, then drop the `.venv/...`
> prefix: `source .venv/bin/activate` (macOS/Linux) or `.venv\Scripts\Activate.ps1` (Windows; if
> PowerShell refuses, first run `Set-ExecutionPolicy -Scope Process Bypass`).

**Using Cursor?** [First run with Cursor](docs/first-run-with-cursor.md) walks through the same
path, then lets the agent in Cursor resume from your checkpoint, add a skill, and resume again
after a restart, with a timing sheet.

---

## Tour: a skill shared by another agent

This instance holds a skill it did not write: `notebook-handoff`, shared by another AgentLoom
instance (the reference deployment) as a recorded package.

- **A named person accepted the install.** See `skill_packages` in `.agentloom/instance.json`.
- **A different agent answered its quiz** through this instance's own knowledge graph. Its
  answers and the graded receipt are in `.agentloom/receipts/`.
- **The receipt went back** to the sharing instance's ledger. That made the share complete.

Try the receiving side yourself. The package as it was sent is in `examples/packages/`.

<!-- tour:posix -->
```bash
.venv/bin/agentloom-skills quiz questions skill:builder:notebook-handoff
.venv/bin/agentloom-skills uninstall skill:builder:notebook-handoff
.venv/bin/agentloom-skills install examples/packages/notebook-handoff --accepted-by "Your Name"
```

<!-- tour:windows -->
```powershell
.venv\Scripts\agentloom-skills quiz questions skill:builder:notebook-handoff
.venv\Scripts\agentloom-skills uninstall skill:builder:notebook-handoff
.venv\Scripts\agentloom-skills install examples/packages/notebook-handoff --accepted-by "Your Name"
```

Then let your agent answer the five questions from the installed skill and write them numbered in a
file (`1. …`). Grade them with
`agentloom-skills receipt skill:builder:notebook-handoff --answers answers.md --answered-by "my-agent"`.
How sharing works, from both sides: the [skill-sharing guide](https://github.com/Keven1894/AgentLoom/blob/main/docs/guides/skill-sharing.md).

---

## What is in it

| Path | What it is |
|---|---|
| `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/` | What your coding agent reads first: resume the session, follow the bootstrap, checkpoint before stopping. Generated from `agents/AGENT_BOOTSTRAP.md` |
| `agents/knowledge-graphs/` | The governed knowledge graphs (skills, knowledge, behaviors; builder and domain) |
| `agents/skills/builder/` | AgentLoom's general skill set (code quality, git workflow, model benchmarking, sharing a skill), and `notebook-handoff`, shared by another instance |
| `agents/skills/domain/` | The packs' skills: figure provenance records, publication maps, results talks, notifying a person and their agent, citing sources between agents, stakeholder updates |
| `docs/governance/` | The packs' governance: where a named person approves, supervision levels, exact and statistical checks |
| `.agentloom/instance.json` | The instance manifest: versions, packs, hosts, which files the framework manages |
| `.env.example` | Settings to copy to `.env`: the agent id and where session memory lives |
| `.agentloom/packages/`, `.agentloom/receipts/` | The installed shared package, the receiving agent's quiz answers, and the graded receipt |
| `examples/packages/` | The shared package as it was sent, for the tour |
| `docs/first-run-with-cursor.md` | The first-run tutorial with a timing sheet |

## Next steps

- **Open the folder in your editor's agent** (Cursor, Claude Code, or any host that reads
  `AGENTS.md`). It resumes from your checkpoint and works within the rules.
- **Add a skill**: a Markdown file with Agent Skills frontmatter in `agents/skills/`, then
  `agentloom-skills sync` gives it a node in the graph and `agentloom-skills validate` checks it
  ([skill contract](https://github.com/Keven1894/AgentLoom/blob/main/docs/builder/concepts/skill-contract.md)).
- **Grow the graph** only through [propose → review → accept](https://github.com/Keven1894/AgentLoom/blob/main/docs/builder/protocols/propose-review-protocol.md).
- **Share a skill with another agent**, recorded, with a quiz and a receipt
  ([guide](https://github.com/Keven1894/AgentLoom/blob/main/docs/guides/skill-sharing.md)).
- **Start your own instance** instead of this one: `agentloom init --name "My Agent"`
  ([start here](https://github.com/Keven1894/AgentLoom/blob/main/docs/guides/START_HERE.md)).
- **Work across machines**: move session memory to MySQL or a team session service
  (`agentloom-session migrate-store`; see the [runtime README](https://github.com/Keven1894/agentloom-runtime)).
- **Cite what you used** in a paper: `agentloom cite` prints BibTeX (or `--format apa`, or `--format methods` for one
  sentence) for the framework, the runtime and the packs, at the versions installed here, each with its own DOI.

## How this repository is kept honest

- **It was made by the framework, not by hand**:
  `agentloom init --name "Reference Agent" --domain scientific-visualization --pack general --pack scientific-visualization`,
  with co-agenticOS 1.2.0. The AgentLoom and runtime versions it runs are pinned in `requirements.txt` and
  recorded in `.agentloom/instance.json`; `agentloom upgrade` moves them.
- **CI runs this README.** On every push and once a week, the workflow in `.github/workflows/`
  runs the marked blocks of steps 2–5 verbatim on Ubuntu, macOS and Windows, checks that the
  workbench (step 6) serves the checkpoint, then runs the tour's blocks. It records how long each step took in the run's
  summary. A README edit that breaks the path fails CI.
- **The 15 minutes is meant to be measured with a person, not only by CI**: someone who has never
  used AgentLoom follows [the first-run tutorial](docs/first-run-with-cursor.md) on their own machine
  with a timing sheet. That has not been done yet; the result will be added here when it has.

## License

MIT. The packs' content comes from [co-agenticOS](https://github.com/Keven1894/co-agenticOS)
(MIT) and the framework files from [AgentLoom](https://github.com/Keven1894/AgentLoom) (MIT).
