# ADR 0003: Future dependency management

- **Status:** Accepted as a future adoption policy; not yet implemented
- **Context:** No Python dependencies or runnable project code exist. The target is Apple Silicon with CPU and MPS, while future CUDA compatibility is desirable.
- **Decision:** Prefer `uv` when the first concrete Python functionality needs a reproducible environment. At that point, evaluate a supported Python version and define dependencies once in `pyproject.toml`, use a `.python-version`, and generate and maintain `uv.lock`. Introduce dependency groups only for demonstrated responsibilities; avoid a duplicate `requirements.txt` source of truth.
- **Adoption conditions:** Identify the actual functionality and minimum dependencies; verify the chosen Python and PyTorch versions and installation guidance for the target macOS hardware; check CPU and MPS behavior on the actual machine; document any CUDA-specific installation and verify it when suitable hardware is available. Preserve and validate any existing environment before migration.
- **Consequences:** There is no reproducible installed environment or verified accelerator support yet. Delaying setup avoids speculative dependencies, but environment setup will be required before executable work.
