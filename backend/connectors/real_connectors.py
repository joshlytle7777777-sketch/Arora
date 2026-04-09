
from __future__ import annotations
from typing import Dict, Any
import os


def build_request(connector_id: str, prompt: str | None = None, params: Dict[str, Any] | None = None) -> Dict[str, Any]:
    params = params or {}
    if connector_id == "ollama_local":
        return {"method": "POST", "url": "http://localhost:11434/api/generate", "json": {"model": params.get("model", "gemma3"), "prompt": prompt or ""}}
    if connector_id == "openrouter_free":
        return {"method": "POST", "url": "https://openrouter.ai/api/v1/chat/completions", "headers": {"Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY','')}"}, "json": {"model": params.get("model", "openrouter/free"), "messages": [{"role": "user", "content": prompt or ""}]}}
    if connector_id == "huggingface_inference":
        return {"method": "POST", "url": "https://router.huggingface.co/v1/chat/completions", "headers": {"Authorization": f"Bearer {os.getenv('HF_TOKEN','')}"}, "json": {"model": params.get("model", "openai/gpt-oss-20b"), "messages": [{"role": "user", "content": prompt or ""}]}}
    if connector_id == "groq":
        return {"method": "POST", "url": "https://api.groq.com/openai/v1/chat/completions", "headers": {"Authorization": f"Bearer {os.getenv('GROQ_API_KEY','')}"}, "json": {"model": params.get("model", "openai/gpt-oss-20b"), "messages": [{"role": "user", "content": prompt or ""}]}}
    if connector_id == "data_gov_ckan":
        return {"method": "GET", "url": "https://catalog.data.gov/api/3/action/package_search", "params": {"q": params.get("q", "water")}}
    if connector_id == "census":
        return {"method": "GET", "url": "https://api.census.gov/data/2023/acs/acs1", "params": {"get": params.get("get", "NAME,B01001_001E"), "for": params.get("for", "us:1"), "key": os.getenv("CENSUS_API_KEY", "")}}
    if connector_id == "nasa_open":
        return {"method": "GET", "url": "https://api.nasa.gov/planetary/apod", "params": {"api_key": os.getenv("NASA_API_KEY", "DEMO_KEY")}}
    if connector_id == "usgs_water":
        return {"method": "GET", "url": "https://api.waterdata.usgs.gov/ogcapi/v0/collections", "headers": ({"X-API-Key": os.getenv("USGS_WATER_API_KEY", "")} if os.getenv("USGS_WATER_API_KEY") else {})}
    if connector_id == "crossref":
        return {"method": "GET", "url": "https://api.crossref.org/works", "params": {"query": params.get("q", "alignment"), "rows": params.get("rows", 5)}}
    if connector_id == "openalex":
        req = {"method": "GET", "url": "https://api.openalex.org/works", "params": {"search": params.get("q", "alignment"), "per-page": params.get("per_page", 5)}}
        if os.getenv("OPENALEX_API_KEY"):
            req["headers"] = {"api-key": os.getenv("OPENALEX_API_KEY", "")}
        return req
    if connector_id == "pubmed_eutils":
        return {"method": "GET", "url": "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", "params": {"db": "pubmed", "term": params.get("q", "alignment"), "retmode": "json"}}
    if connector_id == "wikidata_sparql":
        return {"method": "GET", "url": "https://query.wikidata.org/sparql", "params": {"format": "json", "query": params.get("query", "SELECT * WHERE { wd:Q42 ?p ?o } LIMIT 5")}}
    if connector_id == "openmeteo_forecast":
        return {"method": "GET", "url": "https://api.open-meteo.com/v1/forecast", "params": {"latitude": params.get("lat", 41.88), "longitude": params.get("lon", -87.63), "hourly": params.get("hourly", "temperature_2m")}}
    if connector_id == "nws_weather":
        return {"method": "GET", "url": f"https://api.weather.gov/points/{params.get('lat','39.7456')},{params.get('lon','-97.0892')}", "headers": {"User-Agent": params.get("user_agent", "omega/1.0 (contact: local)")}}
    if connector_id == "github_rest":
        headers = {"Accept": "application/vnd.github+json"}
        token = os.getenv("GITHUB_TOKEN")
        if token:
            headers["Authorization"] = f"Bearer {token}"
        return {"method": "GET", "url": "https://api.github.com/search/repositories", "headers": headers, "params": {"q": params.get("q", "omega assistant"), "per_page": params.get("per_page", 5)}}
    if connector_id == "replicate":
        return {"method": "GET", "url": "https://api.replicate.com/v1/models", "headers": {"Authorization": f"Bearer {os.getenv('REPLICATE_API_TOKEN','')}"}}
    raise KeyError(f"No real connector for {connector_id}")
