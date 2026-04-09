# oculuv.py
# ARORA / OMEGA — OCULUV Contrast / Visibility Metric
# STATUS: CANON-VERIFIED
#
# OCULUV = visibility / contrast style metric
# Distinct from ORICULUV topology role.
# Feeds directly into the coherence pipeline.

import math


def visibility(I_max: float, I_min: float) -> float:
    """
    V = (Imax − Imin) / (Imax + Imin)
    Michelson contrast formula.
    V ∈ [0, 1]: 0 = no contrast, 1 = maximum contrast.
    """
    denom = I_max + I_min
    if denom == 0:
        return 0.0
    return (I_max - I_min) / denom


def mean_intensity(I_max: float, I_min: float) -> float:
    """
    I = 1/2 (Imax + Imin)
    """
    return 0.5 * (I_max + I_min)


def interference_intensity(I1: float, I2: float, delta_phi: float) -> float:
    """
    I = I1 + I2 + 2√(I1 I2) cos(Δφ)
    Two-source optical interference.
    delta_phi = phase difference (radians)
    """
    return I1 + I2 + 2 * math.sqrt(I1 * I2) * math.cos(delta_phi)


def coherence_from_contrast(I_max: float, I_min: float) -> float:
    """
    Full pipeline: OCULUV → coherence
    V = (Imax − Imin) / (Imax + Imin)
    C = 1 / (1 + V)
    """
    V = visibility(I_max, I_min)
    return 1.0 / (1.0 + V)


def full_optical_pipeline(I1: float, I2: float, delta_phi: float) -> dict:
    """
    Complete chain from interference → visibility → coherence.
    """
    I_total = interference_intensity(I1, I2, delta_phi)
    I_max = I1 + I2 + 2 * math.sqrt(I1 * I2)
    I_min = max(0.0, I1 + I2 - 2 * math.sqrt(I1 * I2))
    V = visibility(I_max, I_min)
    C = 1.0 / (1.0 + V)
    return {
        "I_total": I_total,
        "I_max": I_max,
        "I_min": I_min,
        "V": V,
        "C": C
    }
