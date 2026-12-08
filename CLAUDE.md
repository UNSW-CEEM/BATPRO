# BATPRO

BATPRO (battery price-responsive operation) is a Python package, imported as `batpro`, for modelling how home batteries perform under different retail offers, network tariffs and VPP operation. The project is at the setup stage, with no model code yet. An existing model codebase is being reviewed before it moves in.

Planned layers, each built on the one below: the core package API, then a CLI and scripts, then a local browser UI. Everything runs on the user's own computer.

## Commands

- `uv sync`: install the package and dev tools into `.venv`
- `uv run pytest`: run the tests (add `--cov` for a coverage report)
- `uv run ruff check --fix` and `uv run ruff format`: lint and format

Use uv for everything Python-related, never pip or conda.

## Layout

- `src/batpro/`: the package
- `tests/`: pytest tests
- `notes/`: gitignored planning notes, which may not exist in every clone

## Conventions

Follow CONTRIBUTING.md, included here:

@CONTRIBUTING.md

Comments and docstrings are for people using or reading the code. Keep them short, and don't use them to explain your own reasoning or decisions.
