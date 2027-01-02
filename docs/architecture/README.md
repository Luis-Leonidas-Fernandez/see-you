# Architecture

See You follows a **modular monolith**: one evolving project with explicit responsibility boundaries, rather than separate services. Future scientific boundaries remain design guidance; the hardware selection boundary is implemented. See [ADR 0001](../adr/0001-modular-monolith.md).

## Initial architecture: what exists

Documentation, references, a planned experiment, environment setup/check code, the `see_you.hardware` selector and their tests exist. Phase 3 is closed within its approved bounded scope; there is no dataset, model or training pipeline. `runs/` is the single local location for generated experiment outputs; `experiments/` holds experiment descriptions and evidence.

## Target architecture: introduce only when needed

| Responsibility | Intended location | Boundary |
| --- | --- | --- |
| Data storage | `data/` | Original, intermediate, and processed artifacts; original inputs remain unchanged. |
| Offline curation | `src/see_you/curation/` | Cleaning, corrupt-sample detection, deduplication, segmentation, and keypoint extraction when justified. |
| Data preparation | `src/see_you/data/` | Normalization, transformations, and tensor preparation. |
| PyTorch integration | `src/see_you/datasets/` | Dataset, DataLoader, collation, and sampling. |
| Learning and evaluation | Future modules under `src/see_you/` | Models, training, evaluation, inference, and checkpoints only as research requires. |

A split by signer, training-only augmentation, and training-only fitted statistics are requirements for future data pipelines, not implemented protections. Record dataset versions, split assignments, provenance, and transformations. Avoid overlapping responsibilities and premature modules.

## Three connected loops

- **Scientific:** paper → hypothesis → protocol → experiment → result.
- **Engineering:** design → implementation → tests → training → evaluation.
- **Personal learning:** understand a technique → guided implementation → error analysis → consolidate learning.

The experiment record specifies the question, procedure, and evidence; the research log records learning and pending decisions. Architecture decisions belong in `docs/adr/`.

## Verification and evidence

Unit tests check isolated behavior; integration tests check collaborating components; smoke tests check a minimal end-to-end path using small or synthetic data. Scientific experiments evaluate a research hypothesis against an appropriate baseline. Passing software tests alone does not establish predictive capability. Environment tests exist; no experiment manager exists. The [bounded infrastructure smoke is formally closed by human approval](infrastructure-smoke.md#formal-bounded-closure); its canonical record owns evidence and limitations.

## Cross-platform environment design

The [Python environment design](python-environment-design.md) preserves the historical phase-2 proposal and records approved phase-3 implementation and bounded closure. The [validation record](phase-3-validation.md) owns executable evidence and remaining platform limitations.

## Approved hardware selection design

The [phase-4 hardware contract](hardware-abstraction-design.md), informed by the [approved research](../research/hardware-abstraction-audit.md), is approved. The L5 implementation gate was satisfied; L8 now approves the package, public contract and tests and formally closes phase 4 within its bounded scope. The specialized `see_you.hardware` package publicly exports `resolve_device`, with implementation internal to `device.py`. The [implementation evidence](hardware-abstraction-validation.md) records 75 mocked selector tests plus seven preserved setup tests. Independent T5 technical verification passed without blockers (82 candidate tests, seven baseline tests and 15 independent scratch probes); native review was approved and acknowledged, and human review/closure approval is fulfilled by L8. Phase 5 is now [formally closed within its approved bounded scope](infrastructure-smoke.md#formal-bounded-closure), with CPU/MPS smoke evidence accepted by the human. No general accelerator support claim follows.
