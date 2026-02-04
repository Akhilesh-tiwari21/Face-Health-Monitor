import numpy as np

class FacialColorAnalyzer:
    def analyze(self, roi):
        mean_color = np.mean(roi, axis=(0, 1))

        r, g, b = mean_color
        if g < 90:
            return "Pale"
        elif r > 150:
            return "Reddish"
        else:
            return "Normal"
