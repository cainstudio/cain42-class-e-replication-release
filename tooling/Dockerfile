# CAIN-42 Class E replication — reproducible environment (release tooling).
#
# The study is stdlib-only (no numpy/scipy/pandas), so any Python 3.8+ works.
# This image pins a Python and provides a clean, disposable container.
#
# Build:   docker build -t cain42-class-e .
# Verify:  docker run --rm -v "$PWD/kit:/kit:ro" cain42-class-e /tooling/verify_all.sh
# Fresh:   docker run --rm -v "$PWD:/work" cain42-class-e \
#              python3 /work/tooling/fresh_seed_runner.py --first-seed 900000 --lines 24 --out-dir /work/fresh_run

FROM python:3.12-slim

LABEL org.opencontainers.image.title="CAIN-42 Class E replication (inherited-step-size-2026-12-30)"
LABEL org.opencontainers.image.description="Clean environment for independent execution of the frozen Class E replication kit."
LABEL org.opencontainers.image.source="https://github.com/cainstudio/cain-42-public-evidence"

# No pip dependencies: the study imports only the Python standard library.

COPY kit /kit
COPY tooling /tooling

WORKDIR /kit/study

CMD ["python3", "-I", "check.py"]
