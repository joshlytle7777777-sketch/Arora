# federation.py — Phase 13
# Unanimity-required shared commits. No silent sync. No majority override.

class SharedCommitValidator:
    def approve(self, mirrors):
        return all(m.get("approved", False) for m in mirrors)

class ConflictResolver:
    def resolve(self, events):
        return sorted(events, key=lambda e: e.get("timestamp_tick", 0))

class MessageTypes:
    STATE_DELTA          = "MSG_STATE_DELTA"
    EVENT_NODE           = "MSG_EVENT_NODE"
    ACTIONCARD_REQUEST   = "MSG_ACTIONCARD_REQUEST"
    ACTIONCARD_APPROVAL  = "MSG_ACTIONCARD_APPROVAL"
    RECEIPT              = "MSG_RECEIPT"

class NetworkProtocol:
    def wrap(self, msg_type, payload):
        return {"type": msg_type, "payload": payload}
