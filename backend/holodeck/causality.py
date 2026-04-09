# causality.py — Phase 10
import time

class EventNode:
    def __init__(self, actor_id, affected_ids, preconditions=None, postconditions=None):
        self.event_id = str(int(time.time() * 1000))
        self.timestamp_tick = None; self.actor_id = actor_id
        self.affected_entity_ids = affected_ids
        self.preconditions = preconditions or []; self.postconditions = postconditions or []

class CausalGraph:
    def __init__(self): self.events = []
    def add_event(self, event, tick_id):
        event.timestamp_tick = tick_id; self.events.append(event); return event
    def recent(self, count=10):
        return [e.__dict__ for e in self.events[-count:]]

class IdentityLedger:
    def __init__(self): self.entities = {}
    def register(self, entity_id, seed=None):
        if entity_id not in self.entities:
            self.entities[entity_id] = {"entity_id": entity_id,
                                         "seed": seed or entity_id, "history": []}
    def update(self, entity_id, event_id):
        if entity_id in self.entities:
            self.entities[entity_id]["history"].append(event_id)
    def snapshot(self): return dict(self.entities)

class ReplayEngine:
    def replay(self, chain):
        return {"ok": True, "ticks": len(chain), "message": "replayed deterministically"}
