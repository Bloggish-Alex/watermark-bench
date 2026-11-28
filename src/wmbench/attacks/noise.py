"""Additive noise."""
import numpy as np

from ..utils.audio import volume_below


def add_noise(audio, snr_db):
    """Add white Gaussian noise at the given signal-to-noise ratio (dB)."""
    noise = np.random.default_rng(0).standard_normal(len(audio))
    return audio + volume_below(audio, snr_db) * noise
