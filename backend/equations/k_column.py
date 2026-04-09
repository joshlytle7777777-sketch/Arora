# k_column.py
# ARORA / OMEGA — K-Column Coherence Spine
# STATUS: CANON-VERIFIED

def k_coherence(V_K: float) -> float:
    """
    C_K = 1 / (1 + V_K)
    V_K = variance along the K-column (center spine)
    K := { (x0, y0, z, t) : z ∈ [0..N-1], t ∈ [0..T-1] }
    """
    return 1.0 / (1.0 + V_K)


def k_column_gate(C_K: float, C_min: float) -> dict:
    """
    Gate check against K-column coherence threshold.
    Returns pass/fail with reason.
    """
    if C_K < C_min:
        return {"ok": False, "reason": "K_SPINE_FAILURE", "C_K": C_K, "C_min": C_min}
    return {"ok": True, "C_K": C_K, "C_min": C_min}


def temporal_stack(frames: list, predictions: list, tau: int) -> list:
    """
    Stack(t, τ) := { (F_(t-i), P_(t-i)) for i=0..τ-1 }
    frames      = list of recent frame values (most recent last)
    predictions = list of corresponding prediction values
    tau         = stack depth window
    Returns list of (frame, prediction) pairs for the window.
    """
    paired = list(zip(frames, predictions))
    return paired[-tau:] if len(paired) >= tau else paired


def drift_from_stack(stack: list) -> float:
    """
    Compute mean absolute deviation between frames and predictions
    across the temporal stack window. Proxy for drift signal.
    """
    if not stack:
        return 0.0
    return sum(abs(f - p) for f, p in stack) / len(stack)
