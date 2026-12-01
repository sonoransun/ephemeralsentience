#!/usr/bin/env python3
"""Run every toy model and report whether its self-checks pass.

Run from the repository root:

    python3 models/run_all.py            # one line per model
    python3 models/run_all.py --verbose  # also list each model's checks
    python3 models/run_all.py m05 m11    # only the models whose file name contains these words

Standard library only. Exit status is 0 only if every selected model passes.
"""

import json
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent


def run(path):
    started = time.time()
    done = subprocess.run([sys.executable, str(path), "--json"], capture_output=True, text=True)
    elapsed = time.time() - started
    try:
        data = json.loads(done.stdout)
    except ValueError:
        return {"file": path.name, "ok": False, "elapsed": elapsed, "title": "(no JSON output)",
                "checks": [], "error": (done.stderr or done.stdout).strip().splitlines()[-1:] or ["no output"]}
    checks = data.get("checks", [])
    ok = done.returncode == 0 and bool(data.get("all_passed")) and all(c.get("passed") for c in checks)
    return {"file": path.name, "ok": ok, "elapsed": elapsed, "title": data.get("title", ""), "checks": checks}


def main(argv):
    verbose = "--verbose" in argv
    words = [a for a in argv[1:] if not a.startswith("--")]
    files = sorted(p for p in HERE.glob("m[0-9][0-9]_*.py") if not words or any(w in p.name for w in words))
    if not files:
        print("no model files matched")
        return 2
    failures = 0
    total_checks = 0
    for path in files:
        result = run(path)
        passed = sum(1 for c in result["checks"] if c.get("passed"))
        total_checks += len(result["checks"])
        print("%-4s %-34s %3d/%-3d checks  %5.1fs  %s" % (
            "PASS" if result["ok"] else "FAIL", result["file"], passed, len(result["checks"]),
            result["elapsed"], result["title"]))
        if result.get("error"):
            print("       %s" % result["error"][0])
        if verbose or not result["ok"]:
            for check in result["checks"]:
                if verbose or not check.get("passed"):
                    print("       %-4s %s" % ("ok" if check.get("passed") else "FAIL", check.get("name", "")))
        if not result["ok"]:
            failures += 1
    print()
    print("%d models, %d checks, %d models failing" % (len(files), total_checks, failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
