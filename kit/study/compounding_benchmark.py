#!/usr/bin/env python3
"""
CAIN-42 compounding benchmark (Part III, v2.0.0): does improving the improver pay, at equal compute?

Version 1.0.0 is withdrawn: its five-generation arm kept a candidate only if it was better on the HELD-OUT data,
and its second- and third-order arms had other amounts of compute than their rivals.

Task: a rule with eight numbers puts items into bins online: it scores the space that would be left. Loss = bins used above the lower bound, in percent.
Every arm gets exactly the same number of measurements on training streams. Held-out and foreign streams are only
scored after an arm has finished all generations, and nothing is ever chosen by them.

Arms (five generations each)
  frozen          best fit, the textbook rule made by people; no search
  random          the budget spent on independent random rules
  no_inheritance  five separate searches from the start, the best on the training data is kept
  first_order     each generation starts from the best rule so far; the step size stays fixed
                  (this is the same thing as one long search: inheritance of the rule alone adds nothing to it)
  step_only       each generation starts again from best fit, but inherits and adjusts the step size of the search
  second_order    as first_order, and each generation also inherits and adjusts the step size from its success rate
  third_order     as second_order, and the strength of that adjustment is adjusted and inherited too

After that, inheritance into another world: a new search there with one generation's budget, starting from nothing,
from the inherited rule, from the inherited step size, or from both.

  python3 compounding_benchmark.py controls             does the instrument find a planted effect, and none where there is none?
  python3 compounding_benchmark.py run PLAN.json OUT    run a frozen plan (the hash of plan and program is checked)
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import statistics as st
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from five_gen_interfaces import assess_five_gen_compounding

GENS = 5
K = 8
START = tuple(i / (K - 1) for i in range(K))      # best fit: the less space is left, the better
ARMS = ("frozen", "random", "no_inheritance", "step_only", "first_order", "second_order", "third_order")
HEIRS = ("nothing", "rule", "step", "both")


def stream(rng, n, world):
    if world == "home":
        return [rng.uniform(.2, .5) for _ in range(n)]
    return [rng.uniform(.10, .32) if rng.random() < .55 else rng.uniform(.50, .75) for _ in range(n)]      # small and large items


def loss(w, streams):
    """percent of bins above the lower bound; lower is better"""
    total = 0.0
    for items in streams:
        bins = []                          # free space of each bin
        for x in items:
            best, at = math.inf, -1
            for i, free in enumerate(bins):
                if free + 1e-9 >= x:
                    a = min(max(0.0, free - x) * (K - 1), K - 1 - 1e-9)
                    j = int(a)
                    v = w[j] + (w[j + 1] - w[j]) * (a - j)
                    if v < best:
                        best, at = v, i
            if at < 0 or best > w[0] + 1:  # a rule may leave a bin closed that would keep a bad gap
                bins.append(1 - x)
            else:
                bins[at] -= x
        total += len(bins) / math.ceil(sum(items) - 1e-9) - 1
    return 100 * total / len(streams)


def play(arm, f, rng, per_gen, start=START, step0=.3, gens=GENS):
    """f(rule) = training loss. Returns the rule after every generation, the number of measurements used and the last step size."""
    used = 0

    def m(w):
        nonlocal used
        used += 1
        return f(w)
    if arm == "frozen":
        return [start] * gens, 0, step0
    out, best, best_f = [], start, None
    step, rate = step0, 1.5
    prev = None
    for g in range(gens):
        if arm in ("no_inheritance", "step_only"):
            cur, cur_f = start, m(start)
        elif best_f is None:
            best_f = m(start)
            cur, cur_f = best, best_f
        else:
            cur, cur_f = best, best_f
        begin, wins, tries = cur_f, 0, 0
        while used < (g + 1) * per_gen:
            c = tuple(rng.uniform(-2, 2) for _ in start) if arm == "random" else tuple(x + rng.gauss(0, step) for x in cur)
            v = m(c)
            tries += 1
            if v < cur_f:
                cur, cur_f, wins = c, v, wins + 1
        if best_f is None or cur_f < best_f:
            best, best_f = cur, cur_f
        if arm in ("step_only", "second_order", "third_order"):
            up = wins / max(1, tries) > .2                         # the well-known one-fifth rule
            if arm == "third_order" and prev is not None:
                rate = min(8.0, rate * 1.5) if up == prev else max(1.1, rate ** .5)
            step, prev = (step * rate if up else step / rate), up
        out.append(best)
    return out, used, step


def one(job):
    """one line: the same tasks for all arms, separate chance for each"""
    kind, seed, per_gen, n_train, n_test, length = job
    r = random.Random(f"{seed}/tasks")
    if kind == "packing":
        fr = [stream(r, length, "foreign") for _ in range(n_train)]
        tr, ho = ([stream(r, length, "home") for _ in range(k)] for k in (n_train, n_test))
        fo = [stream(r, length, "foreign") for _ in range(n_test)]
        assert not {tuple(x) for x in tr} & {tuple(x) for x in ho}
        f, tests = (lambda w: loss(w, tr)), {"held_out": lambda w: loss(w, ho), "foreign": lambda w: loss(w, fo)}
    else:
        aim = [r.gauss(0, 1) * 100 for _ in START] if kind == "planted" else [0, 0, 0]
        f = (lambda w: math.log10(1e-9 + math.dist(w, aim))) if kind == "planted" else (lambda w: r.random())     # "nothing": pure noise
        noise = random.Random(f"{seed}/test")
        tests = {"held_out": f if kind == "planted" else (lambda w: noise.random())}
    out = {}
    for a in ARMS:
        t = time.process_time()
        rules, used, step = play(a, f, random.Random(f"{seed}/{a}"), per_gen)
        assert a == "frozen" or used == GENS * per_gen, (a, used)
        out[a] = {"cpu": time.process_time() - t, "measurements": used, **{k: [g(w) for w in rules] for k, g in tests.items()}}
        out[a]["start"] = tests["held_out"](START)
        if a == "second_order":
            heir = (rules[-1], step)
    if kind == "packing":                  # the heirs get tasks they have never seen, all the same budget
        out["heirs"] = {}
        for h in HEIRS:
            rule = heir[0] if h in ("rule", "both") else START
            step = heir[1] if h in ("step", "both") else .3
            got, used, _ = play("first_order", lambda w: loss(w, fr), random.Random(f"{seed}/heir"), per_gen, rule, step, 1)
            assert used == per_gen
            out["heirs"][h] = {"before": loss(rule, fo), "after": loss(got[-1], fo)}
    return out


def interval(d, seed=1, n=4000):
    r = random.Random(seed)
    k = len(d)
    ms = sorted(sum(r.choices(d, k=k)) / k for _ in range(n))
    return [ms[int(.025 * n)], ms[int(.975 * n)]]


def compare(d):
    """d = advantage per line, plus is better. Sign-flip test, 95% bootstrap interval, effect size, smallest effect found with 80% power."""
    k, mean, sd = len(d), st.mean(d), st.stdev(d)
    r, n = random.Random(2), 5000
    hit = sum(abs(sum(x if r.random() < .5 else -x for x in d)) >= abs(sum(d)) - 1e-12 for _ in range(n))
    return {"n": k, "mean": mean, "ci95": interval(d), "p": (hit + 1) / (n + 1), "cohen_d": mean / sd if sd else 0.0,
            "better_worse_same": [sum(x > 1e-12 for x in d), sum(x < -1e-12 for x in d), sum(abs(x) <= 1e-12 for x in d)],
            "smallest_effect_80_percent_power": 2.8 * sd / math.sqrt(k)}


def holm(tests):
    top = 0.0
    for i, k in enumerate(sorted(tests, key=lambda k: tests[k]["p"])):
        top = max(top, min(1.0, tests[k]["p"] * (len(tests) - i)))
        tests[k]["p_holm"] = top
        lo, hi = tests[k]["ci95"]
        tests[k]["outcome"] = "SUPPORTED" if top < .05 and lo > 0 else "CONTRADICTED" if top < .05 and hi < 0 else "NOT_SHOWN"


def study(kind, seeds, per_gen, n_train=6, n_test=40, length=60, workers=4):
    jobs = [(kind, s, per_gen, n_train, n_test, length) for s in seeds]
    with ProcessPoolExecutor(workers) as ex:
        rows = list(ex.map(one, jobs, chunksize=2))
    end = lambda a, where="held_out": [x[a][where][-1] for x in rows]
    gain = lambda a, b, where="held_out": [q - p for p, q in zip(end(a, where), end(b, where))]
    tests = {f"second_order_vs_{b}": compare(gain("second_order", b)) for b in ("frozen", "random", "no_inheritance", "first_order")}
    tests["third_order_vs_second_order"] = compare(gain("third_order", "second_order"))
    tests["first_order_vs_frozen"] = compare(gain("first_order", "frozen"))
    if kind == "packing":
        for h in HEIRS[1:]:
            tests[f"heir_of_{h}_vs_nothing"] = compare([x["heirs"]["nothing"]["after"] - x["heirs"][h]["after"] for x in rows])
    # do the two inherited things help each other? (both - rule only) - (step only - neither), plus = more than their sum
    tests["rule_and_step_together"] = compare([p - q for p, q in zip(gain("second_order", "first_order"), gain("step_only", "no_inheritance"))])
    holm(tests)
    steps = {}
    for a in ("first_order", "second_order", "third_order"):
        path = [[x[a]["start"], *x[a]["held_out"]] for x in rows]
        steps[a] = [{"mean": st.mean(d), "ci95": interval(d)} for d in ([p[g] - p[g + 1] for p in path] for g in range(GENS))]
    level = {a: {"held_out_loss": st.mean(end(a)), "measurements": rows[0][a]["measurements"], "cpu_seconds": st.mean(x[a]["cpu"] for x in rows)} for a in ARMS}
    for a in ARMS:
        if kind == "packing":
            level[a]["foreign_loss"] = st.mean(end(a, "foreign"))
        s = level[a]["cpu_seconds"]
        level[a]["gain_per_cpu_second"] = None if a == "frozen" else (level["frozen"]["held_out_loss"] - level[a]["held_out_loss"]) / s
    regress = {a: st.mean(p > q + 1e-12 for p, q in zip(end(a), end("frozen"))) for a in ARMS}
    kept = [(x["second_order"]["start"] - x["second_order"]["held_out"][-1]) - (x["second_order"]["start"] - x["second_order"]["held_out"][0]) for x in rows]
    crit = assess_five_gen_compounding([s["ci95"] for s in steps["second_order"]],
                                       {b: tests[f"second_order_vs_{b}"]["ci95"] for b in ("frozen", "random", "no_inheritance", "first_order")})
    if kind == "packing":
        level["heirs"] = {h: {w: st.mean(x["heirs"][h][w] for x in rows) for w in ("before", "after")} for h in HEIRS}
    return {"kind": kind, "lines": len(rows), "measurements_per_generation": per_gen, "levels": level, "tests": tests, "gain_per_generation": steps,
            "share_of_lines_worse_than_best_fit": regress, "generation_5_minus_generation_1": {"mean": st.mean(kept), "ci95": interval(kept)},
            "compounding_criterion": crit, "rows": rows}


def controls():
    """The instrument must notice an effect that is there, and report none where there is only noise."""
    good = study("planted", range(40), 30)
    alarms = sum(any(t["outcome"] != "NOT_SHOWN" for k, t in study("nothing", range(1000 * i, 1000 * i + 40), 30)["tests"].items()) for i in range(1, 21))
    return {"planted_effect_found": good["tests"]["second_order_vs_first_order"]["outcome"] == "SUPPORTED",
            "planted_five_generation_criterion_met": good["compounding_criterion"]["local_criterion_met"],
            "planted_gain": good["tests"]["second_order_vs_first_order"]["mean"], "false_alarms_in_20_studies_of_noise": alarms}


def main():
    if sys.argv[1:] == ["controls"]:
        print(json.dumps(controls(), indent=1))
        return 0
    if len(sys.argv) != 4 or sys.argv[1] != "run":
        print(__doc__)
        return 2
    plan_raw = Path(sys.argv[2]).read_bytes()
    plan = json.loads(plan_raw)
    sha = lambda b: hashlib.sha256(b).hexdigest()
    here = Path(__file__).resolve()
    if plan["program_sha256"] != {n: sha((here.parent / n).read_bytes()) for n in ("compounding_benchmark.py", "five_gen_interfaces.py")}:
        print("refused: the program is not the one in the plan")
        return 1
    out = Path(sys.argv[3])
    if out.exists():
        print("refused: the result exists already; a planned run happens once")
        return 1
    a, n = plan["first_seed"], plan["lines"]
    res = study("packing", range(a, a + n), plan["measurements_per_generation"])
    rows = res.pop("rows")
    out.write_text(json.dumps({"plan_sha256": sha(plan_raw), "evidence_level": "L2, one machine, one author", **res}, indent=1) + "\n")
    out.with_name(out.stem + "_rows.jsonl").write_text("".join(json.dumps(x) + "\n" for x in rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
