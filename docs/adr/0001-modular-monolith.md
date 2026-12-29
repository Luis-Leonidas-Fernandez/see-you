# ADR 0001: Modular monolith

- **Status:** Accepted
- **Context:** See You is an early research and learning project with no implemented application. It needs clear boundaries without distributed-system overhead.
- **Decision:** Develop one modular monolith. Separate offline curation, data preparation, and PyTorch dataset integration by responsibility when concrete functionality warrants them. The current structure is distinct from the longer-term target described in `docs/architecture/README.md`.
- **Consequences:** Components can evolve and be tested independently within one project. Boundaries require discipline, and future code must not be pre-created solely to mirror the target diagram.
