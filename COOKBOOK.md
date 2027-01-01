# Cookbook

The repository is currently documentation-only. No environment installation, dataset download, model execution, or training is required to follow the steps below.

## Start a research cycle

1. Study the relevant section of *Deep Learning with PyTorch, Second Edition* (2026) and the applicable papers; record sources in `references/`.
2. Formulate a question and hypothesis, then document the protocol and comparison in an experiment directory using the fields in `experiments/README.md`.
3. When implementation and data are authorized, record provenance, signer-disjoint splits, configuration, seeds, hardware, metrics, results, and limitations. Keep raw data unchanged.
4. Record what was learned and any open decisions in `docs/research_log.md`; record consequential architecture decisions in `docs/adr/`.

`experiments/E00/` is planned, not executed. Do not report results until an experiment has actually run and its evidence is available.

## Future environment

Consider `uv` when the first concrete Python functionality needs a reproducible environment. The conditions and verification required before adoption are documented in [ADR 0003](docs/adr/0003-future-dependency-management.md). No dependencies or lockfile are provided yet.

The [engineering standards](docs/engineering/engineering-standards.md) are approved and apply according to their scope, classification and timing. Their approval does not authorize beginning phase 3.
