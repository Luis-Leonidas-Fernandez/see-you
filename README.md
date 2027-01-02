<p align="center">
  <img src="assets/banner.png"
       alt="See You — Lengua de señas argentina e inteligencia artificial"
       width="100%">
</p>


# See You

See You is a research and learning project exploring Argentine Sign Language (LSA) recognition and translation to Spanish text. The initial focus is isolated sign recognition; continuous translation is a long-term research objective, not a claim of current capability.

## Objectives

- Scientific: study representations, experiments, and evaluation methods, recording evidence and limitations.
- Educational: understand, implement, and evaluate each component progressively, guided by *Deep Learning with PyTorch, Second Edition* (2026) and relevant research papers.

## Architecture

See You follows a **modular monolith**: one project with clear responsibility boundaries, not a collection of separate services. Documentation, research records, environment setup checks and the approved hardware selector exist; scientific application modules remain future work.

As concrete research needs arise, the target architecture will separate offline curation, data preparation, and PyTorch dataset integration. Original data must remain unchanged; signer-disjoint splits, training-only augmentation, and training-only preprocessing statistics are future requirements, not implemented protections. See the [architecture guide](docs/architecture/README.md) and [modular monolith decision](docs/adr/0001-modular-monolith.md).

## Structure

- `docs/`: [architecture](docs/architecture/README.md), provisional roadmap, research log, and architecture decision records (`adr/`).
- `references/`: bibliographic references and external resources, without copies.
- `notebooks/`: future exploratory notebooks.
- `data/`: provenance-aware separation of raw, interim, and processed data.
- `src/see_you/`: research package with the implemented `hardware` subpackage; future scientific modules belong to the modular monolith.
- `experiments/`: individually documented experiments; `E00/` is planned, not executed.
- `tests/`: automated environment setup checks and hardware-independent selector tests.
- `runs/`: local experiment outputs, excluded from version control.

## Method

Study the underlying concepts first; formulate a question or hypothesis; design and run a bounded experiment; record results and limitations; and justify decisions before extending the system. Architecture and the roadmap evolve incrementally with evidence. See [the research log](docs/research_log.md), [roadmap](docs/roadmap.md), and [cookbook](COOKBOOK.md).

## Initial status and constraints

Phase 3's minimal Python environment is closed within its approved bounded scope by explicit human approval (task L7). It uses uv 0.13.11, Python 3.13.18, PyTorch 2.10.0 and pytest 9.0.2. See the [cookbook](COOKBOOK.md) for setup and the [validation record](docs/architecture/phase-3-validation.md) for evidence and open requirements.

Two clean macOS ARM64 CPU installations and imports passed on the M4 Pro (24 GB); this is not CPU numerical execution, full platform support, or MPS/CUDA validation. Independent verification passed; seven automated tests and the equivalent-path correction are recorded in the validation record. Local recreations used available cache, not a cold-cache install. One lockfile serves the explicit mutually exclusive `cpu`/`cu128` profiles. No dataset, model or training code is included. Phase 4 is formally closed within its approved bounded scope by human approval (task L8): the hardware package, public `resolve_device` contract and tests are accepted after independent verification and native approval. Recorded results are 75 phase-4 cases / 82 accumulated passes, not workload validation. Phase 5 is formally closed within its approved bounded scope by human approval: the [canonical closure record](docs/architecture/infrastructure-smoke.md#formal-bounded-closure) links actual CPU/MPS evidence and remaining limitations. Phases 6–8 have not started. See the [approved hardware contract](docs/architecture/hardware-abstraction-design.md) and [implementation evidence](docs/architecture/hardware-abstraction-validation.md). Future experiment design must respect the machine's finite shared memory budget.
