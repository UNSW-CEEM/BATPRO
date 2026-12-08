# Contributing to BATPRO

## Development setup

You'll need [uv](https://docs.astral.sh/uv/) and git.

```bash
git clone https://github.com/UNSW-CEEM/BATPRO.git
cd BATPRO
uv sync                    # create .venv and install the package with the dev tools
uv run pre-commit install  # run the checks automatically on each commit
```

`pre-commit install` only affects your own copy of the repo, so run it again after every fresh clone.

## Checks

| Task | Command |
| --- | --- |
| Run the tests | `uv run pytest` |
| Run the tests with a coverage report | `uv run pytest --cov` |
| Lint, fixing what can be fixed automatically | `uv run ruff check --fix` |
| Format | `uv run ruff format` |
| Run every pre-commit check on all files | `uv run pre-commit run --all-files` |

When you commit, the pre-commit hooks run ruff and some basic file checks on the staged files. The tests are not part of the hooks, so run them yourself before opening a pull request.

GitHub Actions runs the same pre-commit checks on every push to `main` and every pull request. It also runs the tests on Linux, macOS and Windows, with each Python version from 3.12 to 3.15. The workflow is in `.github/workflows/ci.yml`.

## Dependencies

Add runtime dependencies with `uv add <package>`, and dev tools with `uv add --dev <package>`. Commit `uv.lock` together with `pyproject.toml`.

BATPRO is MIT licensed, so required dependencies must have permissive licences.

If you upgrade ruff, set the ruff `rev` in `.pre-commit-config.yaml` to the same version.

## Docstrings and comments

Docstrings in this repo use [Google style](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings), and ruff checks their format.

- Sections go in this order: `Args`, `Returns`, `Raises`, `I/O Example`.
- Don't repeat types in `Args` or `Returns`: the type hints already give them.
- Give units for every physical quantity where first mentioned in a docstring (kW, kWh, $/kWh).
- State the sign convention wherever positive and negative values mean different things, such as charging and discharging, or import and export.
- Add an `I/O Example` whenever the structure of input data (e.g. DataFrames, dicts) matters. Show a small written-out example of each input and of the result, with `# comments` on any rows that need explaining.
- Public functions need a full docstring. Private helpers (names starting with `_`) only need a short (one-line is usually fine) summary, plus an `I/O Example` if it helps. The exception is a helper that is called from several places or takes flexible arguments: give it a full docstring, with an example that shows the general case.

```python
def calculate_net_load(site_data: pd.DataFrame, dispatch: pd.DataFrame) -> pd.DataFrame:
    """Calculate each site's net load after battery dispatch.

    Args:
        site_data: Load and solar generation for each site and interval, in kW.
        dispatch: Battery power for each site and interval, in kW. Positive
            values are charging; negative values are discharging.

    Returns:
        Net load for each site and interval, in kW. Positive values are imports
        from the grid; negative values are exports.

    I/O Example:
        site_data:
            site_id  interval_end         load_kw  pv_kw
            A        2025-01-01 12:30:00  1.2      3.0

        dispatch:
            site_id  interval_end         battery_kw
            A        2025-01-01 12:30:00  1.8         # charging from excess solar

        returns:
            site_id  interval_end         net_load_kw
            A        2025-01-01 12:30:00  0.0
    """
```

Comments should explain code that isn't obvious from reading it. The reasoning behind a change belongs in the commit message or the pull request description, not in comments.

Write docs, docstrings and comments in Australian English.
