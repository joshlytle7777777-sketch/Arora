# action_card.py — Phases 2, 7, 14, 20, 26
# ActionCard: canonical membrane between intent and execution.
# Intent → Simulate → Critique → Approve → Execute → Receipt

import time, hashlib, json

class ActionCard:
    def __init__(self, intent, user, lane=None, scope=None):
        self.id = str(int(time.time() * 1000))
        self.intent = intent
        self.user = user
        self.lane = lane
        self.scope = scope
        self.status = "created"
        self.simulations = []
        self.best_plan = None
        self.critic_report = {}
        self.mirror_approved = False
        self.capability = None
        self.tool_result = None
        self.receipt_hash = None
        self.route_trace = [
            "Mirror","ORICULOV","Subcube","Stack",
            "C/C_K","Laser","ORICULUV","Execution Fabric","Receipt"
        ]

    def to_dict(self):
        return {
            "id": self.id, "intent": self.intent, "user": self.user,
            "lane": self.lane, "scope": self.scope, "status": self.status,
            "simulations": self.simulations, "best_plan": self.best_plan,
            "critic_report": self.critic_report,
            "mirror_approved": self.mirror_approved,
            "capability": self.capability, "tool_result": self.tool_result,
            "receipt_hash": self.receipt_hash, "route_trace": self.route_trace
        }


class SimulationGate:
    def run(self, card):
        card.simulations = [
            {"plan": "A", "score": 0.82, "risk": 0.20},
            {"plan": "B", "score": 0.68, "risk": 0.35},
            {"plan": "C", "score": 0.51, "risk": 0.40}
        ]
        return card


class CriticStack:
    def evaluate(self, card):
        best = max(card.simulations, key=lambda x: x["score"])
        card.best_plan = best
        return best


class CapabilitySelector:
    def select(self, intent):
        if "file" in str(intent): return "filesystem"
        if "web" in str(intent):  return "web"
        return "compute"


class ToolExecutor:
    def execute(self, capability, payload):
        return {"capability": capability, "payload": payload, "status": "executed"}


class ReceiptWriter:
    def write(self, card_id, request_hash, response_data):
        payload = {"card_id": card_id, "request_hash": request_hash,
                   "response": response_data, "timestamp": time.time()}
        h = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
        payload["response_hash"] = h
        return payload


class ActionEngine:
    def __init__(self, mirror):
        self.mirror = mirror
        self.sim_gate = SimulationGate()
        self.critics  = CriticStack()
        self.cap_sel  = CapabilitySelector()
        self.executor = ToolExecutor()
        self.receipts = ReceiptWriter()
        self.history  = []

    def run(self, user, intent, payload=None):
        if not self.mirror.is_active(user):
            return {"error": "not_mirror_holder"}
        card = ActionCard(intent, user)
        self.sim_gate.run(card)
        self.critics.evaluate(card)
        card.mirror_approved = True
        cap = self.cap_sel.select(intent)
        card.capability = cap
        result = self.executor.execute(cap, payload or {})
        card.tool_result = result
        receipt = self.receipts.write(card.id, "prev_hash", result)
        card.receipt_hash = receipt["response_hash"]
        card.status = "EXECUTED"
        self.history.append(card.to_dict())
        return {"card": card.to_dict(), "receipt": receipt}
