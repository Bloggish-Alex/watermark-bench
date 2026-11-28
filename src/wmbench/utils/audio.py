"""Audio file I/O and level helpers."""
import librosa
import numpy as np
from scipy.io import wavfile

RATE = 44100  # sample rate used across the package


def load(path):
    """Load an audio file as a mono float array resampled to RATE."""
    return librosa.load(path, sr=RATE, mono=True)[0]


def save(path, audio):
    """Write a 16-bit WAV file at RATE. Samples are clipped to [-1, 1]."""
    wavfile.write(path, RATE, (np.clip(audio, -1, 1) * 32767).astype(np.int16))


def volume_below(audio, db):
    """RMS level `db` dB below the RMS of `audio` (a negative `db` means above it)."""
    return np.sqrt(np.mean(audio ** 2)) * 10 ** (-db / 20)
