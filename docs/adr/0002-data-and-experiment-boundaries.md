# ADR 0002: Data and experiment boundaries

- **Status:** Accepted
- **Context:** Reproducible sign-language research needs traceable inputs and evaluation that avoids leakage between signers.
- **Decision:** Preserve raw inputs; record provenance and derived transformations. Future splits must be signer-disjoint, learned preprocessing statistics must use training data only, and augmentation must be restricted to training. Store experiment protocols and evidence in `experiments/`, learning and pending decisions in `docs/research_log.md`, and generated local outputs in `runs/`.
- **Consequences:** Future pipelines must verify these properties and record versions and split assignments. These requirements are not yet enforced by code. No automatic experiment manager is introduced.
