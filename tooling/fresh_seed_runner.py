#!/usr/bin/env python3
"""
CAIN-42 Class E fresh-seed runner (release tooling).

One-command fresh-seed execution of the frozen inherited-step-size study.
Stdlib only. This tool generates a NEW plan with the requested seeds, runs the
frozen benchmark, and records everything an external reviewer needs:

  - fresh_seeds.txt      the exact seed list used
  - plan_used.json       the plan actually run (deterministic config capture)
  - environment.txt      OS / arch / Python fingerprint
  - result.json          raw statistical summary (from the frozen benchmark)
  - result_rows.jsonl    raw per-line rows
  - summary.txt          human-readable main-verdict summary

Usage:
  python3 fresh_seed_runner.py --first-seed 900000 --lines 24 --out-dir fresh_run
"""
from __future__ import annotations
import argparse, hashlib, json, os, platform, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE.parent / "kit"
STUDY = KIT / "study"

def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main(argv=None):
    ap = argparse.ArgumentParser(description="Run the frozen Class E study with fresh seeds.")
    ap.add_argument("--first-seed", type=int, required=True)
    ap.add_argument("--lines", type=int, required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args(argv)
    if a.lines < 12:
        print("refused: --lines must be >= 12 (see CLASS_E_PROTOCOL.md section 4)")
        return 1

    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=False)   # refuse to overwrite; a run happens once

    # 1. Build a fresh plan from the frozen one (same program hashes, new seeds).
    frozen_plan = json.loads((STUDY / "PLAN.json").read_text())
    plan = dict(frozen_plan)
    plan["first_seed"] = a.first_seed
    plan["lines"] = a.lines
    plan["status"] = "fresh-seed replication, internal release-engineering test; not a Class E designation"
    plan_path = out / "plan_used.json"
    plan_path.write_text(json.dumps(plan, indent=1) + "\n")

    # 2. Record the exact seed list.
    seeds = list(range(a.first_seed, a.first_seed + a.lines))
    (out / "fresh_seeds.txt").write_text("".join(f"{s}\n" for s in seeds))

    # 3. Environment fingerprint.
    env = {
        "os": platform.system(), "arch": platform.machine(),
        "python": platform.python_version(),
        "uname": " ".join(platform.uname()),
        "frozen_kit_sha256": {
            "PLAN.json": sha256_file(STUDY / "PLAN.json"),
            "compounding_benchmark.py": sha256_file(STUDY / "compounding_benchmark.py"),
            "five_gen_interfaces.py": sha256_file(STUDY / "five_gen_interfaces.py"),
        },
        "first_seed": a.first_seed, "lines": a.lines, "workers": a.workers,
    }
    (out / "environment.txt").write_text(json.dumps(env, indent=1, sort_keys=True) + "\n")

    # 4. Run the frozen benchmark (copied into a scratch dir so nothing is mutated).
    scratch = out / "scratch"
    scratch.mkdir()
    shutil.copy(STUDY / "compounding_benchmark.py", scratch)
    shutil.copy(STUDY / "five_gen_interfaces.py", scratch)
    res_json = out / "result.json"
    cmd = [sys.executable, "-I", str(scratch / "compounding_benchmark.py"),
           "run", str(plan_path), str(res_json)]
    run = subprocess.run(cmd, capture_output=True, text=True)
    if run.returncode != 0:
        print("benchmark failed:", run.stderr.strip() or run.stdout.strip())
        return run.returncode or 1
    # The benchmark writes result_rows.jsonl next to result.json (out_dir), not in scratch.

    # 5. Human-readable summary of the two main verdicts.
    res = json.loads(res_json.read_text())
    t = res["tests"]
    def line(name, key):
        x = t[key]
        return f"{name}: {x['mean']:+.3f} [{x['ci95'][0]:+.3f}, {x['ci95'][1]:+.3f}] {x['outcome']}"
    summary = "\n".join([
        f"study inherited-step-size-2026-12-30 (fresh seeds {a.first_seed}..{a.first_seed + a.lines - 1}, {a.lines} lines)",
        line("second order vs inheriting nothing (main)", "second_order_vs_no_inheritance"),
        line("second order vs first order (main)", "second_order_vs_first_order"),
        line("second order vs no search", "second_order_vs_frozen"),
        line("first order vs no search", "first_order_vs_frozen"),
        line("third order vs second order", "third_order_vs_second_order"),
        "compounding:", res["compounding_criterion"]["scientific_status"],
        "",
        "PASS (reproduction) means: 'second order vs nothing' stays negative (CONTRADICTED direction)",
        "and 'second order vs first order' is NOT SHOWN (does not flip to clear positive).",
    ])
    (out / "summary.txt").write_text(summary + "\n")
    print(summary)
    print(f"\nartifacts written to {out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
