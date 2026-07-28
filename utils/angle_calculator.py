import numpy as np

def calculate_angle(a, b, c):
    """
    Menghitung sudut (dalam derajat) yang dibentuk oleh 3 titik: a, b, c.
    Titik 'b' adalah titik sudutnya (misalnya siku).
    a, b, c masing-masing berupa list/tuple [x, y].
    """
    a = np.array(a)  # titik pertama, misal bahu
    b = np.array(b)  # titik tengah/sudut, misal siku
    c = np.array(c)  # titik ketiga, misal pergelangan tangan

    # Hitung sudut menggunakan arctan2 dari dua vektor (b->a) dan (b->c)
    radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(a[1] - b[1], a[0] - b[0])
    angle = np.abs(radians * 180.0 / np.pi)

    # Sudut tidak boleh lebih dari 180 derajat
    if angle > 180.0:
        angle = 360 - angle

    return angle