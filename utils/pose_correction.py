from utils.angle_calculator import calculate_angle
from utils.pose_rules import POSE_RULES

VISIBILITY_THRESHOLD = 0.5


def evaluate_pose(pose_name, landmarks):
    """
    Mengecek semua aturan sudut untuk pose tertentu.
    Mengembalikan list pesan koreksi (kosong jika semua sudah benar).
    """
    corrections = []

    if pose_name not in POSE_RULES:
        return corrections

    rules = POSE_RULES[pose_name]

    for joint_name, idx_a, idx_b, idx_c, min_angle, max_angle, message in rules:
        point_a = landmarks[idx_a]
        point_b = landmarks[idx_b]
        point_c = landmarks[idx_c]

        if (point_a.visibility < VISIBILITY_THRESHOLD or
                point_b.visibility < VISIBILITY_THRESHOLD or
                point_c.visibility < VISIBILITY_THRESHOLD):
            continue

        angle = calculate_angle(
            [point_a.x, point_a.y],
            [point_b.x, point_b.y],
            [point_c.x, point_c.y]
        )

        if not (min_angle <= angle <= max_angle):
            corrections.append(message)

    return corrections