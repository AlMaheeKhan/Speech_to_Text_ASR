import librosa
import numpy as np

def load_audio(file, target_sr=16000):
    audio, sr = librosa.load(file, sr=target_sr)
    return audio

def extract_mfcc(audio, sr=16000, n_mfcc=13):
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=n_mfcc)
    return np.mean(mfcc.T, axis=0)
