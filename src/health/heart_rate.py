import numpy as np
class HeartRateAnalyzer:
    def __init__(self):
        self.prev_mean = 0

    def update(self, green_channel):
        # ----- Simple rPPG demo: mean pixel intensity ------
        mean_val = np.mean(green_channel)
        bpm = int((mean_val / 255) * 60 + 60)  # dummy formula
        return bpm
