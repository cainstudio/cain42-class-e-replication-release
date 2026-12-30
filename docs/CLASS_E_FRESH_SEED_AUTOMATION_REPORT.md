# Class E Fresh-Seed Automation Report

**Date:** 30 December 2026
**Tool:** `tooling/fresh_seed_runner.py`

## 1. Requirement

Directive 204 §2.A: one-command fresh-seed execution, explicit seed-list recording,
deterministic configuration capture, raw output preservation, statistical summary.

## 2. What the tool does

```bash
python3 tooling/fresh_seed_runner.py --first-seed 900000 --lines 120 --out-dir fresh_run
```

It performs, in order:

1. Loads the frozen `kit/study/PLAN.json` and produces a new plan with the
   requested `first_seed`/`lines`, keeping the frozen program hashes unchanged.
2. Records the exact seed list to `fresh_seeds.txt`.
3. Writes `environment.txt` (OS, arch, Python, uname, frozen-kit SHA-256 of
   `PLAN.json` + both programs, seed range, worker count).
4. Copies the two program files into an isolated `scratch/` and runs
   `compounding_benchmark.py run` against the new plan (program-hash check passes).
5. Captures `result.json` and `result_rows.jsonl` (raw, unmodified).
6. Emits `summary.txt` with the two main verdicts and the compounding status.

Artifacts per run: `fresh_seeds.txt`, `plan_used.json`, `environment.txt`,
`result.json`, `result_rows.jsonl`, `summary.txt`.

## 3. Results of the demonstration run (this machine)

Fresh seeds `900000..900119` (120 lines), Python 3.14.4, Linux x86_64:

| Test | Original (seeds 100000..100119) | Fresh (seeds 900000..900119) |
|---|---|---|
| second order vs nothing (main) | −0.52 (−0.74, −0.30) **CONTRADICTED** | −0.39 (−0.59, −0.19) **CONTRADICTED** |
| second order vs first order (main) | −0.25 (−0.51, +0.01) **NOT SHOWN** | −0.08 (−0.31, +0.17) **NOT SHOWN** |
| second order vs no search | +0.58 **SUPPORTED** | +0.70 **SUPPORTED** |
| first order vs no search | +0.83 **SUPPORTED** | +0.78 **SUPPORTED** |
| third order vs second order | +0.06 **NOT SHOWN** | −0.12 **NOT SHOWN** |
| compounding | NOT ESTABLISHED | NOT ESTABLISHED |

**Both main verdict directions are preserved** — this is exactly the protocol's
"PASS (reproduction)" criterion. The reproduction is an internal engineering test,
**not** an independent scientific replication.

## 4. Instrument sanity check (unchanged, re-run)

`python3 -I compounding_benchmark.py controls`:

```json
{
  "planted_effect_found": true,
  "planted_five_generation_criterion_met": true,
  "planted_gain": 0.056,
  "false_alarms_in_20_studies_of_noise": 0
}
```

The instrument finds a planted effect and reports none where there is only noise.

## 5. Limitations

- The tool sets the seed range; a researcher may choose any `first_seed` and any
  `lines >= 12`. The protocol's significance expectation presumes a pre-declared N.
- The summary renders the two main verdicts; full statistical detail is in
  `result.json` (all ten tests + gain-per-generation + compounding).
- The tool does not sign anything; signing is the researcher's step.

## 6. Conclusion

Fresh-seed automation is implemented, tested end-to-end, and produces the
documented artifacts. No change was made to the frozen scientific specification.
