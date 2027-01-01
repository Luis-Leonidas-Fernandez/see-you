# Cross-Platform Infrastructure: Technical Audit

**Status:** phase 0 closed by user approval on 2027-01-01; this remains an evidence snapshot, not a platform support claim. No See You package was installed and no tests, neural training or accelerator validation were executed. See the [literature review](cross-platform-literature-review.md), [approved requirements](../requirements/initial-technical-requirements.md), and [compatibility matrix](../requirements/platform-compatibility-matrix.md).

## Source traceability

The four revisions below were resolved through read-only GitHub metadata; cited files were inspected at those revisions. This corrects an earlier investigation that could only access mutable `main` views. The references describe third-party projects, not See You's environment.

On 2027-01-01, a further anonymous `git ls-remote <public HTTPS URL> HEAD` was attempted for each of the four repositories, with interactive prompts and credential helpers disabled. All four returned exit 128 because `github.com` could not be resolved from the command environment. Consequently, **current remote HEAD was not independently verified by Git**; the previously resolved immutable revisions below are historical audit boundaries, not claims about current branch tips. The read-only GitHub connector subsequently returned the first four lines and blob identity for one file at each of those exact revisions: B022 `pyproject.toml`, Ultralytics `.github/workflows/ci.yml`, B041 `pyproject.toml`, and B008 `pyproject.toml`. This confirms those exact revision/path references were accessible through that connector; it does not re-audit complete files or establish current HEAD. No repository was cloned.

### Independent comparison reported by the user

The user reported an independent GitHub connector comparison performed on **2027-01-01** between each revision below and its repository's `main`: `status: identical`, `ahead_by: 0`, `behind_by: 0` in all four cases. This record preserves that externally obtained result as reported; the comparison was not repeated during closure. The links are live comparisons against mutable `main`, not immutable receipts, and may later show a different result. The DNS failure of the separate `git ls-remote` attempt above remains unchanged and was not a successful Git verification.

