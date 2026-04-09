# partition_guard.py — Phase 25
# Conservative partition detection. Stale peer → halt federation immediately.

import time

class PartitionGuard:
    def __init__(self, timeout_s=10):
        self.timeout_s = timeout_s
        self.peer_heartbeat = {}
        self.partitioned = False

    def beat(self, peer_id):
        self.peer_heartbeat[peer_id] = time.time()

    def check(self):
        now = time.time()
        stale = [p for p, ts in self.peer_heartbeat.items()
                 if now - ts > self.timeout_s]
        self.partitioned = len(stale) > 0
        return {"partitioned": self.partitioned, "stale_peers": stale}
