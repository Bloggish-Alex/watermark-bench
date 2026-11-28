"""
Session 1 demo: embed a watermark in a short tune, apply a few attacks, and
check which ones the watermark survives.

    uv run sessions/01_kickoff/kickoff_demo.py
"""
from pathlib import Path

from wmbench.attacks import add_noise, pitch_shift, time_stretch
from wmbench.utils.audio import save
from wmbench.utils.music import TWINKLE, play
from wmbench.watermarks import spread_spectrum


def main():
    key = 2026
    song = play(TWINKLE)
    marked = spread_spectrum.embed(song, key, db_below=40)

    out = Path(__file__).parent / "output"
    out.mkdir(exist_ok=True)
    save(out / "original.wav", song)
    save(out / "watermarked.wav", marked)

    versions = [
        ("original (no watermark)", song),
        ("watermarked", marked),
        ("+ white noise, SNR 20 dB", add_noise(marked, 20)),
        ("+ white noise, SNR -20 dB", add_noise(marked, -20)),
        ("+ pitch shift, 1 semitone up", pitch_shift(marked, 1)),
        ("+ time stretch, 5% faster", time_stretch(marked, 1.05)),
    ]
    print(f"{'':30} {'score':>6}  detected")
    for name, audio in versions:
        score = spread_spectrum.detect(audio, key)
        detected = "yes" if score > spread_spectrum.THRESHOLD else "no"
        print(f"{name:30} {score:6.1f}  {detected}")


if __name__ == "__main__":
    main()