| Repository | Reported revision | GitHub comparison |
| --- | --- | --- |
| rasbt/reasoning-from-scratch | `17f2add470e11508ade0845d4397009bc1aa298d` | [Revision to main](https://github.com/rasbt/reasoning-from-scratch/compare/17f2add470e11508ade0845d4397009bc1aa298d...main) |
| ultralytics/ultralytics | `7dae99be982be0a57a6472e5677d9f82a01cdadf` | [Revision to main](https://github.com/ultralytics/ultralytics/compare/7dae99be982be0a57a6472e5677d9f82a01cdadf...main) |
| deep-learning-with-pytorch/dlwpt-code-2e | `d220a257c3f8b8800c8980355400f544f0a9fd44` | [Revision to main](https://github.com/deep-learning-with-pytorch/dlwpt-code-2e/compare/d220a257c3f8b8800c8980355400f544f0a9fd44...main) |
| PacktPublishing/LLM-Engineers-Handbook | `28a1ca0cfaaafb6fcccbc872cfe2487dc1185bc8` | [Revision to main](https://github.com/PacktPublishing/LLM-Engineers-Handbook/compare/28a1ca0cfaaafb6fcccbc872cfe2487dc1185bc8...main) |

| Source | Verified revision and files | Relevant observation | Limit |
| --- | --- | --- | --- |
| B022: `rasbt/reasoning-from-scratch` | [`17f2add470e11508ade0845d4397009bc1aa298d`](https://github.com/rasbt/reasoning-from-scratch/commit/17f2add470e11508ade0845d4397009bc1aa298d); [pyproject](https://github.com/rasbt/reasoning-from-scratch/blob/17f2add470e11508ade0845d4397009bc1aa298d/pyproject.toml), [uv.lock](https://github.com/rasbt/reasoning-from-scratch/blob/17f2add470e11508ade0845d4397009bc1aa298d/uv.lock), [setup](https://github.com/rasbt/reasoning-from-scratch/blob/17f2add470e11508ade0845d4397009bc1aa298d/ch02/02_setup-tips/python-instructions.md), [device selector](https://github.com/rasbt/reasoning-from-scratch/blob/17f2add470e11508ade0845d4397009bc1aa298d/reasoning_from_scratch/ch02.py) | Group `dev`, optional dependencies and environment markers; setup describes Torch 2.10 and no `.python-version`; selector considers CUDA, MPS, XPU and CPU. | Its Linux `aarch64` CUDA index condition is not automatic GPU detection and does not cover Linux x86-64. |
| Ultralytics | [`7dae99be982be0a57a6472e5677d9f82a01cdadf`](https://github.com/ultralytics/ultralytics/commit/7dae99be982be0a57a6472e5677d9f82a01cdadf); [CI](https://github.com/ultralytics/ultralytics/blob/7dae99be982be0a57a6472e5677d9f82a01cdadf/.github/workflows/ci.yml), [pyproject](https://github.com/ultralytics/ultralytics/blob/7dae99be982be0a57a6472e5677d9f82a01cdadf/pyproject.toml) | Main OS test matrix installs a CPU backend; separate GPU jobs and conditional dependencies are declared. | Job coverage differs; this does not establish MPS support or a suitable See You dependency set. |
| B041: `dlwpt-code-2e` | [`d220a257c3f8b8800c8980355400f544f0a9fd44`](https://github.com/deep-learning-with-pytorch/dlwpt-code-2e/commit/d220a257c3f8b8800c8980355400f544f0a9fd44); [pyproject](https://github.com/deep-learning-with-pytorch/dlwpt-code-2e/blob/d220a257c3f8b8800c8980355400f544f0a9fd44/pyproject.toml) | Poetry and Python `^3.10`; inspected project dependency list does not explicitly declare Torch. | Do not infer lock/requirements equivalence or accelerator validation. |
| B008: `LLM-Engineers-Handbook` | [`28a1ca0cfaaafb6fcccbc872cfe2487dc1185bc8`](https://github.com/PacktPublishing/LLM-Engineers-Handbook/commit/28a1ca0cfaaafb6fcccbc872cfe2487dc1185bc8); [pyproject](https://github.com/PacktPublishing/LLM-Engineers-Handbook/blob/28a1ca0cfaaafb6fcccbc872cfe2487dc1185bc8/pyproject.toml), [.python-version](https://github.com/PacktPublishing/LLM-Engineers-Handbook/blob/28a1ca0cfaaafb6fcccbc872cfe2487dc1185bc8/.python-version) | Python `~3.11`, `.python-version` 3.11.8, Torch 2.2.2, Poetry groups. | Project-specific versions are examples, not recommendations for See You. |

## Declared workflows versus observed third-party runs

At B022 revision `17f2add…`, [macOS](https://github.com/rasbt/reasoning-from-scratch/blob/17f2add470e11508ade0845d4397009bc1aa298d/.github/workflows/tests-macos.yml) and [Windows](https://github.com/rasbt/reasoning-from-scratch/blob/17f2add470e11508ade0845d4397009bc1aa298d/.github/workflows/tests-windows.yml) declare Python 3.13, `SKIP_EXPENSIVE=1`, dev-group sync and pytest. In this revision Windows installs uv with `python -m pip install uv`: an earlier mutable web view showed a different command and is superseded for this revision. The workflows do not establish MPS or CUDA use.

GitHub metadata reported successful push runs for this revision: [Linux](https://github.com/rasbt/reasoning-from-scratch/actions/runs/52356847399), [Windows](https://github.com/rasbt/reasoning-from-scratch/actions/runs/52356847425), and [macOS](https://github.com/rasbt/reasoning-from-scratch/actions/runs/52356847457). This is evidence of those third-party jobs, not a See You installation, accelerator result or proof of the runner's effective architecture.

For Ultralytics revision `7dae99b…`, the [observed run](https://github.com/ultralytics/ultralytics/actions/runs/53100717520) reported successful Windows, macOS and Ubuntu Python 3.13 test jobs and a GPU job; AMD GPU, Conda and NVIDIA Jetson jobs were skipped. It does not establish MPS execution or target architecture. The queried B008/B041 push-run lists were empty; an empty result is not a failed or successful test.

## Candidate versions and official documentation

Python 3.13 plus PyTorch 2.10.0 is **one candidate for future investigation**, not a decision. [PyPI's Torch 2.10.0 file listing](https://pypi.org/project/torch/2.10.0/#files) lists CPython 3.13 wheels tagged macOS 11+ ARM64, Windows x86-64, and Linux x86-64 manylinux with glibc 2.28+. The [PyTorch previous-versions guide](https://pytorch.org/get-started/previous-versions/) documents 2.10.0 installation variants, including CPU and CUDA indexes for Linux/Windows. Publication does not prove resolution of all project dependencies, successful installation, driver compatibility, MPS/CUDA availability or execution.

Official guidance: [Python venv](https://docs.python.org/3/library/venv.html) describes environments as recreatable, not generally portable copies; [uv lock/sync](https://docs.astral.sh/uv/concepts/projects/sync/) distinguishes resolution from environment synchronization; [uv required environments](https://docs.astral.sh/uv/reference/settings/#required-environments) addresses wheel availability, not runtime behavior; [PyTorch MPS](https://pytorch.org/docs/stable/notes/mps.html) and [reproducibility](https://pytorch.org/docs/stable/notes/randomness.html) must be consulted for the actual selected version; [Actions matrices](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations) create job variations, not guaranteed successes.

## Resolved and pending

| Question | Status | Consequence |
| --- | --- | --- |
| Source identity and immutable links for four priority repositories | Previously resolved for the listed revisions; one file per revision re-accessed. User reports identical GitHub comparisons with `main` on 2027-01-01. | `git ls-remote` could not resolve GitHub; the reported comparison is time-bound and current remote HEAD has not been rechecked during closure. |
| B022 macOS/Windows workflow content and third-party run conclusions | Observed for the pinned revision. | Expensive cases were skipped; accelerator and actual runner architecture are not established. |
| Third-party CPU/GPU separation | Observed in pinned Ultralytics workflow and run. | Not evidence of See You support or MPS validation. |
| Candidate PyTorch wheels | Published for the exact Python 3.13/Torch 2.10.0 combinations in the matrix. | No install, execution, full dependency resolution or accelerator test was performed. |
| Scientific reproducibility across devices | Pending. | Environment reproducibility, experimental reproducibility and numerical determinism must remain separate claims. |
| Python/PyTorch final versions, drivers, operation support and memory | Pending. | Select only after concrete functionality and authorized tests; no platform is yet supported. |
| Original external report completeness and inaccessible library details | Partial. | The [literature review](cross-platform-literature-review.md) preserves recovered locators and explicitly marks unvalidated material. |

Existing [ADR 0001](../adr/0001-modular-monolith.md), [ADR 0002](../adr/0002-data-and-experiment-boundaries.md), [ADR 0003](../adr/0003-future-dependency-management.md), and proposed [ADR 0004](../adr/0004-neural-architecture-reference.md) remain unchanged. Do not copy third-party configurations as decisions for this repository.
