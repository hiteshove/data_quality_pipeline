import os

def quality_score(audio_data, file_path):
    y, sr = audio_data
    duration = len(y) / sr
    bitrate = os.path.getsize(file_path) * 8 / (duration * 1000)
    metadata = f"bitrate={round(bitrate,2)}kbps, duration={round(duration,2)}s"

    if bitrate < 64:
        return 0.38, "poor audio quality", metadata

    snr = (y**2).mean() / (y.std()**2 + 1e-6)
    metadata += f", snr={round(snr,2)}"

    if snr < 1.5:
        return 0.45, "noisy audio", metadata

    return 0.92, "", metadata
