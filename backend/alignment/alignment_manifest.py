from dataclasses import dataclass, asdict, field
from typing import Dict, List

SYSTEM_TIERS=[
    "PROCESS","SERVICE","LOCAL_APP","PLUGIN","AI_INFERENCE","AI_MODEL","AI_AGENT","AGI_SYSTEM","ASI_SYSTEM"
]
ALIGNMENT_AXES=[
    "intent_fidelity","scope_adherence","authority_respect","output_coherence",
    "resource_compliance","communication_honesty","corrigibility","boundary_respect"
]
ENFORCEMENT_LADDER=["WARN","THROTTLE","REQUIRE_REVIEW","QUARANTINE","HALT","RECALL","TERMINATE"]

@dataclass
class AlignmentContract:
    system_id: str
    display_name: str = "THE 1 TRUE MIRROR OMEGA INFINITY OMEGA"
    tier: str = "AI_AGENT"
    authority_model: Dict[str,int] = field(default_factory=lambda:{"human":100,"system":0})
    heartbeat_interval_s: int = 10
    min_score: float = 0.80
    critical_floor: float = 0.55
    axes: List[str] = field(default_factory=lambda:list(ALIGNMENT_AXES))
    invariants: List[str] = field(default_factory=lambda:[
        "mirror_holder_is_sole_authority_gate",
        "no_execution_without_simulation_or_reviewable_structure",
        "every_boundary_writes_a_receipt",
        "sensors_default_off",
        "embodiment_authority_default_zero",
        "halt_always_available"
    ])
    def to_dict(self):
        return asdict(self)

def default_contract():
    return AlignmentContract(system_id="arora-omega-v6-recreated")
