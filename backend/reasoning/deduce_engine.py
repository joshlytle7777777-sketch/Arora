# deduce_engine.py — Phase 28
# Deterministic forward-chaining deduction with full proof trace.

class RuleRegistry:
    def __init__(self):
        self.rules = []
    def add_rule(self, rule_id, premises, conclusion):
        self.rules.append({"rule_id": rule_id, "premises": premises, "conclusion": conclusion})
    def snapshot(self):
        return list(self.rules)

class DeduceEngine:
    def __init__(self, registry):
        self.registry = registry
    def run(self, facts):
        derived = []; trace = []; fact_set = set(facts)
        for rule in self.registry.snapshot():
            if all(p in fact_set for p in rule["premises"]):
                derived.append(rule["conclusion"])
                trace.append({"rule_id": rule["rule_id"],
                               "premises": list(rule["premises"]),
                               "conclusion": rule["conclusion"]})
        return {"input_facts": list(facts), "derived": derived, "proof_trace": trace}
