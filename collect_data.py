import cv2
import csv
import os
import mediapipe as mp
from utils.feature_extractor import extract_landmarks

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

# Ganti nama pose ini setiap kali merekam pose yang berbeda
POSE_NAME = "Bridge"  # opsi lain: "warrior", "downdog", "mountain"

DATASET_PATH = "dataset.csv"

# Buat header CSV hanya jika file belum ada
if not os.path.exists(DATASET_PATH):
    header = ["label"]
    for i in range(33):
        header += [f"x{i}", f"y{i}", f"z{i}", f"v{i}"]
    with open(DATASET_PATH, "w", newline="") as f:
        csv.writer(f).writerow(header)

cap = cv2.VideoCapture(0)
collected = 0

with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = pose.process(image_rgb)

        if results.pose_landmarks:
            mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        cv2.putText(frame, f"Pose: {POSE_NAME} | Data terkumpul: {collected}",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, "Tekan 's' untuk simpan data, 'q' untuk keluar",
                    (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

        cv2.imshow('Pengumpulan Data Pose', frame)

        key = cv2.waitKey(10) & 0xFF

        if key == ord('s'):
            features = extract_landmarks(results)
            if features is not None:
                with open(DATASET_PATH, "a", newline="") as f:
                    csv.writer(f).writerow([POSE_NAME] + list(features))
                collected += 1
                print(f"Data ke-{collected} untuk pose '{POSE_NAME}' disimpan.")
            else:
                print("Tidak ada pose terdeteksi, coba lagi.")

        if key == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()