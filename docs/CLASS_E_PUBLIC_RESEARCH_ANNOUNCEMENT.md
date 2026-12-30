# Public Research Announcement (draft — NOT published)

> This is a neutral, unsolicited-invitation announcement. It is a draft for the
> owner to publish; **do not post it** until release is explicitly approved.

---

## Invitation to independently reproduce a negative self-improvement result

**CAIN-42** is an experimental platform, by FIRME AI Corporation, for studying
*governed recursive self-improvement (RSI)* — whether a search process can get
better at getting better. It publishes its evidence, including failures, and its
status is explicit: **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**.

One small, planned experiment is now packaged so that anyone can run it for
themselves:

**Study `inherited-step-size-2026-12-30`.** *At equal measurements, does a search
that also inherits and adjusts its own step size (second order) leave less waste
after five generations than searches that do not?*

### What it found

- **Second order vs inheriting nothing: CONTRADICTED** — the second-order arm left
  about 0.52 percentage points *more* waste (−0.74 to −0.30).
- **Second order vs first order: NOT SHOWN** — no clear difference (−0.51 to +0.01).
- First-order search still beat no search (+0.83), so the baseline search works;
  the *recursive* step did not help, and no gain appeared after the first generation.

These are **unfavorable** results for the recursion hypothesis, and they are
published in full with raw rows.

### Why the current designation is Class D, not Class E

- **Class D** (already held) = an external, signed reproduction of the frozen
  engine's output.
- **Class E** = a fully independent re-implementation or fresh-seed re-run by an
  **unaffiliated** researcher, on their own hardware, producing new signed evidence.
  **This has not happened.** No independent scientific replication exists yet, and
  CAIN-42 does not claim one.

### How to obtain and run it

The kit is a stdlib-only Python package (no dependencies, no CAIN infrastructure,
no credentials). It contains the frozen plan, the raw 120-line result, an
independent recount script, and a fresh-seed runner.

1. Verify integrity, run the recount, run fresh seeds — see
   `CLASS_E_EXTERNAL_RESEARCHER_ONBOARDING.md`.
2. Pre-register your seeds and decision rule before running.
3. Sign an attestation (Ed25519/PGP/minisign) and publish your raw outputs.

### What we are asking for

**Unsolicited, unaffiliated research.** We do not select, commission, or pay a
researcher. We want people with no obligation to agree with us to reproduce the
result — favorable or not — and to disclose their affiliations and any conflicts.

Researchers must disclose organizational and financial relationships before their
result can be counted as independent.

### Contact / materials

Materials are in the release candidate `CAIN42_CLASS_E_REPLICATION_RELEASE/`
(frozen source, tooling, and this announcement). Distribution channel to be set by
the owner.

---
*This announcement makes no Class E claim, no AGI claim, and no
second-order-improvement claim. It exists to make independent scrutiny possible.*
