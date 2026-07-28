from flask import Flask, render_template, Response, jsonify
import cv2
import pickle
import numpy as np
from utils.pose_detector import PoseDetector
from utils.feature_extractor import extract_landmarks
from utils.pose_correction import evaluate_pose

app = Flask(__name__)
app.secret_key = 'yoga-secret-key-2026'

# Inisialisasi detector dan camera
detector = PoseDetector()
camera = cv2.VideoCapture(0)

# Load model
with open("models/pose_classifier.pkl", "rb") as f:
    classifier = pickle.load(f)

CONFIDENCE_THRESHOLD = 0.6

# Status saat ini
current_status = {
    "pose": "Tidak terdeteksi",
    "confidence": 0,
    "corrections": []
}

# Data sesi terakhir
last_session = {
    "last_pose": "-",
    "confidence": 0,
    "total_corrections": 0
}

def generate_frames():
    """Generator untuk stream video dengan deteksi pose"""
    global current_status, last_session
    
    correction_count = 0
    
    while True:
        success, frame = camera.read()
        if not success:
            break

        frame, results = detector.process_frame(frame)

        pose_name = "Tidak terdeteksi"
        confidence = 0.0
        corrections = []

        features = extract_landmarks(results)

        if features is not None:
            features_2d = features.reshape(1, -1)

            prediction = classifier.predict(features_2d)[0]
            probabilities = classifier.predict_proba(features_2d)[0]
            confidence = max(probabilities)

            if confidence >= CONFIDENCE_THRESHOLD:
                pose_name = prediction
                corrections = evaluate_pose(pose_name, results.pose_landmarks.landmark)
                
                # Update status
                current_status["pose"] = pose_name
                current_status["confidence"] = round(confidence * 100, 1)
                current_status["corrections"] = corrections
                
                # Update last session
                last_session["last_pose"] = pose_name
                last_session["confidence"] = round(confidence * 100, 1)
                
                # Hitung koreksi
                if corrections and corrections[0] != "Pose sudah benar!":
                    correction_count += 1
                last_session["total_corrections"] = correction_count
            else:
                pose_name = "Mendeteksi..."

        # Tampilkan informasi di frame
        cv2.putText(frame, f"Pose: {pose_name} ({confidence*100:.0f}%)",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        y_offset = 60
        for msg in corrections:
            cv2.putText(frame, f"- {msg}", (10, y_offset),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            y_offset += 25

        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()

        yield (b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')


@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/detect')
def detect():
    return render_template('detect.html')

@app.route('/result')
def result():
    if last_session["last_pose"] == "-":
        return render_template('result.html', session_data=None)
    return render_template('result.html', session_data=last_session)

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/pose_status')
def pose_status():
    return jsonify(current_status)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)