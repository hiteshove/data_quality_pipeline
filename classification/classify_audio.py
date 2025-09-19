import numpy as np
import librosa

def classify(audio_data):
    y, sr = audio_data
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    return "noisy" if np.std(mfcc) > 50 else "clean"
