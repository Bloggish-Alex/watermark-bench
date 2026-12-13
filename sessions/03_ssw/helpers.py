"""Helper functions for the Session 3 homework. You don't need to edit this file."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from wmbench.utils.audio import load

HERE = Path(__file__).parent


def secret_pattern(key, length):
    """Pseudo-random +/-1 sequence. The same key always gives the same sequence."""
    return np.random.default_rng(key).choice([-1, 1], size=length)


def load_piece(instrument):
    """Load <instrument>_piece.flac from the Session 2 recordings, as mono audio."""
    path = HERE.parent / "02_fft_stft" / "recordings" / f"{instrument}_piece.flac"
    if not path.exists():
        raise FileNotFoundError(
            f"{path} is missing. Session 3 uses the same recordings as Session 2; "
            f"copy them into {path.parent}"
        )
    return load(path)


def save_figure(name):
    """Save the current figure as output/<name> and close it."""
    path = HERE / "output" / name
    path.parent.mkdir(exist_ok=True)
    plt.tight_layout()
    plt.savefig(path)
    plt.close()
    print(f"Saved {path}")
