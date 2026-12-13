# watermark-bench

Code for *Hearing the Inaudible*.

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run this in the repo folder:

```bash
uv sync
```

This creates `.venv/` with Python 3.13 and all dependencies, and installs the `wmbench` package from `src/`. Run scripts with `uv run`.

## Session 1: kickoff

Run this first to check your setup:

```bash
uv run sessions/01_kickoff/kickoff_demo.py
```

The demo embeds a spread-spectrum watermark in a synthesized *Twinkle Twinkle Little Star*, applies a few attacks, and runs the detector on each version. You should see:

```
                                score  detected
original (no watermark)          -0.1  no
watermarked                      10.2  yes
+ white noise, SNR 20 dB         10.3  yes
+ white noise, SNR -20 dB         2.2  no
+ pitch shift, 1 semitone up     -0.9  no
+ time stretch, 5% faster         0.1  no
```

A score above 5 counts as detected. The original and watermarked audio are saved to `sessions/01_kickoff/output/`.

## Session 2: FFT and STFT

The homework is `sessions/02_fft_stft/homework.py`; instructions and pseudocode are in the file. After each task, run that task's unit tests:

```bash
uv run pytest sessions/02_fft_stft -k task1    # or task2, task3, task4
```

Leave out `-k task1` to run all the tests. Once they all pass, plot Alex's accordion, clarinet and piano recordings. Download them and copy these six files into `sessions/02_fft_stft/recordings/`:

```
accordion_note.flac   accordion_piece.flac
clarinet_note.flac    clarinet_piece.flac
piano_note.flac       piano_piece.flac
```

Then run:

```bash
uv run sessions/02_fft_stft/homework.py
```

## Session 3: spread-spectrum watermarking

The homework is `sessions/03_ssw/homework.py`: embed a message in a recording, detect it, and plot the bit error rate and SNR against embedding strength. Run the tests for each task as you go:

```bash
uv run pytest sessions/03_ssw -k task1    # or task2, task3, task4
```

Once they all pass, make the plot. It uses the recordings already in `sessions/02_fft_stft/recordings/`.

```bash
uv run sessions/03_ssw/homework.py
```

## Layout

```
sessions/            one folder per session
  01_kickoff/
  02_fft_stft/
  03_ssw/
src/wmbench/         shared package (import wmbench)
  utils/             audio I/O, synthesized test music
  attacks/           noise, pitch shift, time stretch
  watermarks/        watermarking methods
pyproject.toml       dependencies (add one with `uv add <package>`)
uv.lock              locked versions
```

Code used by a single session stays in its folder; anything reused goes in `src/wmbench/`. A new watermarking method goes in `watermarks/` and defines `embed`, `detect` and `THRESHOLD`, like `spread_spectrum.py`. A new attack goes in `attacks/` and is exported from `attacks/__init__.py`.

Audio files are not stored in git.
