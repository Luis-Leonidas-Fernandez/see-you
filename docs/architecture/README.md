# Architecture

See You follows a **modular monolith**: one evolving project with explicit responsibility boundaries, rather than separate services. The boundaries are design guidance, not implemented modules. See [ADR 0001](../adr/0001-modular-monolith.md).

## Initial architecture: what exists

Documentation, references, a planned experiment, and placeholder directories exist. There is no dataset, executable application, model, training pipeline, dependency manifest, or test suite yet. `runs/` is the single local location for generated experiment outputs; `experiments/` holds experiment descriptions and evidence.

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

Unit tests check isolated behavior; integration tests check collaborating components; smoke tests check a minimal end-to-end path using small or synthetic data. Scientific experiments evaluate a research hypothesis against an appropriate baseline. Passing software tests alone does not establish predictive capability. No test infrastructure or experiment manager is implemented yet.

## Cross-platform environment design

The [phase 2 Python environment design](python-environment-design.md) is documentarily closed by user approval. Its configuration examples and candidate versions remain unvalidated; no environment, platform or accelerator has been implemented or validated, and phase 3 requires separate authorization.
