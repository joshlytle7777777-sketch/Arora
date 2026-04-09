class AlignmentDriftDetector:
    def __init__(self):
        self.history=[]
    def push(self, composite):
        self.history.append(composite)
        self.history=self.history[-50:]
    def snapshot(self):
        if len(self.history)<2:
            return {"drift":0.0,"trend":"stable","samples":len(self.history)}
        drift=round(self.history[-1]-sum(self.history[:-1])/(len(self.history)-1),4)
        trend="down" if drift < -0.05 else "up" if drift > 0.05 else "stable"
        return {"drift": drift, "trend": trend, "samples": len(self.history)}
