import cv2
def clean(file_path):
    cap = cv2.VideoCapture(file_path)
    if not cap.isOpened():
        return None
    return cap
