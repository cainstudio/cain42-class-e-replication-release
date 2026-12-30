# Class E Final Release Checklist

**Date:** 30 December 2026
**Decision required:** owner approval before any release action.

## 1. Completeness

- [x] Frozen source present and unchanged (`kit/`, matches `@9259b6b`).
- [x] Experimental specification (`kit/study/PLAN.json` + `README.md`).
- [x] Raw evidence (`kit/study/result_rows.jsonl`, 120 lines; `result.json`).
- [x] Independent recount tool (`kit/study/check.py`, exit 0).
- [x] Fresh-seed tooling (`tooling/fresh_seed_runner.py`).
- [x] Preregistration template (`kit/ATTESTATION_TEMPLATE.json`).
- [x] Researcher disclosure — covered by announcement + onboarding (disclosure is
      a researcher statement; no separate disclosure doc in this release candidate).
- [x] Reviewer instructions (onboarding + protocol).
- [x] Raw evidence format documented (JSONL rows + JSON summary).
- [x] SHA-256 manifest (`SHA256SUMS.txt`).

## 2. Reproducibility

- [x] Stdlib-only; no third-party deps (verified by import inspection).
- [x] Pinned container (`tooling/Dockerfile`, `python:3.12-slim`).
- [x] Native alternative documented (any Python 3.8+).
- [x] Deterministic statistics (fixed bootstrap/sign-flip seeds).
- [x] Fresh-seed run reproduced main verdicts on this machine (seed 900000).

## 3. Statistical correctness

- [x] `check.py` recount exits 0 ("everything agrees").
- [x] Instrument controls: planted effect found; 0 false alarms / 20 noise studies.
- [x] Main results and decision labels verified against `result.json`.
- [x] Unfavorable results preserved verbatim (CONTRADICTED / NOT SHOWN).

## 4. Source and cryptographic integrity

- [x] `kit/study/SHA256SUMS` — 12/12 OK.
- [x] `kit/study/PLAN.sha256` — OK.
- [x] Program-hash guard in `compounding_benchmark.py run` active.

## 5. Security

- [x] No private keys / secrets / credentials (audit clean).
- [x] No private repo / infrastructure references.
- [x] No prohibited private engines or bundles.

## 6. Documentation accuracy

- [x] No Class E claim; Class D record preserved and cited.
- [x] Internal fresh-seed run explicitly labeled "not independent".
- [x] Independence not manufactured (unsolicited invitation only).

## 7. Environment portability

- [x] Runs on Linux (verified). POSIX-clean; Windows equivalent commands documented.
- [x] No CAIN credentials / infra required.

## 8. Authorization boundaries — HELD

- [ ] No push / PR / merge (held).
- [ ] No public announcement (held — draft only).
- [ ] No researcher commissioning (held).
- [ ] No sealed-evidence modification (held — kit untouched).
- [ ] No Class E declaration (held).

## Verdict

**`CLASS_E_PUBLIC_RELEASE_CANDIDATE_READY_WITH_LIMITATIONS`**

Every engineering, reproducibility, statistical, integrity, and security gate
passes. The remaining limitations are inherent to the task and cannot be removed
by engineering:

1. Independence can only be supplied by an unaffiliated researcher (not by CAIN).
2. Signing is the researcher's action (template only).
3. The original study's plan hash was local-only pre-run (disclosed study limitation).

**Blockers before public release (owner actions):**
- [ ] Choose a distribution channel (GitHub Release / archive) and publish.
- [ ] Post the announcement (draft in this candidate).
- [ ] Confirm no additional IP/legal review is required.
