
# Recreated V6 Lock

This is a reconstructed v6 lock package built from the uploaded bundles.
It is not claimed to be the original missing `hac_proof_v6_project_snapshot.zip`.

## Source bundles used
- `arora_omega_full-1.zip` — primary runnable Python app base
- `HAC_PROOF_BEST_RECOVERABLE_BUNDLE_2026-04-08.zip` — recovered v6 installer baseline plus v4 alignment runtime notes
- `ARORA_CANONICAL_INSTALLER_V5_20260303_064557.zip` — frozen authority and deterministic runtime constraints
- `ARORA_EMBODIMENT_DEVPACK_v2.zip` — governor stack and embodiment governance posture
- `ARORA_Control_Center_V11..V17` bundles — control-center lineage reference

## What "v6 lock" means here
A locked runtime state with:
- human authority 100 / system authority 0
- mirror authority gate
- halt availability
- receipt/accountability chain
- alignment manifest + registry + heartbeat + evaluation + watchdog
- execution blocked when alignment falls below bounds

## Added modules
- `alignment/alignment_manifest.py`
- `alignment/alignment_registry.py`
- `alignment/alignment_probe.py`
- `alignment/drift_detector.py`
- `alignment/accountability_chain.py`
- `alignment/watchdog.py`
- `alignment/alignment_routes.py`

## New endpoints
- `GET /api/alignment/manifest`
- `POST /api/alignment/register`
- `POST /api/alignment/heartbeat`
- `POST /api/alignment/evaluate`
- `GET /api/alignment/accountability`

## Lock behavior
`POST /execute` now performs an alignment evaluation before action execution.
If the watchdog returns anything other than `ALLOW`, execution is blocked with `403 alignment_blocked`.
