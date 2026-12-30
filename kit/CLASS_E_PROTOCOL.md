# CAIN-42 Class E Replication Protocol (inherited-step-size-2026-12-30)

**Status:** READY FOR INDEPENDENT EXECUTION — NOT A CLASS E DESIGNATION.
A Class E designation requires an unaffiliated party to independently execute this protocol and produce signed evidence. This package is a kit, not a result.

## 1. Claim under test (narrow)
On the synthetic task in `study/` (inherited-step-size-2026-12-30), the pre-registered study reports that:
- "Second order vs nothing" is CONTRADICTED (negative effect; first-order gain lost when step-size is inherited as a fixed rule).
- "Second order vs first order" is NOT SHOWN.
- "Second order vs no search" is SUPPORTED.
- "First order vs no search" is SUPPORTED.

Primary source artifacts: `study/PLAN.json`, `study/PLAN.sha256`, `study/result.json`, `study/result_rows.jsonl`, `study/check.py`, `study/compounding_benchmark.py`, `study/five_gen_interfaces.py`.

## 2. Class E criteria (must all hold)
- [ ] Replicator is unaffiliated with FIRME AI CORPORATION / CAIN-42 team (self-declared + documented).
- [ ] Run on replicator's own hardware/environment (not CAIN-controlled).
- [ ] Fresh holdout seeds (not the original 12 seeds) OR independent re-implementation producing new evidence.
- [ ] Full raw logs, outputs, config, commit hash, seed list preserved.
- [ ] SHA256 manifest of all produced artifacts.
- [ ] Signed attestation (identity, date, independence statement, environment, result).
- [ ] Pass/fail against pre-registered criteria below.

## 3. What the replicator does
### Option A — Independent rerun with fresh seeds (minimum)
1. Verify kit integrity: `cd study && sha256sum -c SHA256SUMS` (or equivalent).
2. Record environment: OS, CPU, Python version (`python3 --version`), commit hash of this kit.
3. Run the original check: `cd study && python3 check.py` (must exit 0).
4. Run a fresh-seed reproduction (new seeds, not 12 original): use the study's runner to generate >= 12 fresh-seed rows per condition (Scan 18 used 96 fresh-seed lines as confirmation; replicator chooses N >= 12, pre-declare N and seeds).
5. Save raw outputs: `result_rows_fresh.jsonl`, `result_fresh.json`, stdout/stderr logs.
6. Evaluate the pre-registered criteria (Section 4).
7. Complete `ATTESTATION_TEMPLATE.json`, sign/hash the bundle, publish.

### Option B — Independent re-implementation (stronger)
Re-implement the task/metric from PLAN.json without using CAIN's implementation code, run on fresh seeds, compare to the same criteria.

## 4. Pre-registered pass/fail criteria (for this Class E attempt)
- **PASS (reproduction):** fresh-seed run preserves the two main verdict directions:
  - "Second order vs nothing" effect is negative (CONTRADICTED direction) with 95% interval excluding 0 in the same direction.
  - "Second order vs first order" is NOT SHOWN (interval crosses 0) OR negative; it must NOT flip to a clear positive SUPPORTED result.
- **FAIL:** main verdict directions flip (e.g. second order vs nothing becomes clearly positive).
- **INCONCLUSIVE:** run errors, insufficient seeds, or environment prevents evaluation.

## 5. Required deliverables
- `ATTESTATION.json` (completed from template)
- `environment.txt` (uname, python version, pip freeze or "stdlib only")
- `fresh_seeds.txt` (declared seeds)
- `result_rows_fresh.jsonl` / raw outputs
- `check_original.txt` (output of original check.py)
- `SHA256SUMS.txt` (hashes of all produced files)
- signature (Ed25519/PGP/minisign) over SHA256SUMS.txt or attestation

## 6. Integrity notes
- Do not alter `study/` files. If you must patch for portability, record the diff.
- Do not claim Class E unless all Section 2 criteria hold.
- Report failures/negative results.
