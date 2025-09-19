import os
import mimetypes

def load_files(input_dir):
    return [os.path.join(input_dir, f) for f in os.listdir(input_dir)]

def detect_file_type(file_path):
    mime = mimetypes.guess_type(file_path)[0]
    if not mime:
        return "unknown"
    if file_path.lower().endswith(".pdf"):
        return "document"
    if "image" in mime:
        return "image"
    elif "audio" in mime:
        return "audio"
    elif "video" in mime:
        return "video"
    return "unknown"
