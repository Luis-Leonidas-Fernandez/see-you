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
- **Closure:** The human formally approved phase 3 in L7 after accepted technical review and independent verification; R2-001/R3-001 stale-status advisories are resolved by this separate documentation task, without reopening technical review. One lockfile serves explicit mutually exclusive `cpu`/`cu128` profiles; Torch 2.10.0 and pytest 9.0.2 are installed. Applicable standards are met within bounded scope, or conditional not triggered / not yet applicable according to timing. Future collaborator understanding is not inferred. The 14 requirements remain unchanged; full acceptance requiring later phases is not closed. At that phase-3 closure, phases 4–8 had not started; the phase-4 entries below record subsequent progress. Installation instructions belong to the [cookbook](../COOKBOOK.md); no scientific experiment or result is claimed.

## Phase 4 — approved research and initial proposed hardware design (historical)

- **Sources:** User-approved static research (Engram #6200 / task L3), consolidated in the [hardware audit](research/hardware-abstraction-audit.md); no fresh investigation or upstream execution in this design task.
- **Prepared:** [Proposed hardware contract](architecture/hardware-abstraction-design.md), alternatives, minimal diagnostics, all-14-requirement contribution mapping and planned mock acceptance/TDD sequence. CPU default and explicit unavailable errors preserve the approved environment contract.
- **Pending review:** Input grammar, CUDA logical-zero normalization, exception wording, diagnostics and inherited-MPS-flag strict rejection versus warning. Current environment cannot certify registration-time fallback state; built-in CPU operator fallbacks prevent a universal native-MPS-only guarantee.
- **Limits:** Design is not definitive adoption. No source/tests, dependency/configuration changes, hardware execution, training or E00; no scientific results. Phase 3 remains closed within its approved scope; hardware implementation and phase 5 have not started. Human design review and explicit implementation authorization come next (subsequently granted in task L5).

## Phase 4 — approved selector implemented, review pending (historical pre-L8)

- **Implemented:** Public `see_you.hardware.resolve_device` with CPU default, explicit logical CUDA indices, canonical ASCII grammar, built-in diagnostics and strict observed MPS fallback policy. No configuration writes or tensor operations.
- **Evidence:** [Validation record](architecture/hardware-abstraction-validation.md) owns actual RED/GREEN runs: 75 new mocked tests and all seven original setup tests pass, 82 total in 3.76 s. Known missing-NumPy warning retained without dependency change.
- **Learning:** Selection descriptors are not placement or workload proof. Current environment does not reconstruct native load-time fallback state; CUDA queries can initialize drivers and affect fork safety.
- **Independent verification:** Parent-supplied T5 receipts report 82 candidate tests passed in 3.81 s, seven baseline tests in 2.75 s and 15 scratch contract probes in 0.89 s; no blockers. All 35 protected tracked files were unchanged and all 11 candidate payload files byte-identical. Parent separately observed 82 passed in 4.05 s. The validation record preserves initial invocation/scratch-fixture errors as harness issues, not candidate defects; no new repository tests were added.
- **Pending:** Human review and parent-owned native outside-view disposition; neither is claimed complete here. No formal phase-4 closure, accelerator validation, phase 5, E00, commit or push.

## Phase 4 — formally closed within approved bounded scope (human approval, task L8)

- **Decision:** L8 accepts the hardware package, public `see_you.hardware.resolve_device` contract and tests and explicitly authorizes bounded closure. The [approved design](architecture/hardware-abstraction-design.md) records the actual root/package initialization and internal `device.py` boundary.
- **Evidence:** The [validation record](architecture/hardware-abstraction-validation.md) owns historical RED/GREEN, 75 phase-4 cases / 82 accumulated passes, independent T5 verification, native approval and the scoped 14-requirement / 41-standard dispositions. Earlier harness errors and attempts remain historical, not rerun. The [six pinned upstream audits](research/hardware-abstraction-audit.md) remain the historical research snapshot; R2-001 stale proposal status is resolved documentarily, without fresh research or repeat review.
- **Accepted limitation / open backlog:** Conservative MPS rejection includes all present nonliteral-`0` values, including unknown values. It does not certify Torch load-time effective state or exclude internal operator CPU fallbacks. [Diagnostic precision remains OPEN, minor and nonblocking](architecture/hardware-abstraction-validation.md#open-nonblocking-improvement); code, tests and messages remain unchanged.
- **Boundaries:** Phase 3 remains closed. No CPU numerical or MPS/CUDA workload validation, complete later-phase requirement acceptance, industrial certification or future collaborator understanding is inferred. Dependency/license and future binary redistribution conditions remain intact. Phases 5–8 and E00 remain unstarted/unexecuted; no commit or push is authorized. This entry consolidates existing approved evidence only.


## Phase 5 — bounded infrastructure smoke implemented; human review pending (historical pre-L8)

- **Sources/protocol:** Approved research 6210 reused without new research, Wiki calls or external code copies. [Canonical infrastructure record](architecture/infrastructure-smoke.md) owns source pins, book sections, analytic proof, fixed tolerances, commands and traceability.
- **Observed software results:** Historical candidate: 21 new cases and 82 unchanged original cases passed, 103 total in 4.91 s. Final candidate: 29 new cases plus 82 unchanged originals, 111 passed in 5.03 s; focused 29 passed in 2.24 s after hardware-record RED (3 failed/26 passed). Added infinity and dedicated gradient shape/dtype rejection coverage. Functional RED/GREEN and the observed MPS descriptor correction are retained in the canonical record.
- **Actual hardware evidence:** CPU and MPS bounded chains pass with separate ignored receipts; not a benchmark, scientific evaluation, universal native-MPS claim or CUDA validation. Final -04 receipts record Darwin 25.5.0/arm64, Python 3.13.18/Torch 2.10.0 and Apple M4 Pro from the narrow Darwin sysctl CPU-brand query. RAM remains supplied context. Earlier receipts preserved. Existing missing-NumPy warning retained.
- **Boundaries/next:** IMPLEMENTED, functional verification passed, human review pending; no formal phase-5 closure, commits, push, phase 6, E00 or neural implementation. Full future requirement acceptance remains open.

## Phase 5 — human-approved S13–S14 corrections verified (historical pre-L8)

- **Changes:** Three tensor factories explicitly use CPU without changing the global default. CUDA metadata distinguishes Torch's compiled build from unqueried effective runtime and driver; no collectors or dependencies added.
- **Observed software evidence:** Before the source fix, focused RED: four failed / 28 passed in 2.25 s (default-device mismatch, two runtime-label cases, CLI key set). GREEN: 32 passed in 2.23 s; full suite: 114 passed in 4.91 s, including the unchanged original 82. One existing NumPy warning retained. The isolated meta-default test proves successful CPU execution and preservation, restoring the prior default in finally; scoped CUDA-version patches also restore their prior value.
- **Actual evidence:** New CPU and MPS correction receipts both exit 0 with ten checks passed, unchanged fixed references and tolerances. Build is `not applicable`; runtime and driver are `unknown/not queried`. The [canonical correction proof](architecture/infrastructure-smoke.md#s13s14-bounded-correction-proof) owns commands, receipt paths and limitations. Prior 111-test results and hardware receipts remain historical.
- **Boundaries:** Only the two approved corrections; no renewed research, scientific evaluation, CUDA hardware validation, review approval, formal closure, commit, push or phase 6.

## Phase 5 — formally closed within approved bounded scope (human approval, task L8)

- **Decision:** The human approved formal bounded closure after reviewing code, tests, documentation and the two accepted corrections. The [canonical closure record](architecture/infrastructure-smoke.md#formal-bounded-closure) links task L8 and owns accepted evidence, scoped standards disposition and remaining limitations. Earlier phase-5 entries are historical checkpoints, not current pending closure.
- **Evidence:** Existing post-correction software and real CPU/MPS receipts are accepted; no functional tests, hardware probes or research were repeated for this documentary closure. Earlier RED/GREEN, 103/111-test results, initial MPS failure/fix and correction receipts remain intact.
- **Limitations:** Native assessment remains controller-blocked, not approved and without a verdict; human closure consciously preserves this limitation. CUDA/Windows/Linux remain unvalidated; MPS placement is not native-only certification. No scientific neural-network or Transformer validation, full future 14-requirement acceptance or future collaborator understanding is inferred.
- **Delivery boundary:** Commit and normal push to origin/main are authorized, not claimed completed. Parent owns delivery and will record proof in Engram. Phases 6–8 are not started or authorized; E00 remains planned and unexecuted.
