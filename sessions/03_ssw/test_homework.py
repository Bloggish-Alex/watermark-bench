"""
Tests for homework.py. Run all of them with

    uv run pytest sessions/03_ssw

or one task's tests with -k task1, -k task2, -k task3 or -k task4.
"""
import matplotlib.pyplot as plt
import numpy as np
import pytest

import helpers
import homework

KEY = 7


def fake_music(length):
    """Random noise standing in for a recording, so the tests don't need the audio files."""
    return 0.1 * np.random.default_rng(0).standard_normal(length)


def random_bits(count):
    return np.random.default_rng(1).integers(0, 2, size=count)


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")


# Task 1: embed()


def test_task1_embed_adds_the_pattern_for_1_bits():
    audio = fake_music(1000)
    added = homework.embed(audio, np.array([1, 1, 1, 1]), KEY, 0.01) - audio
    assert np.allclose(added, 0.01 * helpers.secret_pattern(KEY, 1000))


def test_task1_embed_flips_the_pattern_for_0_bits():
    audio = fake_music(1000)
    ones = homework.embed(audio, np.array([1, 1, 1, 1]), KEY, 0.01) - audio
    mixed = homework.embed(audio, np.array([1, 0, 1, 0]), KEY, 0.01) - audio
    assert np.allclose(mixed[:250], ones[:250])
    assert np.allclose(mixed[250:500], -ones[250:500])
    assert np.allclose(mixed[500:750], ones[500:750])
    assert np.allclose(mixed[750:], -ones[750:])


def test_task1_embed_does_not_change_its_input():
    audio = fake_music(1000)
    before = audio.copy()
    homework.embed(audio, np.array([1, 0]), KEY, 0.01)
    assert np.array_equal(audio, before), "embed() changed audio; work on a copy"


def test_task1_embed_keeps_the_length():
    audio = fake_music(1003)  # not a multiple of the number of bits
    assert len(homework.embed(audio, np.array([1, 0, 1, 1]), KEY, 0.01)) == 1003


# Task 2: detect()


def test_task2_detect_reads_the_sign_of_the_pattern():
    pattern = helpers.secret_pattern(KEY, 1000)
    assert list(homework.detect(pattern, 4, KEY)) == [1, 1, 1, 1]
    assert list(homework.detect(-pattern, 4, KEY)) == [0, 0, 0, 0]


def test_task2_detect_reads_back_an_embedded_message():
    bits = random_bits(20)
    marked = homework.embed(fake_music(20_000), bits, KEY, 0.02)
    assert np.array_equal(homework.detect(marked, 20, KEY), bits)


def test_task2_detect_fails_with_the_wrong_key():
    bits = random_bits(200)
    marked = homework.embed(fake_music(200_000), bits, KEY, 0.02)
    correct = np.mean(homework.detect(marked, 200, KEY + 1) == bits)
    assert 0.35 < correct < 0.65, "with the wrong key, about half the bits should be right by chance"


# Task 3: bit_error_rate() and snr()


def test_task3_bit_error_rate():
    sent = np.array([1, 0, 1, 1])
    assert homework.bit_error_rate(sent, np.array([1, 0, 1, 1])) == 0
    assert homework.bit_error_rate(sent, np.array([1, 0, 1, 0])) == 0.25
    assert homework.bit_error_rate(sent, np.array([0, 1, 0, 0])) == 1


def test_task3_snr():
    audio = fake_music(1000)
    assert homework.snr(audio, 2 * audio) == pytest.approx(0)  # noise as loud as the audio
    assert homework.snr(audio, 1.1 * audio) == pytest.approx(20)  # noise 10 times smaller


# Task 4: plot_ber_and_snr()

STRENGTHS = np.array([0.0001, 0.001, 0.01, 0.1])


def draw(name):
    homework.plot_ber_and_snr(fake_music(100_000), random_bits(100), KEY, STRENGTHS, name)


def panels():
    axes = plt.gcf().get_axes()
    assert len(axes) == 2, "the figure should have two panels, BER above SNR"
    return axes


def test_task4_plot_shows_ber_in_the_top_panel():
    draw("piano")
    line = panels()[0].get_lines()[0]
    bers = np.asarray(line.get_ydata())
    assert np.allclose(line.get_xdata(), STRENGTHS)
    assert 0.3 < bers[0] < 0.7, "at a very low strength the bits should be close to guesses"
    assert bers[-1] == 0, "at a high strength every bit should be correct"


def test_task4_plot_shows_snr_in_the_bottom_panel():
    draw("piano")
    line = panels()[1].get_lines()[0]
    assert np.allclose(line.get_xdata(), STRENGTHS)
    # 10 times the strength means 20 dB less SNR
    assert np.allclose(np.diff(line.get_ydata()), -20, atol=0.1)


def test_task4_plot_uses_log_axes_and_labels():
    draw("piano")
    top, bottom = panels()
    assert top.get_xscale() == "log" and bottom.get_xscale() == "log"
    assert top.get_ylabel() and bottom.get_ylabel() and bottom.get_xlabel()
    assert top.get_legend() is not None, "add a legend to the top panel with plt.legend()"


def test_task4_plot_keeps_all_recordings_in_one_figure():
    draw("clarinet")
    draw("piano")
    assert len(plt.get_fignums()) == 1, "plot_ber_and_snr() should not create a new figure"
    for panel in panels():
        assert [line.get_label() for line in panel.get_lines()] == ["clarinet", "piano"]
