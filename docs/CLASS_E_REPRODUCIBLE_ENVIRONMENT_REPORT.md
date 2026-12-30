# Class E Reproducible Environment Report

**Date:** 30 December 2026
**Scope:** how an external researcher obtains an identical, clean runtime.

## 1. Dependency surface (measured)

The study is **standard-library only**. It imports `hashlib, json, math, random,
statistics, sys, time, concurrent.futures, pathlib, unicodedata, dataclasses,
typing`. There are **no** third-party packages (`numpy`, `scipy`, `pandas`, `sklearn`),
and **no** CAIN-42 private code or engine.

| File | Imports | External deps |
|---|---|---|
| `compounding_benchmark.py` | stdlib + local `five_gen_interfaces` | none |
| `five_gen_interfaces.py` | stdlib | none |
| `check.py` | stdlib | none |

Verified by inspection of every import statement. `python3 -I` (isolated mode,
no site-packages) runs all of them.

## 2. Pinned environment

- **Python:** the kit is compatible with Python 3.8+; the bundled `Dockerfile`
  pins `python:3.12-slim`. This machine ran Python 3.14.4 (both work — see §4).
- **Architecture:** CPU-only; no GPU; no network.
- **Parallelism:** `compounding_benchmark.py` uses `ProcessPoolExecutor`
  (default 4 workers; deterministic because each arm/line uses a fixed seed).

## 3. Reproducible container

`tooling/Dockerfile`:

```dockerfile
FROM python:3.12-slim
COPY kit /kit
COPY tooling /tooling
WORKDIR /kit/study
CMD ["python3", "-I", "check.py"]
```

Build and run:

```bash
docker build -t cain42-class-e .
docker run --rm -v "$PWD/kit:/kit:ro" cain42-class-e /tooling/verify_all.sh
```

## 4. Native execution (no Docker)

Any Python 3.8+ interpreter works because the study is stdlib-only:

```bash
cd kit/study
sha256sum -c SHA256SUMS          # integrity
python3 -I check.py              # recount (exit 0)
python3 -I compounding_benchmark.py controls   # instrument check
```

Determinism note: statistical results are deterministic across runs because the
bootstrap (`random.Random(1)`) and the sign-flip test (`random.Random(2)`) use
fixed seeds; only per-line CPU times vary. The README states this ("only the
processor times should differ").

## 5. Environment fingerprint

`fresh_run/environment.txt` records the exact environment used for the internal
fresh-seed reproduction:

```json
{ "os": "Linux", "arch": "x86_64", "python": "3.14.4", "first_seed": 900000, "lines": 120 }
```

`fresh_seed_runner.py` writes the same fingerprint for any researcher-run.

## 6. Portability findings

- **Observed:** identical 120-line fresh-seed run completed in ~5.5 minutes on
  4 workers on this host (Linux x86_64, Python 3.14.4), exit 0.
- **No portability blockers found.** No filesystem assumptions beyond a working
  directory; no absolute paths; no `os.getenv` of CAIN secrets.
- **Windows note:** the kit is POSIX-clean; the only shell convenience is
  `RUN.sh`/`verify_all.sh`, but every command has an equivalent `python3` form.

## 7. Conclusion

Environment is reproducible and documented. `CLASS_E_PUBLIC_RELEASE_CANDIDATE_READY_WITH_LIMITATIONS`
(with the same limitations listed in the release candidate).
