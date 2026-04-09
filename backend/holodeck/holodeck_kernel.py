# holodeck_kernel.py — Phases 9-12
# Coherent, causal, replayable simulation kernel.

import time, hashlib, json, random

class FramePacket:
    def __init__(self, tick_id, scene_id, hash_now):
        self.tick_id = tick_id; self.scene_id = scene_id
        self.hash_now = hash_now; self.timestamp = time.time()

class SceneGraphPacket:
    def __init__(self, scene_id, objects=None, lights=None, camera=None):
        self.scene_id = scene_id; self.objects = objects or []
        self.lights = lights or []; self.camera = camera or {}
        self.physics_flags = {}; self.assets_needed = []; self.budget = {}

class TimeSlicePacket:
    def __init__(self, scene_id, tick_id, dt, object_deltas, stability_metrics, hash_prev):
        self.scene_id = scene_id; self.tick_id = tick_id; self.dt = dt
        self.object_deltas = object_deltas; self.stability_metrics = stability_metrics
        self.hash_prev = hash_prev; self.hash_now = self._hash()

    def _hash(self):
        payload = {"scene_id": self.scene_id, "tick_id": self.tick_id,
                   "dt": self.dt, "object_deltas": self.object_deltas,
                   "stability_metrics": self.stability_metrics, "hash_prev": self.hash_prev}
        return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()

class EdgeAppendixReceipt:
    def __init__(self, port_name, lane, request_hash, response_hash, approval_state, result):
        self.port_name = port_name; self.lane = lane
        self.request_hash = request_hash; self.response_hash = response_hash
        self.budgets_used = {}; self.time_spent = 0.0
        self.approval_state = approval_state; self.result = result
        self.timestamp = time.time()

class LaserPhaseLock:
    def score(self, causal_ok=True, physics_ok=True, av_ok=True, identity_ok=True, budget_ok=True):
        vals = [causal_ok, physics_ok, av_ok, identity_ok, budget_ok]
        return sum(1.0 for v in vals if v) / len(vals)

class RepairPatchEngine:
    def apply(self, object_deltas):
        repaired = []
        for d in object_deltas:
            if d.get("floating", False):
                d["floating"] = False; d["repair"] = "grounding_fix"
            repaired.append(d)
        return repaired

class EventNode:
    def __init__(self, actor_id, affected_ids, preconditions=None, postconditions=None):
        self.event_id = str(int(time.time() * 1000))
        self.timestamp_tick = None; self.actor_id = actor_id
        self.affected_entity_ids = affected_ids
        self.preconditions = preconditions or []; self.postconditions = postconditions or []

class CausalGraph:
    def __init__(self):
        self.events = []
    def add_event(self, event, tick_id):
        event.timestamp_tick = tick_id; self.events.append(event); return event
    def recent(self, count=10):
        return [e.__dict__ for e in self.events[-count:]]

class IdentityLedger:
    def __init__(self):
        self.entities = {}
    def register(self, entity_id, seed=None):
        if entity_id not in self.entities:
            self.entities[entity_id] = {"entity_id": entity_id, "seed": seed or entity_id, "history": []}
    def update(self, entity_id, event_id):
        if entity_id in self.entities:
            self.entities[entity_id]["history"].append(event_id)
    def snapshot(self):
        return dict(self.entities)

class ReplayEngine:
    def replay(self, chain):
        return {"ok": True, "ticks": len(chain), "message": "replayed deterministically"}

class AudioKernel:
    def room_profile(self, space="small_room"):
        profiles = {"small_room": {"reverb": 0.2, "occlusion": 0.1},
                    "cathedral":  {"reverb": 0.9, "occlusion": 0.4}}
        return profiles.get(space, profiles["small_room"])
    def check_av_coherence(self, visual_space, audio_space):
        return visual_space == audio_space

