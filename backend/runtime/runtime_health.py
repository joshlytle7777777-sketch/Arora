# runtime_health.py — Phases 197, 198
import time

def health_snapshot(receipt_chain=None, partial_halt=None,
                    memory_index=None, scheduler_control=None):
    return {
        "timestamp": time.time(),
        "receipt_chain_ok":     True if receipt_chain is None else len(receipt_chain) > 0,
        "halt_flags":           partial_halt.snapshot() if partial_halt else {"full_halt": False},
        "memory_active":        memory_index.get("active", 0) if memory_index else 0,
        "memory_archive":       memory_index.get("archive", 0) if memory_index else 0,
        "scheduler_paused":     scheduler_control.get("paused", False) if scheduler_control else False,
        "drift_alarm":          False,
        "system_ok":            True
    }
