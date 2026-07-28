import numpy as np

def extract_landmarks(results):
    """
    Mengubah hasil deteksi MediaPipe (results) menjadi
    satu baris angka (feature vector) berisi x, y, z, visibility
    dari 33 landmark = 132 angka total.
    Mengembalikan None jika tidak ada pose terdeteksi.
    """
    if not results.pose_landmarks:
        return None

    row = []
    for landmark in results.pose_landmarks.landmark:
        row.extend([landmark.x, landmark.y, landmark.z, landmark.visibility])

    return np.array(row)