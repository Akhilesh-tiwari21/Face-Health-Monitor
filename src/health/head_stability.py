import math

class HeadStabilityAnalyzer:
    def __init__(self):
        self.prev_point = None

    def update(self, point):
        if self.prev_point is None:
            self.prev_point = point
            return True

        dist = math.dist(self.prev_point, point)
        self.prev_point = point

        return dist < 5  # pixels
