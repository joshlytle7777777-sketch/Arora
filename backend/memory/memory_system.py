# memory_system.py — Phases 4, 8, 15, 32, 146
# Full seed lifecycle: SEED→SPROUT→PLANT→TREE with tickets and promotion gate.

import time

TIER_LADDER = ["SEED", "SPROUT", "PLANT", "TREE"]

active_memory  = []
archive_memory = []


class MemoryTicketStore:
    def __init__(self):
        self.tickets = []
    def create(self, concept_label, confidence):
        ticket = {"ticket_id": str(int(time.time() * 1000)),
                  "concept_label": concept_label,
                  "confidence": confidence, "status": "PENDING"}
        self.tickets.append(ticket)
        return ticket
    def approve(self, ticket_id):
        for t in self.tickets:
            if t["ticket_id"] == ticket_id:
                t["status"] = "APPROVED"; return t
        return None


class PromotionGate:
    def allow(self, confidence, threshold=0.75):
        return confidence >= threshold


class DriftDetector:
    def check(self, chain):
        if len(chain) < 2: return {"drift": 0.0, "alarm": False}
        recent = chain[-1]; prev = chain[-2]
        drift = abs(recent.get("coherence", 1.0) - prev.get("coherence", 1.0))
        return {"drift": drift, "alarm": drift > 0.50}


def add_seed(label, source, confidence=0.0):
    seed = {"id": str(int(time.time() * 1000)), "label": label, "source": source,
            "confidence": confidence, "tier": "SEED",
            "created_at": time.time(), "history": []}
    active_memory.append(seed)
    return seed


def promote(seed_id, threshold=0.75):
    for obj in active_memory:
        if obj["id"] == seed_id:
            if obj["confidence"] < threshold:
                return {"ok": False, "reason": "below_threshold"}
            idx = TIER_LADDER.index(obj["tier"])
            if idx < len(TIER_LADDER) - 1:
                obj["tier"] = TIER_LADDER[idx + 1]
                obj["history"].append({"event": "promoted", "to": obj["tier"], "at": time.time()})
                if obj["tier"] == "TREE":
                    active_memory.remove(obj)
                    archive_memory.append(obj)
                return {"ok": True, "new_tier": obj["tier"], "id": seed_id}
    return {"ok": False, "reason": "not_found"}


def snapshot_index():
    return {"active": len(active_memory), "archive": len(archive_memory)}


def query(tier=None, min_confidence=0.0):
    pool = active_memory + archive_memory
    return [o for o in pool
            if (tier is None or o["tier"] == tier)
            and o["confidence"] >= min_confidence]
