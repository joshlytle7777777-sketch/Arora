# action_card.py — Phases 2, 7, 14, 20, 26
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
        self.critic_report = None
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
            "critic_report": self.critic_report, "mirror_approved": self.mirror_approved,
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
        if "web" in str(intent): return "web"
        return "compute"


class ToolExecutor:
    def execute(self, capability, payload):
        return {"capability": capability, "result": "ok", "payload": payload}


class ReceiptWriter:
    def write(self, card_id, request_hash, response_hash):
        payload = {"card_id": card_id, "request_hash": request_hash,
                   "response_hash": response_hash, "timestamp": time.time()}
        payload["hash"] = hashlib.sha256(
            json.dumps(payload, sort_keys=True).encode()).hexdigest()
        return payload


class ActionCardStore:
    def __init__(self):
        self.cards = []
        self.selected_id = None

    def add(self, card):
        self.cards.append(card)
        self.selected_id = card.get("id") if isinstance(card, dict) else card.id

    def list(self):
        return list(self.cards)

    def get_selected(self):
        if self.selected_id is None: return None
        for c in self.cards:
            cid = c.get("id") if isinstance(c, dict) else c.id
            if cid == self.selected_id: return c
        return None


class DryRunExporter:
    def export(self, intent, simulations, critic_report):
        return {"intent": intent, "simulations": simulations,
                "critic_report": critic_report, "status": "DRY_RUN_ONLY"}
