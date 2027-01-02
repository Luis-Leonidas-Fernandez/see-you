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

## Phase 3 — closed within approved bounded scope (human approval, task L7)

- **Decision and sources:** Explicit human approval replaced historical candidates with uv 0.13.11 and Python 3.13.18 after official release/security review; see the [design update](architecture/python-environment-design.md#phase-3-implementation-update--closed-within-approved-scope). No new architecture, speculative tool or scientific dependency was adopted.
- **Observed software evidence:** Execution worker recreated two isolated macOS ARM64 CPU environments; inventories matched all 15 packages and the active lock closure. Lock checks, imports and uv pip check passed. Historical T4: six tests passed in 2.61 s; parent spot-check six in 2.65 s. The initial independent attempt was partial due to network/cache guards; that is historical, not outstanding. Subsequent whole-install independent verification passed 25 commands, equal 15-package inventories and six tests in 2.57 s on the preceding candidate. Current equivalent-path correction: independent targeted verification passed 18 CLI invocations and seven tests in 2.67 s; parent separately observed seven passing in 2.74 s. These are recorded results, not new executions.
- **Errors and limits:** A wrong executable path failed before installation; an export parser initially mistook indented comments for requirements. Both corrections and the nonfatal missing-NumPy warning are retained in the [validation record](architecture/phase-3-validation.md), which owns exact commands and results. Clean environment recreation reused cache; cold-cache network access, numerical execution and all accelerators/other platforms remain unproven.
- **Boundaries:** E00, ADRs, approved requirements and standards are unchanged by this documentation task. No LLM Wiki tool was called. Engram normal operation is explicitly authorized by L2; this is not a zero-memory-write claim. Historically, the implementation worker performed no global edits, commits, push, formal closure or phase-4 work; L7 subsequently authorized bounded phase-3 closure.
- **Follow-up evidence:** Parent-authorized temporary pytest fixtures demonstrated the documented runner's exits: one pass returned 0 and one intentional assertion failure returned 1, both with empty stderr. Config/lock/Engram-config hashes and the 15-distribution inventory were unchanged. Installed metadata/license files and official versioned uv/Python license texts were inspected; the [validation record](architecture/phase-3-validation.md#t5-follow-up--installed-licenses-and-controlled-runner-exits) owns commands, the 15-package license table and raw-evidence locations. Top-level licenses do not exhaust Torch/setuptools/managed-Python bundled terms; ES-I03 is met for current bounded unmodified local use, with no observed blocker. Artifact-specific assessment before future binary redistribution remains conditional, not redistribution approval or legal assurance.
- **Closure:** The human formally approved phase 3 in L7 after accepted technical review and independent verification; R2-001/R3-001 stale-status advisories are resolved by this separate documentation task, without reopening technical review. One lockfile serves explicit mutually exclusive `cpu`/`cu128` profiles; Torch 2.10.0 and pytest 9.0.2 are installed. Applicable standards are met within bounded scope, or conditional not triggered / not yet applicable according to timing. Future collaborator understanding is not inferred. The 14 requirements remain unchanged; full acceptance requiring later phases is not closed. Phases 4–8 remain not started. Installation instructions belong to the [cookbook](../COOKBOOK.md); no scientific experiment or result is claimed.
