"""Synthesized test music."""
import numpy as np

from .audio import RATE

PITCH = {"C": 262, "D": 294, "E": 330, "F": 349, "G": 392, "A": 440, "B": 494}  # Hz
BEAT = 0.5  # seconds per quarter note (120 bpm)

# One letter per quarter note; each "-" holds the note for another beat.
TWINKLE = """
C C G G A A G-
F F E E D D C-
G G F F E E D-
G G F F E E D-
C C G G A A G-
F F E E D D C-
"""


def note(freq, seconds):
    """Plucked-string tone: 8 harmonics with 1/k amplitudes and an exponential decay."""
    t = np.arange(int(RATE * seconds)) / RATE
    tone = np.zeros(len(t))
    for k in range(1, 9):
        tone += np.sin(2 * np.pi * k * freq * t) / k
    fade_out = np.clip((seconds - t) / 0.01, 0, 1)  # 10 ms release, avoids clicks between notes
    return tone * np.exp(-3 * t) * fade_out


def play(melody):
    """Render a melody string, normalized to a peak of 0.8."""
    notes = []
    for symbol in melody.split():
        notes.append(note(PITCH[symbol[0]], len(symbol) * BEAT))
    audio = np.concatenate(notes)
    return 0.8 * audio / np.max(np.abs(audio))
