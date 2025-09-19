import cv2

def classify(img):
    edges = cv2.Canny(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 100, 200)
    density = edges.sum() / edges.size
    return "scan" if density > 0.05 else "photograph"
