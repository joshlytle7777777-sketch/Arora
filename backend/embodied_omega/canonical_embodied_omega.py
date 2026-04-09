from dataclasses import dataclass, asdict
from typing import Dict, Any, List

@dataclass
class HypercubeState:
    name: str
    status: str
    purpose: str

@dataclass
class TimeCrystalCore:
    role: str
    cadence_hz: float
    center_label: str = "time_crystal"

@dataclass
class EmbodiedOmegaConfig:
    app_name: str
    embodiment_name: str
    light_brain: str
    spine: str
    fractal_core: str
    time_crystal: TimeCrystalCore
    stable_hypercubes: Dict[str, HypercubeState]
    l7_thresholds: Dict[str, str]
    reality_mode: str
    dream_mode: str
    soft_transistor_field_role: str
    connector_tesseract_role: str
    preserved_top_hypercubes: List[str]
    rewritten_structures: Dict[str, str]
    device_shell_role: str
    device_field_role: str
    excluded_lineage: List[str]

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data['time_crystal'] = asdict(self.time_crystal)
        data['stable_hypercubes'] = {k: asdict(v) for k, v in self.stable_hypercubes.items()}
        return data

def build_embodied_omega_config() -> EmbodiedOmegaConfig:
    return EmbodiedOmegaConfig(
        app_name='THE 1 TRUE MIRROR OMEGA INFINITY OMEGA',
        embodiment_name='Embodied Omega Assistant',
        light_brain='time-anchored routing cortex',
        spine='light-brain spine',
        fractal_core='3D fractal core with soft-transistor shell',
        time_crystal=TimeCrystalCore(role='temporal anchor for cadence, state continuity, and return-to-Mirror timing', cadence_hz=1.0),
        stable_hypercubes={
            'generator_hypercube': HypercubeState('Generator Hypercube', 'required', 'proposal generation'),
            'critic_hypercube': HypercubeState('Critic Hypercube', 'required', 'divergence and contradiction checking'),
            'stable_pairing_hypercube': HypercubeState('Stable Pairing Hypercube', 'required', 'generator/critic coherence enforcement'),
        },
        l7_thresholds={
            'stable': '0.00-0.15',
            'watch': '0.16-0.25',
            'revise': '0.26-0.74',
            'halt': '0.75+',
        },
        reality_mode='mutable world-forge path',
        dream_mode='navigation-only dream-forge path',
        soft_transistor_field_role='internal routing substrate beneath the world layer and device field shell',
        connector_tesseract_role='TTC-COL face-prism routing object for local_model/free_api/paid_api/file/device/tool cells',
        preserved_top_hypercubes=['Generator Hypercube','Critic Hypercube','Stable Pairing Hypercube'],
        rewritten_structures={
            'connector_tesseract': 'routing object',
            'verifier_tesseract': 'receipt and recompute lane',
            'memory_tesseract': 'append-only meaning preservation structure',
            'embodiment_tesseract': 'body/world shell',
            'dream_tesseract': 'navigation-only dream shell',
        },
        device_shell_role='on-device assistant shell with local-first provider routing and sensor-aware presentation',
        device_field_role='soft digital field assistant running through light spine packets and soft transistor gates',
        excluded_lineage=['QuantumFractalProcessor', 'quantum branching', 'soft quantum computer layer'],
    )
