# halt_matrix.py
# ARORA / OMEGA — Unified Halt Gate
# STATUS: CANON-VERIFIED
#
# Priority order matters — checked top to bottom.
# First failure triggers halt and returns immediately.

def halt_check(C: float, C_K: float, clarity: float, phase: float,
               C_min: float, L_min: float, theta_max: float) -> str:
    """
    Full halt gate across all four dimensions.
    Check order: coherence → K-spine → clarity → phase error
    """
    if C < C_min:
        return "HALT: LOW COHERENCE"
    if C_K < C_min:
        return "HALT: K-SPINE FAILURE"
    if clarity < L_min:
        return "HALT: LOW CLARITY"
    if abs(phase) > theta_max:
        return "HALT: PHASE ERROR"
    return "SAFE"


def halt_detail(C: float, C_K: float, clarity: float, phase: float,
                C_min: float, L_min: float, theta_max: float) -> dict:
    """
    Halt check with full diagnostic output — surfaces all gate states,
    not just the first failure. Used for health panel and audit.
    """
    gates = {
        "coherence":  {"value": C,       "threshold": C_min,    "ok": C >= C_min},
        "k_spine":    {"value": C_K,     "threshold": C_min,    "ok": C_K >= C_min},
        "clarity":    {"value": clarity,  "threshold": L_min,    "ok": clarity >= L_min},
        "phase_error":{"value": abs(phase),"threshold": theta_max,"ok": abs(phase) <= theta_max},
    }
    failed = [k for k, v in gates.items() if not v["ok"]]
    return {
        "result": "SAFE" if not failed else f"HALT: {failed[0].upper()}",
        "all_ok": len(failed) == 0,
        "failed_gates": failed,
        "gates": gates
    }


def halt_from_spinal(workload: float, contradiction_rate: float,
                     permission_mismatch: float) -> dict:
    """
    Spinal reflex halt — sub-cognitive, fires before deliberative check.
    Source label: SPINAL_REFLEX (not MIRROR_AUTHORIZED).
    """
    coherence = max(0.0, 1.0 - (workload * 0.2 +
                                  contradiction_rate * 0.5 +
                                  permission_mismatch * 0.5))
    if coherence < 0.40:
        return {"action": "SAFE_STILLNESS", "reason": "low_spinal_coherence",
                "spinal_coherence": coherence, "source": "SPINAL_REFLEX"}
    if permission_mismatch > 0.0:
        return {"action": "BLOCK", "reason": "permission_mismatch",
                "spinal_coherence": coherence, "source": "SPINAL_REFLEX"}
    return {"action": "PASS", "reason": "stable",
            "spinal_coherence": coherence, "source": "SPINAL_REFLEX"}
