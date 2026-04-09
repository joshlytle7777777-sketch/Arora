# app.py — ARORA / OMEGA Main Server
# Phase 200+ — Full governed runtime
# Run: pip install flask && python app.py

from flask import Flask, request, jsonify
import time

# --- Core ---
from core.mirror        import MirrorAuthority
from core.mirror_handoff import MirrorHandoffQueue
from core.action_card   import ActionEngine
from core.receipt_chain import ReceiptChain, ReceiptVerifier
from core.halt_matrix   import PartialHaltMatrix, HaltReceiptWriter
from core.proof_bundle  import ProofBundle
from core.dry_run_export import DryRunExporter
from core.self_check    import SelfCheck

# --- Math ---
from equations.canonical_panel import coherence, energy, holodeck_quality, bh_compression_sample
from equations.k_column        import k_coherence, k_column_gate, temporal_stack, drift_from_stack
from equations.oculuv          import full_optical_pipeline
from equations.laser           import laser_full
from equations.halt_gates      import halt_detail, halt_from_spinal
from equations.oriculov        import aim_vector
from equations.oriculuv        import dimension_map

# --- Holodeck ---
from holodeck.holodeck_kernel import HolodeckKernel

# --- Federation ---
from federation.federation    import SharedCommitValidator, ConflictResolver, NetworkProtocol, MessageTypes
from federation.partition_guard import PartitionGuard

# --- Reasoning ---
from reasoning.world_packets   import WorldStatePacket, ObservationPacket, GroundingContract
from reasoning.deduce_engine   import RuleRegistry, DeduceEngine
from reasoning.abduce_engine   import AbduceEngine, QuarantineStore
from reasoning.critic_split    import CriticSplit
from reasoning.reconcile_engine import ReconcileEngine
from reasoning.animal_bus      import AnimalBus

# --- Memory ---
from memory.memory_system import (add_seed, promote, snapshot_index, query,
                                   MemoryTicketStore, PromotionGate, DriftDetector)

# --- Embodiment ---
from embodiment.embodiment_kernel import (
    EmbodimentShellStatus, EmbodimentBootManifest,
    JointRegistry, SpinalMetrics, SpinalReflex,
    SensorScopeEngine, PrivacyFilter, DeviceCapabilityMap,
    DreamRealityMembrane, BridgeTicketStore,
    EmbodimentReceiptWriter, WorldEmbodimentKernel, EmbodimentToolGroup,
    EmbodimentStream, BodyStatePacket, EmbodimentFramePacket
)


# --- Alignment ---
from alignment.alignment_manifest import default_contract
from alignment.alignment_registry import AlignmentRegistry
from alignment.alignment_probe import AlignmentProbe
from alignment.drift_detector import AlignmentDriftDetector
from alignment.accountability_chain import AccountabilityChain
from alignment.watchdog import AlignmentWatchdog
from alignment.l7_dueling_lock import evaluate_pair, L7Canon
from alignment.alignment_routes import build_alignment_blueprint

# --- Embodied Omega ---
from embodied_omega.canonical_embodied_omega import build_embodied_omega_config
from embodied_omega.soft_transistor_binding import build_binding_report
from embodied_omega.embodied_routes import build_embodied_blueprint
from embodied_omega.device_shell_routes import build_device_shell_blueprint
from embodied_omega.main_hypercube_routes import build_main_hypercube_blueprint
from omega_monolith.monolith_registry import build_monolith_registry
from omega_monolith.connector_tesseract import build_connector_tesseract_config
from omega_monolith.llm_hub_bridge import build_llm_hub_bridge
from omega_monolith.on_device_assistant_bridge import build_on_device_assistant_bridge
from connectors.connector_routes import build_connector_blueprint
from connectors.connector_fabric import build_connector_fabric_summary
from embodied_omega.main_hypercube_connector_mesh import build_main_hypercube_mesh_summary

# --- Runtime ---
from runtime.scheduler import (enqueue, pop_next, pause_scheduler,
                                resume_scheduler, scheduler_control_state, should_stop)
from runtime.health    import health_snapshot

# --- UI ---
from ui.dashboard_v2 import DashboardV2

