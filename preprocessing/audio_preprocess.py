import librosa
import numpy as np

def clean(file_path):
    y, sr = librosa.load(file_path, sr=None)
    y = y / np.max(np.abs(y))
    y_fft = np.fft.fft(y)
    magnitude = np.abs(y_fft)
    threshold = np.mean(magnitude) * 0.5
    y_fft[magnitude < threshold] = 0
    y_clean = np.fft.ifft(y_fft).real
    return (y_clean, sr)
