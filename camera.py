import cv2

def get_camera():
    cap = cv2.VideoCapture(0)  # 0 = default camera
    if not cap.isOpened():
        raise Exception("Camera not accessible")
    return cap

def get_frame(cap):
    ret, frame = cap.read()
    if not ret:
        raise Exception("Failed to capture frame")
    return frame