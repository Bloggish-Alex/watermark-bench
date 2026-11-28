"""
Tests for homework.py. Run all of them with

    uv run pytest sessions/02_fft_stft

or one task's tests with -k task1, -k task2, -k task3 or -k task4.
"""
import matplotlib.pyplot as plt
import numpy as np
import pytest

import homework

RATE = 8000  # low sample rate to keep the tests fast; 1 s of audio gives 1 Hz FFT bins


def tone(freq, amplitude=1.0, seconds=1.0):
    t = np.arange(int(RATE * seconds)) / RATE
    return amplitude * np.sin(2 * np.pi * freq * t)


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")


# Task 1: dft()


def test_task1_dft_matches_numpy_fft():
    x = np.random.default_rng(0).standard_normal(50)
    assert np.allclose(homework.dft(x), np.fft.fft(x))


def test_task1_dft_of_impulse_is_all_ones():
    x = np.zeros(16)
    x[0] = 1
    assert np.allclose(homework.dft(x), np.ones(16))


def test_task1_dft_does_not_use_np_fft(monkeypatch):
    class NoFFT:
        def __getattr__(self, name):
            raise AssertionError("dft() must not use np.fft")

    monkeypatch.setattr(np, "fft", NoFFT())
    homework.dft(np.ones(8))


# Task 2: stft()


def test_task2_stft_shape():
    audio = np.random.default_rng(0).standard_normal(10_000)
    spec = homework.stft(audio, size=1024, hop=256)
    assert spec.shape == (1 + (10_000 - 1024) // 256, 1024 // 2 + 1)


def test_task2_stft_of_steady_tone_peaks_at_its_frequency():
    spec = homework.stft(tone(1000), size=1024, hop=256)
    peak_bins = np.argmax(np.abs(spec), axis=1)
    assert np.all(peak_bins == 128)  # bin k is at k * RATE / size Hz, and 128 * 8000 / 1024 = 1000


def test_task2_stft_uses_a_window():
    # A tone halfway between two bins leaks into distant bins unless each frame is windowed.
    spec = homework.stft(tone(1000 + RATE / 1024 / 2), size=1024, hop=256)
    magnitude = np.abs(spec).mean(axis=0)
    leakage_db = 20 * np.log10(magnitude[128 + 10] / magnitude.max())
    assert leakage_db < -55, "far-away bins are too loud; did you multiply each frame by the window?"


# Task 3: plot_spectrum()


def spectrum_line():
    lines = plt.gca().get_lines()
    assert lines, "plot_spectrum() should draw a line with plt.plot"
    return np.asarray(lines[0].get_xdata()), np.asarray(lines[0].get_ydata())


def test_task3_plot_spectrum_frequency_axis():
    homework.plot_spectrum(tone(440), RATE)
    freqs, db = spectrum_line()
    assert freqs[np.argmax(db)] == pytest.approx(440, abs=1)
    assert freqs.max() == pytest.approx(RATE / 2, abs=1)


def test_task3_plot_spectrum_is_in_db():
    # The second tone is 10 times quieter, which is 20 dB lower.
    homework.plot_spectrum(tone(500) + tone(1000, amplitude=0.1), RATE)
    freqs, db = spectrum_line()
    difference = db[np.argmin(abs(freqs - 500))] - db[np.argmin(abs(freqs - 1000))]
    assert difference == pytest.approx(20, abs=0.5)


def test_task3_plot_spectrum_labels_axes():
    homework.plot_spectrum(tone(440), RATE)
    assert plt.gca().get_xlabel() and plt.gca().get_ylabel()


# Task 4: plot_spectrogram()


def spectrogram_image():
    """The image data, the frequency at the centre of each row, and the time range."""
    images = plt.gca().get_images()
    assert images, "plot_spectrogram() should draw the spectrogram with plt.imshow"
    image = images[0]
    data = np.asarray(image.get_array())
    left, right, bottom, top = image.get_extent()
    rows = data.shape[0]
    row_freqs = bottom + (np.arange(rows) + 0.5) * (top - bottom) / rows
    if image.origin == "upper":  # row 0 is drawn at the top
        row_freqs = row_freqs[::-1]
    return data, row_freqs, (left, right)


def test_task4_plot_spectrogram_time_axis():
    homework.plot_spectrogram(tone(1000, seconds=2), RATE)
    _, _, (start, end) = spectrogram_image()
    assert start == pytest.approx(0, abs=0.3)
    assert end == pytest.approx(2, abs=0.3)


def test_task4_plot_spectrogram_frequency_axis():
    homework.plot_spectrogram(tone(1000, seconds=2), RATE)
    data, row_freqs, _ = spectrogram_image()
    brightest = row_freqs[np.argmax(data.mean(axis=1))]
    assert brightest == pytest.approx(1000, abs=10), "a 1000 Hz tone should be brightest at 1000 Hz on the y axis"


def test_task4_plot_spectrogram_is_in_db():
    # The second tone is 10 times quieter, which is 20 dB lower.
    homework.plot_spectrogram(tone(500, seconds=2) + tone(1000, amplitude=0.1, seconds=2), RATE)
    data, row_freqs, _ = spectrogram_image()
    level = data.mean(axis=1)
    difference = level[np.argmin(abs(row_freqs - 500))] - level[np.argmin(abs(row_freqs - 1000))]
    assert difference == pytest.approx(20, abs=1)


def test_task4_plot_spectrogram_labels_axes():
    homework.plot_spectrogram(tone(1000, seconds=2), RATE)
    assert plt.gca().get_xlabel() and plt.gca().get_ylabel()
