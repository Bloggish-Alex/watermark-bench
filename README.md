# watermark-bench

Code for *Hearing the Inaudible*.

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run this in the repo folder:

```bash
uv sync
```

This creates `.venv/` with Python 3.13 and all dependencies, and installs the `wmbench` package from `src/`. Run scripts with `uv run`.

## Layout

```
sessions/            one folder per session
src/wmbench/         shared package (import wmbench)
  utils/             audio I/O, synthesized test music
  attacks/           noise, pitch shift, time stretch
  watermarks/        watermarking methods
pyproject.toml       dependencies (add one with `uv add <package>`)
uv.lock              locked versions
```

Code used by a single session stays in its folder; anything reused goes in `src/wmbench/`. A new watermarking method goes in `watermarks/` and defines `embed`, `detect` and `THRESHOLD`, like `spread_spectrum.py`. A new attack goes in `attacks/` and is exported from `attacks/__init__.py`.

Audio files are not stored in git.
