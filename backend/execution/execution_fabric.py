# execution_fabric.py — Phase 7, 21
import time, hashlib, json
from .action_card import (ActionCard, SimulationGate, CriticStack,
                           CapabilitySelector, ToolExecutor, ReceiptWriter)

class ExecutionFabric:
    def __init__(self, mirror_holder="alpha"):
        self.mirror_holder = mirror_holder
        self.sim_gate   = SimulationGate()
        self.critic     = CriticStack()
        self.cap_sel    = CapabilitySelector()
        self.executor   = ToolExecutor()
        self.receipt_wr = ReceiptWriter()
        self.C_min = 0.55
        self.L_min = 0.55
        self.theta_max = 0.85

    def run(self, user, intent, meaning=0.8, variance=0.18,
            column_variance=0.10, theta=0.40, payload=None):
        payload = payload or {}

        if user != self.mirror_holder:
            return {"error": "not_mirror_holder"}

        from ..math.canonical_panel import coherence
        from ..math.k_column import k_coherence
        from ..math.laser import laser_check

        C   = coherence(variance)
        C_K = k_coherence(column_variance)
        clarity = 1.0 / (1.0 + abs(theta) / 3.14159)
        phase_error = theta

        approved = (C >= self.C_min and C_K >= self.C_min and
                    clarity >= self.L_min and abs(phase_error) <= self.theta_max)

        request_id = str(int(time.time() * 1000))
        request = {"request_id": request_id, "intent": intent,
                   "route": {"axis": payload.get("world_id", "default")},
                   "payload": payload}

        decision = {
            "approved": approved, "coherence": C, "column_coherence": C_K,
            "clarity_score": clarity, "phase_error": phase_error,
            "selected_backend": "local", "selected_capability": self.cap_sel.select(intent),
            "reason": "SAFE" if approved else "GATE_FAILED"
        }

        result = None
        receipt = None
        if approved:
            result = self.executor.execute(decision["selected_capability"], payload)
            receipt = self.receipt_wr.write(request_id, "prev_hash", request_id + "_resp")

        return {"request": request, "decision": decision,
                "result": result, "receipt": receipt}
