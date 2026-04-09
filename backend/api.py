# api.py
# ARORA / OMEGA — Canonical API Layer
# Endpoints: /api/canonical /api/halt /api/laser /api/memory /api/oriculov /api/k_column
#
# All routes are Mirror-gated except /api/canonical (read-only math).
# Run: python api.py

from flask import Flask, request, jsonify
import math

from canonical_panel import coherence, energy, energy_squared, holodeck_quality, bh_compression_sample
from k_column import k_coherence, k_column_gate, temporal_stack, drift_from_stack
from oriculov import aim_vector
from oriculuv import fold_lattice, dimension_map
from oculuv import full_optical_pipeline, coherence_from_contrast
from laser import laser_full, laser_check
from halt_matrix import halt_check, halt_detail, halt_from_spinal
from memory_index import snapshot_index, add_seed, promote, query
from avatar_node import AvatarNode

app = Flask(__name__)

# --- Runtime state ---
MIRROR_HOLDER = "alpha"
avatar = AvatarNode(mirror_holder=MIRROR_HOLDER)

# Default gate thresholds
C_MIN = 0.55
L_MIN = 0.55
THETA_MAX = 0.85


def mirror_guard(data: dict):
    if data.get("user") != MIRROR_HOLDER:
        return jsonify({"error": "not_mirror_holder"}), 403
    return None


# ══════════════════════════════════════════════════════════════════
# /api/canonical  — core math (read-only, no mirror gate)
# ══════════════════════════════════════════════════════════════════

@app.get("/api/canonical")
def api_canonical():
    """
    Run all canonical equations with provided or default values.
    Query params: V, M, V_K, I1, I2, delta_phi, Q_s, Q_t, meaning, noise, dt
    """
    V       = float(request.args.get("V", 0.18))
    M       = float(request.args.get("M", 0.82))
    V_K     = float(request.args.get("V_K", 0.10))
    I1      = float(request.args.get("I1", 0.6))
    I2      = float(request.args.get("I2", 0.4))
    dphi    = float(request.args.get("delta_phi", 0.3))
    Q_s     = float(request.args.get("Q_s", 0.88))
    Q_t     = float(request.args.get("Q_t", 0.84))
    meaning = float(request.args.get("meaning", 0.82))
    noise   = float(request.args.get("noise", 0.18))
    dt      = float(request.args.get("dt", 0.016))

    C    = coherence(V)
    C_K  = k_coherence(V_K)
    E    = energy(M, C)
    E2   = energy_squared(M, C)
    Q_h  = holodeck_quality(Q_s, Q_t, C)
    BH   = bh_compression_sample(meaning, C, noise, dt)
    opt  = full_optical_pipeline(I1, I2, dphi)

    return jsonify({
        "inputs": {"V": V, "M": M, "V_K": V_K, "I1": I1, "I2": I2,
                   "delta_phi": dphi, "Q_s": Q_s, "Q_t": Q_t,
                   "meaning": meaning, "noise": noise, "dt": dt},
        "C":       round(C, 6),
        "C_K":     round(C_K, 6),
        "E":       round(E, 6),
        "E_sq":    round(E2, 6),
        "Q_h":     round(Q_h, 6),
        "BH":      round(BH, 6),
        "optical": {k: round(v, 6) for k, v in opt.items()},
        "dimensions": dimension_map()
    })


# ══════════════════════════════════════════════════════════════════
# /api/halt  — full halt gate diagnostic
# ══════════════════════════════════════════════════════════════════

@app.get("/api/halt")
def api_halt():
    """
    Run halt_detail with provided or default values.
    Query params: C, C_K, clarity, phase, C_min, L_min, theta_max
    """
    C       = float(request.args.get("C", 0.80))
    C_K     = float(request.args.get("C_K", 0.80))
    clarity = float(request.args.get("clarity", 0.90))
    phase   = float(request.args.get("phase", 0.05))
    c_min   = float(request.args.get("C_min", C_MIN))
    l_min   = float(request.args.get("L_min", L_MIN))
    t_max   = float(request.args.get("theta_max", THETA_MAX))

    return jsonify(halt_detail(C, C_K, clarity, phase, c_min, l_min, t_max))


