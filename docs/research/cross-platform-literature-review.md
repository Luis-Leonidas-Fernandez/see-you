# Cross-Platform Infrastructure: Literature Review

**Status:** research consolidation for phases 0–1; no environment has been implemented or validated. This document preserves the earlier LLM Wiki consultation as a guide to study, not a full scientific validation of the library. See the [technical audit](cross-platform-technical-audit.md), [proposed requirements](../requirements/initial-technical-requirements.md), and [compatibility matrix](../requirements/platform-compatibility-matrix.md).

## Scope and evidence levels

The earlier read-only consultation of LLM Wiki's `biblioteca-ia` reported 42 inventoried books among 43 PDFs, with inventories in progress. Structural inventory, excerpts read, search matches, and scientific validation are distinct: an absent indexed concept does not establish absence from a book. Page numbers below are PDF physical pages unless explicitly marked printed. Section identifiers are inventory identifiers, not proof of evaluated knowledge. The information is a snapshot, not a claim that the library remains unchanged.

| Book and inventory ID | Recovered locator and evidence | Application to See You | Limitation |
| --- | --- | --- | --- |
| B022, Sebastian Raschka, *Build a Reasoning Model (From Scratch)*, 2026, edition not recorded | `B022-C002-S002`, ch. 2 §2.2, PDF 45–47, printed 20–22; direct excerpt on Python environments, pip and uv. PDF 55 has a device-selection search match. | Study environment and accelerator concepts before selecting versions. | The selector was not run; a book example does not prove platform support. |
| B008, Iusztin and Labonne, *LLM Engineer's Handbook*, 2024, edition not recorded | `B008-C002-S001-S001`, PDF 56–57, printed 27–28, Poetry and lockfiles; `B008-C011-S002-S005`, PDF 453–456, Docker; `B008-C011-S003-S003-S001`, PDF 467–470, CI; `B008-C012-S006`, PDF 502–503, reproducibility. | Separate requirements from resolution and study build/test workflows. | Poetry examples and a container example are not an implementation contract for uv or MPS. |
| B018, Gift and Deza, *Practical MLOps*, 1st ed., 2021 | `B018-C001-S005-S002`, PDF 34–36, Actions; `B018-C003-S001`, PDF 106–113, containers. A small pytest example was recovered from PDF 31–35. | Learn test automation and environment isolation. | Historical Python and Actions versions must not be copied uncritically. |
| B005, Chip Huyen, *Designing Machine Learning Systems*, 1st ed., 2022 | `B005-C010-S002-S002`, PDF 326–327, printed 306–307, environment standardization; `B005-C010-S002-S003`, PDF 328–330, printed 308–310, containers. | Understand environmental drift and reproducibility. | Historical platform examples are not evidence about this Mac. |
| B041, Huang et al., *Deep Learning with PyTorch*, 2nd ed., 2026 | `B041-C003-S010-S001`, PDF 95, printed 65, tensor device; direct excerpt mentions MPS. | Study device movement and PyTorch fundamentals. | Device availability does not prove operator, numerical or memory compatibility. |
| B011; B014; B042 | Search matches on device selection (B011 PDF 453; B014 PDF 656) and numerical differences (B042 PDF 246). | Locate material for follow-up study. | Matches were not comprehensively read or independently validated. |
| B021; B020 | Search matches on dataset manifests and hashes (B021 PDF 38–39) and deterministic systems testing (B020 PDF 410–411). | Explore provenance and test design. | Systems determinism is not proof of deterministic ML training; examples require full reading. |

## Coverage and gaps

| Area | Evidence recovered | Status and next verification |
| --- | --- | --- |
| Python environments, dependency declarations and locks | B022 and B008 | Partial: contrast Python versions, platform markers, optional groups, wheels and current uv documentation. |
| OS/architecture portability and native binaries | B005 and B022 | Partial: no evidence yet proves all three target platforms. |
| Devices and numerical behavior | B041; search matches in B022, B011, B014 and B042 | Partial: availability checks do not validate all operations or numerical equivalence. |
| Tests, CI and containers | B008, B018 and B005 | Partial: review current Actions and accelerator access; historical examples can age. |
| Experiment provenance | B008, B005 and a B021 search match | Partial: define and verify the records specified in the requirements, including datasets and checkpoints. |

The earlier source list did not show *Hypermodern Python Tooling*, *Publishing Python Packages*, *Machine Learning Engineering with Python* (2nd ed.), *Machine Learning in Production*, or *Building AI Systems with Python* by those exact titles. The search was not exhaustive across aliases or other stores. Do not infer that they are absent everywhere or automatically ingest them; reconsider additional bibliography only after a specific remaining gap is established.

## Study route and current references

Study B022 §2.2 and B008's dependency section; then B005 on environment drift, B041 on devices, B018/B008 on tests and CI, and the reproducibility and provenance sections. Compare the book examples with current [Python virtual environments](https://docs.python.org/3/library/venv.html), [uv project layout](https://docs.astral.sh/uv/concepts/projects/layout/), [uv lock and sync](https://docs.astral.sh/uv/concepts/projects/sync/), [PyTorch reproducibility](https://pytorch.org/docs/stable/notes/randomness.html), and [GitHub Actions matrices](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations). A virtual environment is recreated on the destination machine; it is not a portable archive. None of these references authorizes an installation or changes [ADR 0003](../adr/0003-future-dependency-management.md).
