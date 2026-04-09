# health.py — Phases 197, 198
# Full runtime health panel. No backend-only health state.

def health_snapshot(receipt_chain=None, receipt_verifier=None,
                    halt_matrix=None, memory_index=None,
                    scheduler_control=None, drift_score=0.0):
    chain_ok = True
    chain_len = 0
    if receipt_chain and receipt_verifier:
        result = receipt_verifier.verify(receipt_chain.export())
        chain_ok = result.get("ok", False)
        chain_len = result.get("length", 0)

    halt_flags = {}
    if halt_matrix:
        halt_flags = halt_matrix.snapshot().get("flags", {})

    mem_index = {}
    if memory_index:
        mem_index = memory_index()

    return {
        "receipt_chain_ok":     chain_ok,
        "receipt_chain_length": chain_len,
        "drift_alarm":          drift_score > 0.50,
        "drift_score":          drift_score,
        "halt_flags":           halt_flags,
        "memory_index":         mem_index,
        "scheduler":            scheduler_control or {},
    }
