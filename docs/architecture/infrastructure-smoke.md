# Infrastructure smoke — fixed pre-execution protocol

Status: formally closed within the approved bounded phase-5 scope by human approval; see [formal bounded closure](#formal-bounded-closure).

One cohesive `see_you.infrastructure` module reuses `from see_you.hardware import resolve_device`; no selector changes, new dependencies, global configuration mutations or scientific model. CPU default; MPS/CUDA explicit; unavailable requests fail without fallback. JSON stdout and nonzero failure exit are the CLI contract.

## Formal bounded closure

The human formally closed phase 5 after reviewing the code, tests, documentation
and two accepted S13–S14 corrections; [phase-5 task L8](../../odd/tasks/phase-5-infrastructure-smoke.md#l8--formal-human-closurepublication-authorization-verbatim)
is the controlling closure and publication authorization. Earlier pending-closure
statements below describe historical checkpoints, not the current status.

Accepted recorded evidence is **114 tests passed (82 original + 32 infrastructure)**,
plus actual CPU and MPS executions with ten checks each on Apple M4 Pro,
Python 3.13.18 and Torch 2.10.0. The [correction proof](#s13s14-bounded-correction-proof)
owns exact commands, RED/GREEN results and receipt paths. The fixed analytic proof
and tolerances remain unchanged; no tests or hardware probes were repeated for
documentary closure.

Native assessment remains **BLOCKED by the controller, NOT APPROVED; no verdict**.
Human closure consciously accepts that tooling limitation; it is not native approval.
Applicable ES-C03 human review is fulfilled, not blanket standards compliance,
future collaborator understanding or scientific evaluation.

CUDA, Windows and Linux remain pending validation. MPS placement is not
certification that every operation is native. No neural-network, Transformer or
scientific model validation is claimed. Full future acceptance criteria of all
14 approved requirements remain open. Phases 6–8 have not started or been
authorized; E00 remains planned and unexecuted. ADRs and standards are unchanged.

Commit and normal push to origin/main are authorized, but publication is not
claimed complete here. The parent owns Git delivery and will record delivery
proof in Engram.

## Fixed fixture and independent proof

Declared before any test or CPU/MPS workload execution: float32,
A=[[1,2],[3,4]], W=[[1],[-1]]. A W=[[-1],[-1]] by row dot products.
L=0.5 sum((AW)^2)=1. Analytic gradient A^T AW=[[-4],[-6]].
One plain SGD step with lr=1/16 yields W=[[1.25],[-0.625]].
Next row dot products are [[0],[1.25]], hence postloss=25/32=0.78125 < 1.
These literal expectations are not recomputed by the Torch oracle.
Absolute tolerance 1e-6 and relative tolerance 1e-5 are fixed for every check.
Validate shape, float32, finiteness, observed device and values at source,
transfer, product, scalar loss, gradient, updated parameter, next product and loss.
Missing gradients fail. No RNG: seed not applicable. No benchmarks or timing claims.

## Execution protocol

Reusable execution instructions belong to the [cookbook](../../COOKBOOK.md#infrastructure-smoke-phase-5).
Keep the existing approved environment; no sync/install/download.

The following are **actual local historical receipt commands**, from the repository
root using the approved temporary executable. They are not portable setup instructions:

```sh
PYTHONPATH=src UV_OFFLINE=1 /var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e/uv/uv run --locked --no-sync python -m see_you.infrastructure
PYTHONPATH=src UV_OFFLINE=1 /var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e/uv/uv run --locked --no-sync python -m see_you.infrastructure --device mps
```

Keep separate unique JSON/stdout, stderr and exit receipts under ignored runs/phase-5-smoke-*.
CUDA is prepared, mocked only; no actual CUDA validation is claimed. Windows/Linux remain phase 6.
MPS placement does not establish exclusively native kernels; inherited fallback policy and unknown registration-time state remain unchanged.

## Reused sources (approved research 6210; no new consultation)

B041 PDF72–76,81–83,94–96,158–166: tensors, placement, autograd and optimizer.
B042 Appendix A PDF280–286,296–298,301–302: tensor/autograd/training boundaries.
B002 PDF91–92/117–119: analytic gradients and descent. B022 PDF55–56 is contrast only, not a reason to add automatic selection or precision policy.
PyTorch v2.10.0 API/source semantics; NVIDIA cuda-samples v13.0 matrixMul reference comparison;
Torchvision v0.25.0 training reference explicit placement (2.10/0.25 pair not confirmed);
Lightning 8baa3ab474b101e7eb682e0e6e3876fc050d7aa9 automatic.py optimizer lifecycle;
Raschka 4f16b9ba0756370f29af8ad041d45ee31e79f383 gpt_train.py explicit backward/step.
Ideas only: no external code/book copies or framework adoption, AMP or precision changes.

## Evidence

Approved runner U is `/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e/uv/uv`. All commands ran foreground with `UV_OFFLINE=1`; no install/sync or alternate executable.

| Command (U expanded as above) | Observed result |
| --- | --- |
| `U --version` | exit 0: uv 0.13.11 (426388cf4 2026-12-01 aarch64-apple-darwin) |
| `UV_OFFLINE=1 U run --locked --no-sync python scripts/setup_environment.py check --profile cpu` | exit 0: Python 3.13.18, Torch 2.10.0, pytest 9.0.2, cpu |
| `UV_OFFLINE=1 U run --locked --no-sync python -m pytest tests/test_infrastructure.py` | initial import RED exit 2, 1 collection error/0.04s; initial GREEN 1 pass/2.56s; functional RED exit 1, 11 failed/2 passed/1.84s; GREEN 13 passed/2.15s; preservation 20 passed/2.15s; MPS placement regression RED 1 failed/20 passed/2.15s, GREEN 21 passed/2.16s; historical 21 passed/2.17s; hardware-record RED 3 failed/26 passed/2.23s, exit 1; final GREEN 29 passed/2.24s, exit 0 |
| `UV_OFFLINE=1 U run --locked --no-sync python -m pytest` | exit 0: 102 passed/4.93s before placement fix; 103 passed/4.90s after; historical 103 passed/4.91s; final 111 passed/5.03s |
| CPU module command above | exit 0; final receipt CPU-04 below, ten checks passed |
| MPS module command above | first exit 1, `a: device mismatch`; correction maps selected mps to observed mps:0, not relaxed numeric tolerances; subsequent exits 0, final MPS-04 below |

No skips or expected failures. Existing missing-NumPy warning occurs on stderr for direct executions and as one captured warning in pytest; no dependency added. No other stderr diagnostics on successful workloads. Failed initial MPS stderr additionally ends `error: a: device mismatch`.

Final receipts read back (JSON, `.exit`, `.stderr`):
- `runs/phase-5-smoke-cpu-writer-20270101-04.json`: requested null/default, resolved/observed cpu, passed true, exit 0.
- `runs/phase-5-smoke-mps-writer-20270101-04.json`: requested/resolved mps, observed mps:0 after CPU source checks, passed true, exit 0.
- Historical receipts retained: CPU-01, MPS-01 (failure), MPS-02 (first success), CPU-03/MPS-03 (earlier successful candidate), same naming prefix and sidecars. Shell noclobber prevented overwriting.

Both final records show Python 3.13.18/Torch 2.10.0, Darwin kernel 25.5.0, arm64, hardware `Apple M4 Pro`, observed fallback flag absent. The CPU model is read from the narrow Darwin-only `/usr/sbin/sysctl -n machdep.cpu.brand_string` query, using standard-library subprocess without a shell. Empty output records `unknown/empty CPU brand`; failed execution records `unknown/CPU brand query failed` without changing the computational outcome. Other platforms retain platform.processor() or explicit unknown, with no sysctl query. No retry, timeout, environment mutation or alternate collector was added. Parent identifies MacBook Pro/24GB; RAM remains supplied context, not measured. Earlier -03 records retained processor `arm`, which identified architecture rather than model. The current kernel receipt differs from historical phase-3 metadata; no historical OS version is asserted for this run. Historical -04 receipts labeled the absent CUDA build as `cuda_runtime: not applicable`; that field did not measure an effective runtime. The correction below supersedes that labeling, not those historical executions. Both observed product, loss, gradient, update, nextproduct and postloss exactly match the independent literals above. CPU and MPS passed this bounded workload only; no general platform-support certification.

## S13–S14 bounded correction proof

Source tensors (`source_a`, `source_w`) and every literal reference now explicitly
use `device='cpu'`; no production global default is changed. The public CPU smoke
regression runs with an isolated `meta` default, asserts ten successful CPU checks
and that the default remains `meta` after the call, then restores the prior device
in `finally` and checks restoration. This needs no accelerator. Shape validation,
SGD and the exact fixed numerical oracle pass unchanged under that default.

Metadata now reports `cuda_build` from `torch.version.cuda` (`not applicable` for
this CPU build), `cuda_runtime: unknown/not queried`, and the unchanged
`driver: unknown/not queried`. No runtime/driver collector or extra probe was added.
A parameterized regression uses both None and a fake compiled `12.8`, proving
that neither is presented as an effective runtime; its patch context restores the
original CUDA build even on assertion failure, with restoration checked on success.
The CLI environment-key assertion includes `cuda_build`.

Using the same approved U above, foreground commands and observed results:

| Command | Correction result |
| --- | --- |
| `UV_OFFLINE=1 U run --locked --no-sync python -m pytest tests/test_infrastructure.py` before source fix | RED exit 1: 4 failed, 28 passed, one warning, 2.25 s. CPU regression rejected `source_a: device mismatch`; metadata cases returned `not applicable` / `12.8` as runtime; CLI lacked `cuda_build`. |
| Same focused command after source fix | GREEN exit 0: 32 passed, one warning, 2.23 s |
| `UV_OFFLINE=1 U run --locked --no-sync python -m pytest` | exit 0: 114 passed (82 original + 32 infrastructure), one warning, 4.91 s |
| CPU module command from execution protocol | exit 0; requested null, resolved cpu; all ten checks passed on cpu |
| MPS module command from execution protocol | exit 0; requested/resolved mps; two source checks on cpu, eight transferred/computed checks on mps:0; all ten passed |

New ignored receipts, read back with `.stderr` and `.exit` sidecars:
- `runs/phase-5-smoke-correction-cpu-writer-20270101-01.json`
- `runs/phase-5-smoke-correction-mps-writer-20270101-01.json`

Both record Python 3.13.18, Torch 2.10.0, Darwin 25.5.0, arm64, Apple M4 Pro,
fallback flag absent, `cuda_build: not applicable`, and runtime/driver
`unknown/not queried`. Both match every fixed numerical literal above with
unchanged ATOL=1e-6 and RTOL=1e-5. Direct stderr contains only the existing
missing-NumPy warning; pytest reports it as one warning. No dependencies changed.
Earlier 111-test and hardware receipts remain historical evidence, not reruns.
No CUDA hardware or exclusively native MPS execution is claimed.

Manual type/self-review: three explicit factory-device keywords and one build
field plus the unknown runtime replace only the requested behavior. Signatures,
selector, validators, optimizer, tolerance constants and hardware helpers are
unchanged. Existing CLI/configuration/error tests remain green. No existing shared
helper was changed, so sibling-command differential testing is inapplicable.
Parent scoped technical review checked the before/after diff: only the three CPU factory keywords, CUDA build/runtime distinction, associated regressions and affected records changed; no refactor, new collector or dependency. The parent reran the full suite: 114 passed, one existing warning, 5.04 s, exit 0; CPU and MPS commands each returned 0 with ten checks matching the unchanged references. One native assessment attempt in this correction round remained blocked by the controller's untracked-file declaration handling. No further retry or native approval is claimed. At this pre-L8 checkpoint, human approval of formal phase-5 closure remained pending; L8 subsequently approved bounded closure below.
Additions: three regression cases and updated CLI keys provide S13–S14 proof;
new receipts preserve hardware evidence without overwriting history.

## Parent functional readback (historical pre-correction)

The parent reran the documented complete suite: **111 passed, one existing warning, 5.03 s**, exit 0. Separate real CPU and MPS module commands also returned 0 with all ten checks passed. Both reports identify Apple M4 Pro, Darwin 25.5.0/arm64, Python 3.13.18 and Torch 2.10.0; all numerical values match the fixed references. The 82 pre-existing tests remain included. RAM is supplied context, not measured.

Native review assessment was unavailable: the controller required an explicit untracked declaration; inspect accepted the four intended new files, but assessment still rejected untracked files. No native review verdict or approval was produced and no review lineage was started. This tooling limitation does not replace or invalidate the observed functional results. At this historical pre-correction checkpoint, human review and formal closure remained pending; L8 subsequently approved bounded closure below. No review switch, authority reset or delivery operation was performed.

## Responsibility, tests and manual type review

`run_smoke(request: str | None) -> dict[str, Any]` resolves once, validates the fixed chain and captures errors. One local validator owns shape/dtype/finite/device/value rules for every tensor, including gradients. `_same_device` handles observed MPS index-zero equivalence; it does not select or detect hardware. `main(argv: list[str] | None) -> int` handles CLI/JSON and exits. Argparse help describes default and no fallback; missing device values exit 2 with JSON and diagnostics; selector/computation failures exit 1. `--help` is conventional text, not an execution receipt.

Manual review: `_hardware_model() -> str` returns stripped text or an explicit unknown; subprocess captures only the single CPU-brand query and catches OSError/CalledProcessError. No new tooling or global configuration. Tensor-or-None narrowing precedes gradient access; JSON values are detached to CPU only after finite checks, scalars retain scalar shape; Any is limited to heterogeneous reports/reference literals. No approved typechecker/linter exists or was added. Broad exception capture is confined to the reporting boundary, not a retry or pass-on-error policy. The test's autograd graph traversal is fixture-specific fault injection, not production API or general machinery.

Before the S13–S14 corrections, twenty-nine tests exercised the public function/CLI: success, numeric/nonfinite/shape/dtype product faults, missing/incorrect/nonfinite gradients, omitted SGD update, observed mismatch, unavailable MPS/CUDA, invalid/missing CLI selection, configuration preservation and mocked CUDA transfer failure. Additional product +inf/-inf cases reject nonfinite output with finite JSON. Dedicated gradient shape/dtype cases replace only the read descriptor temporarily: Torch's actual gradient assignment invariants are not weakened. Both fail through run_smoke at the gradient boundary before SGD. These four new rejection cases already passed before the metadata change, so no new RED is claimed for existing validation behavior. Three fake-Darwin success/empty/error cases observed meaningful RED before implementation; a non-Darwin preservation case confirms no sysctl query. No actual CUDA execution is claimed. Existing 82 tests and hardware source are untouched. No changed shared old helper: sibling differential is inapplicable.

## Fourteen-requirement scoped traceability

| Requirement | Contribution / remaining criterion |
| --- | --- |
| RF-001 | Existing setup preserved; no new clean installations or other-target acceptance |
| RF-002 | Reused resolver, explicit errors and requested/resolved/observed reporting; other backends unqueried |
| RF-003 | Real bounded CPU chain passed on recorded Mac only |
| RF-004 | Real bounded MPS chain passed; native-only execution not established |
| RF-005 | CUDA selection/error/transfer boundary mocked; real GPU/driver check open |
| RF-006 | Documented pytest entry point, historical 111 passes and accepted post-correction 114 passes; RED nonzero and GREEN zero observed |
| RF-007 | Runtime JSON plus linked protocol/source/receipts; unknown fields explicit, no credentials |
| RNF-001 | Named local execution only; Windows/Linux phase-6 criteria remain open; matrix unchanged |
| RNF-002 | Declaration/profiles/lock unchanged; no new recreation claim |
| RNF-003 | Explicit device argument, no configuration mutation; public preservation tests |
| RNF-004 | One cohesive module and existing hardware boundary, no framework |
| RNF-005 | Cookbook commands supplied; collaborator walkthrough remains open |
| RNF-006 | Software evidence, not scientific experiment; seeds/data/preprocessing/checkpoints not applicable; future full experiment traceability open |
| RNF-007 | Same bounded operation chain with selected device; no model logic or neural acceptance implied |

## Scoped engineering-standard review

ES-D01–D05, A01/A05, P01–P04: cohesive functional module, reused selector, explicit typed public boundaries and failures. No inheritance, new configuration state or speculative abstraction. ES-A03/A06 conditional triggers absent; A02/A04 remain future scientific obligations, with explicit device propagation used here.
ES-I01–I04: portable module, local absolute runner path only a receipt, existing authorized dependencies, no external implementation copied, no data/credentials/full environment dumps. Existing dependency licensing assessment retained; no redistribution approval.
ES-T01/T03–T05: test-first observable rules and separate actual receipts; no skipped-as-pass or unsupported hardware claims. ES-T02 placement bug pinned; no old tests edited.
ES-ML01–ML05 remain scoped to future science/data/model evaluation; tensor boundary practice is applied here without claiming neural validation. ES-R01–R03: software/science/determinism distinguished; protocol and actual versions/results linked, no reproducibility/benchmark claim from smoke alone.
ES-C01/C02/C04 and AI01–AI04: scoped cohesive task, inspected mandatory context, evidence and limitations supplied; human understanding remains contributor-owned. ES-C03 applicable human review of code, tests and documentation is fulfilled by L5 and L8; future collaborator understanding is not inferred. Commit/normal push is authorized by L8, not recorded as completed here. ES-E01 not triggered; standards unchanged.

## Self-review and next gate (historical pre-correction)

S1/S2: parent context and required documents consulted; no new external research. S3/S4: independent bounded smoke with approved environment/resolver. S5: approved source payload above reused only. S6: fixed proof/tolerances and tensor/gradient/update checks, finite JSON error reporting. S7: real CPU/MPS receipts, CUDA mocked/unvalidated. S8/S9: cohesive typed code and 29 new tests, 82 old cases preserved. S6G/S7 hardware identity now has a measured CPU brand, while RAM remains contextual; S6F/S9 infinities and gradient metadata have dedicated rejection coverage. S10 separates cookbook instructions from local historical receipt paths. S10: one canonical design/evidence/traceability document plus command/status links. S11: protected scopes, E00 and later phases untouched. S12: handoff supports parent review; formal closure/recommendation remains parent/human-owned.

Historical pre-L8 review recommendation: assess this bounded implementation and receipts before any formal closure; full 14-requirement acceptance and phase 6 are not implied. No benchmark, linguistic model, dataset or scientific result was produced.

Additions: tests, CLI/report boundary, MPS placement equivalence and this protocol/traceability record are required by the task or observed failure; no speculative additions.
