"""
Session 2: a model answer to homework.py

    uv run sessions/02_fft_stft/best_answer.py

The plots are saved as best_spectra.png and best_spectrograms.png in
sessions/02_fft_stft/output/.
"""
import matplotlib.pyplot as plt
import numpy as np

import helpers


def dft(x):
    """Task 1: the definition as a matrix product, with one row per frequency k."""
    N = len(x)
    n = np.arange(N)
    k = n.reshape(-1, 1)
    return np.exp(-2j * np.pi * k * n / N) @ x


def stft(audio, size=2048, hop=512):
    """Task 2: window all the frames at once, then take the FFT of each row."""
    rows = helpers.frames(audio, size, hop)
    return np.fft.rfft(rows * np.hanning(size), axis=1)


def plot_spectrum(audio, rate):
    """Task 3: the same axis limits for every instrument, so the panels can be compared."""
    freqs = np.fft.rfftfreq(len(audio), 1 / rate)
    plt.plot(freqs, helpers.to_db(np.fft.rfft(audio)), linewidth=1)
    plt.xlim(0, 5000)
    plt.ylim(-80, 5)
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude (dB)")


def plot_spectrogram(audio, rate):
    """Task 4: zoom in on 0-5000 Hz, and spend the colors on the loudest 80 dB."""
    image = helpers.to_db(stft(audio)).T
    seconds = len(audio) / rate
    plt.imshow(image, origin="lower", aspect="auto", extent=[0, seconds, 0, rate / 2],
               vmin=-80, vmax=0, cmap="magma")
    plt.colorbar(label="Magnitude (dB)", pad=0.02, fraction=0.05)
    plt.ylim(0, 5000)
    plt.xlabel("Time (s)")
    plt.ylabel("Frequency (Hz)")


def main():
    instruments = ["accordion", "clarinet", "piano"]

    plt.figure(figsize=(10, 8))
    for i, instrument in enumerate(instruments):
        plt.subplot(3, 1, i + 1)
        plt.title(instrument)
        audio, rate = helpers.load_recording(instrument, "note")
        plot_spectrum(audio, rate)
    helpers.save_figure("best_spectra.png")

    plt.figure(figsize=(10, 8))
    for i, instrument in enumerate(instruments):
        plt.subplot(3, 1, i + 1)
        plt.title(instrument)
        audio, rate = helpers.load_recording(instrument, "piece")
        plot_spectrogram(audio, rate)
    helpers.save_figure("best_spectrograms.png")


if __name__ == "__main__":
    main()
