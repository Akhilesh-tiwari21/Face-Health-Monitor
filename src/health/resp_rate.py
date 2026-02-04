import numpy as np

class RespirationAnalyzer:
    def __init__(self):
        self.y_positions = []

    def update(self, nose_y):
        self.y_positions.append(nose_y)

        if len(self.y_positions) > 120:
            self.y_positions.pop(0)

        if len(self.y_positions) < 60:
            return "--"

        motion = np.diff(self.y_positions)
        zero_crossings = np.where(np.diff(np.sign(motion)))[0]
        breaths = len(zero_crossings) // 2

        return breaths * 2  # breaths/min approx
