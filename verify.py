"""Run every example in this repository and check it against the book.

Each example file ends with the output printed in the book:

    # Expected output:
    #   apple
    #   banana

This script runs every file with the current interpreter, in a throwaway copy
of its folder (so example-created files never land in the repo), and compares
what it prints with that block.

Usage:
    python verify.py                 # everything
    python verify.py ch10            # only paths containing "ch10"
    python verify.py -v              # show diffs for failures
"""
import ast
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import difflib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HEADER = "# Python Won't Bite"
TIMEOUT = 120

ENV = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1",
           PYTHONDONTWRITEBYTECODE="1")


def parse(path):
    """Return (expected_output or None, directives dict)."""
    text = path.read_text(encoding="utf-8")
    directives = {}
    for m in re.finditer(r"^# verify: (\S+) ?(.*)$", text, re.M):
        key, value = m.group(1), m.group(2).strip()
        directives[key] = ast.literal_eval(value) if key == "stdin" else value
    expected = None
    m = re.search(r"^# Expected output[^\n]*:\n((?:#.*\n?)*)", text, re.M)
    if m:
        lines = []
        for line in m.group(1).splitlines():
            if line.startswith("#   "):
                lines.append(line[4:])
            elif line.strip() == "#":
                lines.append("")
            else:
                break
        expected = "\n".join(lines)
    return expected, directives


def normalise(text):
    text = text.replace("\r\n", "\n")
    text = re.sub(r"0x[0-9a-fA-F]+", "0x...", text)
    lines = [line.rstrip() for line in text.split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines)


def run_file(src, workdir, stdin=None, extra_env=None):
    env = dict(ENV, **(extra_env or {}))
    return subprocess.run([sys.executable, src.name], cwd=workdir, input=stdin,
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=TIMEOUT, env=env)


def port_free(port):
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", port)) != 0


def check(path, verbose):
    """Return (status, detail). status in pass/fail/skip."""
    expected, d = parse(path)
    if "network" in d:
        return "skip", "calls a placeholder URL (api.example.com)"
    if "module" in d:
        compile(path.read_text(encoding="utf-8"), str(path), "exec")
        return "pass", "module (compiles)"

    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "w"
        shutil.copytree(path.parent, work)
        target = work / path.name

        server = None
        if "server" in d:
            try:
                import uvicorn, fastapi  # noqa: F401
            except ImportError:
                return "skip", "fastapi/uvicorn not installed"
            if not port_free(8000):
                return "skip", "port 8000 busy"
            server = subprocess.Popen(
                [sys.executable, "-m", "uvicorn", "main:app", "--port", "8000"],
                cwd=work, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=ENV)
            for _ in range(60):
                if not port_free(8000):
                    break
                time.sleep(0.25)
        try:
            extra = dict([d["env"].split("=", 1)]) if "env" in d else None
            r = run_file(target, work, d.get("stdin"), extra)
        except subprocess.TimeoutExpired:
            return "fail", f"timed out after {TIMEOUT}s"
        finally:
            if server:
                server.terminate()
                server.wait()

    missing = re.search(r"ModuleNotFoundError: No module named '([\w.]+)'", r.stderr)
    if missing and missing.group(1).split(".")[0] in {
            "numpy", "pandas", "requests", "pytest", "fastapi", "uvicorn"}:
        return "skip", f"package not installed: {missing.group(1)}"

    if "expect-error" in d:
        name = d["expect-error"]
        if r.returncode != 0 and name in r.stderr:
            return "pass", f"raises {name} as the book shows"
        return "fail", f"expected {name}, got rc={r.returncode}\n{r.stderr[-400:]}"

    if expected is not None and "Traceback (most recent call last)" in expected:
        before = expected.split("Traceback (most recent call last)")[0]
        last = normalise(expected).splitlines()[-1].strip()
        got_last = normalise(r.stderr).splitlines()[-1].strip() if r.stderr.strip() else ""
        if r.returncode != 0 and got_last == last and normalise(r.stdout) == normalise(before):
            return "pass", "traceback matches the book"
        return "fail", f"traceback differs: {got_last!r} vs {last!r}"

    if r.returncode != 0:
        return "fail", "exit code %d\n%s" % (r.returncode, r.stderr[-800:])
    if "version-specific" in d:
        if normalise(r.stdout) == normalise(expected):
            return "pass", "output matches the book"
        return "pass", "runs cleanly (output is specific to the Python version)"
    if expected is None or "varies" in d:
        return "pass", "runs cleanly" + (" (output varies)" if "varies" in d else "")
    if normalise(r.stdout) == normalise(expected):
        return "pass", "output matches the book"
    detail = "output differs from the book"
    if verbose:
        diff = difflib.unified_diff(normalise(expected).splitlines(),
                                    normalise(r.stdout).splitlines(),
                                    "book", "actual", lineterm="")
        detail += "\n" + "\n".join(diff)
    return "fail", detail


def run_pytest(folder):
    try:
        import pytest  # noqa: F401
    except ImportError:
        return "skip", "pytest not installed"
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "w"
        shutil.copytree(folder, work)
        tests = sorted(p.name for p in work.glob("test_*.py"))
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                            *tests], cwd=work, capture_output=True, text=True, env=ENV,
                           timeout=TIMEOUT)
    summary = (r.stdout.strip().splitlines() or ["?"])[-1]
    return ("pass" if r.returncode == 0 else "fail"), f"pytest: {summary}"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    verbose = "-v" in sys.argv
    files = sorted(p for p in ROOT.glob("*/**/*.py")
                   if p.read_text(encoding="utf-8").startswith(HEADER)
                   and not p.name.startswith("test_"))
    if args:
        files = [p for p in files if any(a in p.as_posix() for a in args)]

    print(f"Python {sys.version.split()[0]}  ({sys.executable})")
    print(f"Checking {len(files)} examples...\n")
    counts = {"pass": 0, "fail": 0, "skip": 0}
    failures = []
    for p in files:
        status, detail = check(p, verbose)
        counts[status] += 1
        rel = p.relative_to(ROOT).as_posix()
        if status != "pass":
            print(f"  {status.upper():4}  {rel}: {detail.splitlines()[0]}")
        if status == "fail":
            failures.append((rel, detail))

    for folder in sorted({p.parent for p in ROOT.glob("chapters/**/test_*.py")}):
        if args and not any(a in folder.as_posix() for a in args):
            continue
        status, detail = run_pytest(folder)
        counts[status] += 1
        print(f"  {status.upper():4}  {folder.relative_to(ROOT).as_posix()}/  {detail}")
        if status == "fail":
            failures.append((folder.name, detail))

    print(f"\n{counts['pass']} passed, {counts['fail']} failed, {counts['skip']} skipped")
    if failures and verbose:
        for rel, detail in failures:
            print(f"\n--- {rel}\n{detail}")
    sys.exit(1 if counts["fail"] else 0)


if __name__ == "__main__":
    main()
