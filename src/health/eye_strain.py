import time

class EyeStrainDetector:
    def __init__(self):
        self.EAR_THRESHOLD = 0.22
        self.STRain_TIME_LIMIT = 2.5   # seconds
        self.low_ear_start_time = None

    def update(self, ear):
        current_time = time.time()

        if ear < self.EAR_THRESHOLD:
            if self.low_ear_start_time is None:
                self.low_ear_start_time = current_time
            elif (current_time - self.low_ear_start_time) >= self.STRain_TIME_LIMIT:
                return True   # Eye strain detected
        else:
            self.low_ear_start_time = None

        return False
