import numpy as np
import time

class HeartRateAnalyzer:
    def __init__(self, buffer_size=150):
        self.green_buffer = []
        self.time_buffer = []
        self.buffer_size = buffer_size

    def update(self, roi_green):
        self.green_buffer.append(np.mean(roi_green))
        self.time_buffer.append(time.time())

        if len(self.green_buffer) > self.buffer_size:
            self.green_buffer.pop(0)
            self.time_buffer.pop(0)

        if len(self.green_buffer) < 60:
            return "--"

        signal = np.array(self.green_buffer)
        signal -= np.mean(signal)

        peaks = np.where(signal > np.std(signal))[0]
        if len(peaks) < 2:
            return "--"

        duration = self.time_buffer[-1] - self.time_buffer[0]
        bpm = (len(peaks) / duration) * 60
        return int(bpm)
