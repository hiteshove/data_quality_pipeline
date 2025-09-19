def classify(doc_img):
    non_white = (doc_img < 200).sum()
    return "handwritten" if non_white / doc_img.size > 0.3 else "printed"
