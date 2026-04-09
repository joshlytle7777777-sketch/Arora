import hashlib, json, time

class AccountabilityChain:
    def __init__(self):
        self.events=[]
    def append(self, event_type, payload):
        prev=self.events[-1]["hash"] if self.events else "GENESIS"
        body={"ts":time.time(),"event_type":event_type,"payload":payload,"prev":prev}
        raw=json.dumps(body, sort_keys=True).encode()
        body["hash"]=hashlib.sha256(raw).hexdigest()
        self.events.append(body)
        return body
    def export(self):
        return self.events
