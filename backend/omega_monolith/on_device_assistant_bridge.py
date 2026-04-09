from typing import Dict, Any
from embodied_omega.device_field_config import build_device_field_config

def build_on_device_assistant_bridge() -> Dict[str, Any]:
    cfg = build_device_field_config()
    return {
        "bridge_name": "omega_x_device_shell_bridge",
        "assistant_role": cfg.assistant_role,
        "local_paths": {
            "base": cfg.base_path,
            "models": cfg.models_path,
            "world_forge": cfg.world_forge_path,
            "dream_forge": cfg.dream_forge_path,
            "vault": cfg.vault_path,
        },
        "provider_policy": {
            "mode": cfg.llm_policy,
            "providers": cfg.providers,
            "free_llms": cfg.free_llms,
        },
        "device_shell": {
            "sensor_shell": cfg.sensor_shell,
            "connectivity": cfg.connectivity,
        },
        "field_binding": {
            "soft_transistor_layer": cfg.soft_transistor_layer,
            "top_hypercubes": cfg.top_hypercubes,
            "excluded_lineage": cfg.excluded_lineage,
        },
    }
