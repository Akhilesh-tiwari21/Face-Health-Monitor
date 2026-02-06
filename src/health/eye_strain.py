class EyeStrainDetector:
    def __init__(self, ear_limit=0.25):
        self.ear_limit = ear_limit
        self.strain_time = 0.0

    def update(self, avg_ear, elapsed_time):
        # --- Option 2: time-based accumulation ----
        if avg_ear < self.ear_limit:
            self.strain_time += elapsed_time
        return round(self.strain_time, 2)