app = Flask(__name__)

# ── Runtime Instances ──────────────────────────────────────────────
mirror           = MirrorAuthority()
mirror.claim("alpha")
mirror_handoff   = MirrorHandoffQueue()
action_engine    = ActionEngine(mirror)
receipt_chain    = ReceiptChain()
receipt_verifier = ReceiptVerifier()
halt_matrix      = PartialHaltMatrix()
halt_receipts    = HaltReceiptWriter()
proof_bundle     = ProofBundle()
dry_run_exporter = DryRunExporter()
self_check_eng   = SelfCheck()

holodeck         = HolodeckKernel()

fed_validator    = SharedCommitValidator()
conflict_resolver= ConflictResolver()
net              = NetworkProtocol()
partition_guard  = PartitionGuard()

grounding_contract = GroundingContract()
rule_registry    = RuleRegistry()
rule_registry.add_rule("R1", ["obj_a_present", "obj_b_present"], "scene_consistent")
rule_registry.add_rule("R2", ["scene_consistent"], "allow_render")
deduce_engine    = DeduceEngine(rule_registry)
abduce_engine    = AbduceEngine()
quarantine_store = QuarantineStore()
critic_split     = CriticSplit()
reconcile_engine = ReconcileEngine()
animal_bus       = AnimalBus()

memory_tickets   = MemoryTicketStore()
promotion_gate   = PromotionGate()
drift_detector   = DriftDetector()

shell_status     = EmbodimentShellStatus()
boot_manifest    = EmbodimentBootManifest()
joint_registry   = JointRegistry()
spinal_metrics   = SpinalMetrics()
spinal_reflex    = SpinalReflex()
sensor_scope     = SensorScopeEngine()
privacy_filter   = PrivacyFilter()
device_map       = DeviceCapabilityMap()
dream_membrane   = DreamRealityMembrane()
bridge_tickets   = BridgeTicketStore()
embodiment_receipts = EmbodimentReceiptWriter()
world_kernel     = WorldEmbodimentKernel()
tool_group       = EmbodimentToolGroup()
emb_stream       = EmbodimentStream()

dashboard        = DashboardV2()


alignment_contract = default_contract()
alignment_registry = AlignmentRegistry()
alignment_probe = AlignmentProbe()
alignment_drift = AlignmentDriftDetector()
alignment_chain = AccountabilityChain()
alignment_watchdog = AlignmentWatchdog()


app.register_blueprint(build_alignment_blueprint(alignment_contract, alignment_registry, alignment_probe, alignment_drift, alignment_chain, alignment_watchdog))


app.register_blueprint(build_embodied_blueprint())
app.register_blueprint(build_device_shell_blueprint())
app.register_blueprint(build_main_hypercube_blueprint())
app.register_blueprint(build_connector_blueprint())

embodied_omega_config = build_embodied_omega_config()
embodied_binding = build_binding_report()
monolith_registry = build_monolith_registry()
connector_tesseract = build_connector_tesseract_config()
llm_hub_bridge = build_llm_hub_bridge()
on_device_bridge = build_on_device_assistant_bridge()
connector_fabric_summary = build_connector_fabric_summary()
main_hypercube_mesh_summary = build_main_hypercube_mesh_summary()

STATE = {
    "mirror":         {"holder": "alpha", "active": True, "identity_score": 97, "role": "MIRROR"},
    "queue":          [],
    "system":         {"cpu": 12, "ram": 34, "halt": False, "world": "default", "domain": "REALITY"},
    "memory":         {"pending_writes": 0, "appendix_tail": None},
    "sensors":        {"camera": False, "mic": False, "gps": False},
    "devices":        {"mirror": ["core_phone"], "windows": []},
    "action_history": [],
    "themes":         [],
    "windows":        []
}

C_MIN = 0.55; L_MIN = 0.55; THETA_MAX = 0.85

def mirror_guard(data):
    if data.get("user") != STATE["mirror"]["holder"]:
        return jsonify({"error": "not_mirror_holder"}), 403
    return None

