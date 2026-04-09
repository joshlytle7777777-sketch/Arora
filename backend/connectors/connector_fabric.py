
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import json
from typing import Any, Dict, List

_REG_PATH = Path(__file__).with_name("connector_registry.json")

@dataclass
class ConnectorFabric:
    data: Dict[str, Any]

    @classmethod
    def load(cls) -> "ConnectorFabric":
        return cls(json.loads(_REG_PATH.read_text()))

    def all_connectors(self) -> List[Dict[str, Any]]:
        if "items" in self.data:
            return list(self.data.get("items", []))
        out: List[Dict[str, Any]] = []
        for category, items in self.data.get("categories", {}).items():
            for item in items:
                row = dict(item)
                row["category"] = category
                out.append(row)
        return out

    def categories(self) -> List[str]:
        items = self.all_connectors()
        return sorted({c.get("class", c.get("category", "unknown")) for c in items})

    def by_class(self, class_name: str) -> List[Dict[str, Any]]:
        return [c for c in self.all_connectors() if c.get("class") == class_name or c.get("category") == class_name]

    def summary(self) -> Dict[str, Any]:
        items = self.all_connectors()
        counts: Dict[str, int] = {}
        for item in items:
            key = item.get("class", item.get("category", "unknown"))
            counts[key] = counts.get(key, 0) + 1
        return {
            "fabric_name": self.data.get("fabric_name", "Omega Connector Fabric"),
            "version": self.data.get("version"),
            "connector_count": len(items),
            "category_count": len(counts),
            "categories": counts,
            "main_hypercube_only": self.data.get("summary", {}).get("main_hypercube_only", False),
            "other_hypercubes_untouched": self.data.get("summary", {}).get("other_hypercubes_untouched", False),
        }

def build_connector_fabric_summary() -> Dict[str, Any]:
    return ConnectorFabric.load().summary()
