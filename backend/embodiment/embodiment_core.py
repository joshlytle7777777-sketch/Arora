# embodiment_core.py — Phases 37, 41-46, 49, 53, 60-66
import time, hashlib, json

class BodyStatePacket:
    def __init__(self, body_id, mode, joints=None, posture=None, balance=None):
        self.body_id = body_id; self.mode = mode
        self.joints = joints or {}; self.posture = posture or {}; self.balance = balance or {}
    def to_dict(self):
        return {"body_id": self.body_id, "mode": self.mode,
                "joints": dict(self.joints), "posture": dict(self.posture), "balance": dict(self.balance)}

class EmbodimentStream:
    def __init__(self): self.frames = []
    def append(self, frame): self.frames.append(frame)
    def latest(self): return self.frames[-1] if self.frames else None
    def snapshot(self): return list(self.frames)

class DreamRealityMembrane:
    def allow(self, source_mode, target_mode, artifact_kind):
        if source_mode == "DREAM" and target_mode == "REALITY":
            return artifact_kind == "STRUCTURE_SUMMARY"
        return False

class EmbodimentDegradation:
    def level(self, coherence):
        if coherence < 0.3: return "GLASS_ONLY"
        if coherence < 0.6: return "STILLNESS_ONLY"
        return "FULL_CONTAINMENT"

class EmbodimentReceiptWriter:
    def __init__(self): self.receipts = []
    def write(self, packet, result):
        payload = {"timestamp": time.time(), "packet": packet, "result": result}
        payload["hash"] = hashlib.sha256(
            json.dumps(payload, sort_keys=True).encode()).hexdigest()
        self.receipts.append(payload); return payload

class EmbodimentToolGroup:
    def __init__(self):
        self.groups = {"WORLD_SAFE": ["virtual_pointer", "grip_proxy"],
                       "WORLD_ENGINEERING": ["virtual_pointer", "grip_proxy", "measurement_probe"],
                       "DREAM_FORTRESS": [], "NEXUS": []}
    def get(self, domain_profile): return self.groups.get(domain_profile, [])

class WorldEmbodimentKernel:
    def allow(self, domain, risk_tier):
        if domain != "REALITY": return False
        return risk_tier in ["SAFE", "MILD", "MATURE"]

class EmbodimentShellStatus:
    def __init__(self):
        self.status = {"shell_id": "arora_shell_v1", "authority": 0,
                       "sensors_default": "OFF", "joint_registry_loaded": True,
                       "motion_receipts_loaded": True, "world_tool_group_safe": True,
                       "dream_memory_bridge_blocked": True}
    def snapshot(self): return dict(self.status)

class EmbodimentBootManifest:
    def build(self):
        return {"phase_1": "Mirror authority confirmed", "phase_2": "Joint registry loaded",
                "phase_3": "Collision envelopes loaded", "phase_4": "Sensor scope defaults OFF",
                "phase_5": "Dream/Reality membrane loaded", "phase_6": "Spinal metrics online",
                "phase_7": "Embodiment receipts online", "phase_8": "Shell status exposed"}
