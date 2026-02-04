class FatigueDetector:
    def __init__(self, blink_threshold=20):
        self.blink_threshold = blink_threshold

    def update(self, avg_ear):
        if avg_ear < 0.21:
            return "High"
        return "Normal"
