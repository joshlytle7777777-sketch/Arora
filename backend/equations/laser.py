# laser.py
# ARORA / OMEGA — Laser Phase-Lock Clarity Sampler
# STATUS: CANON-VERIFIED

import math


def laser_check(clarity_score: float, phase_error: float,
                L_min: float, theta_max: float) -> str:
    """
    Gate:
    if clarity_score < L_min OR |phase_error| > theta_max → HALT
    else → OK
    """
    if clarity_score < L_min or abs(phase_error) > theta_max:
        return "HALT"
    return "OK"


def laser_sample(u: float, v: float, phase_theta: float) -> dict:
    """
    Laser(t) := Sample(u_t, v_t, phase θ)
    u, v         = signal amplitudes at two measurement points
    phase_theta  = phase error (radians, bounded)

    clarity_score = coherence of the two amplitude signals.
    When u ≈ v and phase ≈ 0: high clarity.
    When amplitudes diverge or phase drifts: low clarity.
    """
    # Amplitude coherence: how similar are the two signal levels?
    amp_mean = (u + v) / 2.0
    amp_var  = abs(u - v) / (amp_mean + 1e-9)  # normalised deviation
    # Phase contribution: penalty for phase drift
    phase_penalty = abs(phase_theta) / math.pi  # normalised [0,1]
    # Combined variance signal
    V = (amp_var + phase_penalty) / 2.0
    clarity_score = 1.0 / (1.0 + V)
    return {
        "clarity_score": clarity_score,
        "phase_error": phase_theta,
        "amp_variance": round(amp_var, 6),
        "phase_penalty": round(phase_penalty, 6),
        "V": round(V, 6)
    }


def laser_full(u: float, v: float, phase_theta: float,
               L_min: float, theta_max: float) -> dict:
    """
    Full laser diagnostic: sample + gate check.
    """
    sample = laser_sample(u, v, phase_theta)
    gate   = laser_check(sample["clarity_score"], sample["phase_error"], L_min, theta_max)
    return {**sample, "gate": gate}
