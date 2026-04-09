# mirror.py — Phase 1
# Mirror Authority — sole authority gate. One holder at a time.

class MirrorAuthority:
    def __init__(self):
        self.current = None

    def claim(self, user):
        if self.current is None:
            self.current = user
            return True
        return False

    def release(self, user):
        if self.current == user:
            self.current = None

    def is_active(self, user):
        return self.current == user

    def snapshot(self):
        return {"holder": self.current, "active": self.current is not None}
