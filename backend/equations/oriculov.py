# oriculov.py
# ARORA / OMEGA — ORICULOV Alignment Field
# STATUS: DEFINITIONS CANON-VERIFIED / equation DERIVED
#
# ORICULOV = aim / orientation manifold
# - Creator-anchored
# - Resolves direction / aim
# - Omega reads alignment; Omega is the lens, not the light source

def resolve_alignment(options: list, coherence_scores: dict) -> str:
    """
    Select the option with the highest coherence score.
    ORICULOV picks the most coherent aim vector.
    options          = list of candidate option labels
    coherence_scores = dict mapping option label → score in [0,1]
    """
    if not options:
        raise ValueError("options list is empty")
    missing = [o for o in options if o not in coherence_scores]
    if missing:
        raise ValueError(f"coherence_scores missing keys: {missing}")
    return max(options, key=lambda x: coherence_scores[x])


def aim_vector(options: list, coherence_scores: dict) -> dict:
    """
    Return full alignment field snapshot:
    - selected aim
    - score of selected aim
    - all scores for inspection
    """
    selected = resolve_alignment(options, coherence_scores)
    return {
        "selected": selected,
        "score": coherence_scores[selected],
        "field": dict(coherence_scores),
        "status": "CANON_DEFINITIONS_DERIVED_EQUATION"
    }
