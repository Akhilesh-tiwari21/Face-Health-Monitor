class AttentionAnalyzer:
    def __init__(self):
        pass
    def update(self, landmarks, head_stable):
        #  --- Simple: if head is stable → attention good ----
        return "High" if head_stable else "Low"
