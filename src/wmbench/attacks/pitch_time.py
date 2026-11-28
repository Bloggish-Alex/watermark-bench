"""Pitch shifting and time stretching (librosa's phase vocoder)."""
import librosa

from ..utils.audio import RATE


def pitch_shift(audio, semitones):
    """Shift the pitch by `semitones` without changing the duration."""
    return librosa.effects.pitch_shift(audio, sr=RATE, n_steps=semitones)


def time_stretch(audio, speed):
    """Speed up (speed > 1) or slow down without changing the pitch."""
    return librosa.effects.time_stretch(audio, rate=speed)
