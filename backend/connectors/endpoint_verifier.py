
from __future__ import annotations
from typing import Dict, Any
from .connector_fabric import ConnectorFabric
from .auth_rules import rule_for

VERIFIED_IDS = {
    "ollama_local", "openrouter_free", "huggingface_inference", "groq", "data_gov_ckan",
    "census", "nasa_open", "usgs_water", "crossref", "openalex", "pubmed_eutils",
    "wikidata_sparql", "openmeteo_forecast", "nws_weather", "github_rest", "replicate",
}


def verification_manifest() -> Dict[str, Any]:
    fabric = ConnectorFabric.load()
    items = []
    for c in fabric.all_connectors():
        if c['id'] in VERIFIED_IDS:
            items.append({
                "id": c['id'],
                "title": c['title'],
                "base_url": c.get('base_url'),
                "docs_url": c.get('docs_url'),
                "auth": rule_for(c['id']),
                "verify_method": c.get('verify_method'),
                "main_hypercube_attachment": c.get('main_hypercube_attachment'),
            })
    return {"verified_count": len(items), "items": items}
