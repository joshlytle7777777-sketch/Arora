# reconcile_engine.py — Phase 31
# Merge deduction, abduction, and critic into concept packets. Contradictions visible.

class ConceptPacket:
    def __init__(self, label, sources=None, confidence=0.0):
        self.label = label; self.sources = sources or []; self.confidence = confidence
    def to_dict(self):
        return {"label": self.label, "sources": list(self.sources), "confidence": self.confidence}

class ReconcileEngine:
    def run(self, deduced, abduced, critic_report):
        contradictions = []
        if critic_report.get("approved") is False:
            contradictions.append("critic_rejected")
        concepts = []
        for d in deduced.get("derived", []):
            concepts.append(ConceptPacket(d, ["deduce"], critic_report.get("truth", 0.0)).to_dict())
        for h in abduced.get("hypotheses", []):
            concepts.append(ConceptPacket(h["hypothesis"], ["abduce"], h["score"]).to_dict())
        return {"concepts": concepts, "contradictions": contradictions, "critic_report": critic_report}
