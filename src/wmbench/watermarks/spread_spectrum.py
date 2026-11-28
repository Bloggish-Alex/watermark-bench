"""Spread-spectrum watermarking.

A pseudo-random +/-1 sequence seeded by the key is added to the audio at a low
level. Detection correlates the audio with the same sequence.
"""
import numpy as np

from ..utils.audio import volume_below

THRESHOLD = 5


def secret_pattern(key, length):
    """Pseudo-random +/-1 sequence of the given length, seeded by `key`."""
    return np.random.default_rng(key).choice([-1, 1], size=length)


def embed(audio, key, db_below):
    """Add the key's pattern at `db_below` dB below the RMS of the audio."""
    return audio + volume_below(audio, db_below) * secret_pattern(key, len(audio))


def detect(audio, key):
    """Normalized correlation between the audio and the key's pattern.

    Without the watermark the score is roughly standard normal, so it rarely
    leaves [-3, 3]. The watermark adds a term that grows with sqrt(len(audio)).
    """
    pattern = secret_pattern(key, len(audio))
    return np.dot(audio, pattern) / np.linalg.norm(audio)
