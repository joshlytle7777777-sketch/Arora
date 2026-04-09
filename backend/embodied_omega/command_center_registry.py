from typing import Dict, Any


def build_command_center_registry() -> Dict[str, Any]:
    return {
        "center": {
            "is_mirror": False,
            "visibility": "always_visible",
            "gates": ["consent", "visibility", "scope", "retention"],
            "routing_path": [
                "input", "consent", "visibility", "scope", "retention",
                "fish", "black_hole", "heart_string", "logic"
            ]
        },
        "soft_components": {
            "fracker": {
                "side": "right",
                "role": "structural_decomposer",
                "default_state": "dormant",
                "can_write_memory": False,
                "can_bypass_black_hole": False,
                "can_bypass_fish": False,
            },
            "bugs_bunny": {
                "side": "left",
                "role": "paradox_release_valve",
                "default_state": "quiet_observer",
                "non_executable_only": True,
                "can_change_system_state": False,
            }
        }
    }
