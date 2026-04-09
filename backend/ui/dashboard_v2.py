# dashboard_v2.py — Phase 34
# Consolidated operator snapshot. One endpoint, whole system view.

class DashboardV2:
    def build(self, state):
        return {
            "mirror_holder": state.get("mirror", {}).get("holder"),
            "halt":          state.get("system", {}).get("halt"),
            "world":         state.get("system", {}).get("world"),
            "domain":        state.get("system", {}).get("domain"),
            "actions":       len(state.get("action_history", [])),
            "themes":        state.get("themes", []),
            "windows":       len(state.get("windows", []))
        }
