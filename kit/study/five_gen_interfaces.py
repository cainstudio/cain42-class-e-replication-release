#!/usr/bin/env python3
"""
CAIN-42 Five-Generation RSI Operational Interfaces (Part II — v1.1.0)

Defines strict, measurable, versioned contracts between Generations 1–5:
  G1: Base Intelligence (problem solving, planning, baseline evaluation)
  G2: Self-Improvement (weakness analysis, candidate proposals, evaluation)
  G3: Improvement of the Improvement Process (meta-optimization of search rules)
  G4: Generational Knowledge Transfer (provenance-preserving transfer + regression guards)
  G5: Compounding Intelligence (multi-cycle independent evaluation of persistent gains)

EPISTEMIC BOUNDARY:
These are operational research interfaces, NOT established achievements.
No generation may declare its own success; every verdict requires an independent evaluator.
"""

from __future__ import annotations

import hashlib
import json
import math
import unicodedata
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional, Tuple


FAILURE_CLASSES = {
    "NONE",
    "REGRESSION",
    "NULL_NO_GAIN",
    "COMPUTE_BUDGET_EXCEEDED",
    "EVALUATION_LEAKAGE_DETECTED",
    "NON_FINITE_METRIC",
    "SELF_EVALUATION_PROHIBITED",
    "PROVENANCE_INCOMPLETE",
    "AUTHORIZATION_DENIED",
}


def canonical_hash(obj: Any) -> str:
    raw = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


@dataclass(frozen=True)
class EvaluationContract:
    contract_id: str
    held_out_dataset_hash: str
    train_dataset_hash: str
    primary_metric: str
    higher_is_better: bool
    max_wall_clock_sec: float
    max_candidate_evals: int
    regression_tolerance: float = 0.0

    def validate(self) -> List[str]:
        errs: List[str] = []
        if self.held_out_dataset_hash == self.train_dataset_hash:
            errs.append("EVALUATION_LEAKAGE_DETECTED: held_out_dataset_hash equals train_dataset_hash")
        if not math.isfinite(self.max_wall_clock_sec) or self.max_wall_clock_sec <= 0:
            errs.append("NON_FINITE_METRIC: max_wall_clock_sec must be finite and > 0")
        if self.max_candidate_evals <= 0:
            errs.append("COMPUTE_BUDGET_EXCEEDED: max_candidate_evals must be > 0")
        if not math.isfinite(self.regression_tolerance) or self.regression_tolerance < 0:
            errs.append("NON_FINITE_METRIC: regression_tolerance must be finite and >= 0")
        return errs


@dataclass(frozen=True)
class GenerationRecord:
    experiment_id: str
    parent_experiment_id: Optional[str]
    generation: int  # 1..5
    generation_role: str
    config_version: str
    config_hash: str
    input_artifact_hash: str
    output_artifact_hash: str
    proposer_identity: str
    executor_identity: str
    evaluator_identity: str
    held_out_score: float
    parent_held_out_score: Optional[float]
    wall_clock_sec: float
    candidate_evals: int
    provenance_chain_hash: str
    failure_class: str = "NONE"
    independent_verdict: str = "PENDING"  # ADOPTED | REJECTED | NULL | FAILED

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def evaluate_generation_transition(
    record: GenerationRecord,
    contract: EvaluationContract,
) -> Dict[str, Any]:
    """
    Independent evaluator gate enforcing:
    1. No generation may declare its own success (evaluator != proposer & evaluator != executor).
    2. No train/held-out dataset hash leakage.
    3. Finite scores & strict budget compliance.
    4. Explicit regression & failure classification.
    """
    errors: List[str] = list(contract.validate())

    if record.generation not in {1, 2, 3, 4, 5}:
        errors.append("PROVENANCE_INCOMPLETE: generation must be 1..5")
    who = lambda x: unicodedata.normalize("NFKC", x).strip().casefold()
    if who(record.evaluator_identity) in {who(record.proposer_identity), who(record.executor_identity)} or not who(record.evaluator_identity):
        errors.append("SELF_EVALUATION_PROHIBITED: evaluator_identity must be distinct from proposer and executor")
    if not math.isfinite(record.held_out_score) or (record.parent_held_out_score is not None and not math.isfinite(record.parent_held_out_score)):
        errors.append("NON_FINITE_METRIC: NaN/Inf score rejected")
    if not math.isfinite(record.wall_clock_sec) or not 0 <= record.wall_clock_sec <= contract.max_wall_clock_sec:
        errors.append(f"COMPUTE_BUDGET_EXCEEDED: wall_clock_sec={record.wall_clock_sec} > {contract.max_wall_clock_sec}")
    if not 0 <= record.candidate_evals <= contract.max_candidate_evals:
        errors.append(f"COMPUTE_BUDGET_EXCEEDED: candidate_evals={record.candidate_evals} > {contract.max_candidate_evals}")

    if errors:
        return {
            "accepted": False,
            "verdict": "FAILED",
            "failure_class": errors[0].split(":")[0],
            "delta": None,
            "errors": errors,
        }

    if record.parent_held_out_score is None:
        return {
            "accepted": True,
            "verdict": "BASELINE_RECORDED",
            "failure_class": "NONE",
            "delta": 0.0,
            "errors": [],
        }

    raw_delta = record.held_out_score - record.parent_held_out_score
    signed_gain = raw_delta if contract.higher_is_better else -raw_delta
    if signed_gain < -contract.regression_tolerance:
        return {
            "accepted": False,
            "verdict": "REJECTED",
            "failure_class": "REGRESSION",
            "delta": round(signed_gain, 6),
            "errors": [],
        }
    if signed_gain <= 0.0:
        return {
            "accepted": False,
            "verdict": "NULL",
            "failure_class": "NULL_NO_GAIN",
            "delta": round(signed_gain, 6),
            "errors": [],
        }
    return {
        "accepted": True,
        "verdict": "ADOPTED",
        "failure_class": "NONE",
        "delta": round(signed_gain, 6),
        "errors": [],
    }


def assess_five_gen_compounding(step_ci95: List[Tuple[float, float]], control_ci95: Dict[str, Tuple[float, float]]) -> Dict[str, Any]:
    """
    Operational G5 check. Needs the 95% interval, not only the mean, above zero:
    - for the gain of every one of at least five generations on held-out tasks, and
    - against every equal-compute control: frozen, random, no_inheritance and first_order must all be there.
    A gain that is merely positive on average is no evidence, and one missing control means no verdict.
    """
    needed = {"frozen", "random", "no_inheritance", "first_order"}
    missing = sorted(needed - set(control_ci95))
    values = [x for ci in [*step_ci95, *control_ci95.values()] for x in ci]
    sound = all(isinstance(x, (int, float)) and math.isfinite(x) for x in values)
    steps = [ci[0] > 0 for ci in step_ci95]
    beaten = sorted(k for k, ci in control_ci95.items() if ci[0] > 0)
    met = bool(sound and not missing and len(steps) >= 5 and all(steps) and needed <= set(beaten))
    return {
        "generations_executed": len(steps),
        "steps_with_gain_shown": sum(steps),
        "controls_beaten": beaten,
        "controls_missing": missing,
        "local_criterion_met": met,
        "scientific_status": "MET_ON_THIS_MACHINE_ONLY_NEEDS_OUTSIDE_REPLICATION" if met else "FIVE_GENERATION_COMPOUNDING_NOT_ESTABLISHED",
    }
