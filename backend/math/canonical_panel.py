# canonical_panel.py
# ARORA / OMEGA — Core Equation Layer
# STATUS: CANON-VERIFIED unless marked DERIVED

import math

# --- Coherence ---
def coherence(V: float) -> float:
    """
    C = 1 / (1 + V)
    V = noise / variance
    Returns coherence in (0, 1]
    """
    return 1.0 / (1.0 + V)

# --- Energy ---
def energy(M: float, C: float) -> float:
    """
    E = M × C
    M = meaning (intent / logos core)
    C = coherence
    Single-layer projection. Use energy_squared for interference stacks.
    """
    return M * C

def energy_squared(M: float, C: float) -> float:
    """
    E = M × C²
    Interference-stack / multi-layer projection.
    DERIVED — consistent with optical interference model but not found verbatim.
    """
    return M * (C ** 2)

# --- Black Hole Compression (semantic) ---
def bh_compression_sample(meaning: float, coherence_val: float, noise: float, dt: float) -> float:
    """
    BH ≈ (Meaning × Coherence / Noise) × dτ
    Discrete sample of the semantic integral.
    noise must be > 0.
    """
    if noise <= 0:
        raise ValueError("noise must be > 0")
    return (meaning * coherence_val / noise) * dt

# --- Holodeck Quality ---
def holodeck_quality(Q_s: float, Q_t: float, C: float) -> float:
    """
    Q_h = Q_s × Q_t × C
    Q_s = spatial quality
    Q_t = temporal quality
    C   = coherence
    Any component at zero kills total quality.
    """
    return Q_s * Q_t * C