@app.post("/api/halt/spinal")
def api_halt_spinal():
    data = request.json or {}
    return jsonify(halt_from_spinal(
        data.get("workload", 0.2),
        data.get("contradiction_rate", 0.05),
        data.get("permission_mismatch", 0.0)
    ))


# ══════════════════════════════════════════════════════════════════
# /api/laser  — laser phase-lock diagnostic
# ══════════════════════════════════════════════════════════════════

@app.get("/api/laser")
def api_laser():
    """
    Query params: u, v, phase, L_min, theta_max
    """
    u     = float(request.args.get("u", 0.6))
    v     = float(request.args.get("v", 0.4))
    phase = float(request.args.get("phase", 0.03))
    l_min = float(request.args.get("L_min", L_MIN))
    t_max = float(request.args.get("theta_max", THETA_MAX))

    result = laser_full(u, v, phase, l_min, t_max)
    return jsonify({k: round(v, 6) if isinstance(v, float) else v
                    for k, v in result.items()})


# ══════════════════════════════════════════════════════════════════
# /api/memory  — memory index and seed management
# ══════════════════════════════════════════════════════════════════

@app.get("/api/memory")
def api_memory():
    tier       = request.args.get("tier")
    min_conf   = float(request.args.get("min_confidence", 0.0))
    return jsonify({
        "index":   snapshot_index(),
        "results": query(tier=tier, min_confidence=min_conf)
    })


@app.post("/api/memory/seed")
def api_memory_seed():
    data = request.json or {}
    err = mirror_guard(data)
    if err: return err
    seed = add_seed(
        data.get("label", "unlabeled"),
        data.get("source", "runtime"),
        float(data.get("confidence", 0.0))
    )
    return jsonify(seed)


@app.post("/api/memory/promote")
def api_memory_promote():
    data = request.json or {}
    err = mirror_guard(data)
    if err: return err
    return jsonify(promote(
        data.get("seed_id"),
        float(data.get("threshold", 0.75))
    ))


# ══════════════════════════════════════════════════════════════════
# /api/oriculov  — alignment field
# ══════════════════════════════════════════════════════════════════

@app.post("/api/oriculov")
def api_oriculov():
    data = request.json or {}
    err = mirror_guard(data)
    if err: return err
    options = data.get("options", [])
    scores  = data.get("coherence_scores", {})
    if not options or not scores:
        return jsonify({"error": "options and coherence_scores required"}), 400
    return jsonify(aim_vector(options, scores))


# ══════════════════════════════════════════════════════════════════
# /api/k_column  — K-spine coherence
# ══════════════════════════════════════════════════════════════════

@app.get("/api/k_column")
def api_k_column():
    V_K   = float(request.args.get("V_K", 0.10))
    c_min = float(request.args.get("C_min", C_MIN))
    C_K   = k_coherence(V_K)
    gate  = k_column_gate(C_K, c_min)
    return jsonify({"V_K": V_K, "C_K": round(C_K, 6), "gate": gate})


@app.post("/api/k_column/stack")
def api_k_column_stack():
    data = request.json or {}
    frames = data.get("frames", [])
    preds  = data.get("predictions", [])
    tau    = int(data.get("tau", 5))
    stack  = temporal_stack(frames, preds, tau)
    drift  = drift_from_stack(stack)
    return jsonify({
        "stack": stack,
        "drift": round(drift, 6),
        "drift_alarm": drift > 0.50
    })


# ══════════════════════════════════════════════════════════════════
# /api/avatar  — operator node status and intent routing
# ══════════════════════════════════════════════════════════════════

@app.get("/api/avatar")
def api_avatar():
    return jsonify(avatar.status())


@app.post("/api/avatar/intent")
def api_avatar_intent():
    data = request.json or {}
    return jsonify(avatar.receive_input(data))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
