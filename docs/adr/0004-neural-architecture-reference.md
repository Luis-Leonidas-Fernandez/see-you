# ADR 0004 — Neural Architecture Reference for See-You

- **Status:** Proposed

## Context

See You is an Argentine Sign Language (LSA) research, learning, and applied-development project. The team is beginning its neural-network education. Prior Argentine and international research, repository audits, and a historical B00/B01 laboratory are available. LLM Wiki is the scientific foundations library. Initial hardware is a MacBook Pro M4 Pro with 24 GB unified memory; feasibility has not been measured.

## Proposed decision

Prioritize Argentine architectural references when evaluating a suitable model for LSA, with the goal of reducing adaptation friction, not as a guarantee of better performance. Use the recovered research and audits, and treat KeypointsModel-LSA as the **preliminary preferred candidate for study**, not a definitively accepted architecture.

Understand each selected component before implementation; cross-check it against scientific papers, source code, mathematics and modern books in LLM Wiki. Reconstruct incrementally only after approval rather than copying a complete implementation without understanding it. Preserve B00/B01 as historical references and possible comparators. Do not adopt an architecture until the scientific and bibliographic investigation is complete and the user approves the final decision. No neural implementation starts before that approval.

The [research analysis](../research/argentine-models-analysis.md) distinguishes primary evidence, historical claims and unresolved questions. The proposed preference is pedagogical, not a claim of validated superiority.

## Alternatives considered

- **KeypointsModel-LSA:** preliminary candidate; direct keypoint-to-text structure is historically described as approachable, but revision-specific details and risks need verification.
- **SignformerAdaptation-LSA:** Argentine translation adaptation with a revision-specific prior audit; configuration and reproducibility findings require resolution.
- **International architectures:** useful scientific comparisons and potential transfer references, but data, representation, compute and language adaptation must be evaluated.
- **Own B01:** a documented historical small Transformer and possible comparator; synthetic checks do not establish LSA performance.
- **Other relevant Argentine architectures:** remain eligible when supported by identifiable scientific and source evidence.

## Consequences and acceptance conditions

**Potential benefits:** reuse local scientific work, reduce avoidable task and data mismatch, and build understanding through traceable components.

**Risks and dependencies:** Argentine origin does not establish quality or compatibility; a historical preference may be incomplete or stale. Dataset versions, usage rights, signer-disjoint splits, source revisions, masks, checkpoints, training protocol, and Apple Silicon feasibility require independent verification. Focusing too narrowly could overlook a stronger international reference.

Before accepting or reconsidering this proposal, complete the four phases in the [roadmap](../roadmap.md), compare alternatives and their evidence, document limitations and pedagogical dependencies, verify reproducibility and evaluation boundaries, and obtain explicit user approval. Unverified evidence remains open rather than becoming an implicit acceptance.

This proposal does not supersede [ADR 0001](0001-modular-monolith.md), [ADR 0002](0002-data-and-experiment-boundaries.md), or [ADR 0003](0003-future-dependency-management.md).
