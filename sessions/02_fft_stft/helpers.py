"""Helper functions for the Session 2 homework. You don't need to edit this file."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from wmbench.utils.audio import RATE, load

HERE = Path(__file__).parent


def load_recording(instrument, part):
    """Load recordings/<instrument>_<part>.flac, where part is "note" or "piece".

    Returns (audio, rate): mono audio resampled to 44.1 kHz, and its sample rate.
    """
    path = HERE / "recordings" / f"{instrument}_{part}.flac"
    if not path.exists():
        raise FileNotFoundError(
            f"{path} is missing. Download Alex's recordings and copy them into {path.parent}"
        )
    return load(path), RATE


def frames(audio, size, hop):
    """Split audio into overlapping frames. Row i is audio[i*hop : i*hop + size]."""
    count = 1 + (len(audio) - size) // hop
    return np.stack([audio[i * hop : i * hop + size] for i in range(count)])


def to_db(spectrum):
    """Magnitude in dB, normalized so the maximum is 0 dB."""
    magnitude = np.abs(spectrum)
    return 20 * np.log10(magnitude / magnitude.max() + 1e-10)


def save_figure(name):
    """Save the current figure as output/<name> and close it."""
    path = HERE / "output" / name
    path.parent.mkdir(exist_ok=True)
    plt.tight_layout()
    plt.savefig(path)
    plt.close()
    print(f"Saved {path}")