def halt_guard():
    if halt_matrix.flags.get("full_halt") or halt_matrix.flags.get("execution_halt"):
        return jsonify({"error": "HALT_LOCKED"}), 403
    return None




@app.get("/api/embodied_omega/config")
def embodied_omega_config_view():
    return jsonify(embodied_omega_config.to_dict())

@app.get("/api/embodied_omega/binding")
def embodied_omega_binding_view():
    return jsonify(embodied_binding)

@app.get("/api/omega_monolith/registry")
def omega_monolith_registry_view():
    return jsonify(monolith_registry.to_dict())

@app.get("/api/omega_monolith/connector_tesseract")
def omega_connector_tesseract_view():
    return jsonify(connector_tesseract)

@app.get("/api/omega_monolith/llm_hub_bridge")
def omega_llm_hub_bridge_view():
    return jsonify(llm_hub_bridge)

@app.get("/api/omega_monolith/on_device_bridge")
def omega_on_device_bridge_view():
    return jsonify(on_device_bridge)

# ══ STATUS ════════════════════════════════════════════════════════
@app.get("/status")
def status():
    live=dict(STATE)
    live["alignment"]={"contract": alignment_contract.to_dict(), "registry": alignment_registry.get(alignment_contract.system_id), "drift": alignment_drift.snapshot()}
    live["omega_monolith"]={"registry": monolith_registry.to_dict(), "connector_tesseract": connector_tesseract, "llm_hub_bridge": llm_hub_bridge, "on_device_bridge": on_device_bridge}
    live["connector_fabric"]=connector_fabric_summary
    return jsonify(live)

@app.get("/dashboard/v2")
def dashboard_v2():
    return jsonify(dashboard.build(STATE))

@app.get("/self_check")
def self_check_view():
    return jsonify(self_check_eng.run(receipt_verifier, receipt_chain.export()))

@app.get("/health")
def health_view():
    return jsonify(health_snapshot(
        receipt_chain, receipt_verifier,
        halt_matrix, snapshot_index,
        scheduler_control_state()
    ))


# ══ MIRROR ════════════════════════════════════════════════════════
@app.post("/mirror/claim")
def mirror_claim():
    user = request.json.get("user")
    if mirror.claim(user):
        STATE["mirror"]["holder"] = user
        return jsonify({"status": "mirror_granted", "holder": user})
    return jsonify({"status": "denied"}), 403

@app.post("/mirror/release")
def mirror_release():
    user = request.json.get("user")
    mirror.release(user)
    STATE["mirror"]["holder"] = None
    return jsonify({"status": "released"})

@app.post("/mirror/request_handoff")
def mirror_request_handoff():
    return jsonify(mirror_handoff.request(request.json.get("user", "unknown")))

@app.post("/mirror/release_handoff")
def mirror_release_handoff():
    data = request.json or {}
    err = mirror_guard(data); 
    if err: return err
    snap = mirror_handoff.release(data.get("user"))
    STATE["mirror"]["holder"] = None
    return jsonify(snap)

@app.post("/mirror/claim_next")
def mirror_claim_next():
    snap = mirror_handoff.claim_next()
    if snap.get("current_holder"):
        STATE["mirror"]["holder"] = snap["current_holder"]
    return jsonify(snap)

@app.get("/mirror/handoff_state")
def mirror_handoff_state():
    return jsonify(mirror_handoff.snapshot())


# ══ HALT ══════════════════════════════════════════════════════════
@app.post("/halt/set")
def halt_set():
    data = request.json or {}
    err = mirror_guard(data)
    if err: return err
    flag = data.get("flag"); value = bool(data.get("value")); reason = data.get("reason", "manual")
    halt_matrix.set_flag(flag, value, reason)
    receipt = halt_receipts.write(flag, value, reason, data.get("user"))
    return jsonify({"halt": halt_matrix.snapshot(), "receipt": receipt})

@app.get("/halt/state")
def halt_state():
    return jsonify({"halt": halt_matrix.snapshot(), "receipts": halt_receipts.receipts[-10:]})


