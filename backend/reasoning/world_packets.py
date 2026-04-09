# world_packets.py — Phase 27
# Typed world state packets with grounding contracts. No domain ambiguity.

class WorldStatePacket:
    def __init__(self, world_id, domain, objects=None, constraints=None, source="runtime"):
        self.world_id = world_id; self.domain = domain
        self.objects = objects or []; self.constraints = constraints or []
        self.source = source
    def to_dict(self):
        return {"world_id": self.world_id, "domain": self.domain,
                "objects": list(self.objects), "constraints": list(self.constraints),
                "source": self.source}

class ObservationPacket:
    def __init__(self, observation_id, world_id, facts=None, confidence=1.0):
        self.observation_id = observation_id; self.world_id = world_id
        self.facts = facts or []; self.confidence = confidence
    def to_dict(self):
        return {"observation_id": self.observation_id, "world_id": self.world_id,
                "facts": list(self.facts), "confidence": self.confidence}

class GroundingContract:
    def validate(self, world_packet, observation_packet):
        if world_packet["world_id"] != observation_packet["world_id"]:
            return {"ok": False, "reason": "world_id_mismatch"}
        if world_packet["domain"] not in ["REALITY", "SIMULATION", "DREAM"]:
            return {"ok": False, "reason": "invalid_domain"}
        return {"ok": True, "reason": "grounded"}
