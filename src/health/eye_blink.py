import numpy as np
import math

def euclidean(p1, p2):
    return math.dist(p1, p2)

def eye_aspect_ratio(landmarks, eye_indices, frame_shape):
    h, w = frame_shape[:2]   # unpack properly

    points = [(int(landmarks.landmark[i].x * w),int(landmarks.landmark[i].y * h))
            for i in eye_indices]

    # ---- EAR formula -----
    A = euclidean(points[1], points[5])
    B = euclidean(points[2], points[4])
    C = euclidean(points[0], points[3])

    if C == 0:
        return 0.0
    ear = (A + B) / (2.0 * C)
    return ear
class BlinkDetector:
    def __init__(self):
        self.left_indices = [33, 160, 158, 133, 153, 144]
        self.right_indices = [362, 385, 387, 263, 373, 380]

        self.last_left_ear = 0.0
        self.last_right_ear = 0.0

        self.left_closed = False
        self.right_closed = False

        self.EAR_THRESHOLD = 0.21

        self.left_count = 0
        self.right_count = 0

    def update(self, landmarks, frame_shape):
        left_ear = eye_aspect_ratio(landmarks, self.left_indices, frame_shape)
        right_ear = eye_aspect_ratio(landmarks, self.right_indices, frame_shape)

            # ---- Latest EAR values store karo ----
        self.last_left_ear = left_ear
        self.last_right_ear = right_ear

        # ---- LEFT EYE -----
        if left_ear < self.EAR_THRESHOLD:
            if not self.left_closed:
                self.left_closed = True
        else:
            if self.left_closed:
                self.left_count += 1
                self.left_closed = False

        # --- RIGHT EYE ----
        if right_ear < self.EAR_THRESHOLD:
            if not self.right_closed:
                self.right_closed = True
        else:
            if self.right_closed:
                self.right_count += 1
                self.right_closed = False
        return {
            "left": self.left_count,
            "right": self.right_count,
            "both": min(self.left_count, self.right_count)
        }
