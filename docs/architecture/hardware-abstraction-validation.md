# Hardware resolver — approved implementation and bounded closure

The approved selector is implemented and software-tested through `see_you.hardware`.
Independent T5 technical verification **passed with no blockers** and native review was approved/acknowledged. Human approval in [task L8](../../odd/tasks/phase-4-hardware-design.md#l8--phase-4-closure-authorization-verbatim) accepts the package, public contract and tests and **formally closes phase 4 within its approved bounded scope**. Phase 5 and E00 have not started. No CPU numerical or MPS/CUDA workload execution is validated. All execution results below are historical receipts, not reruns during closure.

## Reproduce the observed checks

The original implementation-worker pytest invocations used the following exact shell prefix and suffix;
`ARGS` in the evidence table identifies the literal suffix appended to the prefix.
The existing project `.venv` was used without synchronization or repair.

```sh
ROOT=/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e; HOME="$ROOT/home" TMPDIR="$ROOT/tmp" UV_CACHE_DIR="$ROOT/cache" UV_PYTHON_INSTALL_DIR="$ROOT/python" UV_OFFLINE=true UV_PYTHON_DOWNLOADS=never PYTHONDONTWRITEBYTECODE=1 "$ROOT/uv/uv" run --locked --no-sync python -m pytest
```

Observed Python 3.13.18, Torch 2.10.0, pytest 9.0.2; approved uv path exists.
Checks ran sequentially in the foreground, each bounded to 30 seconds.

| Step | ARGS | Exit / stdout summary / pytest time |
| --- | --- | --- |
| Public boundary RED | `tests/test_hardware.py` | 2; missing `see_you.hardware`, 0 collected/1 error; 1.13 s. This evidence applies only to the initially absent public boundary. |
| Harness correction | `tests/test_hardware.py` | 2; pytest reserves parameter name `request`; 1 collection error, 0.91 s. Renamed test parameter to `value`; not behavior RED. |
| Public boundary GREEN | `tests/test_hardware.py` | 0; 4 passed, 0.90 s. |
| Type/grammar RED | `tests/test_hardware.py` | 1; 23 failed/4 passed, 0.94 s; missing TypeError/ValueError on working import. |
| Type/grammar GREEN | `tests/test_hardware.py` | 0; 27 passed, 0.91 s. |
| Requested backend RED | `tests/test_hardware.py` | 1; 36 failed/39 passed, 1.06 s; wrong CPU descriptors or missing exceptions. |
| Requested backend GREEN | `tests/test_hardware.py` | 0; 75 passed, 1.00 s. |
| Preservation strengthening | `tests/test_hardware.py` | 0; 75 passed, 0.91 s. |
| Original phase 3 | `tests/test_setup_environment.py` | 0; 7 passed, 2.67 s. |
| Complete suite | no suffix | 0; 82 passed, 3.76 s. |

Mocked selector runs and the suite emitted one known missing-NumPy Torch import warning;
it is not an accelerator query or dependency-change justification. The original
seven-test run had no warning. No separate stderr text was reported by the runner;
its output combines stdout/stderr, so stream separation is not independently proven.

### Rule-to-test evidence

- Root import, public export and CPU: initial RED/GREEN above; subprocess asserts
  empty output and absence of Torch after importing only `see_you`.
- Types and exact canonical ASCII syntax: 5 type and 18 malformed-string cases
  failed with DID NOT RAISE before validation; all pass with exact message checks.
- CUDA: six descriptor/boundary cases and two unavailable cases failed before
  backend implementation. Tests now check logical zero, valid indices, zero visible
  devices, upper boundary/higher indices, exact errors and availability/count order.
- MPS: 18 build/runtime/flag combinations failed before implementation. Now check
  flag-first rejection, build short circuit, runtime failure, success and exact messages.
- Flag irrelevance: CPU cases already passed; six CUDA cases failed on the old CPU
  result, then passed. All missing/0/1/empty/false/other values remain unchanged.
- Unexpected failures: all four query sites originally failed to propagate the
  injected exception; now preserve the same exception instance without fallback.
- Every case inherits forbidden query/setter/allocation mocks and environment
  preservation checks; TF32/cuDNN sentinels additionally verify direct attribute
  preservation. Preservation is a passing invariant, not a manufactured RED.

No shared phase-3 code changed, so no sibling-command differential was needed.
Protected SHA256 values remain:

```text
b64d435bce0201f5440a4d6ac8848ad16ad198f64250576c79bca9b1012f3693 tests/test_setup_environment.py
7c5519a85e098f7dd4fdb7dded45bf6997026d4aecb39db7e2df19014f10b0f4 scripts/setup_environment.py
```

## Independent T5 verification and parent confirmation

The following are parent-supplied observed receipts, not new executions by this
documentation worker. T5 completed with **no blockers**. Source organization,
grammar and repository tests remain frozen at the verified candidate.

The independent verifier used the same approved executable. Exact command bodies
and working directories were reported as follows; these shell variables identify
the paths, not new environments or instructions to recreate them:

```sh
U=/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e/uv/uv
S=/private/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/galZ7B4P/tmp.HTkoTwXrhI
cd "$S/work"
"$U" run --locked --no-sync python -m pytest
cd "$S/baseline"
"$U" run --locked --no-sync python -m pytest tests/test_setup_environment.py
cd "$S/work"
"$U" run --locked --no-sync python -m pytest tests/test_verifier_contract.py
```

| Observation | Final result |
| --- | --- |
| Isolated candidate complete suite | Exit 0; 82 passed in 3.81 s; one known missing-NumPy warning. |
| Baseline original tests | Exit 0; seven passed in 2.75 s. |
| Independent scratch contract probes | Exit 0; 15 passed in 0.89 s. |
| Protected tracked files | All 35 unchanged. |
| Candidate payload | All 11 files byte-identical to the supplied candidate. |
| Parent complete-suite confirmation | Exit 0; 82 passed in 4.05 s, using the approved project runner. |

The scratch probes include omitted-default invocation, signature checks,
additional malformed types and indexed CUDA ignoring the MPS flag. They are
independent evidence, not new repository tests or a request to expand the suite.

**Harness history, not candidate defects:** initial relative `cd work/baseline`
failed with exit 1 before tests; an absolute-path correction fixed the invocation.
The first scratch probe run had 15 passed plus three teardown errors from a
scratch-fixture leak; a monkeypatch-context correction produced the final 15-pass
result above. These failures were not source defects and required no candidate
changes. No third-party framework source was executed.

Evidence is held in receipts/tool transcripts; no separate saved log files or
log URLs were supplied. Worker stdout/stderr separation remains unavailable as
noted above. No standalone build or type checker is configured; neither is
claimed to have run. Initial native assessment was unassessable because of undeclared
untracked payload, not a technical defect. After explicit payload selection, native
review `review-e8c54761b228a3d4` was approved and acknowledged. An initial readability
artifact cited a nonexistent repository path and was refused at admission; fresh
bound STATUS reoffered only pending slots, which completed without source changes.
Non-blocking advisory R2-001 at `docs/research/hardware-abstraction-audit.md:3`
concerned stale proposal wording. L8-authorized documentary consolidation resolves it by distinguishing the historical research snapshot from the current approved, implemented and closed scope; no technical correction or repeat review was needed. This paragraph records the outcome after the frozen
review snapshot; it does not claim an additional implementation change or review.

## Explain the code

The root package docstring establishes the research package without importing
Torch. The hardware package re-exports one typed function through `__all__`;
`device.py` owns validation and backend queries. This is a concrete responsibility
boundary, not an accelerator class hierarchy.

The type check precedes comparisons; CPU returns immediately. `re.fullmatch` with
explicit ASCII ranges rejects normalization opportunities, including trailing
newlines. MPS checks the observed environment snapshot first, then build/runtime
availability with Boolean short circuit. CUDA checks availability, obtains the
visible logical count, validates the requested index, then constructs an indexed
descriptor. Bare CUDA explicitly uses zero rather than current-device semantics.
Built-in errors carry the approved diagnostics; unexpected query errors propagate.

Sources and rationale: [approved design](hardware-abstraction-design.md), its
pinned PyTorch v2.10.0 device/backend/native-fallback references and Lightning
package examples, [six-source audit](../research/hardware-abstraction-audit.md),
and ADR 0001. No external implementation was copied or new ML technique introduced.
The approved prior study supplies foundations; this unit adds no new research.

## Fourteen-requirement contribution, not closure

| Requirement | Current contribution / remaining evidence |
| --- | --- |
| RF-001 | Original setup tests preserved; additional target recreation remains separate. |
| RF-002 | Explicit selection/errors tested; broader inventory and real execution pending. |
| RF-003 | CPU descriptor tested; tensor/autograd execution pending phase 5. |
| RF-004 | MPS mocked policy/detection; named Mac workload pending. |
| RF-005 | CUDA mocked visible logical indices; actual CUDA workloads pending. |
| RF-006 | Public-interface deterministic tests and documented runner; later smoke check pending. |
| RF-007 | Request/result or exception diagnostics only; complete experiment metadata pending. |
| RNF-001 | Hardware-independent mocks; cross-platform execution remains unvalidated. |
| RNF-002 | Dependencies and lock unchanged; platform reproduction remains separate. |
| RNF-003 | Explicit typed input boundary; future model integration pending. |
| RNF-004 | Cohesive monolith package; independent T5 verification passed without blockers; human approval fulfilled by L8 within bounded scope. |
| RNF-005 | Pedagogical explanation supplied; collaborator walkthrough pending. |
| RNF-006 | Software evidence distinguished from science; experiment traceability pending. |
| RNF-007 | Returns explicit descriptor; placement and same-operation checks pending. |

## Forty-one-rule scoped audit

Grouped IDs below enumerate all 41 rules. “Met” refers only to observed bounded
implementation, supplied T5 evidence and L8 human approval, not complete project
compliance or industrial/hardware certification. Class labels below preserve the normative M (mandatory), R
(recommended) and C (conditional) classifications; scope/timing is separate from
classification.

| IDs (normative class) | Scoped disposition / evidence |
| --- | --- |
| ES-D01, D02, D03, D05 (M) | Met within scope: cohesive function, existing descriptor, no duplicated selector, explicit errors/effects; human approval fulfilled by L8 within bounded scope. |
| ES-D04 (R) | Recommendation followed proportionately: direct functional composition, no inheritance or mechanical SOLID/pattern gate. |
| ES-A01, A05 (M) | Met: existing monolith and explicit request/configuration boundary preserved. |
| ES-A02, A04 (M) | Not yet applicable to scientific code: no neural/data/training components introduced. |
| ES-A03, A06 (C) | Conditional, not triggered: no substitute implementation or material architectural change. |
| ES-P01, P02, P03, P04 (M) | Met within scope by typed readable code, docstrings, explanation and exact error-path tests; independent T5 passed, human approval fulfilled by L8. |
| ES-I01 (M) | Met for bounded portable selector configuration and mocked policy tests; actual other-platform execution remains future evidence, not inferred. Absolute runner path is local evidence only. |
| ES-I02 (M) | Met within scope: approved PyTorch reuse assessed against the approved dependency/environment design; no dependency addition or change. Mandatory classification is unchanged. |
| ES-I03 (M) | Met for this bounded original source/local use: existing approved dependencies, no incorporated third-party code or redistribution. Future redistribution assessment conditional. |
| ES-I04 (M) | Met within scope: no personal data/credential handling or environment dumps in artifacts. |
| ES-T01, T03, T04, T05 (M) | Met within scope: rule cases, public boundary, honest recorded failures/passes; no accelerator support claims. |
| ES-T02 (M) | Bug-fix scope not triggered by this new function; mandatory classification unchanged. Existing setup behavior preserved. |
| ES-ML01, ML02, ML03, ML04, ML05 (M) | Not yet applicable: no data, neural boundaries, scientific results, experimental promotion or evaluation. |
| ES-R01, R02, R03 (M) | Not yet applicable to experiments/support: none performed or claimed; versions and software evidence recorded separately. |
| ES-C01, C02, C04 (M) | Met within contribution: authorized cohesive task, incremental tests, explanation; L8 accepts this contribution after the supplied explanation. Future collaborators’ understanding is not inferred. |
| ES-C03 (M) | Met for bounded closure: independent T5 verification and native review passed; L8 human review/closure approval fulfilled. Commit, push and future integration operations remain separately authorized. |
| ES-AI01, AI02, AI03, AI04 (M) | Met within worker scope: inspected approved context, preserved boundaries, reported observed evidence, no integration operations. |
| ES-E01 (C) | Conditional, not triggered: no standards revision or exception adopted. |

## Historical structural verification

T6 documentation-only follow-up checked all five allowed Markdown files: 41 local
links (including supplied fragments), zero errors; `git diff --check` exited 0.
No source/tests, broad suites, builds, installs or technical review were rerun.
The parent concurrently owns the root README status update; this worker did not
edit it. No worker-created scratch/cache appeared in the final status.

Historical implementation-worker checks: `git diff --check` exited 0 with no output. Final `git status --short`
showed only the authorized changes and pre-existing parent artifacts; no new
worktree scratch/cache was present. Protected hashes above were rechecked and
matched. Existing `.gitkeep` was preserved. No additional scratch directory was
created by this worker; the approved temporary runner root remains parent-owned.

Additions beyond the resolver: public package boundaries required by the approved
contract; rule-level tests required by TDD; this evidence/traceability/explanation
record and minimal status links required for review. No speculative additions.

## Limits and next gate

These are mocked selection tests, not CPU numerical or MPS/CUDA workload validation.
CUDA queries themselves may initialize drivers and affect fork behavior; no NVML
flag is set. Current fallback environment cannot reconstruct load-time native
state. Built-in MPS operator CPU fallbacks can remain even with the flag absent/0.
No tensors, placement, autograd, optimizer, model, dataset or experiment ran.
Independent T5 verification and native review passed; L8 human approval formally closes phase 4 within approved scope, not full requirements dependent on later phases. Phases 5–8 remain not started; no commit or push is authorized.

## Open nonblocking improvement

**OPEN — minor diagnostic precision:** the approved error says the observed flag “is active”. The conservative policy rejects every present value other than literal `0`, including unknown values such as `UNKNOWN`, `false` and empty text. This is an environment-policy observation, not proof of the effective state captured when Torch loaded. Even absent/`0` cannot certify that state, and internal operator CPU fallbacks remain possible. L8 accepts this limitation and defers more precise wording; no code, tests or messages change during closure.
