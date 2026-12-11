# signals

A small library for building signals from periodic components and sampling
them. `src/main.py` plots a demo.

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python 3.14 or newer.

```sh
uv sync
```

## Usage

Plot the demo signals:

```sh
uv run python src/main.py
```

Or build your own. Save this as `src/example.py` and run it with
`uv run python src/example.py`:

```python
import numpy as np

from signals import Component, Signal

tone = Signal((Component(freq=440, func=np.sin, amp=0.5),))
wave = tone.make_wave(duration=0.01)
print(wave.ys[:5])
```

## Development

Run these from the project folder.

| Task             | Command                                                 |
|------------------|---------------------------------------------------------|
| Tests            | `uv run pytest`                                         |
| Doctests         | `uv run pytest --doctest-modules src/signals.py`        |
| Coverage         | `uv run pytest --cov`                                   |
| Type check       | `uv run basedpyright`                                   |
| Lint             | `uv run ruff check`                                     |
| Format check     | `uv run ruff format --check`                            |
| Apply formatting | `uv run ruff format`                                    |

Coverage leaves out the tests and the ThinkDSP reference code. This is set under
`[tool.coverage.run]` in `pyproject.toml`.
