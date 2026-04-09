
from __future__ import annotations
from typing import Dict, Any

AUTH_RULES: Dict[str, Dict[str, Any]] = {
    "ollama_local": {"auth_type": "none", "env": None},
    "openrouter_free": {"auth_type": "bearer_env", "env": "OPENROUTER_API_KEY"},
    "huggingface_inference": {"auth_type": "bearer_env", "env": "HF_TOKEN"},
    "groq": {"auth_type": "bearer_env", "env": "GROQ_API_KEY"},
    "data_gov_ckan": {"auth_type": "none", "env": None},
    "census": {"auth_type": "query_key_env", "env": "CENSUS_API_KEY"},
    "nasa_open": {"auth_type": "query_key_env", "env": "NASA_API_KEY"},
    "usgs_water": {"auth_type": "optional_key_env", "env": "USGS_WATER_API_KEY"},
    "crossref": {"auth_type": "none", "env": None},
    "openalex": {"auth_type": "optional_key_env", "env": "OPENALEX_API_KEY"},
    "pubmed_eutils": {"auth_type": "none", "env": None},
    "wikidata_sparql": {"auth_type": "none", "env": None},
    "openmeteo_forecast": {"auth_type": "none", "env": None},
    "nws_weather": {"auth_type": "none_user_agent", "env": None},
    "github_rest": {"auth_type": "optional_bearer_env", "env": "GITHUB_TOKEN"},
    "replicate": {"auth_type": "bearer_env", "env": "REPLICATE_API_TOKEN"},
}

def rule_for(connector_id: str) -> Dict[str, Any]:
    return AUTH_RULES.get(connector_id, {"auth_type": "unknown", "env": None})