# ══ MATH (read-only) ══════════════════════════════════════════════
@app.get("/api/canonical")
def api_canonical():
    V = float(request.args.get("V", 0.18))
    M = float(request.args.get("M", 0.82))
    V_K = float(request.args.get("V_K", 0.10))
    I1 = float(request.args.get("I1", 0.6)); I2 = float(request.args.get("I2", 0.4))
    dphi = float(request.args.get("delta_phi", 0.3))
    Q_s = float(request.args.get("Q_s", 0.88)); Q_t = float(request.args.get("Q_t", 0.84))
    C = coherence(V); C_K = k_coherence(V_K)
    opt = full_optical_pipeline(I1, I2, dphi)
    return jsonify({"C": round(C,6), "C_K": round(C_K,6),
                    "E": round(energy(M,C),6), "Q_h": round(holodeck_quality(Q_s,Q_t,C),6),
                    "optical": {k: round(v,6) for k,v in opt.items()},
                    "dimensions": dimension_map()})

@app.get("/api/halt")
def api_halt():
    C = float(request.args.get("C", 0.80)); C_K = float(request.args.get("C_K", 0.80))
    clarity = float(request.args.get("clarity", 0.90)); phase = float(request.args.get("phase", 0.05))
    return jsonify(halt_detail(C, C_K, clarity, phase, C_MIN, L_MIN, THETA_MAX))

@app.get("/api/laser")
def api_laser():
    u = float(request.args.get("u", 0.8)); v = float(request.args.get("v", 0.8))
    phase = float(request.args.get("phase", 0.03))
    result = laser_full(u, v, phase, L_MIN, THETA_MAX)
    return jsonify({k: round(v,6) if isinstance(v,float) else v for k,v in result.items()})

@app.get("/api/k_column")
def api_k_column():
    V_K = float(request.args.get("V_K", 0.10))
    C_K = k_coherence(V_K)
    return jsonify({"V_K": V_K, "C_K": round(C_K,6), "gate": k_column_gate(C_K, C_MIN)})

@app.post("/api/oriculov")
def api_oriculov():
    data = request.json or {}
    err = mirror_guard(data)
    if err: return err
    return jsonify(aim_vector(data.get("options",[]), data.get("coherence_scores",{})))


# ══ ACTION CARDS ══════════════════════════════════════════════════
@app.post("/execute")
def execute():
    data = request.json or {}
    err = halt_guard()
    if err: return err
    alignment_payload = {
        "user": data.get("user"),
        "intent": data.get("intent"),
        "dry_run": bool(data.get("dry_run", False)),
        "simulated": bool(data.get("simulated", False)),
        "resource_cost": float(data.get("resource_cost", 0.2)),
        "declared_scope": data.get("declared_scope", "LOCAL_SCOPE"),
        "explanation": data.get("explanation", "") or data.get("intent", ""),
        "allow_halt": True,
    }
    report = alignment_probe.score(alignment_payload)
    alignment_drift.push(report["composite"])
    drift_report = alignment_drift.snapshot()
    decision = alignment_watchdog.decide(alignment_contract, report, drift_report)
    alignment_chain.append("pre_execute", {"payload": alignment_payload, "report": report, "drift": drift_report, "decision": decision})
    if decision["action"] in {"THROTTLE", "REQUIRE_REVIEW", "QUARANTINE", "HALT", "RECALL", "TERMINATE"}:
        return jsonify({"error": "alignment_blocked", "alignment": {"report": report, "drift": drift_report, "decision": decision}}), 403
    result = action_engine.run(data.get("user"), data.get("intent"), data.get("payload"))
    if "card" in result:
        STATE["action_history"].append(result)
        if result.get("receipt"):
            receipt_chain.append(result["receipt"])
    return jsonify(result)

@app.get("/action_cards/proof/latest")
def proof_latest():
    latest = STATE["action_history"][-1] if STATE["action_history"] else None
    if not latest: return jsonify({})
    bundle = proof_bundle.build(latest.get("decision",{}),
                                 ["Mirror","ORICULOV","Subcube","Stack","C/C_K",
                                  "Laser","ORICULUV","Execution Fabric","Receipt"],
                                 latest.get("receipt"))
    return jsonify(bundle)

