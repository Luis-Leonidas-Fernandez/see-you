# Hardware selection — approved phase-4 contract

**Status: approved contract implemented; phase 4 formally closed within approved bounded scope by human approval (task L8), following independent T5 verification and native approval.** See [implementation evidence](hardware-abstraction-validation.md). Historical planning language below records the design-first baseline. Human approval in task L5 authorizes phase-4 implementation conditional on no material normative contradiction. The compatibility assessment below finds none. The design-first unit preceded source/tests; the subsequent implementation evidence records their execution. Phase 3 remains closed within its bounded scope. Phase 5, hardware execution and E00 have not started.

## Review path and evidence

Review the decision matrix, input/error contract, MPS limitation and planned acceptance matrix in that order. Implementation must follow this approved contract; design amendments precede source/test work. The [consolidated audit](../research/hardware-abstraction-audit.md) owns the six upstream comparisons, immutable revisions, sources and methodological limitations. This document uses the same approved research (task L3 / Engram #6200), not fresh investigation. Third-party tests were inspected statically, not executed or validated for See-You.

The [environment design](python-environment-design.md) already accepts CPU default, explicit accelerators, no silent selection fallback and device-independent scientific logic. Its phase-3 update records uv 0.13.11, CPython 3.13.18, Torch 2.10.0 and pytest 9.0.2. This contract changes none of those or the single-lock/profile contracts. Installation profile is not runtime selection.

## Approved decisions and rationale

| Approved topic | Existing contract and research contrast | Decision and consequence |
| --- | --- | --- |
| Standard library and PyTorch only | ADR 0003 and ES-I02 require concrete dependency need. Frameworks audited introduce unrelated orchestration. | Use existing dependencies only; Lightning/Accelerate are real alternatives but their strategies/shared state add no demonstrated value here. |
| CPU default; explicit cpu/mps/cuda/cuda:N | Phase 2 already accepts CPU and explicit accelerators. Reasoning/Lightning use automatic priorities; Ultralytics may substitute CPU for unavailable MPS. | Preserve CPU default and fail explicit unavailable requests. Reject auto; no DDP or multi-device list. Automatic priority would need new approval. |
| Bare cuda means logical 0 | Approved research distinguishes descriptor, current device and visible indices. | Normalize to cuda:0, never current_device(). Bare torch.device('cuda') follows current-device semantics; construct the explicit logical-zero descriptor torch.device('cuda', 0) instead. |
| Validate visible indices; one device per execution | RF-002 requires explicit failures; visibility may remap physical GPUs. | Validate against PyTorch visible logical count, not physical IDs or parsed CUDA_VISIBLE_DEVICES. Caller resolves once and passes result; no global singleton enforcing execution identity. |
| No configuration changes | Phase 2 and ES-D05 favor explicit effects. Reasoning changes TF32, Accelerate sets fallback, other frameworks configure execution. | Do not copy these mutations. Availability calls may initialize runtime/caches or affect fork safety; absolute zero Torch state change is not a valid promise. |
| Inherited MPS fallback | Strict selection does not establish native-only operators. PyTorch reads fallback environment at native registration. | Reject an observed present value other than literal `0` (including unknown values) for an MPS request. Warn-and-allow was considered but is not approved. Clearing/setting environment is rejected: mutates configuration and may be too late. |
| Minimal interface and diagnostics | ADR 0001 and ES-D02 do not require framework abstraction. Vision demonstrates explicit device propagation; Lightning registries serve broader requirements. | One public function returning torch.device; built-in errors, no registry/class/plugin or metadata framework. A result object or separate public detector adds unneeded API until a real caller needs it. |
| Future integration | ES-A02/RNF-007 require device-independent model logic; ADR 0004 is Proposed, not accepted. | Pass device explicitly later. Selection is not placement, workload validation or neural architecture adoption. |

The grammar, built-in exception categories, strict observed-flag policy and minimal diagnostic transport below are approved. Message templates make the expected diagnostics concrete without changing normative documents.

## Approved boundary and public contract

Approved specialized package (not created by this documentation unit):

```text
src/see_you/
    __init__.py
    hardware/
        __init__.py
        device.py
```

Public use: `from see_you.hardware import resolve_device`. `hardware/__init__.py` re-exports the resolver implemented internally in `device.py`; callers and tests use the public package interface. The root `__init__.py` establishes the actual package boundary with a meaningful package docstring, not a placeholder or eager Torch import. Package initialization adds no configuration/probing side effects beyond imports required for the resolver.

Approved signature: `resolve_device(request: str | None = None) -> torch.device`.

**Why a subpackage, not a framework:** [ADR 0001](../adr/0001-modular-monolith.md) permits a concrete cohesive boundary when functionality warrants it. PyTorch v2.10.0’s [`torch/backends/mps/__init__.py`](https://github.com/pytorch/pytorch/blob/v2.10.0/torch/backends/mps/__init__.py) illustrates a backend-facing package API. Lightning’s pinned [`accelerators/__init__.py`](https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/src/lightning/fabric/accelerators/__init__.py), [`cuda.py`](https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/src/lightning/fabric/accelerators/cuda.py) and [`mps.py`](https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/src/lightning/fabric/accelerators/mps.py) illustrate package exports and cohesive internal responsibilities. These organizational references do not require their inheritance, registries or setup mutations. Raschka’s small functions and explicit propagation from Vision favor one function and existing types; applicable NeMo provenance, Accelerate placement separation and Ultralytics logical-index tests inform boundaries, not dependencies. Industrial quality means explicit contracts, testability and honest evidence, not industrial size. No empty modules, abstract classes, framework, plugins, accelerator hierarchy or new ADR is needed.

Responsibility: validate one requested device, query only its relevant availability, and return a normalized descriptor or raise. Logical detection is a boundary within selection, not a requirement for another public API. Small private functions are permissible only where implementation needs clarity. Use torch.device rather than a parallel device type; it is a descriptor, not proof that kernels will run. Built-in TypeError, ValueError and RuntimeError distinguish caller errors from unavailable runtime without introducing an exception hierarchy.

### Input, normalization and failure order

Approved grammar is deliberately narrow and case-sensitive: None, exact `cpu`, `mps`, `cuda`, or `cuda:N`, where N is exactly `0` or matches `[1-9][0-9]*` using ASCII digits only. No whitespace stripping, case folding, signs, lists, `auto`, cpu:0 or mps:0. Leading zeros are rejected: `cuda:00` and `cuda:01` are invalid; no silent correction. Empty string is not the default. No torch.device input overload is accepted.

| Boundary | Result / diagnostic wording template |
| --- | --- |
| None or cpu | Return torch.device('cpu'), type cpu and index None; no accelerator queries. |
| Other Python type, including bool | TypeError: `device request must be str or None`. |
| Unknown backend or malformed string, including negative index | ValueError: `invalid device request: {request!r}; expected cpu, mps, cuda, or cuda:N (N = 0 or [1-9][0-9]*)`. Reject before availability queries. |
| mps with build or runtime availability false | RuntimeError: `requested MPS backend is unavailable`. Build/runtime checks remain internal; this message does not expose which check failed. No fallback. |
| cuda / cuda:N with CUDA unavailable | RuntimeError: `requested CUDA backend is unavailable`. No CPU substitution. |
| CUDA available, N >= visible count | ValueError: `CUDA index {N} is out of range for {count} visible devices`. Count zero also admits no index. |
| mps with observed present non-`0` inherited flag (including unknown values) | RuntimeError: `MPS request rejected: observed PYTORCH_ENABLE_MPS_FALLBACK is active; effective load-time state is unknown`. Approved conservative policy; “active” describes the existing diagnostic, not certified effective runtime state. See the [open wording improvement](hardware-abstraction-validation.md#open-nonblocking-improvement). |
| Valid CUDA index | Return torch.device('cuda:N') with integer index; bare cuda always N=0 even when current device differs. |
| Valid MPS with flag absent or literal `0` | Return torch.device('mps'), index None, subject to the limitations below. |

Order: type and grammar, then requested-backend checks. For MPS, inspect the inherited flag before build/runtime queries; a policy rejection need not initialize MPS. Otherwise check is_built then is_available, stopping on failure. For CUDA, check is_available then device_count; validate N before constructing the normalized result. Unexpected PyTorch query errors propagate visibly; do not catch them and return CPU. No runtime tensor probe, retries or automatic repair is added.

## Configuration preservation and MPS limits

Our implementation must not set precision/TF32, threads, CUDA visibility, environment fallback, default device, or current CUDA device. In particular it must not call set_default_device or cuda.set_device merely to resolve a descriptor. It must not alter seeds, deterministic settings or installation state either. CPU selection does not query accelerator backends. CUDA availability/count and MPS runtime availability may inherently call drivers, initialize runtime/caches and affect later fork behavior. In particular, default CUDA is_available can call cudaGetDeviceCount, initialize the CUDA driver and poison later fork. The documented NVML-based check can avoid that effect, but this resolver must not set PYTORCH_NVML_BASED_CUDA_CHECK itself. No multiprocessing, probe or cache framework is introduced. Preserving configuration does not assert pure, side-effect-free PyTorch internals.

Approved PyTorch v2.10.0 native-source evidence reads PYTORCH_ENABLE_MPS_FALLBACK at registration/import: environment presence with value other than literal `0` enables the global fallback path. This includes `1`, `false`, and the empty value; do not implement Python truthiness or a conventional Boolean parser. The documentation's familiar `1` example does not exhaust native semantics.

A current environment snapshot cannot certify effective registration-time state: the value could have changed since Torch loaded. Under the approved conservative policy, missing or literal `0` permits availability checks, **not proven effective fallback disabled**. Every other present value, including unknown values such as `UNKNOWN`, is grounds for policy rejection, not proof that fallback is actually enabled or of the exact runtime state. The existing diagnostic’s “active” wording remains an open nonblocking precision improvement accepted by L8; no message or test change is authorized here. CPU/CUDA ignore the flag for selection and mark it not applicable if reported; never mutate it. Do not require process resets, new override flags, cached state or a runtime probe to solve an unobservable history.

Some PyTorch operators have built-in CPU fallback registrations even with the flag off. Consequently the promise is **no selection fallback and no automatic configuration changes**, not zero CPU operations. If the intended requirement is absolute MPS-only execution, this design conflicts with it and cannot certify it. That absolute guarantee is not the approved contract; phase 5 must examine its actual bounded operations after authorization, not claim universal operator support.

## Minimal diagnostics and future caller

On success, the caller can retain only its original request and the returned torch.device type/index. On failure, it can retain its request and the exception class/message, including relevant context actually present in that message (for example, the already-queried visible count in an out-of-range error). No printing, CLI, automatic logging, telemetry or new result schema is included. A successful result exposes neither availability/count inventory nor query history. Internal query results are not accessible without a new API or another query; neither is added here to meet a hypothetical need.

Broader detection/reporting remains future infrastructure-check caller scope, subject to approval, not a capability of this return type. If a caller separately observes the current inherited environment flag, that is its own snapshot, not a field returned by this function or proof of load-time state. Unexposed availability/count is `unknown/not reported` to the caller; within detection, unqueried values are `unknown/not queried`, never false or zero. Unexecuted workload is `not validated`; effective load-time fallback is `unknown`, even if current environment is missing/0. CPU has no CUDA index; inherited MPS policy is not applicable to CPU/CUDA. Do not record arbitrary environment contents, credentials or unrelated telemetry. Full RF-007 metadata belongs to the later check/experiment record, not this selector.

A future caller resolves once before placement and passes the same descriptor to model/data boundaries. Later placement uses explicit PyTorch transfers; training, checkpoint loading, optimizer creation, tensor execution and outcome recording remain separate responsibilities. There is no training caller implemented today. Phases 5/6 must establish placement, actual operations and per-target evidence; selection mocks cannot establish any of these.

## Approved unit acceptance matrix — implementation evidence linked above

Every row is a future public-interface assertion using mocks independent of installed hardware. Across success and failure, snapshot configuration before/after and assert preservation (precision/TF32, threads, visibility/environment, default/current device and other settings named above). Use mocked sentinels/stubs for runtime-only settings, not real current_device/default-accelerator queries; assert forbidden setters and allocations are not called. Test observation must not introduce accelerator probes into the CPU-no-probe contract. This checks our behavior, not absence of PyTorch internal runtime effects. No console-output assertions are required by this library contract.

| Rule / cases | Mock setup and acceptance |
| --- | --- |
| Public package import | Import resolve_device from see_you.hardware; call through that public interface, not device.py internals. Root package initialization has no eager Torch import or probes. |
| Default None / explicit cpu | Return cpu with index None; accelerator availability/count functions must not be called, regardless of mocked accelerator presence. |
| Grammar and types | Non-string/bool gives TypeError; empty, auto, xpu, uppercase, whitespace, cpu:0, mps:0, cuda:, cuda:-1, cuda:+1, cuda:00, cuda:01 and non-ASCII digits give ValueError; no backend queries or configuration mutations. |
| MPS built and available | Both true, flag missing or 0: return mps/index None; query only MPS; do not infer workload support. |
| MPS unavailable | is_built false (runtime query not needed), or built true/runtime false: RuntimeError; no CPU descriptor or alternate-backend probe. |
| CUDA unavailable | is_available false: RuntimeError for cuda and indexed requests; no fallback or count needed. |
| CUDA default logical zero | Available, count >=1 and mocked current device !=0: cuda and cuda:0 return cuda:0; current device is not queried/set. |
| CUDA boundaries | Count 2: cuda:0, cuda:1 succeed; cuda:00 and cuda:01 fail syntax validation before queries; cuda:2 and higher give out-of-range ValueError. Available with count 0 rejects index 0. Negative is grammar error, not backend error. |
| Inherited MPS flag | Missing and literal 0 permit availability checks; 1, false and empty/non-0 present values reject MPS with policy RuntimeError. Original environment remains unchanged. |
| Flag irrelevant to CPU/CUDA | Each inherited value leaves successful CPU/CUDA selection unchanged; no MPS queries or environment writes. |
| Unexpected query failure / no fallback | Inject PyTorch availability/count exception; observe exception, no alternate result, no repair or mutation. |
| Preservation | All above successes/rejections preserve before/after configuration; verify no setters, tensor allocations, placement, autograd or optimizer calls. Existing setup/profile behavior remains untouched. |

**Documentary acceptance, not a unit probe:** the observed-flag cases above assert only current environment values, return/exception behavior and preservation. There is no observable load-time-history interface to mock or validate. Review must retain the limitation that missing/0 does not prove effective fallback disabled and an active snapshot does not prove effective fallback enabled; registration-time state remains unknown. No unit or hardware assertion about that history is proposed.

### Future TDD sequence and evidence gates

| Stage | Planned action and acceptance |
| --- | --- |
| Authorization | L5 approves this contract and conditionally authorizes implementation; the assessment below finds no material normative contradiction. This unit remains documentation-only; source/tests follow in a separate scoped unit. |
| RED per rule | Add the smallest public-interface mock test for one matrix rule; run the documented runner `uv run --locked --no-sync python -m pytest` selecting that rule through pytest's existing selection mechanism when authorized. Capture its intended failure, not an import/setup failure masquerading as RED. |
| GREEN per rule | Implement only that rule, rerun with the same documented runner and authorized selection; assert descriptor or exception plus configuration preservation. Repeat RED/GREEN for each rule. Exact future test identifiers do not yet exist. |
| Preserve/refactor | Keep focused cases passing while simplifying; preserve all seven existing phase-3 tests and environment/setup contracts without changing profiles or dependencies. After implementation, run the bounded applicable suite with `uv run --locked --no-sync python -m pytest`. Record exit codes and counts, including failures. |
| Later hardware gates | Separately authorized phases 5/6 exercise small tensors, placement, matrix reference/tolerance, autograd and one optimizer step on named targets, with unavailable/skipped distinguished from passed. None is a current unit test or current execution. |

The design-only unit executed no tests. Subsequent RED/GREEN and software-suite results are recorded in the linked validation record; no hardware checks or builds were executed. This matrix is not evidence of platform support.

## Traceability — contribution, not requirement closure

The [14 requirements](../requirements/initial-technical-requirements.md) retain their original acceptance criteria. All full acceptance depending on execution remains open; this table does not close any requirement.

| Requirement | Phase-4 contribution / remaining evidence |
| --- | --- |
| RF-001 | Preserve phase-3 setup; per-claimed-platform recreations remain outside selector scope. |
| RF-002 | Approved selection/errors/limited detection; mocked unit evidence and independent T5 verification passed; actual-platform evidence still required. No all-backend inventory on CPU; later check owns broader reporting. |
| RF-003 | CPU descriptor only; phase-5 tensor/autograd check outstanding. |
| RF-004 | MPS availability and policy limits; named Mac workload validation outstanding. |
| RF-005 | CUDA logical indices and explicit failure; Windows/Linux CUDA workload evidence outstanding. |
| RF-006 | Documented runner/mocks implemented; actual RED/GREEN and independent passing evidence recorded in the validation record. |
| RF-007 | Minimal request/resolution/error observations; complete version/environment record remains later work. |
| RNF-001 | No new portability claim; target execution evidence remains phase 6. |
| RNF-002 | No dependency/lock changes; per-target inventory reproduction remains separate. |
| RNF-003 | Explicit input outside model logic; future integration/configuration tests remain. |
| RNF-004 | Cohesive functional boundary in monolith; executable tests and independent T5 verification passed; human approval fulfilled by L8. |
| RNF-005 | Reviewable contract is not collaborator onboarding; independent walkthrough remains phase 8. |
| RNF-006 | Unknowns explicit; no experiment record/results created; phase-7 traceability remains. |
| RNF-007 | Device propagation proposed; same-operation actual-device checks remain phases 5/6. |

ADR 0001 governs the monolith; ADR 0002 governs later data/experiment integrity and prevents interpreting selector tests as science; ADR 0003 governs dependency adoption, with historical text qualified by the approved phase-3 update. ADR 0004 remains **Proposed** and receives no neural adoption from this document. None is edited or superseded.

| Applicable standards | Design evidence / timing |
| --- | --- |
| ES-D01–D05; ES-A01, A02, A05 | One responsibility, existing device type, explicit effects and future propagation; no speculative abstractions or global state. |
| ES-A03, A04, A06 | Alternative implementations are not needed; ML separation and any material ADR change await concrete authorized work. No new ADR is adopted here. |
| ES-P01–P04 | Approved typed contract, documentation and built-in explicit errors; implemented code and test evidence are recorded separately; human approval fulfilled by L8 within bounded scope. |
| ES-I01–I04 | Logical rather than physical indices; no new dependencies/source incorporation; no credentials or arbitrary environment logging. |
| ES-T01–T05 | Observable acceptance, mock/hardware separation and recorded software results; ES-T02 remains mandatory within its bug-fix scope, which this new function does not trigger. |
| ES-R01–R03; ES-ML01–ML05 | Later experiment/tensor/data/evaluation obligations remain; no scientific or determinism claim, data access or promotion occurs. |
| ES-C01–C04; ES-AI01–AI04 | Bounded documentation scope, evidence and alternatives for human understanding/review; implementation is conditionally authorized by L5; native approval and L8 human review fulfilled for bounded closure; no commit/push authorized, and future collaborator understanding is not inferred. |
| ES-E01 | Normative documents are unchanged; approved component detail does not revise requirements/standards. |

## Normative compatibility verdict and remaining evidence

**No material contradiction observed** against ADRs 0001–0004, all 14 approved requirements, all 41 Engineering Standards v1.0 rules (according to scope/timing), and the approved Python environment design. The specialized package is a concrete responsibility boundary under ADR 0001 / RNF-004 / ES-D01–D02, not an architectural departure requiring a new ADR. ADR 0002 data/scientific protections are untouched; ADR 0003’s historical environment state is qualified by the documented phase-3 closure; proposed ADR 0004 is not neural implementation approval.

RF-002’s broader availability reporting belongs to the later infrastructure-check caller: request plus returned descriptor or exception is deliberately narrower, not full requirement closure. RF-003–005 and RNF-007 still need real bounded workloads in later authorized phases. Historical “not authorized/not implemented” statements in requirements and phase-2 documents describe their approval state, not a veto of subsequent explicit L5 authorization. `package = false` and pytest’s existing src import path permit public-package tests without packaging, dependency or environment changes; arbitrary-process installed imports remain unclaimed.

The L5 conditional implementation gate was satisfied; the approved package and public contract are implemented with the recorded 75 phase-4 cases / 82 accumulated passes. Independent T5 verification and native review passed; human approval in L8 formally closes phase 4 within its approved bounded scope. Earlier design-first authorization and planned acceptance/TDD sections preserve the sequence, not pending adoption. No hardware inventory, load-time flag history, CPU numerical or accelerator workload validation is claimed. Phase 5 (tensors, placement, autograd and optimizer), E00, commits and push remain outside this closure. The [validation record](hardware-abstraction-validation.md) owns evidence, limitations and the open nonblocking diagnostic-wording improvement.
