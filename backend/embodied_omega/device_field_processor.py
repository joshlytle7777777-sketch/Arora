from dataclasses import dataclass, asdict
from typing import Dict, Any, List
from alignment.l7_dueling_lock import evaluate_pair
from .device_field_config import build_device_field_config

@dataclass
class DeviceFieldStatus:
    field_state: str
    routing_path: List[str]
    gate_state: str
    tesseract_state: str
    hypercube_state: str
    notes: List[str]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

def process_device_field(generator_divergence: float = 0.0, critic_divergence: float = 0.0, safety_contradiction: bool = False) -> Dict[str, Any]:
    cfg = build_device_field_config()
    l7 = evaluate_pair(generator_divergence, critic_divergence, safety_contradiction)
    status = DeviceFieldStatus(
        field_state="active" if l7["decision"] != "HALT" else "glass_only",
        routing_path=[
            "device shell intake",
            "light spine packet",
            "soft transistor gate",
            "tesseract evaluator stack",
            "generator/critic/stable pairing hypercubes",
            "world_forge or dream_forge target",
        ],
        gate_state="open" if l7["decision"] in {"STABLE", "WATCH"} else "constrained",
        tesseract_state="evaluation-only",
        hypercube_state="top-3 preserved",
        notes=[
            "non-quantum merge path active",
            "soft transistor gates do not compute",
            "tesseracts do not issue commands",
        ],
    )
    return {
        "config": cfg.to_dict(),
        "l7": l7,
        "status": status.to_dict(),
    }
