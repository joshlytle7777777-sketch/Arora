
# Omega Connector Fabric

This pack adds a broad connector registry for **free/open/local LLMs**, **public APIs**, **research metadata**, **government data**, **weather/geo feeds**, and **developer catalogs**.

## What it does
- Central registry of connector classes and base URLs
- Adapter stubs showing request shapes
- Flask routes to inspect the registry and request templates
- Keeps the **top 3 hypercubes** unchanged
- Intended to sit under Omega's existing LLM hub / monolith bridge

## What it does not honestly claim
- It does **not** connect to every provider on Earth.
- It does **not** bypass rate limits, keys, or terms of service.
- It does **not** guarantee that all listed sources remain free forever.
- It does **not** ingest restricted or covert data channels.

## Current source buckets
- Local/open LLM runtime: Ollama, llama.cpp-compatible servers
- Free/open gateways: OpenRouter free router, Hugging Face Inference, Groq
- Government data: Data.gov CKAN, Census, NASA, USGS Water
- Science/research: Crossref, OpenAlex, NCBI, Wikidata
- Code/dev: GitHub, Hugging Face Hub
- Weather/geo: weather.gov, Open-Meteo, USGS earthquakes

## Integration points
- `/api/connectors/summary`
- `/api/connectors/registry`
- `/api/connectors/all`
- `/api/connectors/shape/<connector_id>`

## Notes on free/public status
Some public services still require a free API key (for example Census, NASA, OpenAlex, Hugging Face). Others are public with optional identification or rate-limit improvements (Crossref, NCBI, GitHub public data).
