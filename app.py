"""    ======== Face Based Health Monitoring System ========
--------------- Advanced Health Parameters --------------
NOTE:• This is a non-medical, research-based system
    • All values are approximate
"""
# =========================
# ---- Package Imports ----
# =========================
import cv2
import mediapipe as mp
import numpy as np
import time

from src.health.eye_blink import BlinkDetector
from src.health.eye_strain import EyeStrainDetector
from src.health.fatigue import FatigueDetector
from src.health.attention_level import AttentionAnalyzer
from src.features.motion_features import MotionAnalyzer
from src.health.heart_rate import HeartRateAnalyzer
from src.health.resp_rate import RespirationAnalyzer
from src.health.facial_color import FacialColorAnalyzer
from src.health.posture import PostureAnalyzer

# =============================
# ---- MediaPipe FaceMesh -----
# =============================
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(max_num_faces=1,refine_landmarks=True,
                                min_detection_confidence=0.5,min_tracking_confidence=0.5)
# =========================
# ------ Camera --------
# =========================
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("❌ Camera not accessible")
    exit()
# =============================
# ---- Initialize Detectors ---
# =============================
detectors = {
    "blink": BlinkDetector(),
    "eye_strain": EyeStrainDetector(),
    "fatigue": FatigueDetector(),
    "motion": MotionAnalyzer(),
    "attention": AttentionAnalyzer(),
    "heart_rate": HeartRateAnalyzer(),
    "respiration": RespirationAnalyzer(),
    "facial_color": FacialColorAnalyzer(),
    "posture": PostureAnalyzer()
}

print("✅ Health Monitoring System Started")

# ===========================
# ---- Helper: Draw Label ---
# ===========================
def draw_label(frame, text, x, y, color=(255, 255, 255)):
    cv2.putText(frame, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX,0.55, color, 1, cv2.LINE_AA)

# ===============================
# --- Helper: Update Metrics ----
# ===============================
def update_metrics(frame, landmarks):
    h, w, _ = frame.shape
    metrics = {}

    # ---- Eye Blink -----
    metrics["blink"] = detectors["blink"].update(landmarks, frame.shape)

    # ----- Eye Strain (Option 2: time-based) -----
    avg_ear = (detectors["blink"].last_left_ear + detectors["blink"].last_right_ear)/2
    metrics["eye_strain"] = detectors["eye_strain"].update(avg_ear, 1/30)

    # ---- Fatigue ----
    metrics["fatigue"] = detectors["fatigue"].update(avg_ear)

    # ---- Motion & Head Stability ----
    head_stable = detectors["motion"].is_head_stable(landmarks)

    # ---- Attention----
    metrics["attention"] = detectors["attention"].update(landmarks, head_stable)

    # ---- Phase 3: Heart Rate & Facial Color ----
    x_min, x_max = int(0.3*w), int(0.7*w)
    y_min, y_max = int(0.35*h), int(0.6*h)
    roi = frame[y_min:y_max, x_min:x_max]
    if roi.size > 0:
        metrics["heart_rate"] = detectors["heart_rate"].update(roi[:, :, 1])
        metrics["facial_color"] = detectors["facial_color"].analyze(roi)
    else:
        metrics["heart_rate"] = metrics["facial_color"] = "--"

    # ---- Respiration ----
    nose_y = int(landmarks.landmark[1].y * h)
    metrics["respiration"] = detectors["respiration"].update(nose_y)

    # ---- Posture ----
    nose = (int(landmarks.landmark[1].x*w), int(landmarks.landmark[1].y*h))
    chin = (int(landmarks.landmark[152].x*w), int(landmarks.landmark[152].y*h))
    metrics["posture"] = detectors["posture"].analyze(nose, chin)

    return metrics

# =========================
# ----- Main Loop -------
# =========================
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb_frame)

    #  --- metrics ----
    metrics = {"blink":"--","eye_strain":"--","fatigue":"--","attention":"--",
            "heart_rate":"--","respiration":"--","facial_color":"--","posture":"--"}

    if result.multi_face_landmarks:
        landmarks = result.multi_face_landmarks[0]
        metrics = update_metrics(frame, landmarks)

    # =========================
    # ---- UI Overlay ------
    # =========================
    overlay = frame.copy()
    cv2.rectangle(overlay, (0,0), (380,360), (0,0,0), -1)
    cv2.addWeighted(overlay, 0.5, frame, 0.5, 0, frame)

    # Labels
    draw_label(frame, "FACE HEALTH MONITOR", 10, 25, (0,255,255))
    draw_label(frame, f"Blink Count : {metrics['blink']}", 10, 60)
    draw_label(frame, f"Eye Strain  : {metrics['eye_strain']}", 10, 85)
    draw_label(frame, f"Fatigue     : {metrics['fatigue']}", 10, 110)
    draw_label(frame, f"Attention   : {metrics['attention']}", 10, 135)
    draw_label(frame, f"Heart Rate  : {metrics['heart_rate']} BPM", 10, 165)
    draw_label(frame, f"Resp Rate   : {metrics['respiration']}", 10, 190)
    draw_label(frame, f"Face Color  : {metrics['facial_color']}", 10, 215)
    draw_label(frame, f"Posture     : {metrics['posture']}", 10, 240)
    draw_label(frame, "Non-medical | Approximate Results", 10, 330, (0,0,255))

    cv2.imshow("Face Health Monitoring System", frame)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC
        break
# =========================
# --- Cleanup ------
# =========================
cap.release()
cv2.destroyAllWindows()
print("🛑 System Stopped")

