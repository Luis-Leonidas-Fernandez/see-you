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

See You follows a **modular monolith**: one project with clear responsibility boundaries, not a collection of separate services. The initial architecture consists of documentation, research records, and placeholder directories; the application and its modules are not implemented yet.

As concrete research needs arise, the target architecture will separate offline curation, data preparation, and PyTorch dataset integration. Original data must remain unchanged; signer-disjoint splits, training-only augmentation, and training-only preprocessing statistics are future requirements, not implemented protections. See the [architecture guide](docs/architecture/README.md) and [modular monolith decision](docs/adr/0001-modular-monolith.md).

## Structure

- `docs/`: [architecture](docs/architecture/README.md), provisional roadmap, research log, and architecture decision records (`adr/`).
- `references/`: bibliographic references and external resources, without copies.
- `notebooks/`: future exploratory notebooks.
- `data/`: provenance-aware separation of raw, interim, and processed data.
- `src/see_you/`: future source code for a modular monolith.
- `experiments/`: individually documented experiments; `E00/` is planned, not executed.
- `tests/`: future automated tests.
- `runs/`: local experiment outputs, excluded from version control.

## Method

Study the underlying concepts first; formulate a question or hypothesis; design and run a bounded experiment; record results and limitations; and justify decisions before extending the system. Architecture and the roadmap evolve incrementally with evidence. See [the research log](docs/research_log.md), [roadmap](docs/roadmap.md), and [cookbook](COOKBOOK.md).

## Initial status and constraints

The project contains documentation and placeholder directories only. No dataset, model, training code, or dependencies are included. Development targets a MacBook Pro M4 Pro with 24 GB of unified memory; experiment design must account for this finite shared memory budget. Dependency management and accelerator compatibility will be verified when implementation requires them.
