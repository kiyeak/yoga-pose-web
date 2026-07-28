import cv2
import mediapipe as mp

# Inisialisasi modul pose dari MediaPipe
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

# Buka webcam (0 = kamera default/utama laptop Anda)
cap = cv2.VideoCapture(0)

# Buat objek pose detector
with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # MediaPipe butuh gambar format RGB, sedangkan OpenCV pakai BGR
        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Jalankan deteksi pose
        results = pose.process(image_rgb)

        # Gambar landmark di atas frame asli jika terdeteksi
        if results.pose_landmarks:
            mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        cv2.imshow('Tes Deteksi Pose - Tekan Q untuk keluar', frame)

        if cv2.waitKey(10) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()