#!/usr/bin/env python3
"""Counts again from result_rows.jsonl and compares with result.json. Python 3 only. Shares no code with the benchmark;
intervals by the t formula, while the benchmark resampled the lines."""
import hashlib, json, math, statistics as st
from pathlib import Path
H = Path(__file__).resolve().parent; rows = [json.loads(x) for x in (H / "result_rows.jsonl").read_text().splitlines()]
R, plan = json.loads((H / "result.json").read_text()), json.loads((H / "PLAN.json").read_text())
sha = lambda n: hashlib.sha256((H / n).read_bytes()).hexdigest(); bad = 0
def say(ok, *a):
    global bad
    bad += not ok; print(*a, "" if ok else "  DIFFERS")
say(R["plan_sha256"] == sha("PLAN.json") and all(sha(k) == v for k, v in plan["program_sha256"].items()), "plan and programs are the ones named in the result")
say(len(rows) == plan["lines"] == 120, len(rows), "lines"); T = 1.98010
def show(name, d, key):
    m, h, t = st.mean(d), T * st.stdev(d) / math.sqrt(len(d)), R["tests"][key]
    say(abs(m - t["mean"]) < 1e-9 and abs(m - h - t["ci95"][0]) < .03 and abs(m + h - t["ci95"][1]) < .03, f"{name}: {m:+.2f} ({m-h:+.2f} to {m+h:+.2f}), {t['outcome'].replace('_', ' ')}")
end = lambda r, a: r[a]["held_out"][-1]; W = {"frozen": "no search", "random": "random rules", "no_inheritance": "inheriting nothing", "first_order": "inheriting the rule only"}
print("Waste saved at the end, percentage points; plus means the first is better")
for b in ("no_inheritance", "first_order", "random", "frozen"): show(f"rule and step size inherited, against {W[b]}", [end(r, b) - end(r, "second_order") for r in rows], f"second_order_vs_{b}")
show("adjusting the adjustment too, against not doing so", [end(r, "second_order") - end(r, "third_order") for r in rows], "third_order_vs_second_order")
show("inheriting the rule only, against no search", [end(r, "frozen") - end(r, "first_order") for r in rows], "first_order_vs_frozen")
for h, w in (("rule", "the rule"), ("step", "the step size"), ("both", "both")): show(f"new world, start with {w}, against starting from nothing", [r["heirs"]["nothing"]["after"] - r["heirs"][h]["after"] for r in rows], f"heir_of_{h}_vs_nothing")
def beside(name, a, b):
    d = [end(r, b) - end(r, a) for r in rows]; m, h = st.mean(d), T * st.stdev(d) / math.sqrt(len(d)); print(f"beside the plan, {name}: {m:+.2f} ({m-h:+.2f} to {m+h:+.2f})")
beside("starting anew each time, adjusting the step against a fixed step", "step_only", "no_inheritance")
beside("fixed step, inheriting the rule against starting anew", "first_order", "no_inheritance")
print("Mean waste at the end:", ", ".join(f"{a} {st.mean(end(r, a) for r in rows):.2f}" for a in R["levels"] if a != "heirs"))
print("Gain per generation, rule and step size inherited:", end=" ")
for g in range(5):
    d = [([r["second_order"]["start"]] + r["second_order"]["held_out"])[g] - r["second_order"]["held_out"][g] for r in rows]; print(f"{st.mean(d):+.3f}", end=" ")
print("\nMeasurements per line:", ", ".join(f"{a} {rows[0][a]['measurements']}" for a in R["levels"] if a != "heirs"), "| same in every line:", all(r[a]["measurements"] == rows[0][a]["measurements"] for r in rows for a in R["levels"] if a != "heirs"))
print("Processor seconds per line:", ", ".join(f"{a} {st.mean(r[a]['cpu'] for r in rows):.2f}" for a in R["levels"] if a not in ("heirs", "frozen")))
print("everything agrees" if not bad else f"{bad} differences"); raise SystemExit(bool(bad))
