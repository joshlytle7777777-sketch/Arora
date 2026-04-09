# memory_index.py
# ARORA / OMEGA — Memory Index Layer
# STATUS: CANON-VERIFIED (structure); index query DERIVED

import time

# In-memory stores (replace with persistent backend for production)
active_memory: list = []   # SEED / SPROUT / PLANT tier objects
archive_memory: list = []  # TREE tier — promoted canonical knowledge


def snapshot_index() -> dict:
    """
    Returns current memory tier counts.
    """
    return {
        "active": len(active_memory),
        "archive": len(archive_memory)
    }


def add_seed(label: str, source: str, confidence: float = 0.0) -> dict:
    """
    Create a new SEED-tier memory object.
    """
    seed = {
        "id": str(int(time.time() * 1000)),
        "label": label,
        "source": source,
        "confidence": confidence,
        "tier": "SEED",
        "created_at": time.time(),
        "history": []
    }
    active_memory.append(seed)
    return seed


def promote(seed_id: str, threshold: float = 0.75) -> dict:
    """
    Attempt promotion along tier ladder.
    SEED → SPROUT → PLANT (all in active_memory)
    PLANT → TREE (moves to archive_memory)
    Requires confidence >= threshold.
    """
    ladder = ["SEED", "SPROUT", "PLANT", "TREE"]
    for obj in active_memory:
        if obj["id"] == seed_id:
            if obj["confidence"] < threshold:
                return {"ok": False, "reason": "below_threshold",
                        "confidence": obj["confidence"], "threshold": threshold}
            current_idx = ladder.index(obj["tier"])
            if current_idx < len(ladder) - 1:
                obj["tier"] = ladder[current_idx + 1]
                obj["history"].append({
                    "event": "promoted",
                    "to": obj["tier"],
                    "at": time.time()
                })
                if obj["tier"] == "TREE":
                    active_memory.remove(obj)
                    archive_memory.append(obj)
                return {"ok": True, "new_tier": obj["tier"], "id": seed_id}
    return {"ok": False, "reason": "not_found", "id": seed_id}


def query(tier: str = None, min_confidence: float = 0.0) -> list:
    """
    Query active memory by tier and confidence floor.
    """
    pool = active_memory + archive_memory
    results = [
        obj for obj in pool
        if (tier is None or obj["tier"] == tier)
        and obj["confidence"] >= min_confidence
    ]
    return results
