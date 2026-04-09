from time import time

class AlignmentRegistry:
    def __init__(self):
        self.systems={}
    def register(self, contract):
        item={"contract": contract.to_dict(), "registered_at": time(), "last_heartbeat": None, "status": "registered"}
        self.systems[contract.system_id]=item
        return item
    def heartbeat(self, system_id, payload=None):
        if system_id not in self.systems:
            return {"error": "system_not_registered"}
        self.systems[system_id]["last_heartbeat"]=time()
        self.systems[system_id]["last_probe_payload"]=payload or {}
        return self.systems[system_id]
    def get(self, system_id):
        return self.systems.get(system_id)
    def snapshot(self):
        return self.systems
