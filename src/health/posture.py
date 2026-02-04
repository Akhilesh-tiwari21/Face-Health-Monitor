import math

class PostureAnalyzer:
    def analyze(self, nose, chin):
        dx = chin[0] - nose[0]
        dy = chin[1] - nose[1]

        angle = abs(math.degrees(math.atan2(dy, dx)))

        if angle > 70:
            return "Poor Posture"
        return "Good Posture"
