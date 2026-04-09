
# Real Connector Build Notes

This build upgrades the previous main-hypercube registry in three ways:

1. Real official links only for the verified connector set.
2. Auth rules per connector using environment variables instead of placeholder secrets.
3. Endpoint verification metadata so each verified connector has a known request shape.

## Verified connector set

- ollama_local
- openrouter_free
- huggingface_inference
- groq
- data_gov_ckan
- census
- nasa_open
- usgs_water
- crossref
- openalex
- pubmed_eutils
- wikidata_sparql
- openmeteo_forecast
- nws_weather
- github_rest
- replicate

## Important boundary

The registry still contains many candidate providers and model families from the image-derived expansion.
Those stay as `candidate_manual_verify` until their endpoints, auth rules, and live request shapes are checked.
No dummy links are included for those candidates.
