import cv2

def quality_score(video_cap, file_path):
    if video_cap is None:
        return 0.0, "file could not be opened", ""

    width = int(video_cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(video_cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = video_cap.get(cv2.CAP_PROP_FPS)

    metadata = f"resolution={width}x{height}, fps={round(fps,2)}"

    if width < 1280 or height < 720:
        return 0.4, "low resolution", metadata
    if fps < 20 or fps > 60:
        return 0.5, "unstable framerate", metadata

    return 0.95, "", metadata
