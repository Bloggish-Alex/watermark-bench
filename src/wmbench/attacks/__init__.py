"""Attacks: changes applied to watermarked audio to test robustness."""
from .noise import add_noise
from .pitch_time import pitch_shift, time_stretch

__all__ = ["add_noise", "pitch_shift", "time_stretch"]
