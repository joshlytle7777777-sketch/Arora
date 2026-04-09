# joint_registry.py — Phases 38, 39
class JointRegistry:
    def __init__(self):
        self.joints = {
            "J_HEAD_ROOT": {"group": "HEAD"}, "J_NECK_TOP": {"group": "HEAD"},
            "J_SHOULDER_LEFT": {"group": "ARM_LEFT"}, "J_ELBOW_LEFT": {"group": "ARM_LEFT"},
            "J_WRIST_LEFT": {"group": "ARM_LEFT"}, "J_SHOULDER_RIGHT": {"group": "ARM_RIGHT"},
            "J_ELBOW_RIGHT": {"group": "ARM_RIGHT"}, "J_WRIST_RIGHT": {"group": "ARM_RIGHT"},
            "J_PELVIS_CORE": {"group": "TORSO"}, "J_HIP_LEFT": {"group": "LEG_LEFT"},
            "J_KNEE_LEFT": {"group": "LEG_LEFT"}, "J_ANKLE_LEFT": {"group": "LEG_LEFT"},
            "J_HIP_RIGHT": {"group": "LEG_RIGHT"}, "J_KNEE_RIGHT": {"group": "LEG_RIGHT"},
            "J_ANKLE_RIGHT": {"group": "LEG_RIGHT"},
        }
    def snapshot(self): return dict(self.joints)

class JointMotionPacket:
    def __init__(self, joint_id, target, speed_cap, force_cap, expiry_ms):
        self.joint_id = joint_id; self.target = target
        self.speed_cap = speed_cap; self.force_cap = force_cap; self.expiry_ms = expiry_ms
    def to_dict(self):
        return {"joint_id": self.joint_id, "target": self.target,
                "speed_cap": self.speed_cap, "force_cap": self.force_cap,
                "expiry_ms": self.expiry_ms}

class CollisionEnvelope:
    def __init__(self):
        self.envelopes = {
            "WORLD": {"max_extension": 1.0, "contact_allowed": True},
            "DREAM_FORTRESS": {"max_extension": 2.0, "contact_allowed": False},
            "NEXUS": {"max_extension": 0.5, "contact_allowed": False}}
    def get(self, domain): return self.envelopes.get(domain, self.envelopes["WORLD"])

class JointResolver:
    def resolve(self, packet, domain, envelope):
        if packet["expiry_ms"] <= 0: return {"ok": False, "reason": "expired"}
        return {"ok": True, "joint_id": packet["joint_id"],
                "applied_target": packet["target"], "domain": domain, "envelope": envelope}
