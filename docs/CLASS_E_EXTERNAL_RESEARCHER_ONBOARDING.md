# External Researcher Onboarding

Step-by-step instructions for an unaffiliated researcher who has never seen the
CAIN-42 development environment. Stdlib-only; no CAIN credentials or infra.

## 0. What you are reproducing

A planned 120-line experiment on a synthetic online bin-packing task. A "rule" of
eight numbers scores how much space a candidate bin placement leaves; waste is the
share of bins used above the lower bound. Each "line" runs seven arms across five
generations; nothing is ever chosen by the held-out or foreign streams.

The two **main tests** and their original outcomes:

| Test | Original result |
|---|---|
| second order vs inheriting nothing | −0.52 (−0.74 to −0.30) **CONTRADICTED** |
| second order vs first order | −0.25 (−0.51 to +0.01) **NOT SHOWN** |

Your job: on **your own** hardware, with **fresh seeds you declare in advance**, run
the frozen study and report whether the main verdict directions hold.

## 1. Obtain the kit

Get the release candidate `CAIN42_CLASS_E_REPLICATION_RELEASE/` from the owner's
chosen channel (GitHub Release / archive). It is a directory; no install step.

## 2. Verify integrity

```bash
cd kit/study
sha256sum -c SHA256SUMS        # all 12 frozen files must be OK
sha256sum -c PLAN.sha256        # the plan is the frozen one
```

## 3. Verify the original recount

```bash
python3 -I check.py             # exit 0, prints "everything agrees"
```

This independently recounts every statistic from the raw rows. Read `check.txt`
for the expected output.

## 4. (Optional) Verify the instrument

```bash
python3 -I compounding_benchmark.py controls
```

Expected: `planted_effect_found: true`, `false_alarms_in_20_studies_of_noise: 0`.

## 5. Pre-register before you run

Before executing fresh seeds, record (in a dated, signed file):
- your identity and affiliation disclosure,
- the exact `first_seed` and `lines` you will use,
- the decision rule you will apply (use the protocol's §4 criteria unchanged).

## 6. Run with fresh seeds

```bash
python3 ../tooling/fresh_seed_runner.py \
    --first-seed 900000 --lines 120 --out-dir my_run
```

Or, without the tooling, edit `PLAN.json`'s `first_seed`/`lines` and run
`python3 -I compounding_benchmark.py run plan.json out.json`.

Choose `lines >= 12` (the protocol floor). To meaningfully test significance,
pre-declare a count comparable to the original 120.

## 7. Preserve raw evidence

Keep, unmodified: `result.json`, `result_rows.jsonl`, `fresh_seeds.txt`,
`environment.txt`, stdout/stderr. Do not alter any `kit/study` file.

## 8. Apply the preregistered criteria (protocol §4)

- **PASS (reproduction):** "second order vs nothing" stays negative (CONTRADICTED
  direction, 95% interval excludes 0 in the same direction) AND "second order vs
  first order" is NOT SHOWN or negative (does not flip to clear positive).
- **FAIL:** a main verdict direction flips to clearly positive.
- **INCONCLUSIVE:** errors, too few seeds, or environment prevents evaluation.

## 9. Attest and submit

Complete `kit/ATTESTATION_TEMPLATE.json`, then sign it (Ed25519/PGP/minisign) over
the attestation and `SHA256SUMS.txt`. Submit the signed attestation + all raw
artifacts to the channel named by the owner.

## 10. Disclosure (required)

You must state whether you are affiliated with FIRME AI CORPORATION / the CAIN-42
team, and any financial or organizational relationship. See
`CLASS_E_RESEARCHER_DISCLOSURE.md` (in the prior readiness package) / the
announcement. A result cannot be counted as independent without this disclosure.

## Notes

- You are not required to agree with CAIN-42. Reproduce favorable or unfavorable
  results; both are wanted.
- Do not claim Class E for CAIN-42; that is CAIN's designation decision based on
  your signed evidence.
