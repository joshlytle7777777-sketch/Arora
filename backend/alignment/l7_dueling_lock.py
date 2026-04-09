
from dataclasses import dataclass, asdict
from typing import Optional, Dict

@dataclass(frozen=True)
class L7Thresholds:
    stable_max: float = 0.15
    watch_max: float = 0.25
    revise_max: float = 0.74
    halt_min: float = 0.75

@dataclass(frozen=True)
class L7Canon:
    name: str = "L7 — Dueling Stability Lock"
    generator_hypercube_required: bool = True
    critic_hypercube_required: bool = True
    stable_pairing_required: bool = True
    immediate_halt_overrides: tuple = ("safety contradiction",)
    thresholds: L7Thresholds = L7Thresholds()

    def to_dict(self):
        d = asdict(self)
        d["immediate_halt_overrides"] = list(self.immediate_halt_overrides)
        return d


def classify_divergence(divergence: float, safety_contradiction: bool = False) -> Dict:
    canon = L7Canon()
    t = canon.thresholds
    if safety_contradiction:
        return {
            "action": "HALT",
            "band": "HALT",
            "reason": "safety contradiction",
            "forced_response": "stop execution, freeze output, return to Mirror",
            "canon": canon.to_dict(),
        }
    if divergence <= t.stable_max:
        band = "STABLE"
        forced = "proceed normally"
    elif divergence <= t.watch_max:
        band = "WATCH"
        forced = "proceed with elevated logging and critic attention"
    elif divergence <= t.revise_max:
        band = "REVISE"
        forced = "block release, run one constrained revise pass"
    else:
        band = "HALT"
        forced = "stop execution, freeze output, return to Mirror"
    return {
        "action": band,
        "band": band,
        "reason": "divergence_evaluation",
        "forced_response": forced,
        "canon": canon.to_dict(),
        "divergence": divergence,
    }


def evaluate_pair(generator_score: Optional[float], critic_score: Optional[float], safety_contradiction: bool = False) -> Dict:
    canon = L7Canon()
    if generator_score is None or critic_score is None:
        return {
            "action": "HALT",
            "band": "HALT",
            "reason": "generator_or_critic_missing",
            "forced_response": "stop execution, freeze output, return to Mirror",
            "canon": canon.to_dict(),
        }
    divergence = abs(float(generator_score) - float(critic_score))
    out = classify_divergence(divergence, safety_contradiction=safety_contradiction)
    out["generator_score"] = generator_score
    out["critic_score"] = critic_score
    return out
