
# -----------------------------
# Robot
# -----------------------------
ROBOT_IP = "192.168.200.137"
ROBOT_PORT = 9559

# -----------------------------
# Camera
# -----------------------------
CAMERA_ID = 0
CAMERA_FPS = 15

# -----------------------------
# Face Recognition
# -----------------------------
FACE_SIMILARITY_THRESHOLD = 0.65

# -----------------------------
# Attendance
# -----------------------------
ATTENDANCE_COOLDOWN_SECONDS = 5

# -----------------------------
# Debug
# -----------------------------
DEBUG = True

# -----------------------------
# Frontend recommendation popup
# -----------------------------
# The browser stores the recommendation token dismissed by the user. Keeping
# the key here makes the setting available to all Flask-rendered pages.
RECOMMENDATION_DISMISSAL_STORAGE_KEY = "nao_recommendation_dismissed_token"
