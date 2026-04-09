# Expanded Main Hypercube Image Lock

This pack expands the main hypercube connector mesh with model/provider candidates visible in the user-provided image.

## What changed
- Preserved the original three top hypercubes policy.
- Attached new candidates to the **main hypercube only**.
- Kept the other two top hypercubes untouched.
- Added **213** image-derived model candidates.
- Total registry size is now **338** entries.

## Safety boundary
This pack does **not** create hidden or unauthorized access.
It expands the registry and attachment map only.
Every live connector still requires a real adapter, valid auth where needed, and explicit user approval.

## Image-derived provider families included
- google
- ibm
- apple
- openai
- minimax
- nvidia
- xai
- hugging-face
- moondream
- naver
- stepfun
- tencent
- yandex
- ai21-labs
- anthropic
- moonshot-ai
- zhipu-ai
- meta-ai
- alibaba
- bytedance
- mistral-ai
- cohere
- allen-ai
- nous-research
- deepseek
- microsoft
- amazon
- reka-ai

## Attachment rule
Each added item is attached to one exposed soft-transistor point on the main hypercube across X/Y/Z.
The assignment is explicit in `backend/connectors/connector_registry.json`.
