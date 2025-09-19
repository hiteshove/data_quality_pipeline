import cv2
import numpy as np
from pdf2image import convert_from_path

def clean(file_path):
    if file_path.lower().endswith(".pdf"):
        pages = convert_from_path(file_path, dpi=300)
        images = []
        for page in pages:
            img = cv2.cvtColor(np.array(page), cv2.COLOR_RGB2GRAY)
            _, threshed = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            images.append(threshed)
        return images
    else:
        img = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)
        _, threshed = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        return [threshed]
