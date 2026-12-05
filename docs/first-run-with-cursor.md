# First run: this instance on your own computer, with Cursor

A tutorial for someone who has never used AgentLoom. It takes you from an empty computer to an
agent in Cursor that knows where the last session stopped. It is also a **test of this
repository**: the README promises "about 15 minutes from clone to the first checkpoint", and your
times and stumbles say whether that is true.

Keep the **timing sheet** at the end open beside you and fill it in as you go.

---

## Part 0 — Before you start (not timed)

Install these if you do not have them, then check each one in a new terminal (PowerShell on
Windows, Terminal on macOS):

| Tool | Get it | Check |
|---|---|---|
| Python 3.11 or newer | https://www.python.org/downloads/ (Windows: tick **"Add python.exe to PATH"** in the installer) | `python --version` (macOS: `python3 --version`) |
| Git | https://git-scm.com/downloads | `git --version` |
| Cursor | https://cursor.com | opens, and you are signed in |

Pick a folder for projects (for example `Documents\projects`) and `cd` into it in the terminal.

---

## Part A — The 15 minutes (timed)

**Start the clock** when you type the first command below. Use a terminal outside Cursor for this
part, exactly as the README says.

1. Follow the [README](../README.md), section "15 minutes: from clone to the first checkpoint",
   steps **1 to 5**. Use the PowerShell blocks on Windows and the bash blocks on macOS or Linux.
   Copy each block as it is.
2. **Stop the clock** when the second `agentloom-session resume` in step 5 shows your sentence
   under `NEXT ACTION`. Write the time down.
3. Then step 6, `agentloom ui`, opens the workbench. Find your session under **Sessions**, then
   stop the workbench with Ctrl+C. This part is not timed.

If something fails, **do not fix it from memory or ask anyone yet**. Copy the full error into the
sheet, then try once more by reading the README again. A stumble is the result this test is
looking for.

---

## Part B — The agent in Cursor (recorded, not part of the 15 minutes)

1. In Cursor: **File → Open Folder**, and choose the `agentloom-reference-instance` folder.
2. Open Cursor's terminal (**Terminal → New Terminal**) and activate the environment, so the
   agent can run the commands:
   - Windows: `.venv\Scripts\Activate.ps1`. If PowerShell refuses, first run
     `Set-ExecutionPolicy -Scope Process Bypass`.
   - macOS/Linux: `source .venv/bin/activate`

   The prompt now starts with `(.venv)`.
3. Open the chat in **Agent** mode and send:

   > Start the session as AGENTS.md says.

   **Expected:** the agent runs `agentloom-session resume` and tells you the next action you wrote
   in Part A. It found it in the session store, not in this chat.
4. Ask:

   > Which skills does this instance have, and where does each one come from?

   **Expected:** eleven skills:
   - four from AgentLoom's general set;
   - six from the two co-agenticOS packs;
   - `notebook-handoff`, shared by another instance. It has a receipt in `.agentloom/receipts/`.
5. Ask it to grow the instance by the rules:

   > Add a small skill called weekly-summary that explains how to write a weekly progress summary
   > for a supervisor. Follow the skill contract, then sync and validate the skills.

   **Expected:** a new Markdown file under `agents/skills/`, then `agentloom-skills sync`, then
   `agentloom-skills validate` ending in `0 violation(s)`.
6. Send:

   > Checkpoint before we stop.

   **Expected:** `agentloom-session checkpoint --next "…"` with a next action the agent wrote.
7. **Close Cursor completely, open the folder again**, activate the environment again (step 2), and
   send "Start the session as AGENTS.md says." **Expected:** the agent reports the next action
   from step 6.

That last step is the point of the whole thing: a new session that knows where the old one stopped.

---

## What counts as a pass

- **Part A:** from the first command to `NEXT ACTION` in **15 minutes or less**, with no help
  beyond the README.
- **Part B:** the agent resumes from your checkpoint (steps 3 and 7) and adds a skill that
  validates (step 5), without you telling it the commands.

---

## Timing sheet

Copy this into a note and fill it in.

```text
Computer / OS:                 (e.g. Windows 11 home PC)
Python version:                (python --version)
Date:

PART A (clock starts at git clone)
  start time:
  step 1 clone        done at:      notes:
  step 2 install      done at:      notes:
  step 3 memory store done at:      notes:
  step 4 doctor       done at:      notes:  (any line that is not [ok  ]? the packs line should say "checked against co-agenticOS"; it warns only with no internet)
  step 5 checkpoint   done at:      notes:
  TOTAL minutes (clone -> NEXT ACTION):
  step 6 workbench showed the session? yes / no

PART B (Cursor)
  activation worked?               yes / no   notes:
  3. agent resumed by itself?      yes / no   what it said:
  4. skills listed correctly?      yes / no
  5. new skill validated?          yes / no   violations:
  6. checkpoint written?           yes / no
  7. after restart, resumed?       yes / no   what it said:

STUMBLES (everything you had to guess, re-read, or fix; paste errors in full)
  -
```

Send the filled sheet back to the maintainers. Every stumble becomes a fix in the README or in
the framework.
