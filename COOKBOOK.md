# Cookbook

Phase 3 adds a minimal Python environment and setup checks. Research steps below do not require dataset downloads, model execution, or training.

## Start a research cycle

1. Study the relevant section of *Deep Learning with PyTorch, Second Edition* (2026) and the applicable papers; record sources in `references/`.
2. Formulate a question and hypothesis, then document the protocol and comparison in an experiment directory using the fields in `experiments/README.md`.
3. When implementation and data are authorized, record provenance, signer-disjoint splits, configuration, seeds, hardware, metrics, results, and limitations. Keep raw data unchanged.
4. Record what was learned and any open decisions in `docs/research_log.md`; record consequential architecture decisions in `docs/adr/`.

`experiments/E00/` is planned, not executed. Do not report results until an experiment has actually run and its evidence is available.

## Python environment (phase 3)

Use verified **uv 0.13.11** on PATH and **CPython 3.13.18**. These versions replace the historical design candidates after explicit approval and isolated executable checks; the Python range remains `>=3.13,<3.14`. PyTorch `2.10.0` is the sole application dependency; pytest `9.0.2` is in the dev group. uv is the only dependency manager. The project is not packaged; pytest adds `src` to its import path, not to arbitrary Python processes.

### Setup and check

From the repository root, with no existing `.venv`:

```sh
python3.13 scripts/setup_environment.py --help
python3.13 scripts/setup_environment.py setup --profile cpu
uv run --locked --no-sync python scripts/setup_environment.py check --profile cpu
uv run --locked --no-sync python -m pytest
```

`setup` checks uv's version, runs `uv sync --locked --extra cpu --group dev`, then the separate no-sync check. Replace `cpu` with `cu128` only on Windows/Linux for the CUDA 12.8 build. Exactly one `--profile` is required. Missing, repeated, unknown profiles and macOS `cu128` exit 2 before sync. A bare `uv sync` is **not** complete setup, even if it exits zero. Profile means installation build, not runtime device selection.

`check` never synchronizes or repairs. It requires the intended virtual environment, exact Python, Torch and pytest versions, installed versions present in the reviewed lock, and Torch build matching the declared profile. It exits 1 on failure and prints `error: ...` to stderr. Success prints the checked versions/profile. No prior extra can be inferred from installed metadata; retain the declared profile and sync output. Build metadata is not proof of package provenance or accelerator availability. The inventory check only verifies that each present distribution's version occurs in the universal lock; it does not prove complete active-profile dependency closure or installed provenance. Import failures, including Torch runtime initialization errors, produce a nonzero exit with `error: ...`, not automatic repair.

Existing environments are rejected by `setup` rather than overwritten. Inspect them and use `check`, or choose a **new, absent** path via process-local `UV_PROJECT_ENVIRONMENT` for both setup and check. Do not reuse an existing user environment. Two clean isolated recreations and their inventory comparison remain parent-owned verification, not evidence supplied by one successful sync.

### Sources and lock maintenance

`pyproject.toml` is the single declaration; `uv.lock` records direct and transitive versions, sources and artifact hashes. Both mutually exclusive extras keep the same Torch constraint. macOS CPU uses PyPI (also preserving future MPS investigation); Windows/Linux CPU uses `https://download.pytorch.org/whl/cpu`, CUDA uses `https://download.pytorch.org/whl/cu128`. Both Torch indexes are explicit; other dependencies use PyPI. No NumPy or other scientific dependency is declared directly.

Only when dependency changes are authorized, run `uv lock` using the pinned Python. Inspect source identities, platform markers and wheels **before** any sync. Stop on unexpected sources, missing wheels or incompatible resolution; do not split the lock or change versions silently. Normal setup's `uv sync --locked` rejects lock drift. By contrast, `uv run --locked --no-sync` does not check lock freshness: run `uv lock --check` separately when checking consistency without synchronization. A successful no-sync preflight or pytest run is not lock-freshness evidence.

Local evidence so far: uv 0.13.11 resolved 37 lock records and `uv lock --check` passed. macOS ARM64 CPU sync installed 15 distributions with Python 3.13.18. The public `setup --profile cpu` also created a new isolated environment and passed its no-sync preflight; the six-test suite passed there. Torch import emitted a missing-NumPy warning but succeeded; no dependency was added to suppress it. Controlled CLI probes cover rejection and build/version checks, not actual Windows/Linux execution. This is not the final two-install inventory comparison, scientific evaluation, numerical execution, or Windows/Linux/MPS/CUDA validation. No phase closure or support claim follows from resolution alone.

See the [environment design](docs/architecture/python-environment-design.md), [ADR 0003](docs/adr/0003-future-dependency-management.md), and [engineering standards](docs/engineering/engineering-standards.md) for responsibility boundaries. Device selection, accelerator probes and tensor smoke tests belong to later phases.
