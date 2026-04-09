# proof_bundle.py — Phase 26
# Proof-carrying Action Cards: verifiable gate evidence per execution.

import hashlib, json

class ProofBundle:
    def build(self, decision, route_trace, receipt):
        bundle = {
            "coherence_gate_passed": bool(decision.get("coherence", 0) >= 0.55),
            "column_gate_passed":    bool(decision.get("column_coherence", 0) >= 0.55),
            "laser_gate_passed":     bool(
                decision.get("clarity_score", 0) >= 0.55 and
                abs(decision.get("phase_error", 999)) <= 0.85
            ),
            "mirror_approved":  bool(decision.get("approved", False)),
            "route_trace":      route_trace,
            "receipt_hash":     receipt.get("response_hash") if receipt else None
        }
        bundle["proof_digest"] = hashlib.sha256(
            json.dumps(bundle, sort_keys=True).encode()
        ).hexdigest()
        return bundle
