# halt_matrix.py — Phases 18, 22
# Partial halt matrix + halt receipts. command_center_live always True.

import hashlib, json, time

class PartialHaltMatrix:
    def __init__(self):
        self.flags = {
            "full_halt": False,
            "holodeck_halt": False,
            "execution_halt": False,
            "memory_promotion_halt": False,
            "network_federation_halt": False,
            "command_center_live": True
        }
        self.history = []

    def set_flag(self, flag_name, value, reason="manual"):
        if flag_name not in self.flags:
            raise ValueError(f"unknown halt flag: {flag_name}")
        self.flags[flag_name] = value
        self.history.append({"flag": flag_name, "value": value, "reason": reason})

    def execution_allowed(self):
        return not self.flags["full_halt"] and not self.flags["execution_halt"]

    def holodeck_allowed(self):
        return not self.flags["full_halt"] and not self.flags["holodeck_halt"]

    def memory_allowed(self):
        return not self.flags["full_halt"] and not self.flags["memory_promotion_halt"]

    def network_allowed(self):
        return not self.flags["full_halt"] and not self.flags["network_federation_halt"]

    def snapshot(self):
        return {"flags": dict(self.flags), "history": list(self.history)}


class HaltReceiptWriter:
    def __init__(self):
        self.receipts = []

    def write(self, mode, value, reason, actor):
        payload = {"timestamp": time.time(), "mode": mode,
                   "value": value, "reason": reason, "actor": actor}
        payload["hash"] = hashlib.sha256(
            json.dumps(payload, sort_keys=True).encode()
        ).hexdigest()
        self.receipts.append(payload)
        return payload
