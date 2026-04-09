
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import json
from typing import Any, Dict, List

_REG_PATH = Path(__file__).resolve().parents[1] / "connectors" / "connector_registry.json"

@dataclass
class MainHypercubeConnectorMesh:
    registry: Dict[str, Any]

    @classmethod
    def load(cls) -> "MainHypercubeConnectorMesh":
        return cls(json.loads(_REG_PATH.read_text()))

    def items(self) -> List[Dict[str, Any]]:
        return list(self.registry.get("items", []))

    def summary(self) -> Dict[str, Any]:
        items = self.items()
        return {
            "main_hypercube": "generator_hypercube",
            "connector_count": len(items),
            "other_hypercubes_untouched": self.registry.get("summary", {}).get("other_hypercubes_untouched", True),
            "axes": {
                "x": "connector family / class",
                "y": "access lane shard",
                "z": "time/update shard",
            },
            "soft_transistor_points": sorted({i["main_hypercube_attachment"]["soft_transistor_point"] for i in items})[:24],
        }

    def by_axis(self, axis: str, value: int) -> List[Dict[str, Any]]:
        key = f"axis_{axis.lower()}"
        return [i for i in self.items() if i.get("main_hypercube_attachment", {}).get(key) == value]

    def by_point(self, point: str) -> List[Dict[str, Any]]:
        return [i for i in self.items() if i.get("main_hypercube_attachment", {}).get("soft_transistor_point") == point]

def build_main_hypercube_mesh_summary() -> Dict[str, Any]:
    return MainHypercubeConnectorMesh.load().summary()
