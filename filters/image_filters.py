import cv2

def quality_score(img):
    h, w = img.shape[:2]
    metadata = f"resolution={w}x{h}"

    if h < 512 or w < 512:
        return 0.4, "low resolution", metadata

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    fm = cv2.Laplacian(gray, cv2.CV_64F).var()
    metadata += f", blur_var={round(fm,2)}"

    if fm < 100:
        return 0.42, "blurred / low resolution", metadata

    return 0.89, "", metadata
