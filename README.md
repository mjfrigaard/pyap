<h1 align="center"> <code>pyap</code> </h1>

<h3 align="center"> Code examples for Shiny for Python App-Packages </h3>

<hr>

# pyap

`pyap` provides code examples demonstrating how to build and package a [Shiny for Python](https://shiny.posit.co/py/) application as a proper Python package, using [`uv`](https://docs.astral.sh/uv/) for environment management and [`pytest`](https://docs.pytest.org/) for testing.

## Movie review data application

The original code and data for the Shiny app comes from the [Building Web Applications with Shiny](https://rstudio-education.github.io/shiny-course/) course.

## Using code examples

Each branch contains the app at a specific stage of development.

```bash
git clone https://github.com/mjfrigaard/pyap.git
cd pyap
git checkout <branch_name>
```

Install the Python version and dependencies listed in `pyproject.toml` (uv creates the `.venv/` folder and `uv.lock` for us):

```bash
uv sync
```

Run the app with:

```bash
uv run pyap
```

or with the module path (`shiny run src/pyap/app.py` no longer works, because the package modules now use relative imports):

```bash
uv run shiny run pyap.app:app
```

Only `uv run pyap` (the `run()` function) and the root `app.py` set up logging. `uv run shiny run pyap.app:app` imports the app without calling `run()`, so it prints no `pyap` log lines (Shiny's own traceback output still appears). Control the console and file logs with environment variables:

```bash
PYAP_LOG_LEVEL=DEBUG PYAP_LOG_FILE=_logs/app.log uv run pyap
```

## Branches

| Branch | Description |
|--------|-------------|
| `01_whole-game` | Whole game: `app.py` to an installable package (`src/` layout, `uv`, `pytest`, `run()`) |
| `02.1_shiny-app` | Default "Hello Shiny" template |
| `02.2_movies-app` | Movies scatter plot app |
| `02.3_proj-app` | App with project structure and Shiny modules |
| `03.1_pyproject` | Add `pyproject.toml` metadata and dependencies |
| `03.2_uv` | uv environment management |
| `03.3_create-package` | Full Python package structure |
| `04_dev` | Development workflow: light grid added to `scatter_plot()` |
| `06.1_exports` | Export `scatter_plot()` from `__init__.py` with `__all__` |
| `06.2_imports` | Audit imports with deptry and remove the unused `numpy` dependency |
| `07_data` | Ship `movies.csv` inside the package (`src/pyap/data/`) and read it with `importlib.resources` |
| `08_launch` | Add `create_app()` and `run()`, a `pyap` console command, a root `app.py`, and relative imports |
| `09_www` | Ship static resources (`src/pyap/www/`: CSS and a logo) and serve them with `static_assets` and `ui.include_css()` |
| `10_debugger` | Debug the app with the IDE debugger: a `.vscode/launch.json` that starts `shiny run pyap.app:app` under debugpy (VS Code and Positron) |
| `11_debug-print` | Print debugging: `print()` in a `reactive.effect`, and `ui.output_code()` with `render.code` to show the module inputs and (with `dir(input)`) every app input in the UI |
| `12.1_debug-mods` | Split the input module into variables (`mod_var_input.py`) and aesthetics (`mod_aes_input.py`), and show each module's inputs in the UI to debug module namespaces |
| `12.2_mod-comms` | Debug module communication: the reactives returned by the two input modules flow into `scatter_display_server()`, which has a bug in the key it reads (`KeyError: 'x'`) to track down |
| `13_logging` | Standard library `logging`: a logger per module, a `NullHandler` in `__init__.py`, handlers and levels set only at the entry points (`run()` and the root `app.py`) with `pyap.logs.configure_logging()` (`PYAP_LOG_LEVEL`, `PYAP_LOG_FILE`), session-aware log calls, and `_logs/` kept out of git |
| `14_test-suite` | Set up the test suite: pytest as a dev dependency, a `tests/` folder with unit tests for `scatter_plot()`, and `[tool.pytest.ini_options]` in `pyproject.toml` (`testpaths`, doctests, strict markers) |
| `15_specs` | Write the app specifications (`tests/specs.md`: user specifications, features, BDD scenarios, and a traceability matrix), tie tests to specifications with a registered `spec` marker, and fix the plot title bug in `scatter_display_server()` (`aes_vals["title"]`) |
| `16.1_test-help` | Test helpers: `tests/conftest.py` holds the shared fixtures (`movies`, `movies_small`, `scatter_args`), the `Agg` backend, and an autouse fixture that closes figures, and `test_utils.py` uses them instead of repeating setup |
| `16.2_test-data` | Test data: a small sample of the movies data in `tests/data/movies_sample.csv`, the script that makes it (`make_movies_sample.py`), and a `movies_sample` fixture that finds the file with `Path(__file__)` |
| `16.3_test-logger` | Test the logs: the `caplog` fixture (wrapped in a `pyap_log` fixture) captures what the modules log, with tests for the `pyap` records from `load_movies()` and `scatter_plot()` and for `configure_logging()` (`tests/test_logs.py`), and pytest's live logs (`log_cli`) show them in the console |
| `16.4_test-snapshots` | Snapshot tests: a `text_logo()` utility (docstring and doctests) exported from `pyap`, tested against the `syrupy` snapshot file `tests/__snapshots__/test_text_logo.ambr` (`uv run pytest --snapshot-update` accepts a change) |
| `17_test-modules` | Test the modules without a browser: `shiny.testserver.test_server()` tests for `var_input_server()`, `aes_input_server()`, and `scatter_display_server()` (return values with `export_test_values()`, output status, and log records), plus smoke tests for `create_app()`; `shiny>=1.8.0` is now required |
| `18_test-system` | System tests: Playwright (`pytest-playwright`, `shiny.playwright` controllers, `create_app_fixture()`) drives the root `app.py` in a browser (`tests/e2e/`, marked `e2e` and skipped by default; run with `uv run pytest -m e2e`), and `scatter_display_server()` exports the values the plot is built from with `export_test_values()` |
| `19_connect-cloud` | Deploy to Posit Connect Cloud: a `requirements.txt` exported with `uv export --no-dev --no-editable --no-hashes` (its `.` line installs `pyap` itself), the root `app.py` as the primary file, and deployment metadata (`rsconnect-python/`, `.posit/`) kept out of git |
