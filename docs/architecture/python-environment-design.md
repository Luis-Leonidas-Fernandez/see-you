# Cross-Platform Python Environment — Phase 2 Design

**Status:** phase 2 documentarily closed by user approval on 2027-01-01. This approval covers the design, not an implemented environment, successful dependency resolution or authorization to start phase 3. The user accepted uv, one dependency declaration, CPU as the default runtime device, explicit MPS/CUDA without silent fallback, differentiated installation profiles with incomplete-installation detection, model/device separation, initial PyTorch and pytest only, `package = false` subject to later packaging review, and a smoke check independent of E00. The [14 approved requirements](../requirements/initial-technical-requirements.md) and [ADRs 0001–0004](README.md) remain unchanged.

## Historical phase-2 version proposal and evidence

| Component | First implementation candidate | Rationale | Validation state |
| --- | --- | --- | --- |
| CPython | `3.13.14`; project range `>=3.13,<3.14` | Concrete patch in the candidate 3.13 series; [Python release](https://www.python.org/downloads/release/python-31314/). Standard GIL build is the initial candidate. | Published release; not installed or validated here. Check current security maintenance and availability before implementation. |
| PyTorch | `==2.10.0` | Prior audit identified CPython 3.13 wheels for the three target OS/architectures and official CPU/CUDA variants. See [technical audit](../research/cross-platform-technical-audit.md). | Package publication only; no See You resolution, install or CPU/MPS/CUDA execution. |
| pytest | `==9.0.2` | Concrete version for a small automated test suite; [PyPI metadata](https://pypi.org/project/pytest/9.0.2/) declares Python 3.10+. | Published metadata only; resolution and tests not validated. |
| uv | `0.9.18` | Concrete first candidate published on [PyPI](https://pypi.org/project/uv/0.9.18/); versions and behavior should be recorded for every lock operation. | Not run here; verify feature support, security and the exact version before phase 3. Current documentation may describe newer uv behavior. |

These are recommended starting points, not supported or validated versions. No dependency is selected for a scientific model, dataset or visualization. If security, package availability, license, resolver behavior or compatibility checks make a candidate unsuitable, stop and present the evidence before substituting it.

The remaining phase-2 draft and future-tense checks below are preserved as historical design, not current setup instructions. The phase-3 update at the end supersedes their environment implementation status.

## Dependency and packaging draft

The following TOML is a **non-executable, unvalidated design example** for a possible future root `pyproject.toml`; no such file exists in the repository as a result of this phase. `see-you`/`0.1.0` are provisional metadata, not a published package. `package = false` avoids adding a build backend until packaging is needed: uv manages dependencies but does **not** build or install the project itself. The source and test import strategy is specified below; it remains a future validation item. No build system is proposed yet.

```toml
[project]
name = "see-you"
version = "0.1.0"
description = "Research and learning for Argentine Sign Language"
requires-python = ">=3.13,<3.14"
dependencies = []

[project.optional-dependencies]
cpu = ["torch==2.10.0"]
cu128 = ["torch==2.10.0; sys_platform == 'win32' or sys_platform == 'linux'"]

[dependency-groups]
dev = ["pytest==9.0.2"]

[tool.pytest.ini_options]
pythonpath = ["src"]

[tool.uv]
package = false
conflicts = [[{ extra = "cpu" }, { extra = "cu128" }]]

[tool.uv.sources]
torch = [
  { index = "pytorch-cpu", extra = "cpu", marker = "sys_platform == 'win32' or sys_platform == 'linux'" },
  { index = "pytorch-cu128", extra = "cu128", marker = "sys_platform == 'win32' or sys_platform == 'linux'" },
]

[[tool.uv.index]]
name = "pytorch-cpu"
url = "https://download.pytorch.org/whl/cpu"
explicit = true

[[tool.uv.index]]
name = "pytorch-cu128"
url = "https://download.pytorch.org/whl/cu128"
explicit = true
```

The single declaration **file** contains the same exact Torch constraint in both mutually exclusive extras: this duplication must be kept equal and checked during review. No second `requirements.txt` is proposed. Exactly one extra must be selected for a usable environment: `cpu` for macOS and CPU-only Windows/Linux, `cu128` for a validated compatible CUDA machine. A bare sync selects neither Torch extra and **is not a successful application setup**. The CPU *runtime default* is separate from the `cpu` *installation extra*: a CUDA build may still execute on CPU.

### Incomplete-installation detection

The future setup procedure and preflight must require the operator to state **exactly one** installation profile, `cpu` or `cu128`, before synchronization. Missing or conflicting profile input, or `cu128` on macOS, is a nonzero error; only then may the approved procedure issue its matching `uv sync --locked --extra … --group dev`. Arbitrary direct invocations of uv are outside that future guard: uv itself may allow a bare sync to succeed, so a zero exit from bare sync is **not** setup acceptance.

After sync, a separate check runs in the intended project environment **without automatic synchronization**, checks that the expected interpreter/environment is in use, imports Torch and checks its version and installed build metadata against the declared profile and reviewed lock. Missing Torch, wrong version/build or environment, import failure, or missing profile is a nonzero failure. In a clean environment with no selected extra, the Torch import check therefore fails; a stale environment could still contain Torch, so import success alone cannot prove which extra was selected. Python package metadata does not reliably record the extra passed to a previous sync: retain the operator-declared profile and synchronization evidence, and do not claim the exact prior invocation can be inferred from the installed package. `torch.version.cuda` is a build clue, not proof of GPU availability or package provenance. No setup is complete until these checks pass; all are unimplemented and unvalidated.

### Source imports and future tests

The project is currently documentation-only and `src/see_you` contains no implemented Python package. When approved source modules exist, the proposed **test** configuration above adds `src` to pytest's import path. From the repository root, after the chosen profile and dev group have been synced and verified, the planned test entry point is `uv run --locked --no-sync python -m pytest`; `--no-sync` avoids silently repairing or changing an incomplete environment before the check. Pytest's `pythonpath` setting applies to pytest; it does not install the package or automatically make `see_you` importable in arbitrary Python processes.

For future ad-hoc execution from the repository root, an explicitly configured `PYTHONPATH` pointing to the absolute `src` directory can make source imports available to that process. This is a development-only path, not a distributable or production installation contract. A future `python -m see_you` entry point cannot be claimed until an actual package and `__main__` exist. Before distribution or a stable installed CLI, revisit a build backend and editable installation under ADR 0003 instead of relying on `PYTHONPATH`. Validate imports and pytest discovery on each target only after authorization. References: [uv project packaging](https://docs.astral.sh/uv/concepts/projects/config/#project-packaging) and [pytest import practices](https://docs.pytest.org/en/stable/explanation/goodpractices.html#choosing-a-test-layout).

The CPU source is explicit on Windows/Linux; the design expects the default PyPI source for the `cpu` extra on macOS, where the same macOS Torch installation can be investigated for CPU and MPS. CUDA 12.8 is an initial example from [PyTorch 2.10.0's official variants](https://pytorch.org/get-started/previous-versions/), not a statement that any available driver is compatible. macOS CUDA is outside this design. The `cu128` dependency marker is false on macOS: selecting it there could result in no Torch being installed rather than a clean failure. The future procedure **must precheck and reject** that combination; the TOML alone does not enforce it.

The [uv PyTorch guide](https://docs.astral.sh/uv/guides/integration/pytorch/) documents mutually exclusive extras and explicit indexes, and describes falling back to PyPI on macOS when a platform-specific source does not match. This draft combines those mechanisms but has **not** been resolved or installed with uv 0.9.18. `uv.lock` is intended as one universal lockfile for both extras and all target platforms, but viability, the macOS source fallback, CPU/CUDA local version identities, index availability and reproducibility remain checks for phase 3 after authorization. If the resolver cannot express or reproduce the intended choices, stop; do not silently fall back, split files or change the ADR without review. An optional future `required-environments` policy must be evaluated against actual wheels and supported libc; it is not included as an untested guarantee. See [uv project configuration](https://docs.astral.sh/uv/concepts/projects/config/).

## Planned installation and device checks — do not execute in phase 2

General prerequisites: explicit phase-3 authorization; a reviewed design and candidate versions; verified uv executable/version; access to authorized indexes; sufficient disk and memory; and no existing environment overwritten without inspection. CUDA additionally requires a supported NVIDIA GPU and compatible driver; the correct variant must be checked against official PyTorch guidance. macOS MPS requires an eligible macOS/PyTorch/hardware combination. Before applying a command, verify OS/architecture, existing files, chosen extra and driver. Stop on any mismatch.

The **first** authorized resolution would use the reviewed future configuration and candidate uv to run `uv lock`, inspect the resulting `uv.lock` and its source/variant decisions, and then test a clean install. These commands mutate the environment or repository and are **not** validation performed in this phase. After the lock is reviewed, the intended commands are:

| Target and intended Torch build | Future sync command | Future runtime choice | Required check and error handling |
| --- | --- | --- | --- |
| macOS ARM64, CPU or MPS | `uv sync --locked --extra cpu --group dev` | `cpu` by default; request `mps` explicitly. | Confirm OS/ARM64 and PyPI Torch build; check `torch.backends.mps.is_available()` before MPS. Fail clearly if requested MPS is unavailable. |
| Windows x86-64, CPU | `uv sync --locked --extra cpu --group dev` | `cpu` | Confirm OS/architecture and CPU-index build; report import/version errors. |
| Windows x86-64, CUDA 12.8 | `uv sync --locked --extra cu128 --group dev` | `cpu` by default; request `cuda` explicitly. | Verify NVIDIA GPU/driver, build identity and `torch.cuda.is_available()`; fail on an explicit unavailable CUDA request. |
| Linux x86-64, CPU | `uv sync --locked --extra cpu --group dev` | `cpu` | Confirm OS/architecture, libc and CPU-index build; report resolution/import errors. |
| Linux x86-64, CUDA 12.8 | `uv sync --locked --extra cu128 --group dev` | `cpu` by default; request `cuda` explicitly. | Verify NVIDIA GPU/driver, libc, build identity and CUDA availability; fail on an explicit unavailable CUDA request. |

`uv lock` and `uv sync` can modify files/environments; after the initial reviewed lock, `--locked` is intended to reject an out-of-date lock rather than silently updating it. uv sync is exact by default and can remove packages not selected, so **never run it against an uninspected existing environment**. See [uv lock and sync](https://docs.astral.sh/uv/concepts/projects/sync/). A missing extra, both extras, incompatible OS/architecture, unsatisfied resolver, unexpected index/build, failed import, or unavailable explicitly requested device is a stop/error condition, not an implicit fallback. The extra conflict is declared, but preflight enforcement and error behavior remain unimplemented and unverified.

For any future verification, record `python --version`, `uv --version`, `torch.__version__`, `torch.version.cuda`, OS/architecture and selected device, plus driver/runtime where applicable. Inspect the resolved lock and installed metadata to establish package source; `torch.version.cuda` alone is not proof of a working GPU. Do not log credentials. Recreate separate environments when comparing variants; a shared `.venv` must not be assumed to retain the previous variant after sync.

## Device contract and future infrastructure check

Runtime defaults to CPU regardless of whether the installed build can use CUDA. Explicit `mps`/`cuda` must report and fail on unavailability; no silent fallback. Automatic device choice is not part of the accepted initial contract. Model/scientific logic receives a device from an infrastructure boundary instead of hard-coding it; no new empty module is created speculatively.

The [approved infrastructure check](../requirements/initial-technical-requirements.md#future-infrastructure-check--specification-only) is separate from E00: small synthetic tensors, transfer, matrix operation with predeclared tolerance, finite autograd gradients, one bounded optimizer step, environment record and automated pass/fail. Accelerator checks skip only when not requested and explicitly report why; an explicitly requested unavailable accelerator fails. This is a software smoke check, not linguistic training or evidence of scientific performance.

## Traceability to approved requirements

| Requirement | Design response and future evidence |
| --- | --- |
| RF-001 | One declaration file, reviewed lock, two clean setups per claimed platform. |
| RF-002 | Explicit device contract, CPU default and observable unavailability errors. |
| RF-003 | CPU synthetic check on each platform actually claimed supported. |
| RF-004 | Explicit MPS check on recorded compatible Mac; no availability inference from wheel. |
| RF-005 | Explicit CUDA check per claimed Windows/Linux GPU and driver. |
| RF-006 | pytest dev group and controlled passing/failing test command; not implemented. |
| RF-007 | Runtime environment fields and explicit unknown/not-applicable states. |
| RNF-001 | Separate six target/backend rows in the [matrix](../requirements/platform-compatibility-matrix.md); no present support claims. |
| RNF-002 | One source file, candidate universal lock and two clean environment comparisons. |
| RNF-003 | Configuration/device choice outside scientific code; invalid values fail. |
| RNF-004 | Existing modular-monolith boundaries; no speculative modules. |
| RNF-005 | Per-platform prerequisite, sync, check and error instructions, subject to independent walkthrough. |
| RNF-006 | Commit, environment, dataset, seed, configuration, metrics and artifacts per approved traceability section. |
| RNF-007 | Same model-independent operations use injected device; backend-specific validation is recorded. |

RF-001/RNF-002 and RF-002/RF-003 are conceptual and acceptance relationships, not hard implementation cycles. Establish the declaration/lock contract first, then a minimal CPU execution and tests, then validate clean recreations; define the selection contract before exercising CPU. Existing RF-006/RF-001 and RF-007/RNF-006 references likewise represent joint acceptance or traceability relationships, not instructions to block all first steps.

## Proposed sequence and review gates

| Phase | Responsibility and real dependencies | Acceptance / review gate |
| --- | --- | --- |
| **3 — Python environment implementation** | Only after user authorization and phase-2 closure: inspect existing state; implement the approved environment foundation and validate candidate uv features, indices, versions, PyTorch variants and single-lock resolution. | Review the exact configuration and lock, source identities, incomplete-installation detection and a clean CPU setup. Stop on unresolved lock, missing wheel, unexpected source or incompatible candidate. |
| **4 — Hardware abstraction** | After the environment foundation: implement the approved device-selection contract independently of scientific model logic. CPU is the default; MPS/CUDA are explicit. | Unit-test selection and failure behavior, including unavailable explicitly requested devices, without claiming hardware validation from mocks. |
| **5 — Minimal infrastructure experiment** | After the device contract: implement the approved small synthetic infrastructure check, independent of E00. | Verify tensor transfer, matrix operation, gradients, one bounded optimizer step and environment reporting; record actual devices, failures and skips. No linguistic capability is claimed. |
| **6 — Cross-platform testing** | After the minimal check: test macOS ARM64, Windows x86-64 and Linux x86-64, and MPS/CUDA only where compatible hardware and authorization exist. | Record exact OS, architecture, driver, packages and outcomes; do not label untested combinations supported. |
| **7 — Scientific reproducibility** | After the necessary infrastructure checks: address experiment metadata, dependency state, datasets, seeds, artifacts and the distinction between environment reproducibility and numerical determinism. | Review evidence against the approved traceability criteria and record unknowns; no deterministic equality is assumed. |
| **8 — Collaborator onboarding** | After evidence and instructions exist: prepare and review reproducible onboarding for contributors on claimed supported targets. | A collaborator walkthrough identifies prerequisites, successful checks and unvalidated combinations without copying another machine's virtual environment. |

The phase numbers preserve the infrastructure scope supplied by the user; they are **not authorization** to start subsequent phases. Research on software-engineering standards is a separate cross-cutting task, not a renumbered infrastructure phase and not a change to closed phases 0 or 1. Phase 2 has been documentarily closed, but phase 3 still requires explicit user authorization, verification of candidate tool versions and security status, identification of the clean resolution/installation environment, and a plan to inspect the single-lock CPU/CUDA/macOS behavior before treating any configuration as valid. If the lock cannot be resolved without modifying existing state, or any variant maps to the wrong source, stop and report evidence; no automatic provider, version or backend substitution.

## Phase 3 implementation update — closed within approved scope

The human explicitly approved evaluating and then adopting **uv 0.13.11 + Python 3.13.18**, subject to isolated executable validation. The historical candidates above remain part of the phase-2 record; they were not silently replaced. The range stays `>=3.13,<3.14`. Official [uv advisories](https://github.com/astral-sh/uv/security/advisories) placed candidate 0.9.18 and initially installed 0.13.0 in affected ranges; 0.13.11 was outside the returned affected ranges, not a guarantee of absence of vulnerabilities. The [uv release](https://github.com/astral-sh/uv/releases/tag/0.13.11) supplies the approved [Python release](https://www.python.org/downloads/release/python-31318/). The acquired uv artifact's SHA256 was verified before isolated execution (task log L3).

One `pyproject.toml`, `.python-version` and `uv.lock` now implement the design, with `package = false`, pytest's development import path, Torch 2.10.0 and dev pytest 9.0.2. Explicit mutually exclusive cpu/cu128 profiles and public setup/non-repairing checks reject invalid inputs. PyPI supplies macOS Torch and other dependencies; explicit official PyTorch cpu/cu128 indexes supply the Windows/Linux variants. Lock source/hash inspection is not proof of installed provenance or accelerator function.

The [cookbook](../../COOKBOOK.md) owns installation instructions; the [validation record](phase-3-validation.md) owns executed commands, failures, two clean local recreations and the requirement/standards audit. Local macOS ARM64 CPU installation/import evidence does not validate numerical execution, MPS, CUDA, Windows or Linux. The universal lock resolved, but installation across all targets remains unproven. Independent verification passed, including seven tests and the equivalent-path correction. The human formally approved bounded phase-3 closure in task L7; the applicable standards audit is recorded in the validation record. Local clean recreations used available cache, not a cold cache. Full requirements with later acceptance criteria remain open. No device abstraction, tensor smoke check, E00 or phases 4–8 were implemented.