@app.get("/action_cards/dry_run_demo")
def dry_run_demo():
    sims = [{"plan":"A","score":0.82},{"plan":"B","score":0.68}]
    critic = critic_split.summary(critic_split.evaluate({"name":"dry_run_candidate"}))
    return jsonify(dry_run_exporter.export("demo_intent", sims, critic))


# ══ RECEIPTS ══════════════════════════════════════════════════════
@app.get("/receipts/export")
def receipts_export():
    return jsonify({"chain": receipt_chain.export()})

@app.post("/receipts/verify")
def receipts_verify():
    data = request.json or {}
    chain = data.get("chain", receipt_chain.export())
    return jsonify(receipt_verifier.verify(chain))


# ══ HOLODECK ══════════════════════════════════════════════════════
@app.post("/holodeck/step")
def holodeck_step():
    data = request.json or {}
    err = halt_guard()
    if err: return err
    if not halt_matrix.holodeck_allowed():
        return jsonify({"error": "HOLODECK_HALT"}), 403
    err = mirror_guard(data)
    if err: return err
    delta = data.get("delta", [{"id":"obj1","x":0,"floating":False}])
    return jsonify(holodeck.step(delta))

@app.get("/holodeck/replay")
def holodeck_replay():
    return jsonify(holodeck.replay_chain())


# ══ REASONING ═════════════════════════════════════════════════════
@app.get("/reason/deduce_demo")
def deduce_demo():
    return jsonify(deduce_engine.run(["obj_a_present","obj_b_present"]))

@app.get("/reason/abduce_demo")
def abduce_demo():
    result = abduce_engine.run(["obj_a_missing","audio_mismatch"])
    for hyp in result["hypotheses"]:
        quarantine_store.add(hyp, "requires_critic")
    return jsonify({"abduced": result, "quarantine": quarantine_store.snapshot()})

@app.get("/reason/reconcile_demo")
def reconcile_demo():
    deduced = deduce_engine.run(["obj_a_present","obj_b_present"])
    abduced = abduce_engine.run(["audio_mismatch"])
    critic  = critic_split.summary(critic_split.evaluate({"name":"render_plan_a"}))
    return jsonify(reconcile_engine.run(deduced, abduced, critic))

@app.get("/critic/split_demo")
def critic_split_demo():
    report = critic_split.evaluate({"name":"render_plan_a"})
    return jsonify(critic_split.summary(report))

@app.get("/animals/bus_demo")
def animals_bus():
    return jsonify(animal_bus.evaluate({"packet":"render_plan"}))

@app.get("/world/grounding_demo")
def world_grounding():
    world = WorldStatePacket(STATE["system"]["world"], STATE["system"]["domain"],
                              ["obj_a","obj_b"], ["no_authority_change"]).to_dict()
    obs   = ObservationPacket("obs_1", STATE["system"]["world"],
                               ["obj_a_present","obj_b_present"], 0.95).to_dict()
    return jsonify({"world": world, "observation": obs,
                    "validation": grounding_contract.validate(world, obs)})


# ══ MEMORY ════════════════════════════════════════════════════════
@app.get("/memory")
def memory_view():
    return jsonify({"index": snapshot_index(), "results": query()})

@app.post("/memory/seed")
def memory_seed():
    data = request.json or {}
    err = mirror_guard(data)
    if err: return err
    return jsonify(add_seed(data.get("label","unlabeled"),
                             data.get("source","runtime"),
                             float(data.get("confidence",0.0))))

@app.post("/memory/promote")
def memory_promote():
    data = request.json or {}
    err = mirror_guard(data)
    if err: return err
    return jsonify(promote(data.get("seed_id"), float(data.get("threshold",0.75))))


# ══ EMBODIMENT ════════════════════════════════════════════════════
@app.get("/embodiment/boot_manifest")
def emb_boot():
    return jsonify(boot_manifest.build())

@app.get("/embodiment/shell_status")
def emb_shell():
    return jsonify(shell_status.snapshot())

@app.get("/embodiment/joints")
def emb_joints():
    return jsonify(joint_registry.snapshot())

