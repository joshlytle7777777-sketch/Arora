
from __future__ import annotations
from typing import Dict, Any
from .real_connectors import build_request


def request_shape(connector_id: str, prompt: str | None = None, params: Dict[str, Any] | None = None) -> Dict[str, Any]:
    params = params or {}
    try:
        return build_request(connector_id, prompt=prompt, params=params)
    except KeyError:
        return {"connector_id": connector_id, "status": "candidate_manual_verify", "note": "No live adapter yet. This entry stays in the registry but is not wired to a request shape until its endpoint and auth are verified."}
