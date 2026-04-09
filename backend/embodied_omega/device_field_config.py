from dataclasses import dataclass, asdict, field
from typing import Dict, Any, List

@dataclass
class DeviceFieldConfig:
    field_name: str = "Omega Device Field"
    assistant_role: str = "on-device soft digital field assistant"
    base_path: str = "~/omega_x"
    world_forge_path: str = "~/omega_x/world_forge"
    dream_forge_path: str = "~/omega_x/dream_forge"
    vault_path: str = "~/omega_x/vault"
    cache_path: str = "~/omega_x/cache"
    models_path: str = "~/omega_x/models"
    llm_policy: str = "local-first"
    providers: List[str] = field(default_factory=lambda: [
        "ollama", "openai", "groq", "anthropic", "huggingface", "replicate", "together", "vertexai"
    ])
    free_llms: List[Dict[str, Any]] = field(default_factory=lambda: [
        {"name": "llama3.2:3b", "provider": "ollama", "free": True},
        {"name": "qwen2.5:7b", "provider": "ollama", "free": True},
        {"name": "gemma2:2b", "provider": "ollama", "free": True},
        {"name": "mistral:7b", "provider": "ollama", "free": True},
        {"name": "phi3:mini", "provider": "ollama", "free": True},
    ])
    connectivity: Dict[str, bool] = field(default_factory=lambda: {
        "mesh_available": True,
        "p2p_available": True,
        "bluetooth_available": True,
        "zeroconf_available": True,
    })
    sensor_shell: Dict[str, bool] = field(default_factory=lambda: {
        "camera": True,
        "microphone": True,
        "location": True,
        "accelerometer": True,
        "gyroscope": True,
        "magnetometer": True,
    })
    soft_transistor_layer: Dict[str, str] = field(default_factory=lambda: {
        "purpose": "meaning-flow gating without execution",
        "logging": "always logged",
        "reversibility": "always reversible",
        "self_activation": "forbidden",
    })
    evaluator_tesseracts: List[Dict[str, str]] = field(default_factory=lambda: [
        {"id": "T0", "role": "intake foreign matter"},
        {"id": "T1", "role": "translation and signal extraction"},
        {"id": "T2", "role": "risk and permission boundary"},
        {"id": "T3", "role": "coherence, repetition, entropy"},
        {"id": "T4", "role": "canon alignment"},
        {"id": "T5", "role": "brain unified meaning display"},
    ])
    top_hypercubes: List[str] = field(default_factory=lambda: [
        "Generator Hypercube",
        "Critic Hypercube",
        "Stable Pairing Hypercube",
    ])
    excluded_lineage: List[str] = field(default_factory=lambda: [
        "QuantumFractalProcessor",
        "quantum branching",
        "soft quantum computer layer",
    ])

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

def build_device_field_config() -> DeviceFieldConfig:
    return DeviceFieldConfig()
