# src/features/motion_features.py

class MotionAnalyzer:
    """
    ======= Head / face motion analyze karta hai =========
    ======== Ye batata hai head stable hai ya nahi ========
    """

    def __init__(self):
        self.prev_landmarks = None

    def is_head_stable(self, landmarks, threshold=0.015):
        """
        ======= landmarks: MediaPipe face landmarks =======
        ======== threshold: kitna movement allowed hai =====

        return:
            True  -> head stable
            False -> head move ho raha hai
        """

        if landmarks is None:
            return False

        # First frame
        if self.prev_landmarks is None:
            self.prev_landmarks = landmarks
            return True

        # Nose tip landmark (index 1) — stable reference
        curr_x = landmarks.landmark[1].x
        prev_x = self.prev_landmarks.landmark[1].x

        movement = abs(curr_x - prev_x)

        self.prev_landmarks = landmarks

        return movement < threshold
