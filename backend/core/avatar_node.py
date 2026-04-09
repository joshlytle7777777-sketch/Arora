# avatar_node.py
# ARORA / OMEGA — Avatar / Operator Node (Human-System Interface)
# STATUS: CANON-VERIFIED
#
# The Avatar Node is the human-system interface.
# It does NOT originate intent — it routes and surfaces it.
# The operator is the ground plane; the system serves, not leads.

from canonical_panel import coherence, energy
from halt_matrix import halt_check


def process_intent(input_data: dict, mirror_holder: str) -> dict:
    """
    Route an incoming intent through the canonical pipeline stub.
    Returns a structured intent packet for the ActionCard engine.
    """
    user = input_data.get("user")
    if user != mirror_holder:
        return {"ok": False, "reason": "not_mirror_holder"}
    return {
        "ok": True,
        "intent": input_data.get("intent"),
        "user": user,
        "domain": input_data.get("domain", "REALITY"),
        "payload": input_data.get("payload", {})
    }


class AvatarNode:
    def __init__(self, mirror_holder: str = "alpha"):
        self.role = "operator_interface"
        self.state = "active"
        self.mirror_holder = mirror_holder

    def receive_input(self, input_data: dict) -> dict:
        """
        Entry point for all operator-originated intent.
        Routes through mirror check before any processing.
        """
        return process_intent(input_data, self.mirror_holder)

    def status(self) -> dict:
        return {
            "role": self.role,
            "state": self.state,
            "mirror_holder": self.mirror_holder
        }
