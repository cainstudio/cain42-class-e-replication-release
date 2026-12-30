# CAIN-42 Class E Public Release Candidate

**Status:** `CLASS_E_PUBLIC_RELEASE_CANDIDATE_READY_WITH_LIMITATIONS` (see §9)
**Date:** 30 December 2026
**Frozen baseline:** `cain-42-public-evidence@9259b6be3beb7daca4173bd140fae7c470b3da67`

This is a **release candidate**, not a release. Nothing here is published, pushed,
or announced until the CAIN-42 owner explicitly approves it.

## 1. What this is

A self-contained, stdlib-only replication kit that lets an **unaffiliated
researcher** independently execute the frozen study
`inherited-step-size-2026-12-30` and produce new evidence on their own hardware.

The study asks: *at equal measurements, does a search that also inherits and
adjusts its own step size (second order) leave less waste after five generations
than searches that do not?* The original run answered **no** — the second-order
arm ended worse than inheriting nothing (CONTRADICTED), and no clear gain over
inheriting the rule alone was shown (NOT SHOWN).

## 2. What this is NOT

- It is **not** a Class E designation. Class E requires an unaffiliated party to
  execute this and sign evidence; that has not happened.
- It is **not** a claim of second-order or recursive self-improvement. The frozen
  result is negative.
- The internal fresh-seed reproduction in `fresh_run/` is an engineering test, not
  an independent scientific replication.

## 3. Directory layout

```
CAIN42_CLASS_E_REPLICATION_RELEASE/
├── kit/                      frozen replication source (unchanged from @9259b6b)
│   ├── ATTESTATION_TEMPLATE.json
│   ├── CLASS_E_PROTOCOL.md
│   ├── RUN.sh
│   └── study/                (PLAN.json, result.json, result_rows.jsonl,
│                              check.py, compounding_benchmark.py, …)
├── tooling/
│   ├── fresh_seed_runner.py  one-command fresh-seed execution
│   ├── verify_all.sh         one-command integrity + recount verification
│   └── Dockerfile            pinned reproducible environment
├── fresh_run/                internal fresh-seed reproduction (seed 900000, 120 lines)
├── docs/                     the release-candidate documents
└── SHA256SUMS.txt            manifest of every deliverable
```

## 4. The frozen experiment (unchanged)

| Property | Value |
|---|---|
| Experiment id | `D156-BENCH-2` (inherited-step-size-2026-12-30) |
| Task | online bin packing; a rule with 8 numbers scores free space; waste = % bins above lower bound |
| Arms | 7 (frozen, random, no_inheritance, step_only, first_order, second_order, third_order) |
| Generations | 5 per line, 60 measurements each |
| Lines | 120, seeds 100000..100119 |
| Decision rule | Holm-corrected p < .05 over all ten tests AND 95% interval on one side of zero; else NOT_SHOWN |
| Smallest useful difference | 0.3 points of waste |
| Main results | second order vs nothing **CONTRADICTED** −0.52 (−0.74 to −0.30); second order vs first order **NOT SHOWN** −0.25 (−0.51 to +0.01) |
| Compounding | NOT ESTABLISHED (only the first of five generations gained) |
| Evidence level | L2, one machine, one author |

## 5. How an external researcher uses it

1. `kit/study`: `sha256sum -c SHA256SUMS` (integrity).
2. `python3 -I check.py` (recounts every statistic from the raw rows; exit 0).
3. One-command fresh seeds: `tooling/fresh_seed_runner.py --first-seed <N> --lines <M> --out-dir <dir>`.
4. Independent re-implementation (optional, stronger): rebuild task/metric from `PLAN.json`/`README.md`.
5. Complete `ATTESTATION_TEMPLATE.json`, sign it, publish.

Full instructions: `docs/CLASS_E_EXTERNAL_RESEARCHER_ONBOARDING.md`.

## 6. Preserved December 30 Class D record

The December 30 Class D designation (Darla Brown's signed external frozen-engine
reproduction of KSR-81R, Ed25519 attestation 11/11, Zenodo 10.5281/zenodo.25246277)
is untouched and remains recorded in `cain-42-public-evidence`
(`reconciliation/replication_registry.json`). This kit concerns a different study
and does not alter that record.

## 7. Engineering work completed

- Fresh-seed automation (one command, seed-list capture, environment fingerprint,
  raw output + summary): `tooling/fresh_seed_runner.py`.
- Reproducible environment (pinned Dockerfile; stdlib-only so any Python 3.8+ works):
  `tooling/Dockerfile`, `docs/CLASS_E_REPRODUCIBLE_ENVIRONMENT_REPORT.md`.
- Independent verification (one command): `tooling/verify_all.sh`.
- Release security audit: `docs/CLASS_E_RELEASE_SECURITY_AUDIT.md` — **clean**.

## 8. Verification performed on this machine

| Check | Result |
|---|---|
| Frozen kit SHA256SUMS | 12/12 OK |
| Frozen PLAN.sha256 | OK |
| `check.py` recount | exit 0, "everything agrees" |
| Instrument controls | planted effect found; 0 false alarms in 20 noise studies |
| Fresh-seed reproduction (seed 900000, 120 lines) | main verdicts preserved (second order vs nothing CONTRADICTED; vs first order NOT SHOWN) |

## 9. Limitations (why "WITH LIMITATIONS", not bare "READY")

1. **Independence is not manufactured and cannot be.** Class E can only be
   established by an unaffiliated party; this candidate only makes it possible.
2. **No signed attestation tooling is bundled** beyond the JSON template. Signing
   (Ed25519/PGP/minisign) is left to the researcher.
3. **Two statistical renderings coexist by design** — `check.py` uses the t-formula;
   the benchmark uses a bootstrap. Both are shipped and both agree within tolerance,
   but a replicator who wants byte-level CI identity must run the benchmark (see the
   fresh-seed runner), not only `check.py`.
4. **Fresh-seed N is the researcher's choice** (protocol floor N ≥ 12); significance
   requires a pre-declared N comparable to the original 120.
5. The original plan's hash was local-only before the run (disclosed in `PLAN.json`
   status field); this is a stated limitation of the original study, not the kit.

## 10. Authorization status

Local engineering only. No pushes, no pull requests, no merges, no public
announcement, no researcher commissioning, no modification of sealed evidence, no
Class E claim. Awaiting explicit owner approval before any release action.
