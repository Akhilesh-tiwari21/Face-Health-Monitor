import math
class PostureAnalyzer:
    def analyze(self, nose, chin):
        dy = chin[1] - nose[1]
        dx = chin[0] - nose[0]
        angle = math.degrees(math.atan2(dy, dx))
        if abs(angle) < 15:
            return "Good"
        return "Bad"
