import cv2
import numpy as np
class FacialColorAnalyzer:
    def analyze(self, roi):
        avg_color = cv2.mean(roi)[:3]
        if avg_color[1] > 100:
            return "Normal"
        else:
            return "Pale"
