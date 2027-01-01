# Research log

Copy this template for each entry.

## Entry

- **Date:**
- **Concept studied:**
- **Bibliographic source:**
- **Hypothesis:**
- **Experiment:**
- **Results:**
- **Knowledge gained:**
- **Pending decisions:**

Use this log for learning and pending decisions. Keep each experiment's protocol, configuration, evidence, results, and limitations in its own directory under `experiments/`; see `experiments/README.md` for the required fields. A planned experiment has no results until it is actually executed.

## 2026-12-31 — Recovery of prior scientific research

- **Sources and learning:** Recovered the original plan, historical roadmap, research reports, and repository and B00/B01 laboratory audits. See the [Argentine models analysis](research/argentine-models-analysis.md) for evidence levels and outstanding verification.
- **Proposed decision:** [ADR 0004](adr/0004-neural-architecture-reference.md) records KeypointsModel-LSA as a preliminary reference for study, not an accepted architecture. Prioritize relevant Argentine references without assuming better performance.
- **Order of work:** The user approved the four phases in the [roadmap](roadmap.md): scientific ingestion, architectural selection, scientific and architectural cross-check, and an implementation route with an ADR presented for approval.
- **Results and limitations:** No new scientific experiment or training was performed. Historical synthetic checks are not evidence of linguistic performance. E00 remains planned and unexecuted.
- **Next:** Ingest and validate relevant papers in LLM Wiki. Do not begin neural implementation before the user approves the final architecture.

## 2027-01-01 — Cross-platform phases 0 and 1 closed

- **Decision:** The user closed research consolidation and approved the seven functional and seven non-functional [requirements](requirements/initial-technical-requirements.md), their acceptance criteria and validation methods, the [compatibility matrix](requirements/platform-compatibility-matrix.md), scientific reproducibility fields and the future infrastructure check independent of E00.
- **Evidence:** The user reported independent GitHub comparisons of the four audited revisions against `main` as identical on 2027-01-01. The [technical audit](research/cross-platform-technical-audit.md) retains that time-bound report and the separate failed `git ls-remote` DNS attempt.
- **Limitations:** Documentary approval does not establish installation, dependency resolution, CPU, MPS, CUDA or platform validation. Python 3.13 and PyTorch 2.10.0 remain candidates. Phase 2 remains pending explicit authorization.
- **Pending for phase 2:** Clarify conceptual relationships, implementation dependencies and execution order for RF-001/RNF-002 and RF-002/RF-003. Keep this infrastructure plan separate from the scientific roadmap and ADR 0004. No experiment or implementation was performed.

## 2027-01-01 — Cross-platform phase 2 documentarily closed

- **Decision:** The user approved the [Python environment design](architecture/python-environment-design.md): uv, one dependency declaration, initial PyTorch and pytest, CPU default, explicit MPS/CUDA without silent fallback, installation profiles and incomplete-installation detection, and device-independent scientific logic. `package = false` is initially accepted, subject to later packaging review. The 14 approved requirements and infrastructure phases 3–8 remain unchanged.
- **Limitations:** Python, PyTorch, pytest, uv and CUDA 12.8 are candidates pending validation. The single-lock hypothesis must be checked during phase 3, and installation profiles require evidence of packages actually resolved and installed. No platform or accelerator is supported or validated yet.
- **Next:** Phase 3 requires separate user authorization. Software-engineering standards research remains an independent cross-cutting task; the scientific roadmap and E00 remain separate. No dependency resolution, installation, code implementation or experiment was performed.

## 2027-01-01 — Engineering standards research completed

- **Decision:** The user approved [Engineering Standards v1.0](engineering/engineering-standards.md), including its 41 rules and correspondence with R01–R40. Application follows each rule's scope, classification and timing; conditional rules apply when their condition is met, subject to authorized exceptions.
- **Scope:** The independent, cross-cutting software-engineering research is complete. Approval does not alter the ADRs or the 14 approved technical requirements, authorize phase 3, or imply that tools were installed or experiments executed.