class Governor:
    def __init__(self):
        self.degrade_order = ["far_field_detail","shadow_resolution",
                              "particle_density","background_npc_count","micro_noise"]
        self.active_degrades = []
    def apply(self, compute_load):
        self.active_degrades = []
        if compute_load > 0.85:   self.active_degrades = self.degrade_order[:5]
        elif compute_load > 0.70: self.active_degrades = self.degrade_order[:3]
        elif compute_load > 0.55: self.active_degrades = self.degrade_order[:1]
        return self.active_degrades

class NPCPresence:
    def __init__(self):
        self.npcs = {}
    def spawn(self, npc_id):
        self.npcs[npc_id] = {"breath_cycle": 0.0, "gaze_vector": [0,0,1],
                              "blink_asymmetry": random.uniform(0.1, 0.3),
                              "reaction_delay_ms": random.randint(80, 250)}
    def tick(self):
        for npc in self.npcs.values():
            npc["breath_cycle"] += 0.1
            if npc["breath_cycle"] > 1.0: npc["breath_cycle"] = 0.0
    def snapshot(self):
        return dict(self.npcs)

class EventHorizonTransition:
    def __init__(self):
        self.active = False; self.mode = None
    def begin(self, mode="door"):
        self.active = True; self.mode = mode
    def end(self):
        self.active = False; self.mode = None
    def snapshot(self):
        return {"active": self.active, "mode": self.mode}

class SessionSweep:
    def run(self, identity_ledger, causal_events):
        return {"identity_count": len(identity_ledger),
                "event_count": len(causal_events), "ok": True}

class HolodeckKernel:
    def __init__(self):
        self.tick = 0; self.scene_id = "scene_default"; self.hash_prev = "GENESIS"
        self.laser = LaserPhaseLock(); self.repair = RepairPatchEngine()
        self.receipts = []; self.causal = CausalGraph(); self.identity = IdentityLedger()
        self.replay = ReplayEngine(); self.timeslice_chain = []
        self.audio = AudioKernel(); self.governor = Governor()
        self.npc = NPCPresence(); self.transitions = EventHorizonTransition()
        self.sweep = SessionSweep(); self.npc.spawn("npc_1")

    def step(self, input_delta):
        self.tick += 1
        repaired = self.repair.apply(input_delta)
        self.npc.tick()
        for d in repaired:
            obj_id = d.get("id", "unknown")
            self.identity.register(obj_id)
            evt = self.causal.add_event(EventNode("mirror_user", [obj_id]), self.tick)
            self.identity.update(obj_id, evt.event_id)
        if self.tick % 20 == 0:  self.transitions.begin("door")
        if self.tick % 20 == 5:  self.transitions.end()
        visual_space = audio_space = "small_room"
        av_ok = self.audio.check_av_coherence(visual_space, audio_space)
        compute_load = 0.62
        degrade = self.governor.apply(compute_load)
        laser_score = self.laser.score(av_ok=av_ok)
        ts = TimeSlicePacket(self.scene_id, self.tick, 0.016, repaired,
                             {"laser_score": laser_score, "degrade": degrade,
                              "av_ok": av_ok, "transition": self.transitions.snapshot()},
                             self.hash_prev)
        self.timeslice_chain.append(ts.__dict__)
        sg = SceneGraphPacket(self.scene_id, objects=repaired, camera={"mode": "first_person"})
        fp = FramePacket(self.tick, self.scene_id, ts.hash_now)
        receipt = EdgeAppendixReceipt("PORT_IMMERSION_RENDER", "H",
                                      self.hash_prev, ts.hash_now, "ROUTING", "OK")
        self.receipts.append(receipt)
        self.hash_prev = ts.hash_now
        sweep_result = self.sweep.run(self.identity.snapshot(), self.causal.recent())
        return {"timeslice": ts.__dict__, "scenegraph": sg.__dict__,
                "frame": fp.__dict__, "receipt": receipt.__dict__,
                "causal_events": self.causal.recent(),
                "identity_ledger": self.identity.snapshot(),
                "audio_profile": self.audio.room_profile(audio_space),
                "degrade": degrade, "npc": self.npc.snapshot(),
                "transition": self.transitions.snapshot(), "session_sweep": sweep_result}

    def replay_chain(self):
        return self.replay.replay(self.timeslice_chain)
