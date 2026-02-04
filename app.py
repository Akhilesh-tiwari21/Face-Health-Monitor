"""
=============== Face Based Health Monitoring System ================
----------------- Advanced Health Parameters ----------------------
NOTE:
• This is a non-medical, research-based system
• All values are approximate
"""

import cv2
import mediapipe as mp
import numpy as np
import time

# =========================
# Phase 1 & 2 Imports
# =========================
from src.health.eye_blink import BlinkDetector
from src.health.eye_strain import EyeStrainDetector
from src.health.fatigue import FatigueDetector
from src.health.attention_level import AttentionAnalyzer

# =========================
# Phase 3 Imports
# =========================
from src.health.heart_rate import HeartRateAnalyzer
from src.health.resp_rate import RespirationAnalyzer
from src.health.facial_color import FacialColorAnalyzer
from src.health.posture import PostureAnalyzer
from src.features.motion_features import MotionAnalyzer



# =========================
# MediaPipe Setup
# =========================
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# =========================
# Initialize Camera
# =========================
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Camera not accessible")
    exit()

# =========================
# Initialize Detectors
# =========================
blink_detector = BlinkDetector()
eye_strain_detector = EyeStrainDetector()
fatigue_detector = FatigueDetector()
attention_analyzer = AttentionAnalyzer()

heart_rate_analyzer = HeartRateAnalyzer()
respiration_analyzer = RespirationAnalyzer()
facial_color_analyzer = FacialColorAnalyzer()
posture_analyzer = PostureAnalyzer()
motion_analyzer = MotionAnalyzer()


print("✅ System Started Successfully")

# =========================
# Main Loop
# =========================
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb_frame)

    # =========================
    # Default Values (Safe)
    # =========================
    blink_count = "--"
    eye_strain = "--"
    fatigue = "--"
    attention = "--"
    heart_rate = "--"
    resp_rate = "--"
    face_color = "--"
    posture = "--"

    # =========================
    # If Face Detected
    # =========================
    if result.multi_face_landmarks:
        landmarks = result.multi_face_landmarks[0]

        #--------- Head Motion -------
        head_stable = motion_analyzer.is_head_stable(landmarks)


        # -------- Eye Blink --------
        blink_count = blink_detector.update(landmarks, frame.shape)


        # -------- Eye Strain --------
        avg_ear = (blink_detector.last_left_ear + blink_detector.last_right_ear) / 2
        eye_strain = eye_strain_detector.update(avg_ear)


        # -------- Fatigue --------
        '''avg_ear = (blink_detector.last_left_ear + blink_detector.last_right_ear) / 2 '''
        fatigue = fatigue_detector.update(avg_ear)


        # -------- Attention --------
        attention = attention_analyzer.update(landmarks, head_stable)


        # =========================
        # Phase 3 Logic Starts
        # =========================

        # -------- Heart Rate (rPPG) --------
        # MSG: Cheek region approx for skin color signal
        x_min = int(0.3 * w)
        x_max = int(0.7 * w)
        y_min = int(0.35 * h)
        y_max = int(0.6 * h)

        roi = frame[y_min:y_max, x_min:x_max]
        if roi.size > 0:
            heart_rate = heart_rate_analyzer.update(roi[:, :, 1])
            face_color = facial_color_analyzer.analyze(roi)

        # -------- Respiration --------
        # MSG: Nose up-down motion reflects breathing
        nose_y = int(landmarks.landmark[1].y * h)
        resp_rate = respiration_analyzer.update(nose_y)

        # -------- Posture --------
        nose = (
            int(landmarks.landmark[1].x * w),
            int(landmarks.landmark[1].y * h)
        )
        chin = (
            int(landmarks.landmark[152].x * w),
            int(landmarks.landmark[152].y * h)
        )
        posture = posture_analyzer.analyze(nose, chin)

    # =========================
    # UI Overlay
    # =========================
    cv2.rectangle(frame, (0, 0), (380, 360), (0, 0, 0), -1)

    cv2.putText(frame, "FACE HEALTH MONITOR", (10, 25),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    cv2.putText(frame, f"Blink Count  : {blink_count}", (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)

    cv2.putText(frame, f"Eye Strain   : {eye_strain}", (10, 85),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)

    cv2.putText(frame, f"Fatigue     : {fatigue}", (10, 110),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)

    cv2.putText(frame, f"Attention   : {attention}", (10, 135),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)

    cv2.putText(frame, f"Heart Rate  : {heart_rate} BPM", (10, 165),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 1)

    cv2.putText(frame, f"Resp Rate   : {resp_rate}", (10, 190),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 1)

    cv2.putText(frame, f"Face Color  : {face_color}", (10, 215),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 1)

    cv2.putText(frame, f"Posture     : {posture}", (10, 240),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 1)

    # Disclaimer
    cv2.putText(frame, "Non-medical | Approximate Results", (10, 330),
                cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 255), 1)

    cv2.imshow("Health Monitoring System", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

# =========================
# Cleanup
# =========================
cap.release()
cv2.destroyAllWindows()
print("🛑 System Stopped")
