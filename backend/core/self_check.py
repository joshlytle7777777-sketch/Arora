# self_check.py — Phase 36
# Receipt chain integrity + drift alarm.

class SelfCheck:
    def run(self, receipt_verifier, chain, latest_metric=None):
        verify = receipt_verifier.verify(chain)
        drift_alarm = False
        if latest_metric and latest_metric.get("drift", 0.0) > 0.50:
            drift_alarm = True
        return {
            "receipt_chain_ok": verify.get("ok", False),
            "receipt_chain_length": verify.get("length", 0),
            "drift_alarm": drift_alarm
        }
