"""
Session 2 homework: DFT, FFT and STFT

Implement the four functions marked TODO, in order. Each docstring has
pseudocode for the task. When you finish a task, run its tests, e.g. for Task 1:

    uv run pytest sessions/02_fft_stft -k task1

Use -k task2, -k task3 and -k task4 for the others, or leave out -k to run
all the tests.

When all the tests pass, copy Alex's six .flac recordings into
sessions/02_fft_stft/recordings/ and plot them with

    uv run sessions/02_fft_stft/homework.py

The plots are saved in sessions/02_fft_stft/output/.

Don't use np.fft in Task 1, or a library STFT (scipy, librosa) in Task 2.
Anything in helpers.py is fine to use.
"""
import matplotlib.pyplot as plt
import numpy as np

import helpers


def dft(x):
    """Task 1: compute the DFT directly from its definition.

        X[k] = sum over n = 0 .. N-1 of x[n] * exp(-2j*pi*k*n/N)

    Pseudocode:
        N = length of x
        X = complex array of N zeros
        for k = 0 .. N-1:
            for n = 0 .. N-1:
                X[k] = X[k] + x[n] * exp(-2j*pi*k*n/N)
        return X
    """
    # TODO
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            X[k] = X[k] + x[n] * np.exp(-2j * np.pi * k * n / N)
    return X


def stft(audio, size=2048, hop=512):
    """Task 2: compute the short-time Fourier transform.

    Returns a complex array of shape (number of frames, size // 2 + 1).

    Pseudocode:
        rows = helpers.frames(audio, size, hop)
        window = np.hanning(size)
        spectra = empty list
        for each row in rows:
            append np.fft.rfft(row * window) to spectra
        return spectra as a 2-D array
    """
    # TODO
    rows = helpers.frames(audio, size, hop)
    window = np.hanning(size)
    spectra = []
    for row in rows:
        spectra.append(np.fft.rfft(row * window))
    return np.array(spectra)


def plot_spectrum(audio, rate):
    """Task 3: plot the magnitude spectrum of one note, in dB, against frequency in Hz.

    Pseudocode:
        X = np.fft.rfft(audio)
        freqs = frequency of each entry of X        (entry k is at k * rate / len(audio) Hz)
        plt.plot(freqs, helpers.to_db(X))
        label the x axis "Frequency (Hz)" and the y axis "Magnitude (dB)"
    """
    # TODO
    X = np.fft.rfft(audio)
    freqs = []
    for k in range(len(X)):
        freqs.append(k * rate / len(audio))

    plt.plot(freqs, helpers.to_db(X))
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude (dB)")

def plot_spectrogram(audio, rate):
    """Task 4: plot the spectrogram of a piece in dB, with time (s) on the x axis
    and frequency (Hz) on the y axis.

    Pseudocode:
        S = stft(audio)                              (rows are frames)
        image = helpers.to_db(S), transposed         (rows are now frequencies)
        seconds = len(audio) / rate
        show image with plt.imshow, so that time runs left to right from 0 to seconds
            and frequency runs bottom to top from 0 to rate / 2
            (see the origin, extent and aspect arguments of plt.imshow)
        label the x axis "Time (s)" and the y axis "Frequency (Hz)"
    """
    # TODO
    S = stft(audio)
    image = helpers.to_db(S)
    seconds = len(audio) / rate

    plt.xlabel("Time (s)")
    plt.ylabel("Frequency (Hz)")
    plt.imshow(image.T, origin="lower", extent=[0.0, seconds, 0.0, rate / 2.0])


def main():
    instruments = ["accordion", "clarinet", "piano"]

    plt.figure(figsize=(10, 8))
    for i, instrument in enumerate(instruments):
        plt.subplot(3, 1, i + 1)
        plt.title(instrument)
        audio, rate = helpers.load_recording(instrument, "note")
        plot_spectrum(audio, rate)
    helpers.save_figure("spectra.png")

    plt.figure(figsize=(10, 8))
    for i, instrument in enumerate(instruments):
        plt.subplot(3, 1, i + 1)
        plt.title(instrument)
        audio, rate = helpers.load_recording(instrument, "piece")
        plot_spectrogram(audio, rate)
    helpers.save_figure("spectrograms.png")


if __name__ == "__main__":
    main()
