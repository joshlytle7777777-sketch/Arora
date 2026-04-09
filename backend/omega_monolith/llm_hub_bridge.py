from typing import Dict, Any


def build_llm_hub_bridge() -> Dict[str, Any]:
    return {
        'policy': 'local_first',
        'connector_order': ['local_model', 'free_api', 'paid_api'],
        'quarantine_outputs': True,
        'receipt_required': True,
        'canonical_state_write': 'Tick Authority / Mirror-gated only',
    }
