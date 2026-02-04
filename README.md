# 🩺 Face-Based Health Monitoring System

##  Introduction
This project is a real-time, non-invasive face-based health monitoring system that estimates multiple physiological and behavioral health parameters using a standard webcam and computer vision techniques.

##  Objectives
- Monitor health without wearable sensors
- Provide real-time analysis
- Use lightweight computer vision techniques

##  Health Parameters Monitored
1. 🎥 Live face detection & landmark tracking
2. 👁️ Eye blink detection (left & right eyes)
3. 😴 Eye strain & fatigue estimation
4. 🎯 Attention level analysis (eye + head motion)
5. ❤️ Heart rate estimation (rPPG – approximate)
6. 🌬️ Respiration rate estimation
7. 🎨 Facial color / pallor analysis
8. 🧍 Posture & head stability monitoring
9. ⚡ Real-time on-screen dashboard

##  🛠️ Technologies Used
- Python
- OpenCV
- MediaPipe
- NumPy
- Computer Vision
- Signal Processing (Basic rPPG)

##  How It Works
- Camera captures live video
- Face landmarks are extracted
- Health signals are computed per frame
- Results shown on live dashboard

## ⚙️ Installation & Setup
```bash
python version 3.11.x
- Create Virtual Environment
```bash
python -m venv venv

-- Activate Virtual Environment
- Windows :- venv\Scripts\activate
- Linux / macOS :- source venv/bin/activate
```

## Install Dependencies
pip install -r requirements.txt


## How to Run
```bash
python app.py


