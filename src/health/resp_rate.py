class RespirationAnalyzer:
    def __init__(self):
        self.prev_y = None
        self.breath_count = 0

    def update(self, nose_y):
        if self.prev_y:
            if abs(nose_y - self.prev_y) > 2:
                self.breath_count += 1
        self.prev_y = nose_y
        return self.breath_count