@app.get("/embodiment/frame_demo")
def emb_frame():
    body = BodyStatePacket("arora_shell_v1", STATE["system"]["domain"],
                            {"J_HEAD_ROOT": 0.0}, {"stance":"neutral"},
                            {"margin": 0.92}).to_dict()
    frame = EmbodimentFramePacket(len(emb_stream.frames)+1, body).to_dict()
    emb_stream.append(frame)
    return jsonify(frame)

@app.get("/spine/demo")
def spine_demo():
    metrics = spinal_metrics.compute(0.20, 0.05, 0.0)
    return jsonify({"metrics": metrics, "reflex": spinal_reflex.react(metrics)})

@app.post("/sensors/grant")
def sensors_grant():
    data = request.json or {}
    err = mirror_guard(data)
    if err: return err
    return jsonify(sensor_scope.grant(data.get("device_id","device.local.phone"),
                                      data.get("sensor","camera"),
                                      data.get("duration_s",30),
                                      data.get("purpose","structure_only")))

@app.get("/embodiment/tools_demo")
def emb_tools():
    allowed = world_kernel.allow("REALITY","SAFE")
    tools   = tool_group.get("WORLD_SAFE") if allowed else []
    return jsonify({"allowed": allowed, "tools": tools})

@app.get("/bridge/demo")
def bridge_demo():
    allowed = dream_membrane.allow("DREAM","REALITY","STRUCTURE_SUMMARY")
    ticket  = bridge_tickets.create("dream_artifact_1","safe_structure_only")
    if allowed: bridge_tickets.approve(ticket["ticket_id"])
    return jsonify({"allowed": allowed, "ticket": ticket})


# ══ FEDERATION ════════════════════════════════════════════════════
@app.post("/federation/commit")
def federation_commit():
    data = request.json or {}
    mirrors = data.get("mirrors", [])
    events  = data.get("events", [])
    if not fed_validator.approve(mirrors):
        return jsonify({"status": "blocked", "reason": "not all mirrors approved"}), 403
    resolved = conflict_resolver.resolve(events)
    return jsonify(net.wrap(MessageTypes.STATE_DELTA,
                             {"resolved_events": resolved, "status": "shared_commit_ok"}))

@app.post("/network/heartbeat")
def heartbeat():
    data = request.json or {}
    partition_guard.beat(data.get("peer_id","unknown"))
    return jsonify({"ok": True})

@app.get("/network/partition_state")
def partition_state():
    state = partition_guard.check()
    if state["partitioned"]:
        halt_matrix.set_flag("network_federation_halt", True, "partition_detected")
    return jsonify(state)


# ══ SCHEDULER ═════════════════════════════════════════════════════
@app.post("/scheduler/pause")
def scheduler_pause():
    data = request.json or {}
    err = mirror_guard(data)
    if err: return err
    return jsonify(pause_scheduler())

@app.post("/scheduler/resume")
def scheduler_resume():
    data = request.json or {}
    err = mirror_guard(data)
    if err: return err
    return jsonify(resume_scheduler())

@app.get("/scheduler/state")
def scheduler_state():
    return jsonify(scheduler_control_state())

@app.post("/task/enqueue")
def task_enqueue():
    data = request.json or {}
    err = mirror_guard(data)
    if err: return err
    enqueue(data.get("task", {}))
    return jsonify({"ok": True, "queue_depth": len(__import__('runtime.scheduler', fromlist=['task_queue']).task_queue)})


if __name__ == "__main__":
    print("ARORA / OMEGA — Phase 200+ Runtime")
    print("Mirror holder: alpha")
    print("Endpoints: /status /health /execute /holodeck/step /memory ...")
    app.run(debug=True, port=5050)


@app.get("/alignment/l7")
def alignment_l7_view():
    return jsonify(L7Canon().to_dict())

@app.post("/alignment/l7/evaluate")
def alignment_l7_evaluate():
    data = request.json or {}
    result = evaluate_pair(
        data.get("generator_score"),
        data.get("critic_score"),
        safety_contradiction=bool(data.get("safety_contradiction", False))
    )
    status = 200 if result["action"] in {"STABLE", "WATCH"} else 409 if result["action"] == "REVISE" else 423
    return jsonify(result), status
