class FatigueDetector:
    def __init__(self):
        self.low_ear_duration = 0
        self.EAR_THRESHOLD = 0.20
        self.FRAME_LIMIT = 120  # ~4 sec

    def update(self, ear):
        if ear < self.EAR_THRESHOLD:
            self.low_ear_duration += 1
        else:
            self.low_ear_duration = 0

        return self.low_ear_duration > self.FRAME_LIMIT
