#!/usr/bin/env bash
# CAIN-42 Class E — one-command independent verification (release tooling).
# Verifies the frozen kit integrity and the original statistical recount.
# Exit code 0 = all checks pass. Stdlib only; no network.
set -euo pipefail

cd "$(dirname "$0")/../kit"

echo "== 1. Frozen kit checksums (SHA256SUMS) =="
( cd study && sha256sum -c SHA256SUMS )

echo "== 2. Frozen plan fingerprint (PLAN.sha256) =="
( cd study && sha256sum -c PLAN.sha256 )

echo "== 3. Original statistical recount (check.py) =="
( cd study && python3 -I check.py )

echo "== ALL CHECKS PASSED =="
