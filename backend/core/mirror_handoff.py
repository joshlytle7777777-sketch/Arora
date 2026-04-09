# mirror_handoff.py — Phase 24
# Deterministic authority transfer with queue and history.

class MirrorHandoffQueue:
    def __init__(self):
        self.current_holder = "alpha"
        self.queue = []
        self.history = []

    def request(self, user):
        if user not in self.queue and user != self.current_holder:
            self.queue.append(user)
        self.history.append({"event": "request", "user": user})
        return self.snapshot()

    def release(self, user):
        if user != self.current_holder:
            return {"error": "not current holder"}
        self.history.append({"event": "release", "user": user})
        self.current_holder = None
        return self.snapshot()

    def claim_next(self):
        if self.current_holder is None and self.queue:
            nxt = self.queue.pop(0)
            self.current_holder = nxt
            self.history.append({"event": "claim_next", "user": nxt})
        return self.snapshot()

    def snapshot(self):
        return {
            "current_holder": self.current_holder,
            "queue": list(self.queue),
            "history": list(self.history)
        }
