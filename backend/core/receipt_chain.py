# receipt_chain.py — Phase 23
# Tamper-evident hash-chained receipt ledger.

import hashlib, json

class ReceiptChain:
    def __init__(self):
        self.chain = []

    def append(self, payload):
        prev_hash = self.chain[-1]["hash"] if self.chain else "GENESIS"
        entry = {"prev_hash": prev_hash, "payload": payload}
        entry["hash"] = hashlib.sha256(
            json.dumps(entry, sort_keys=True).encode()
        ).hexdigest()
        self.chain.append(entry)
        return entry

    def export(self):
        return list(self.chain)


class ReceiptVerifier:
    def verify(self, chain):
        prev = "GENESIS"
        for entry in chain:
            expected = {"prev_hash": prev, "payload": entry["payload"]}
            expected_hash = hashlib.sha256(
                json.dumps(expected, sort_keys=True).encode()
            ).hexdigest()
            if expected_hash != entry["hash"]:
                return {"ok": False, "bad_hash": entry["hash"]}
            prev = entry["hash"]
        return {"ok": True, "length": len(chain)}
