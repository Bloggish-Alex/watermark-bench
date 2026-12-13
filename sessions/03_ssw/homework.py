"""
Session 3 homework: spread-spectrum watermarking (SSW)

Hide a message of 0s and 1s in a recording, read it back, and measure how the
embedding strength affects the bit error rate (BER) and the signal-to-noise
ratio (SNR).

Implement the functions marked TODO, in order. Each docstring has pseudocode.
When you finish a task, run its tests, e.g. for Task 1:

    uv run pytest sessions/03_ssw -k task1

Use -k task2, -k task3 and -k task4 for the others, or leave out -k to run
all the tests.

When all the tests pass, plot the results for Alex's recordings with

    uv run sessions/03_ssw/homework.py

This reads the .flac files you copied into sessions/02_fft_stft/recordings/ and
saves the plot in sessions/03_ssw/output/.

Write embed() and detect() yourself instead of using wmbench.watermarks.
Anything in helpers.py is fine to use.
"""
import matplotlib.pyplot as plt
import numpy as np

import helpers


def embed(audio, bits, key, strength):
    """Task 1: hide `bits` in `audio` and return the watermarked audio.

    The audio is cut into one segment per bit. In each segment, with b = +1 for
    a 1 and b = -1 for a 0,

        marked = audio + strength * b * pattern

    Pseudocode:
        n = len(audio) // len(bits)                      (samples per bit)
        pattern = helpers.secret_pattern(key, n * len(bits))
        marked = a copy of audio                         (don't change audio itself)
        for i = 0 .. len(bits)-1:
            b = +1 if bits[i] is 1, otherwise -1
            start, end = i*n, (i+1)*n
            marked[start:end] = audio[start:end] + strength * b * pattern[start:end]
        return marked
    """
    # TODO
    raise NotImplementedError("Task 1: embed()")


def detect(audio, n_bits, key):
    """Task 2: read `n_bits` bits back from watermarked audio.

    Correlate each segment with the same pattern. The music is unrelated to the
    pattern, so the sign of the sum comes mostly from the watermark.

    Pseudocode:
        n = len(audio) // n_bits
        pattern = helpers.secret_pattern(key, n * n_bits)
        bits = empty list
        for i = 0 .. n_bits-1:
            start, end = i*n, (i+1)*n
            score = sum of audio[start:end] * pattern[start:end]
            append 1 to bits if score > 0, otherwise 0
        return bits as an array
    """
    # TODO
    raise NotImplementedError("Task 2: detect()")


def bit_error_rate(sent, received):
    """Task 3: fraction of bits that were read back wrong (0 = all correct).

    Pseudocode:
        errors = number of positions where sent and received differ
        return errors / len(sent)
    """
    # TODO
    raise NotImplementedError("Task 3: bit_error_rate()")


def snr(audio, marked):
    """Task 3: signal-to-noise ratio in dB, where the noise is the watermark.

    Pseudocode:
        noise = marked - audio
        return 10 * log10(sum of audio squared / sum of noise squared)
    """
    # TODO
    raise NotImplementedError("Task 3: snr()")


def plot_ber_and_snr(audio, bits, key, strengths, name):
    """Task 4: plot BER and SNR against embedding strength for one recording.

    BER goes in the top panel and SNR in the bottom panel, both with strength on
    a log axis. main() calls this once per recording, so don't create a new figure.

    Pseudocode:
        bers, snrs = two empty lists
        for each strength in strengths:
            marked = embed the bits in audio at this strength
            received = detect the bits in marked
            append the bit error rate to bers
            append the SNR to snrs

        plt.subplot(2, 1, 1)
        plot bers against strengths with plt.semilogx, using label=name
        label the y axis "Bit error rate", and add a legend

        plt.subplot(2, 1, 2)
        plot snrs against strengths with plt.semilogx, using label=name
        label the x axis "Embedding strength" and the y axis "SNR (dB)"
    """
    # TODO
    raise NotImplementedError("Task 4: plot_ber_and_snr()")


def main():
    key = 2026
    bits = np.random.default_rng(0).integers(0, 2, size=500)
    strengths = np.logspace(-4, -1.5, 11)  # 0.0001 to 0.03

    plt.figure(figsize=(8, 8))
    for instrument in ["accordion", "clarinet", "piano"]:
        audio = helpers.load_piece(instrument)
        plot_ber_and_snr(audio, bits, key, strengths, instrument)
    helpers.save_figure("ber_snr.png")


if __name__ == "__main__":
    main()
