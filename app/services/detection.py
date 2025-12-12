
def detect_face_regions(img):
    # TODO: YOLO or Mediapipe로 교체 예정
    return {
        "forehead": [100, 50, 200, 150],
        "eyes": [90, 150, 210, 250],
        "nose": [120, 250, 180, 350],
    }