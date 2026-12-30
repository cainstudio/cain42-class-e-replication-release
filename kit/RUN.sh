#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/study"
echo "== environment =="
uname -a || true
python3 --version
echo "== verify original kit checksums =="
sha256sum -c SHA256SUMS
echo "== run original check =="
python3 check.py | tee ../check_original.txt
echo "== DONE =="
echo "Next: run fresh-seed reproduction per CLASS_E_PROTOCOL.md and complete ATTESTATION_TEMPLATE.json"
