from dataclasses import dataclass, asdict
from typing import Dict, List, Any

TOP_THREE_HYPERCUBES = [
    'Generator Hypercube',
    'Critic Hypercube',
    'Stable Pairing Hypercube',
]

CANONICAL_ROUTING_STRUCTURES = {
    'connector_tesseract': 'TTC-COL face-prism routing object with H×W×K bounded cells',
    'verifier_tesseract': 'mirrored recompute and receipt validation lane',
    'memory_tesseract': 'append-only meaning preservation structure',
    'embodiment_tesseract': 'body/world sensor routing shell',
    'dream_tesseract': 'navigation-only dream routing shell',
}

@dataclass
class FacePrismConfig:
    height: int = 6
    width: int = 6
    depth: int = 4
    outer_transistor_layers: int = 2
    activation_mode: str = 'subcube_only'
    lane_a: str = 'generator_proposal'
    lane_b: str = 'critic_verifier'
    center_column: str = 'phase_lock -> black_hole_compress -> coherence_check -> halt_matrix_check'

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def build_connector_tesseract_config() -> Dict[str, Any]:
    prism = FacePrismConfig()
    return {
        'top_three_hypercubes_preserved': TOP_THREE_HYPERCUBES,
        'all_other_hypercubes_rewritten_as': CANONICAL_ROUTING_STRUCTURES,
        'face_prism': prism.to_dict(),
        'connector_cell_types': [
            'local_model', 'free_api', 'paid_api', 'file', 'device', 'tool'
        ],
        'rules': {
            'local_first_only': True,
            'receipts_append_only': True,
            'canonical_state_single_writer': True,
            'full_lattice_activation_forbidden': True,
            'transformer_interior_never_bypasses_outer_transistor_layers': True,
        },
    }
