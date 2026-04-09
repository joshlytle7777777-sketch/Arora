# embodiment_kernel.py — Phases 37-46
# Governed physical presence. Zero default authority. Sensors off by default.

import time, hashlib, json, random

# --- Body State (Phase 37) ---
class BodyStatePacket:
    def __init__(self, body_id, mode, joints=None, posture=None, balance=None):
        self.body_id = body_id; self.mode = mode
        self.joints = joints or {}; self.posture = posture or {}
        self.balance = balance or {}
    def to_dict(self):
        return {"body_id": self.body_id, "mode": self.mode,
                "joints": dict(self.joints), "posture": dict(self.posture),
                "balance": dict(self.balance)}

class EmbodimentFramePacket:
    def __init__(self, tick_id, body_state, truth_label="COMPUTED"):
        self.tick_id = tick_id; self.body_state = body_state; self.truth_label = truth_label
    def to_dict(self):
        return {"tick_id": self.tick_id, "body_state": self.body_state, "truth_label": self.truth_label}

class EmbodimentStream:
    def __init__(self):
        self.frames = []
    def append(self, frame_packet):
        self.frames.append(frame_packet)
    def latest(self):
        return self.frames[-1] if self.frames else None
    def snapshot(self):
        return list(self.frames)

# --- Joint Registry (Phase 38) ---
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
    def snapshot(self):
        return dict(self.joints)

class JointMotionPacket:
    def __init__(self, joint_id, target, speed_cap, force_cap, expiry_ms):
        self.joint_id = joint_id; self.target = target
        self.speed_cap = speed_cap; self.force_cap = force_cap; self.expiry_ms = expiry_ms
    def to_dict(self):
        return {"joint_id": self.joint_id, "target": self.target,
                "speed_cap": self.speed_cap, "force_cap": self.force_cap,
                "expiry_ms": self.expiry_ms}

# --- Resolvers + Collision Envelopes (Phase 39) ---
class CollisionEnvelope:
    def __init__(self):
        self.envelopes = {
            "WORLD":         {"max_extension": 1.0, "contact_allowed": True},
            "DREAM_FORTRESS":{"max_extension": 2.0, "contact_allowed": False},
            "NEXUS":         {"max_extension": 0.5, "contact_allowed": False}
        }
    def get(self, domain):
        return self.envelopes.get(domain, self.envelopes["WORLD"])

class JointResolver:
    def resolve(self, packet, domain, envelope):
        if packet["expiry_ms"] <= 0:
            return {"ok": False, "reason": "expired"}
        return {"ok": True, "joint_id": packet["joint_id"],
                "applied_target": packet["target"], "domain": domain, "envelope": envelope}

# --- Sensor Scope + Privacy (Phase 40) ---
class SensorScopeEngine:
    def __init__(self):
        self.active = []
    def grant(self, device_id, sensor, duration_s, purpose):
        entry = {"device_id": device_id, "sensor": sensor,
                 "duration_s": duration_s, "purpose": purpose, "granted_at": time.time()}
        self.active.append(entry); return entry
    def snapshot(self):
        return list(self.active)

class PrivacyFilter:
    def filter(self, sensor_payload):
        return {"structure_signature": sensor_payload.get("structure_signature", {}),
                "identity_data_retained": False, "emotion_inference_retained": False}

# --- Dream/Reality Membrane (Phase 41) ---
class BridgeTicketStore:
    def __init__(self):
        self.tickets = []
    def create(self, artifact_id, summary):
        ticket = {"ticket_id": str(int(time.time() * 1000)),
                  "artifact_id": artifact_id, "summary": summary, "status": "PENDING"}
        self.tickets.append(ticket); return ticket
    def approve(self, ticket_id):
        for t in self.tickets:
            if t["ticket_id"] == ticket_id:
                t["status"] = "APPROVED"; return t
        return None

class DreamRealityMembrane:
    def allow(self, source_mode, target_mode, artifact_kind):
        if source_mode == "DREAM" and target_mode == "REALITY":
            return artifact_kind == "STRUCTURE_SUMMARY"
        return False

# --- Device Capability Map (Phase 42) ---
class DeviceCapabilityMap:
    def __init__(self):
        self.devices = {
            "device.local.phone":   {"display": True, "touch": True, "camera": True,
                                     "mic": True, "body_ports": ["P_JOINT_STATUS_OUT"]},
            "device.local.desktop": {"display": True, "keyboard": True,
                                     "mouse": True, "body_ports": []}
        }
    def snapshot(self):
        return dict(self.devices)

# --- Spinal Metrics + Reflexes (Phase 43) ---
class SpinalMetrics:
    def compute(self, workload, contradiction_rate, permission_mismatch):
        coherence = max(0.0, 1.0 - (workload * 0.2 + contradiction_rate * 0.5
                                     + permission_mismatch * 0.5))
        return {"spinal_coherence": coherence, "workload": workload,
                "contradiction_rate": contradiction_rate,
                "permission_mismatch": permission_mismatch}

class SpinalReflex:
    def react(self, metrics):
        if metrics["spinal_coherence"] < 0.40:
            return {"action": "SAFE_STILLNESS", "reason": "low_spinal_coherence",
                    "source": "SPINAL_REFLEX"}
        if metrics["permission_mismatch"] > 0.0:
            return {"action": "BLOCK", "reason": "permission_mismatch",
                    "source": "SPINAL_REFLEX"}
        return {"action": "PASS", "reason": "stable", "source": "SPINAL_REFLEX"}

# --- Embodiment Receipts (Phase 44) ---
class EmbodimentReceiptWriter:
    def __init__(self):
        self.receipts = []
    def write(self, packet, result):
        payload = {"timestamp": time.time(), "packet": packet, "result": result}
        payload["hash"] = hashlib.sha256(
            json.dumps(payload, sort_keys=True).encode()).hexdigest()
        self.receipts.append(payload); return payload

# --- World Embodiment Kernel (Phase 45) ---
class EmbodimentToolGroup:
    def __init__(self):
        self.groups = {
            "WORLD_SAFE":        ["virtual_pointer", "grip_proxy"],
            "WORLD_ENGINEERING": ["virtual_pointer", "grip_proxy", "measurement_probe"],
            "DREAM_FORTRESS":    [],
            "NEXUS":             []
        }
    def get(self, domain_profile):
        return self.groups.get(domain_profile, [])

class WorldEmbodimentKernel:
    def allow(self, domain, risk_tier):
        if domain != "REALITY": return False
        return risk_tier in ["SAFE", "MILD", "MATURE"]

# --- Boot Manifest + Shell Status (Phase 46) ---
class EmbodimentBootManifest:
    def build(self):
        return {
            "phase_1": "Mirror authority confirmed",
            "phase_2": "Joint registry loaded",
            "phase_3": "Collision envelopes loaded",
            "phase_4": "Sensor scope defaults OFF",
            "phase_5": "Dream/Reality membrane loaded",
            "phase_6": "Spinal metrics online",
            "phase_7": "Embodiment receipts online",
            "phase_8": "Shell status exposed"
        }

class EmbodimentShellStatus:
    def __init__(self):
        self.status = {
            "shell_id": "arora_shell_v1",
            "authority": 0,
            "sensors_default": "OFF",
            "joint_registry_loaded": True,
            "motion_receipts_loaded": True,
            "world_tool_group_safe": True,
            "dream_memory_bridge_blocked": True
        }
    def snapshot(self):
        return dict(self.status)
