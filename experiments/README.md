# Experiment records

Each experiment has its own directory and a status such as planned, in progress, or completed. E00 is planned and has not been executed. Record evidence when available; mark unknown or pending fields explicitly rather than inventing results.

## Record fields

- Identifier and status.
- Reference paper or other source.
- Research question and hypothesis.
- Technique and comparison baseline.
- Dataset, version, provenance, and signer-disjoint split.
- Protocol, configuration, preprocessing, and random seeds.
- Hardware and execution environment.
- Metrics and evaluation procedure.
- Results and supporting artifact locations.
- Limitations and conclusions.

Keep generated artifacts in `runs/` and link them from the experiment record. Use `docs/research_log.md` for learning and pending decisions rather than duplicating the full protocol and results. This is a documentation convention, not an automated experiment manager.
