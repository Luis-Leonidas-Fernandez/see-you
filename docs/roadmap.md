# Provisional roadmap

The following learning topics remain an initial proposal, not a definitive sequence or implementation plan:

1. Understand tensors.
2. Study data representation and normalization.
3. Prepare datasets.
4. Study neural networks.
5. Study convolutions.
6. Study transformers.
7. Study training and evaluation.

## Approved order of work

The user approved the following phases. They organize research and learning; they do not approve a neural architecture or implementation.

1. **Scientific ingestion:** incorporate the current relevant Argentine and international papers into LLM Wiki; validate content, formulas, figures, tables, references, and versions.
2. **Architecture selection:** recover prior research on Argentine repositories, update only findings needing verification, and select a scientifically supported reference for study. Prioritize Argentine examples to reduce LSA adaptation friction, without assuming superiority.
3. **Scientific and architectural cross-check:** decompose the selected architecture and trace components to papers, source code, mathematical formulas, modern LLM Wiki books, AI Learning topics, pedagogical prerequisites, and implementation exercises. Produce a scientific and technical traceability matrix.
4. **Implementation and ADR route:** prepare an incremental learning and implementation route, complete [ADR 0004](adr/0004-neural-architecture-reference.md) with evidence, and present the final decision for user approval. Do not begin neural implementation before that approval.

The reference analysis and its unresolved questions are in [Argentine models research](research/argentine-models-analysis.md). The definitive roadmap will be developed using LLM Wiki, Gemini, and the scientific library; its order and scope remain open to revision based on study and evidence. The learning topics above are preserved. [E00](../experiments/E00/README.md) remains planned and unexecuted, with its existing objective unchanged.

## Cross-platform infrastructure plan

This plan is separate from the scientific and architecture-selection roadmap above and [ADR 0004](adr/0004-neural-architecture-reference.md). On 2027-01-01 the user closed its documentary phases 0 and 1:

| Phase | State | Evidence |
| --- | --- | --- |
| 0 — Research consolidation | **Closed** | [Literature review](research/cross-platform-literature-review.md) and [technical audit](research/cross-platform-technical-audit.md), with access limitations preserved. |
| 1 — Initial technical requirements | **Closed** | [Approved requirements](requirements/initial-technical-requirements.md), including scientific reproducibility and an E00-independent future infrastructure check, and [compatibility matrix](requirements/platform-compatibility-matrix.md). |
| 2 — Python environment design | **Closed documentarily** | [Python environment design](architecture/python-environment-design.md); approved as a design, not implemented or validated. |
| 3 — Python environment implementation | **Not started** | Requires phase-2 closure and explicit authorization. |
| 4 — Hardware abstraction | **Not started** | Device contract after the environment foundation. |
| 5 — Minimal infrastructure experiment | **Not started** | Independent of E00; follows the device contract. |
| 6 — Cross-platform testing | **Not started** | Requires the minimal check and access to actual targets. |
| 7 — Scientific reproducibility | **Not started** | Requires evidence and experiment traceability checks. |
| 8 — Collaborator onboarding | **Not started** | Requires reviewed setup evidence and instructions. |

The design distinguishes conceptual requirement relationships from implementation dependencies and execution order for the RF-001/RNF-002 and RF-002/RF-003 cycles. Python, PyTorch, pytest, uv and CUDA 12.8 remain candidates, not validated final versions; avoid speculative dependencies. A single lockfile remains a hypothesis to verify in phase 3. Installation profiles require evidence of the packages actually resolved and installed; declared extras or a successful bare sync are insufficient. Installation, dependency resolution, CPU execution, MPS, CUDA and cross-platform checks remain unvalidated. No target is currently declared supported. Infrastructure phases 3–8 and their review gates are in the design; none has started, and phase 3 requires explicit user authorization despite phase-2 closure.

### Cross-cutting research — software-engineering standards

The separate, cross-cutting research is complete. The user approved [Engineering Standards v1.0](engineering/engineering-standards.md) on 2027-01-01. The standards apply according to their scope, classification and timing; their approval does not reopen phases 0 or 1, authorize phase 3, or alter the scientific roadmap.
