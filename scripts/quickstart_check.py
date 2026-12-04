"""Run this repository's README quick start, verbatim, the way a newcomer would.

    python scripts/quickstart_check.py --shell posix      # bash blocks (Linux, macOS)
    python scripts/quickstart_check.py --shell windows    # PowerShell blocks (Windows)

1. Clones this checkout into a fresh temporary folder (tracked files only, like `git clone`).
2. Runs each README block marked `<!-- quickstart:posix -->` or `<!-- quickstart:windows -->`,
   in order, in that folder, with bash or PowerShell; any failing command stops the run.
3. Starts the workbench (step 6) and checks that it serves the checkpoint just written.
4. Prints the time per step, and appends a table to $GITHUB_STEP_SUMMARY when it is set.

Exit code 0 only if every step passed.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
NEXT = "Read AGENTS.md, then add the first skill of my own"


def blocks(readme: str, shell: str, section: str = "quickstart") -> list[str]:
    pattern = re.compile(r"<!-- (\w+):(\w+) -->\s*\n```\w*\n(.*?)\n```", re.S)
    return [code for sec, kind, code in pattern.findall(readme) if sec == section and kind == shell]


def run_block(code: str, shell: str, cwd: Path) -> subprocess.CompletedProcess:
    if shell == "posix":
        cmd = ["bash", "-e", "-o", "pipefail", "-c", code]
    else:
        # Windows PowerShell 5.1, the shell a newcomer on Windows has by default. A failing
        # native command does not stop a 5.1 script, so each line is followed by an exit-code check.
        lines = [f"{line}\nif ($LASTEXITCODE) {{ exit $LASTEXITCODE }}" for line in code.splitlines() if line.strip()]
        script = "$ErrorActionPreference = 'Stop'\n" + "\n".join(lines)
        cmd = ["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", script]
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def check_workbench(cwd: Path, shell: str) -> str:
    exe = cwd / (".venv/Scripts/agentloom.exe" if shell == "windows" else ".venv/bin/agentloom")
    port = free_port()
    proc = subprocess.Popen([str(exe), "ui", "--port", str(port), "--no-browser"], cwd=cwd,
                            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    try:
        base = f"http://127.0.0.1:{port}"
        for _ in range(90):
            try:
                req = urllib.request.Request(base + "/api/sessions", headers={"X-AgentLoom-Workbench": "1"})
                body = json.loads(urllib.request.urlopen(req, timeout=5).read().decode("utf-8"))
                break
            except OSError:
                if proc.poll() is not None:
                    raise RuntimeError(proc.stderr.read().decode(errors="replace")[-1500:])
                time.sleep(1)
        else:
            raise RuntimeError("the workbench did not answer within 90 s")
        if NEXT not in json.dumps(body):
            raise RuntimeError("the workbench's Sessions panel does not show the checkpoint")
        return "the Sessions panel shows the checkpoint"
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=15)
        except subprocess.TimeoutExpired:
            proc.kill()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shell", choices=("posix", "windows"), required=True)
    args = ap.parse_args()
    # Windows consoles default to a legacy code page; the steps' output is UTF-8.
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    steps = blocks((REPO / "README.md").read_text(encoding="utf-8"), args.shell)
    if len(steps) < 4:
        print(f"expected at least 4 marked {args.shell} blocks in README.md, found {len(steps)}")
        return 1
    work = Path(tempfile.mkdtemp(prefix="quickstart-")) / "agentloom-reference-instance"
    subprocess.run(["git", "clone", "-q", str(REPO), str(work)], check=True)
    rows, ok, started = [], True, time.monotonic()
    for i, code in enumerate(steps, 2):  # README step 1 is the clone
        t0 = time.monotonic()
        done = run_block(code, args.shell, work)
        seconds = time.monotonic() - t0
        first = code.splitlines()[0]
        # `doctor` must report the packs as checked: it fetches the co-agenticOS release itself.
        packs_checked = "agentloom doctor" not in code or "checked against co-agenticOS" in done.stdout
        rows.append((f"step {i}", first, seconds, done.returncode == 0 and packs_checked))
        print(f"--- step {i} ({seconds:.1f} s, exit {done.returncode}): {first}")
        print(done.stdout[-3000:])
        if done.returncode == 0 and not packs_checked:
            print("doctor did not report the packs as checked against co-agenticOS", file=sys.stderr)
            ok = False
            break
        if done.returncode != 0:
            print(done.stderr[-3000:], file=sys.stderr)
            ok = False
            break
    if ok:
        t0 = time.monotonic()
        try:
            note = check_workbench(work, args.shell)
            rows.append(("step 6", "agentloom ui: " + note, time.monotonic() - t0, True))
        except Exception as exc:  # noqa: BLE001 - report and fail
            rows.append(("step 6", f"agentloom ui: {exc}", time.monotonic() - t0, False))
            ok = False
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    for n, code in enumerate(blocks(readme, args.shell, "tour") if ok else [], 1):
        t0 = time.monotonic()
        done = run_block(code, args.shell, work)
        rows.append((f"tour {n}", code.splitlines()[0], time.monotonic() - t0, done.returncode == 0))
        print(f"--- tour {n} (exit {done.returncode})\n{done.stdout[-3000:]}")
        if done.returncode != 0:
            print(done.stderr[-3000:], file=sys.stderr)
            ok = False
            break
    total = time.monotonic() - started
    lines = [f"### Quick start ({args.shell}, {sys.platform}): {'passed' if ok else 'FAILED'} in {total:.0f} s", "",
             "| Step | First command | Seconds | Result |", "|---|---|---:|---|"]
    lines += [f"| {s} | `{c}` | {t:.1f} | {'ok' if good else 'FAILED'} |" for s, c, t, good in rows]
    report = "\n".join(lines)
    print(report)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(report + "\n\n")
    shutil.rmtree(work.parent, ignore_errors=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
