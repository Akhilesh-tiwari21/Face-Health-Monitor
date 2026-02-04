class AttentionAnalyzer:
    def update(self, face_detected, head_stable):
        if face_detected and head_stable:
            return "Attentive"
        return "Distracted"
