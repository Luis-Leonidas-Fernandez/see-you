# Hardware abstraction: evidence from six upstream implementations

**Outcome:** explicit device propagation and early configuration errors are useful lessons; automatic selection, global policy changes and framework-scale machinery are not requirements for See You. This is a consolidation of the approved static research (Engram #6200, checkpoint #6201), **a historical research snapshot, not fresh research or a support certification**. Current status: the [approved hardware contract](../architecture/hardware-abstraction-design.md) is implemented and phase 4 is formally closed within approved bounded scope by L8 human approval. The [validation record](../architecture/hardware-abstraction-validation.md) owns 75 phase-4 cases / 82 accumulated passes, independent verification and native approval. This current-status consolidation resolves advisory R2-001 without reopening technical review.

## Read this report

1. Read the evidence boundaries and PyTorch semantics before comparing policies.
2. Use the revision table and numbered dimensions to locate each upstream claim.
3. Read the approved design and validation record for current decisions; the original proposal/approval sequence below is historical.

## Evidence boundaries and provenance

The prior audit inspected source, documentation, dependency declarations, licenses and test assertions at fixed revisions. **Zero upstream tests, See You technical tests, tensors, training runs or hardware workloads were executed for this research.** Tests below are inspected assertions, not observed passes. Availability queries, operator coverage, performance, numerical equivalence and actual placement were not validated on CPU, MPS or CUDA.

This consolidation does not repeat network audits. Exact references were restored from the retained read-only source captures and manifest described in the approved research. Those temporary captures are not a durable repository dependency; the immutable upstream links below are the reader-facing evidence. Missing exploratory paths (including old NeMo Lightning/Megatron paths and guessed test files) were not treated as inspected implementations.

No datasets, models or frameworks were downloaded or installed for this documentation unit. Phase-3 environment and source preservation remains required: no source, tests, dependencies, lock/configuration, requirements, standards or ADR changes are authorized here. No E00 execution, phase-5 work, commit or push is implied. Existing modular-monolith, data-integrity and device-independent-scientific-logic constraints remain authoritative; see the [engineering standards](../engineering/engineering-standards.md), especially ES-D01–D05, ES-A01–A06, ES-I02–I03, ES-T04–T05 and ES-R03.

## Audited revisions, licenses and maintenance

Full commit IDs, rather than mutable branches, identify implementation evidence. Tags are recorded only where established. Maintenance observations are the captured activity snapshot, not a new check or a promise of support; archive flags were not independently confirmed.

| Repository | Audited revision / tag | Captured activity | Source license |
| --- | --- | --- | --- |
| [torchvision][V] | `8ac84ee75afb1c327902156b5336f56ad63b7e2f`, `v0.25.0` | Main activity 2026-11-20; observed HEAD `4174d08e42fb04453a373a1208bb086913347adf` differs from audit pin | [BSD-3-Clause][VL] |
| [Reasoning from Scratch][R] | `17f2add470e11508ade0845d4397009bc1aa298d`; no audited release tag recorded | 2026-12-28 at audit pin | [Apache-2.0][RL] |
| [Lightning][L] | `771017e4f39b314b49abd4a1d65905c74268d248`, `2.6.6` | Active **master** 2026-12-28, HEAD `8baa3ab474b101e7eb682e0e6e3876fc050d7aa9`; stale main (2024) does not establish inactivity | [Apache-2.0][LL] |
| [Accelerate][A] | `f938aab2a89a8822101937446057211b8059527b`, peeled `v1.16.0` | Main 2026-12-31, HEAD `290d8eb3d25c225a8466983a12109c4bb12028fb` | [Apache-2.0][AL] |
| [Ultralytics][U] | `d0603381f5bfb8bf94dbf1321dfcba946c20d09c`; no audited release tag recorded | 2027-01-01 at audit pin | [AGPL-3.0][UL] |
| [NeMo Speech][N] | `9cb0cb0296fce52fc8662bed23b20ffa6827b94a`; README describes Speech 3.1.0, not an independently established tag | 2026-12-31 at audit pin | [Apache-2.0][NL] |

Accelerate's annotated tag object is `ad820d17486364df7dabdec98b6f7e84e1ebec29`; links use its peeled commit. NeMo evidence belongs to the current Speech repository after the 2.7.3 split, not a reconstruction of historical Megatron integration.

Recent commits do not establish platform support, security responsiveness, release longevity or compatibility with See You's approved environment.

## Official PyTorch v2.10 semantics

These references establish API/source behavior, not successful execution in this project. Versioned documentation may be maintained separately; source links are anchored to `v2.10.0`, independently of the six repository pins.

| Boundary | Official evidence | Consequence for interpreting audits |
| --- | --- | --- |
| Descriptor versus validation | [Device documentation](https://docs.pytorch.org/docs/2.10/tensor_attributes.html#torch.device) | Constructing `torch.device` describes a target; it does not prove that hardware, an index or a workload is usable. |
| MPS build versus availability | [`torch.backends.mps` source](https://github.com/pytorch/pytorch/blob/v2.10.0/torch/backends/mps/__init__.py), `is_built`, `is_available` | Build support and runtime availability are different facts; neither certifies every operator. |
| CUDA queries and initialization | [`torch.cuda` source](https://github.com/pytorch/pytorch/blob/v2.10.0/torch/cuda/__init__.py), `is_available`, `device_count`, `_lazy_init` | Runtime initialization may fail later. Query effects must not be confused with application configuration mutation. |
| Unified accelerator query | [`torch.accelerator` source](https://github.com/pytorch/pytorch/blob/v2.10.0/torch/accelerator/__init__.py), `current_accelerator`, `is_available` | Default current-accelerator lookup is compile-time/fork-safe; availability checking generally involves runtime detection and can affect fork safety. |
| MPS operator fallback | [`MPSFallback.mm`](https://github.com/pytorch/pytorch/blob/v2.10.0/aten/src/ATen/mps/MPSFallback.mm), fallback registration | `PYTORCH_ENABLE_MPS_FALLBACK` is read during registration. Enabled fallback concerns unsupported operations executing on CPU, with copies/performance implications, not necessarily moving the whole model to CPU. |
| Explicit MPS CPU registrations | Same fallback source: `embedding_renorm_`, `linalg_svd` variants | Some explicit CPU fallback registrations exist even without the environment flag. Flag-off does **not** guarantee all operations run natively on MPS. |

Recording a current `os.environ` value is useful but does not reconstruct the complete initialization/registration state. Setting the flag after imports or backend initialization is not proof that fallback is effective, comprehensive or timed correctly. The audit did not validate those timing questions.

## Comparison dimensions

The eleven audit dimensions are organized consistently below so readers can compare policies without treating framework size as quality: (1) detection; (2) selection/defaults; (3) validation/errors; (4) placement/integration; (5) fallback; (6) precision and global side effects; (7) diagnostics/reproducibility; (8) tests; (9) architecture/complexity; (10) dependencies/version compatibility; (11) licensing/maintenance. Revision, licensing and maintenance evidence above also applies to each profile.

### 1. torchvision: direct device propagation inside reference training scripts

**Anchors:** [classification training][VC], [detection training][VD], [segmentation training][VS], [video classification training][VV], [model tests][VT], [build metadata][VP].

| Dimension | Inspected behavior and limit |
| --- | --- |
| 1. Detection | Reference scripts primarily consume a requested device; native-extension build detection in `setup.py` is not a runtime selector. |
| 2. Selection | `get_args_parser` defaults `--device` to `cuda`; `main` constructs `torch.device(args.device)`. This is not See You's CPU-default policy. |
| 3. Validation/errors | No dedicated availability/error contract was found in these scripts. Failures can occur during later placement; dataset loading may fail first and mask a device problem. |
| 4. Placement | Model placement is explicit; classification, segmentation and video loops visibly transfer batches. Detection delegates its execution loop to an imported engine whose body was not captured. These observations support device propagation, not a complete audit of all four execution paths. |
| 5. Fallback | No own silent device-fallback policy was established; absence of one does not prove native operator coverage. |
| 6. Side effects | CLI, distributed initialization and output-directory setup are entangled with the training entrypoint before final placement. Copying the entire pipeline would import unrelated behavior. |
| 7. Diagnostics | A requested CLI value alone does not prove effective tensor placement or operator execution. |
| 8. Tests | `test_classification_model`, `test_segmentation_model`, `test_detection_model`, `test_video_model` use CPU/CUDA parametrization and forward/backward/autocast checks with gates/skips. No MPS cases or selection mocks were found in the inspected file. None ran here. |
| 9. Complexity | Direct device passing is simple; reference dataset/distributed/native-extension machinery is unnecessary for a small selection boundary. |
| 10. Dependencies | The audited v0.25 README compatibility table only reaches PyTorch 2.9 / torchvision 0.24. It does **not** verify a 2.10/0.25 pair. Setup constraints are environment-controlled; native build availability is a separate concern. |
| 11. License/maintenance | BSD-3-Clause; activity snapshot above, not a support certification. |

**Benefit:** straightforward propagation. **Cost:** selection errors can be deferred into a large entrypoint. **Failure hypothesis (unexecuted):** an unavailable requested device may remain undiagnosed until after unrelated dataset or distributed setup fails. **Lesson:** borrow parameter passing, not the CUDA default or full training pipeline.

### 2. Reasoning from Scratch: small selector with hidden numerical policy

**Anchors:** [`ch02.py` lines 10–39][RC], [`ch03.py` lines 52–145][R3], [chapter tests lines 19–154][RT], [metadata][RP].

| Dimension | Inspected behavior and limit |
| --- | --- |
| 1. Detection | `get_device` queries CUDA, MPS and XPU availability. |
| 2. Selection | Priority is CUDA → MPS → XPU → CPU, rather than explicit-only acceleration. |
| 3. Validation/errors | Automatic selection does not provide See You's explicit-request rejection contract; chapter callers can accept a device parameter. |
| 4. Placement | Loading, downloads, checkpoint `torch.load` without `map_location`, `.to` and compilation occur together in chapter code. |
| 5. Fallback | Automatic CPU selection when no accelerator is available is policy, distinct from unsupported-operator fallback. |
| 6. Side effects | `get_device` prints and changes global TF32 precision settings; a selection call is therefore not configuration-neutral. |
| 7. Diagnostics | `generate_stats` checks actual output device, but memory queries may concern another backend; MPS memory is not reported. |
| 8. Tests | `test_get_device_returns_torch_device` covers CPU/CUDA/MPS assertions, not the implemented XPU branch. `test_get_device_tf32_setting_is_compatible_with_torch_compile` mocks CUDA with a PyTorch 2.9–2.10 gate; it does not execute a GPU kernel or compile workload. `test_generate_stats_prints_output` uses dummy generation. None ran here. |
| 9. Complexity | Small functions are understandable; coupling detection, output and numerical policy makes them less reusable. |
| 10. Dependencies | `torch>=2.10,<3` admits the target version but is not runtime proof. Notebook, tokenizer and visualization dependencies are not justified by See You's boundary. |
| 11. License/maintenance | Apache-2.0; recent activity is not a support guarantee. |

**Benefit:** readable functional approach. **Cost:** automatic priorities and TF32 mutation. **Failure hypothesis (unexecuted):** merely resolving a device changes later numerical behavior, while a memory report misrepresents the output backend. **Lesson:** retain small functions and explicit parameters, separate diagnostics and precision policy.

### 3. Lightning: explicit accelerator contracts at framework scale

**Anchors:** [`_AcceleratorConnector` lines 74–532][LC], [device parser][LP], [CUDA accelerator][LCU], [MPS accelerator][LM], [connector tests lines 259–920][LT], [CUDA tests][LCT], [MPS tests][LMT], [requirements][LR].

| Dimension | Inspected behavior and limit |
| --- | --- |
| 1. Detection | Accelerator classes expose availability and device-count queries; CUDA usable-device discovery can allocate tensors and warns about races. |
| 2. Selection | `auto` prefers TPU → MPS → CUDA → CPU; `gpu` prefers MPS → CUDA. These are framework policies, not universal ordering. |
| 3. Validation/errors | Explicit unavailable requests raise `MisconfigurationException`; parser rejects duplicates and invalid logical CUDA IDs. MPS with DDP is rejected. |
| 4. Placement | Connector separates flags, accelerator, cluster environment, strategy and precision. CUDA setup calls `set_device`; strategy handles further execution integration. |
| 5. Fallback | Selection failures and precision adaptation are distinct; not every policy adjustment is device fallback. |
| 6. Side effects | CPU 16-bit mixed precision adapts to bf16 with a warning. CUDA current-device mutation and allocation probes are stronger effects than descriptor construction. |
| 7. Diagnostics | Configuration exceptions make policy visible, but accepted configuration is not proof of successful workload execution. |
| 8. Tests | `test_gpu_accelerator_misconfiguration_exception`, `test_gpu_accelerator_backend_choice_mps`, `test_invalid_ddp_strategy_with_mps` inspect mocked availability/policy; Fabric `test_mps_availability`, `test_set_cuda_device`, `test_find_usable_cuda_devices_error_handling` exercise distinct boundaries, with native gates where needed. None ran here. |
| 9. Complexity | Common accelerator interfaces, registry and injection support real framework variation. Their existence is not a blanket SOLID endorsement or evidence See You needs registries, inheritance or strategies. |
| 10. Dependencies | 2.6.6 `requirements/pytorch/base.txt` declares `torch>=2.1,<2.10`; its comment says upper bounds are removed on installation unless strict. Packaging behavior was not audited: neither compatibility nor incompatibility with 2.10 is resolved here. |
| 11. License/maintenance | Apache-2.0; master was active, while main was stale. |

**Benefit:** explicit errors and separated responsibilities. **Cost:** distributed/precision/registry machinery exceeds the current need. **Failure hypothesis (unexecuted):** a successful availability probe still loses a race for a GPU, or an accepted precision request is changed. **Lesson:** borrow boundary separation and unavailable-device errors without importing the framework.

### 4. Accelerate: shared process state and unified accelerator discovery

**Anchors:** [`PartialState` / `default_device` / `set_device`][AS], [`Accelerator.prepare_model` lines 1737–1853][AC], [`get_torch_accelerator_backend`][AI], [`send_to_device`][AO], [accelerator tests][AT], [utility tests][AUT], [metadata][AP].

| Dimension | Inspected behavior and limit |
| --- | --- |
| 1. Detection | At the exact audited tag, `get_torch_accelerator_backend` delegates to unified `torch.accelerator.current_accelerator` and then backend-specific checks, including CUDA NVML and MPS built/available checks. Do not substitute an older hard-coded priority implementation. |
| 2. Selection | `PartialState` combines CPU forcing, environment device selection and process/distributed policy; `default_device` consults that helper. |
| 3. Validation/errors | Environment selection can store an unusable index as a descriptor; this does not establish that later placement succeeds. |
| 4. Placement | `Accelerator.prepare_model` and recursive `send_to_device` separate selection from model/container movement, but within a larger framework lifecycle. |
| 5. Fallback | Default MPS selection sets `PYTORCH_ENABLE_MPS_FALLBACK=1`. This setting is not execution evidence or proof of registration timing/coverage. Retrying transfer without `non_blocking` is argument compatibility, not device fallback. |
| 6. Side effects | Borg/shared state and environment mutation make selection process-global rather than an isolated function. |
| 7. Diagnostics | State representation reports backend, process and resolved device, not proof of effective placement or native operator execution. |
| 8. Tests | `test_env_var_device` includes mocked device index 64, demonstrating descriptor handling rather than usable GPU 64. `test_accelerator_state_after_reset`, `test_accelerator_cpu_flag_prepare` and `test_send_to_device` cover lifecycle/preparation/nested transfers. None ran here. |
| 9. Complexity | Shared process/distributed state is purposeful for Accelerate, but adds lifecycle coupling unnecessary for one resolved device per run. |
| 10. Dependencies | Python >=3.11 and PyTorch >=2.6 metadata admits 2.10; it does not demonstrate a tested See You configuration. |
| 11. License/maintenance | Apache-2.0; captured main activity is not certification. |

**Benefit:** separation of selection and recursive placement. **Cost:** shared state and implicit fallback environment policy. **Failure hypothesis (unexecuted):** an environment-selected device is printable but unusable, or changing the MPS flag occurs too late to establish intended behavior. **Lesson:** separate descriptors, placement and execution, without adopting shared state or automatic fallback.

### 5. Ultralytics: convenient selection with asymmetric fallback

**Anchors:** [`select_device` lines 179–360 and `autocast` lines 118–161][UC], [trainer lines 158–204 / 287–428][UTR], [`test_select_device` lines 177–236][UT], [CUDA tests][UCT], [metadata][UP].

| Dimension | Inspected behavior and limit |
| --- | --- |
| 1. Detection | Queries visible CUDA devices and current device; `-1` adds idle-GPU selection. |
| 2. Selection | Empty request uses current CUDA when available, otherwise CPU; explicit MPS unavailability falls back to CPU. |
| 3. Validation/errors | Invalid CUDA requests raise `ValueError`; some `torch.device` or non-CPU backend inputs bypass checks. Visible indices are logical, not necessarily physical IDs. |
| 4. Placement | Trainer parses/selects, configures backend, moves the model and configures precision/training; DDP uses a separate rank path. |
| 5. Fallback | MPS-to-CPU selection is not the same as the older-PyTorch MPS autocast precision disable, which does not itself migrate tensors. |
| 6. Side effects | The audited revision does **not** modify `CUDA_VISIBLE_DEVICES`. It can change CUDA current device, thread count and platform backend settings. Avoid attributing older visibility mutation to this pin. |
| 7. Diagnostics | Saved `args.yaml` may retain `mps` after CPU fallback; a selected-device log is not proof of effective placement. |
| 8. Tests | `test_select_device` mocks counts/setters and checks visibility non-mutation, current-device behavior and index mapping. `test_train`, `test_train_cold_process_nonzero_device` and `test_predict_multiple_devices` in the CUDA file are hardware-gated integration evidence in source only; none ran here. |
| 9. Complexity | One helper is convenient but combines resource selection and global policy; trainer/DDP/export infrastructure is unrelated to See You's minimal boundary. |
| 10. Dependencies | Python >=3.8 / PyTorch >=1.8 constraints alone permit 2.10, not certify it. torchvision, OpenCV and the wider application stack are unnecessary additions here. |
| 11. License/maintenance | AGPL-3.0; active captured revision does not establish support. |

**Benefit:** concrete CUDA validation and index tests. **Cost:** silent MPS substitution and configuration effects. **Failure hypothesis (unexecuted):** requested/saved MPS differs from resolved CPU, misleading experiment traceability. **Lesson:** distinguish requested, resolved and effective device and preserve global settings explicitly.

### 6. NeMo Speech: delegated policy and experiment provenance

**Anchors:** [current Speech README lines 9–72][N], [`ModelPT` lines 29–156][NC], [`AppState`][NA], [`exp_manager` lines 804–825][NE], [checkpoint tests lines 28–136][NT], [dependency tests][NDT], [experiment-manager tests][NET], [test configuration lines 56–166][NF], [metadata][NP].

| Dimension | Inspected behavior and limit |
| --- | --- |
| 1. Detection | Runtime device policy is delegated to Lightning; rank/CUDA metadata in helpers and `AppState` is not an independent three-backend resolver. |
| 2. Selection | `ModelPT` inherits `lightning.pytorch.LightningModule` and accepts a concrete `Trainer`; current Speech scope must not be confused with old Megatron paths that returned 404. |
| 3. Validation/errors | Framework configuration and checkpoint constraints do not establish a standalone explicit CPU/MPS/CUDA selection contract. |
| 4. Placement | Framework inheritance, trainer integration, configuration and checkpoint connectors own lifecycle responsibilities. |
| 5. Fallback | No independent three-backend/no-fallback guarantee was established from inspected Speech files; delegated policies still matter. |
| 6. Side effects | Singleton `AppState`, rank metadata and experiment logging bring shared lifecycle state beyond device resolution. |
| 7. Diagnostics | `exp_manager` records argv, Git SHA/diff, logs and selected files on rank zero; this is valuable provenance but not a complete requested/resolved/effective-device or hardware trace. |
| 8. Tests | `test_last_checkpoint_advances_when_metric_plateaus` uses CPU Trainer; `test_s3_checkpoint_load_policy_and_map_location` mocks S3 policy; dependency tests inspect namespaces/lazy imports/telemetry; `test_default_log_dir` and `test_resume` address logging/resume. `conftest` defaults to GPU test mode with explicit `--cpu`, markers/skips and opt-in model downloads. None ran here. |
| 9. Complexity | Framework inheritance plus concrete Trainer coupling, Hydra/OmegaConf and shared state are appropriate evidence of a large application, not a pattern mandate for See You. |
| 10. Dependencies | Python >=3.12 / PyTorch >=2.7 minima and Lightning extras >=2.6.6,<2.7 are not 2.10 runtime proof. CUDA extras target particular newer Torch versions; CUDA-focused README goals are not MPS certification. |
| 11. License/maintenance | Apache-2.0 source, current Speech post-split activity; source licensing does not establish rights to models or assets. |

**Benefit:** explicit provenance and separation of test modes. **Cost:** extensive framework/configuration coupling. **Failure hypothesis (unexecuted):** a complete-looking experiment directory omits effective device/fallback facts needed to reproduce execution. **Lesson:** borrow traceability and honest test-mode labels, not the framework stack.

## Licensing: studying ideas is not copying code

This report compares general practices; it does not incorporate upstream implementation code. Actual reuse requires reviewing the relevant license and notices. BSD and Apache obligations can include attribution, notices and, for Apache, applicable patent/modification terms. Ultralytics' AGPL obligations require assessment of actual use, modification, distribution and remote interaction; section 13 contains conditional source-offer duties for modified network-interacting versions. AGPL is **not** a blanket prohibition on commercial use. No Enterprise exception or alternative license availability was assessed, and this report provides no legal assurance. Source licenses do not license datasets, weights or other assets automatically.

## Lessons for See You, not an adopted design

| Evidence | Candidate lesson | Constraint preserved |
| --- | --- | --- |
| Vision's direct propagation; Reasoning's small functions | Prefer small functions and existing `torch.device` values passed to future scientific code | ES-D02, ES-A02; no speculative registry/plugin/interfaces |
| Lightning's explicit unavailable errors | Separate request parsing, availability, selection and later placement | ES-D05, ES-P04; no silent device substitution |
| Accelerate descriptors and shared state | A resolved descriptor is not a workload probe; avoid process-global policy coupling | ES-T05, ES-R03; one device per run |
| Reasoning precision changes; Ultralytics thread/backend settings | Selection should not silently change precision, threads, visibility or fallback environment | Existing explicit-behavior requirements |
| MPS source registrations and Accelerate environment writes | Report inherited flag values and uncertainty; do not promise all-native MPS execution | Honest verification; policy needs explicit review |
| NeMo provenance and Ultralytics request/result mismatch | Keep requested, resolved and later effective device facts distinct | ES-R01–R03; unknown fields remain unknown |

The approved direction remains CPU default, explicit acceleration and no silent device fallback, without auto-selection or distributed training. At the historical research stage this report did not finalize the component location, interface, diagnostics, logical CUDA indices or inherited MPS policy. Those decisions are now approved and implemented in the [hardware contract](../architecture/hardware-abstraction-design.md), with bounded closure authorized by L8. Recorded mocked tests prove selection/error policy without hardware; they cannot prove tensor operations, autograd, optimizer behavior, numerical quality or backend support. Those workloads remain reserved for later authorized phases.

### Remaining evidence limits

- No runtime compatibility claim follows from a dependency range, README table, mocked test or recent commit.
- No full repository, packaging, security, legal or cross-platform certification was performed. Negative findings are limited to inspected files.
- No actual fallback timing, MPS operator coverage, CUDA initialization success or resource-race outcome was measured.
- External permalinks preserve reference identity but were not fetched again during consolidation. The parallel design document was pending during the original consolidation; it is now approved, implemented and linked above.

## Source index

Links below use full audited commits; the PyTorch baseline above uses the official version tag. File-level anchors are used where the approved evidence did not preserve an exact line interval.

[V]: https://github.com/pytorch/vision/tree/8ac84ee75afb1c327902156b5336f56ad63b7e2f
[VL]: https://github.com/pytorch/vision/blob/8ac84ee75afb1c327902156b5336f56ad63b7e2f/LICENSE
[VC]: https://github.com/pytorch/vision/blob/8ac84ee75afb1c327902156b5336f56ad63b7e2f/references/classification/train.py
[VD]: https://github.com/pytorch/vision/blob/8ac84ee75afb1c327902156b5336f56ad63b7e2f/references/detection/train.py
[VS]: https://github.com/pytorch/vision/blob/8ac84ee75afb1c327902156b5336f56ad63b7e2f/references/segmentation/train.py
[VV]: https://github.com/pytorch/vision/blob/8ac84ee75afb1c327902156b5336f56ad63b7e2f/references/video_classification/train.py
[VT]: https://github.com/pytorch/vision/blob/8ac84ee75afb1c327902156b5336f56ad63b7e2f/test/test_models.py
[VP]: https://github.com/pytorch/vision/blob/8ac84ee75afb1c327902156b5336f56ad63b7e2f/setup.py
[R]: https://github.com/rasbt/reasoning-from-scratch/tree/17f2add470e11508ade0845d4397009bc1aa298d
[RL]: https://github.com/rasbt/reasoning-from-scratch/blob/17f2add470e11508ade0845d4397009bc1aa298d/LICENSE
[RC]: https://github.com/rasbt/reasoning-from-scratch/blob/17f2add470e11508ade0845d4397009bc1aa298d/reasoning_from_scratch/ch02.py#L10-L39
[R3]: https://github.com/rasbt/reasoning-from-scratch/blob/17f2add470e11508ade0845d4397009bc1aa298d/reasoning_from_scratch/ch03.py#L52-L145
[RT]: https://github.com/rasbt/reasoning-from-scratch/blob/17f2add470e11508ade0845d4397009bc1aa298d/tests/test_ch02.py#L19-L154
[RP]: https://github.com/rasbt/reasoning-from-scratch/blob/17f2add470e11508ade0845d4397009bc1aa298d/pyproject.toml
[L]: https://github.com/Lightning-AI/pytorch-lightning/tree/771017e4f39b314b49abd4a1d65905c74268d248
[LL]: https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/LICENSE
[LC]: https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/src/lightning/pytorch/trainer/connectors/accelerator_connector.py#L74-L532
[LP]: https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/src/lightning/fabric/utilities/device_parser.py
[LCU]: https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/src/lightning/fabric/accelerators/cuda.py
[LM]: https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/src/lightning/fabric/accelerators/mps.py
[LT]: https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/tests/tests_pytorch/trainer/connectors/test_accelerator_connector.py#L259-L920
[LCT]: https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/tests/tests_fabric/accelerators/test_cuda.py
[LMT]: https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/tests/tests_fabric/accelerators/test_mps.py
[LR]: https://github.com/Lightning-AI/pytorch-lightning/blob/771017e4f39b314b49abd4a1d65905c74268d248/requirements/pytorch/base.txt
[A]: https://github.com/huggingface/accelerate/tree/f938aab2a89a8822101937446057211b8059527b
[AL]: https://github.com/huggingface/accelerate/blob/f938aab2a89a8822101937446057211b8059527b/LICENSE
[AS]: https://github.com/huggingface/accelerate/blob/f938aab2a89a8822101937446057211b8059527b/src/accelerate/state.py#L722-L812
[AC]: https://github.com/huggingface/accelerate/blob/f938aab2a89a8822101937446057211b8059527b/src/accelerate/accelerator.py#L1737-L1853
[AI]: https://github.com/huggingface/accelerate/blob/f938aab2a89a8822101937446057211b8059527b/src/accelerate/utils/imports.py
[AO]: https://github.com/huggingface/accelerate/blob/f938aab2a89a8822101937446057211b8059527b/src/accelerate/utils/operations.py
[AT]: https://github.com/huggingface/accelerate/blob/f938aab2a89a8822101937446057211b8059527b/tests/test_accelerator.py
[AUT]: https://github.com/huggingface/accelerate/blob/f938aab2a89a8822101937446057211b8059527b/tests/test_utils.py
[AP]: https://github.com/huggingface/accelerate/blob/f938aab2a89a8822101937446057211b8059527b/setup.py
[U]: https://github.com/ultralytics/ultralytics/tree/d0603381f5bfb8bf94dbf1321dfcba946c20d09c
[UL]: https://github.com/ultralytics/ultralytics/blob/d0603381f5bfb8bf94dbf1321dfcba946c20d09c/LICENSE
[UC]: https://github.com/ultralytics/ultralytics/blob/d0603381f5bfb8bf94dbf1321dfcba946c20d09c/ultralytics/utils/torch_utils.py#L118-L360
[UTR]: https://github.com/ultralytics/ultralytics/blob/d0603381f5bfb8bf94dbf1321dfcba946c20d09c/ultralytics/engine/trainer.py#L158-L428
[UT]: https://github.com/ultralytics/ultralytics/blob/d0603381f5bfb8bf94dbf1321dfcba946c20d09c/tests/test_python.py#L177-L236
[UCT]: https://github.com/ultralytics/ultralytics/blob/d0603381f5bfb8bf94dbf1321dfcba946c20d09c/tests/test_cuda.py
[UP]: https://github.com/ultralytics/ultralytics/blob/d0603381f5bfb8bf94dbf1321dfcba946c20d09c/pyproject.toml
[N]: https://github.com/NVIDIA/NeMo/blob/9cb0cb0296fce52fc8662bed23b20ffa6827b94a/README.md#L9-L72
[NL]: https://github.com/NVIDIA/NeMo/blob/9cb0cb0296fce52fc8662bed23b20ffa6827b94a/LICENSE
[NC]: https://github.com/NVIDIA/NeMo/blob/9cb0cb0296fce52fc8662bed23b20ffa6827b94a/nemo/core/classes/modelPT.py#L29-L156
[NA]: https://github.com/NVIDIA/NeMo/blob/9cb0cb0296fce52fc8662bed23b20ffa6827b94a/nemo/utils/app_state.py
[NE]: https://github.com/NVIDIA/NeMo/blob/9cb0cb0296fce52fc8662bed23b20ffa6827b94a/nemo/utils/exp_manager.py#L804-L825
[NT]: https://github.com/NVIDIA/NeMo/blob/9cb0cb0296fce52fc8662bed23b20ffa6827b94a/tests/core/test_lightning_checkpoint_compatibility.py#L28-L136
[NDT]: https://github.com/NVIDIA/NeMo/blob/9cb0cb0296fce52fc8662bed23b20ffa6827b94a/tests/core/test_dependency_compatibility.py
[NET]: https://github.com/NVIDIA/NeMo/blob/9cb0cb0296fce52fc8662bed23b20ffa6827b94a/tests/core/test_exp_manager.py
[NF]: https://github.com/NVIDIA/NeMo/blob/9cb0cb0296fce52fc8662bed23b20ffa6827b94a/tests/conftest.py#L56-L166
[NP]: https://github.com/NVIDIA/NeMo/blob/9cb0cb0296fce52fc8662bed23b20ffa6827b94a/pyproject.toml
