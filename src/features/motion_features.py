class MotionAnalyzer:
    def __init__(self):
        self.prev_nose = None

    def is_head_stable(self, landmarks):
        nose = (landmarks.landmark[1].x, landmarks.landmark[1].y)
        stable = True
        if self.prev_nose:
            dx = abs(nose[0] - self.prev_nose[0])
            dy = abs(nose[1] - self.prev_nose[1])
            stable = dx < 0.01 and dy < 0.01
        self.prev_nose = nose
        return stable
