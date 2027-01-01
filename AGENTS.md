# Project working rules

- Preserve the modular monolith and its documented responsibility boundaries; respect existing architecture decisions and record relevant changes in `docs/adr/`.
- Make small, reviewable changes with checks proportionate to existing functionality. Do not add empty modules, speculative abstractions, redundant validators, or infrastructure without a concrete need.
- Study the relevant concepts in *Deep Learning with PyTorch, Second Edition* (2026) and research papers before implementing a technique. Keep development incremental.
- Preserve original data, provenance, dataset versions, and the separation of signers across training, validation, and test sets. Fit preprocessing statistics on training data only; apply augmentation only to training data.
- Record scientific questions, sources, protocols, configurations, seeds, hardware, metrics, limitations, and conclusions. Never invent experimental results or imply a planned experiment was executed.
- Distinguish software tests from scientific evaluation. Future smoke tests should use small or synthetic data and avoid lengthy training.
- Do not download datasets or models, add dependencies without justification, delete existing files without authorization, publish changes, or commit automatically.
- Preserve the README banner and visual identity. Follow the project's existing English-language documentation convention.

The [engineering standards](docs/engineering/engineering-standards.md) are approved and apply according to their scope, classification and timing; the working rules above and existing ADRs remain authoritative.
