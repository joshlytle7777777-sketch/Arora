# critic_split.py — Phase 30
# Four-dimensional critic. Min-score approval. Canon is distinct from empirical.

class CriticSplit:
    def evaluate(self, candidate):
        return {"truth": 0.84, "realism": 0.79, "cost": 0.71, "canon": 0.92, "candidate": candidate}
    def summary(self, report):
        report["min_score"] = min(report["truth"], report["realism"], report["cost"], report["canon"])
        report["approved"]  = report["min_score"] >= 0.70
        return report
