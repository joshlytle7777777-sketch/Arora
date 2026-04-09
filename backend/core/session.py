# session.py — Phase 1
class SessionManager:
    def __init__(self):
        self.sessions = {}

    def create(self, user):
        self.sessions[user] = {"active": True}

    def snapshot(self):
        return dict(self.sessions)
