# Engineering Standards v1.0

**Status: Approved. Version: 1.0. Approval date: 2027-01-01.** This document consolidates the reviewed R01–R40 proposal and five additional practices. The standards apply according to each rule’s scope, classification and timing. Existing [working rules](../../AGENTS.md), [cookbook](../../COOKBOOK.md), [ADRs](../architecture/README.md), and [14 approved technical requirements](../requirements/initial-technical-requirements.md) remain authoritative. Phase 3 is not authorized by this document; [E00](../../experiments/E00/README.md) is unchanged.

## Reading and exception policy

Stable identifiers `ES-<area>-<number>` identify the consolidated rules. `M` means mandatory, `R` recommended, and `C` means conditional rules apply when their stated condition is met, subject to authorized exceptions. Application times name the earliest relevant phase, not an authorization to begin it. Verification is proportional to behavior and risk; human judgment is not converted into arbitrary automated thresholds.

`J` means an exception may be proposed with documented rationale and explicit approval where required. `—` means no exception is specified for that rule; an existing ADR or user instruction is never overridden by an exception in these standards. An unavailable check must be recorded as unavailable, not silently waived. Accepted architectural, data, authorization and safety constraints require the approval mechanisms already applicable to them.

## 1. Proportional design

| ID and rule | Scope | Class / time | Verification | Exception |
| --- | --- | --- | --- | --- |
| **ES-D01 Responsibility and cohesion:** give each module, function or class a clear, related purpose and minimize unnecessary coupling. | Changed design and code | M / phase 3 onward | Human design review against actual responsibilities | J: justify pragmatic grouping without concealing responsibilities. |
| **ES-D02 Simplicity and demonstrated need:** prefer understandable, testable solutions; do not introduce features, modules, dependencies or abstractions without a concrete need. | Design and dependencies | M / phase 3 onward | Review alternatives and evidence of need | — |
| **ES-D03 Controlled duplication:** avoid duplicating knowledge or logic; do not abstract merely because code looks similar. | Changed code | M / phase 3 onward | Review behavior and change impact | J: explain intentional local duplication. |
| **ES-D04 Composition and SOLID:** prefer composition over complex inheritance and apply SOLID only where it improves the actual design. | Component design | R / when alternatives arise | Human review of tradeoffs; no metric gate | J: inheritance or a simpler direct design may be justified. |
| **ES-D05 Explicit behavior:** make important dependencies, parameters, configuration, side effects and failures identifiable. | Component boundaries | M / phase 3 onward | Review interfaces and observable behavior | J: document a deliberate hidden implementation detail. |

## 2. Existing architecture

| ID and rule | Scope | Class / time | Verification | Exception |
| --- | --- | --- | --- | --- |
| **ES-A01 Modular monolith:** preserve ADR 0001; do not introduce microservices or alter approved architecture without justification and required approval. | Repository architecture | M / phase 3 onward | Architecture review against ADR 0001 | — |
| **ES-A02 Device-independent scientific logic:** do not hard-code CPU, MPS or CUDA into neural logic; pass the selected device through an appropriate boundary. | Future scientific code | M / hardware abstraction and neural work | Contract tests and code review | —; backend-specific operator limitations must be reported. |
| **ES-A03 Behavioral contracts:** define explicit contracts where alternative implementations are actually needed and verify equivalent required behavior. | Substitutable components | C / when alternatives exist | Contract tests and human review | —; no speculative interface is required. |
| **ES-A04 Scientific responsibilities:** distinguish data loading, preprocessing, models, training and evaluation when those functions exist. | Future ML components | M / neural development | Architecture and tests review | J: small cohesive implementations need not be split prematurely. |
| **ES-A05 Configuration boundary:** keep unnecessary machine-, dataset- and experiment-specific values out of scientific logic. | Environment and experiments | M / phase 3 onward | Configuration and code review | J: justify constants intrinsic to an algorithm. |
| **ES-A06 Trace architectural decisions:** record relevant architectural changes, alternatives, rationale and consequences using ADRs and the required approval process. | Material architecture decisions | C / when such a decision arises | ADR and approval review | — |

## 3. Python code quality

| ID and rule | Scope | Class / time | Verification | Exception |
| --- | --- | --- | --- | --- |
| **ES-P01 Idiomatic Python:** write readable Python consistent with PEP 8, PEP 20 and approved project conventions. | Python code | M / phase 3 onward | Human review; approved lint/format checks if available | J: documented, justified style deviation. |
| **ES-P02 Useful types and contracts:** annotate public interfaces and components where types clarify behavior; do not treat annotations as runtime validation. | Public interfaces and relevant boundaries | M / first applicable code | Type review; approved type checker if selected | J: document a genuinely unclear or unsupported type. |
| **ES-P03 Useful documentation:** document responsibilities, parameters, returns, constraints and non-obvious behavior; do not repeat obvious code. | Public and non-obvious behavior | M / first applicable code | Human documentation review | J: omit inapplicable fields when the behavior is self-evident. |
| **ES-P04 Explicit errors:** detect invalid configuration and relevant failures promptly; do not conceal exceptions or silently substitute behavior. | Configuration and failure paths | M / phase 3 onward | Error-path tests and review | J: an explicitly documented and observable recovery is permitted. |

## 4. Dependencies and portability

| ID and rule | Scope | Class / time | Verification | Exception |
| --- | --- | --- | --- | --- |
| **ES-I01 Portable configuration:** avoid unjustified fixed personal paths, OS-specific commands and hardware assumptions; document necessary platform-specific behavior. | Setup, paths and hardware | M / phase 3 onward | Cross-platform review; tests on available targets | J: justify and document a necessary platform-specific operation. |
| **ES-I02 Justified dependencies:** each new dependency requires a concrete need and compatibility assessment, consistent with ADR 0003. | Dependency changes | M / phase 3 onward | Review need, provenance, licenses and compatibility | — |
| **ES-I03 Licenses and permissions:** verify usage and redistribution permissions separately for data, source code and model weights before use or incorporation. | External material | M / before use | Source/license and permission review | —; unresolved rights remain unresolved. |
| **ES-I04 Personal data and credentials:** avoid exposing personal data or credentials in source, logs, configuration and shared artifacts; apply access and handling controls appropriate to the data. | Data, code and artifacts | M / before handling sensitive material | Human review and approved security checks | —; lawful handling may require additional controls. |

## 5. Verification and testing

| ID and rule | Scope | Class / time | Verification | Exception |
| --- | --- | --- | --- | --- |
| **ES-T01 Acceptance and proportionate tests:** define observable acceptance criteria for new functionality and test according to responsibility and risk. | Functional changes | M / phase 3 onward | Focused tests and review of criteria | J: explain when deterministic automation is not meaningful or available. |
| **ES-T02 Regression protection:** accompany a defect fix with a test that detects recurrence when technically feasible. | Bug fixes | M / first applicable fix | Reproducing regression test | J: document why a runnable reproduction is unavailable. |
| **ES-T03 Test levels:** use unit, integration and smoke tests as relevant; add property, system or other tests when a concrete risk warrants them. | Test strategy | M / phase 3 onward | Review behavior coverage, not a fixed pyramid quota | J: document an unavailable or inapplicable level. |
| **ES-T04 Honest verification:** run applicable checks before integration and report commands, outcomes, failures, omissions and blockers; never label an unrun or skipped check as passed. | Every change | M / phase 3 onward | Human review of observed results | — |
| **ES-T05 Evidence before support claims:** declare a platform or accelerator supported only with execution evidence for an identifiable configuration. | Platform and accelerator claims | M / when making a support claim | Recorded real execution and configuration | —; untested targets remain unvalidated. |

## 6. Data and science

| ID and rule | Scope | Class / time | Verification | Exception |
| --- | --- | --- | --- | --- |
| **ES-ML01 Data integrity and leakage:** preserve raw data and provenance; enforce signer-disjoint splits, fit learned transformations only on train, and apply augmentation only to train, as required by ADR 0002. | Dataset and preprocessing | M / before using data | Manifest/split audit and transformation tests | —; no weaker split is approved by these standards. |
| **ES-ML02 Tensor boundaries:** check dimensions, types, devices and numerical conditions at relevant neural-component boundaries. | Future neural components | M / neural development | Boundary tests and review | J: avoid redundant validation where an existing contract already guarantees it. |
| **ES-ML03 Comparable scientific evidence:** do not assert model superiority without comparable evaluation, suitable metrics and documented conditions and limitations. | Scientific claims | M / reporting results | Protocol, baseline and scientific review | — |
| **ES-ML04 Experimental versus reusable code:** identify experiments and promote code only after defining and meeting evidence and understanding criteria. | Experimental implementations | M / when promoting code | Review tests, limitations and explanation | —; criteria are defined for each promotion. |
| **ES-ML05 Protect final evaluation:** freeze the evaluation protocol and model-selection decisions before using the final test set; do not use final-test feedback to select or tune models. Any deliberate reuse and its consequences must be explicitly approved and documented. | Scientific evaluation | M / before final evaluation | Protocol and access/output review | J: explicit user-approved reuse must invalidate any independence claim affected. |

## 7. Reproducibility

| ID and rule | Scope | Class / time | Verification | Exception |
| --- | --- | --- | --- | --- |
| **ES-R01 Experiment traceability:** record code, versions, dependencies, configuration, data, seeds, hardware, metrics and artifacts, including unavailable fields, as required by the approved requirements. | Experiments | M / first experiment | Review an experiment record against required fields | — |
| **ES-R02 Distinguish reproducibility and determinism:** report environment and experimental reproducibility separately from numerical determinism; a seed alone does not guarantee cross-device identity. | Experiments and claims | M / reporting results | Review setup, tolerances and limitations | — |
| **ES-R03 Trace supported configurations:** for every support claim record OS, architecture, relevant software versions, hardware/backend and execution evidence. | Platform support | M / when claiming support | Review matrix and dated execution evidence | —; untested configurations stay unvalidated. |

## 8. Collaboration

| ID and rule | Scope | Class / time | Verification | Exception |
| --- | --- | --- | --- | --- |
| **ES-C01 Scoped task:** specify objective, scope, constraints and acceptance criteria before implementation, proportionate to the task. | Implementation work | M / phase 3 onward | Review task scope and acceptance evidence | J: a small change may use a concise request rather than a separate artifact. |
| **ES-C02 Incremental contribution:** keep changes small, understandable and verifiable without artificially splitting one coherent behavior. | Changes | M / phase 3 onward | Diff review | J: explain a necessary larger coherent change. |
| **ES-C03 Human review and integration:** review relevant code, tests and documentation before integration; follow a collaboration flow once explicitly approved. | Integration | M / first relevant integration | Human review and recorded applicable checks | J: any exception requires the project's applicable authorization. |
| **ES-C04 Human understanding:** contributors must be able to explain the responsibilities, foundations and limitations of components they introduce. | Contributors and review | M / first contribution | Conversation, review notes or demonstration | J: scope the explanation to the contribution, not the entire system. |

## 9. AI-agent collaboration

| ID and rule | Scope | Class / time | Verification | Exception |
| --- | --- | --- | --- | --- |
| **ES-AI01 Authorized scope:** agents work only on authorized tasks and edit surfaces, respecting project instructions and ADRs. | Agent work | M / all agent actions | Review scope and diff | — |
| **ES-AI02 Inspect before changing:** agents inspect relevant context, recover applicable decisions and check duplication or contradiction before modifying code. | Agent changes | M / before changes | Evidence references and diff review | J: depth remains proportional to the task. |
| **ES-AI03 Report evidence:** agents report changed files, checks, outcomes, failures and open issues without inventing results. | Agent deliverables | M / every deliverable | Compare report with observed evidence | — |
| **ES-AI04 Human authorization:** agents do not introduce architectural decisions, dependencies, tools or integration operations beyond granted authority. | Agent operations | M / all agent actions | Authorization and change review | — |

## 10. Evolution of standards

| ID and rule | Scope | Class / time | Verification | Exception |
| --- | --- | --- | --- | --- |
| **ES-E01 Review and evolve:** revise standards through documented proposals and explicit approval; record material exceptions without weakening existing ADRs or user instructions. | These standards and future revisions | C / when standards or exceptions change | Document and approval review | — |

## Workflow and tool candidates

Use incremental, bounded work and human review. Apply test-first development when behavior is deterministic, a meaningful runnable test exists and the expected result is clear; otherwise document why it is inapplicable and use proportionate checks. GitHub Flow is a **candidate** for the collaborative stage, not an adopted branch policy. A simple Kanban view is conditional on concurrent work. Contributors should understand and explain their own changes.

`pytest` is the candidate already approved in the infrastructure design, subject to the existing validation gates. Evaluate Ruff, mypy or Pyright, pre-commit and GitHub Actions only when a concrete need exists; none is installed or adopted by these standards. Avoid redundant formatter or type-checker chains without an explicit reason. Human review remains necessary for subjective design and scientific judgments.

## Original R01–R40 correspondence

`Retained` preserves the substantive rule; `Merged` combines overlapping obligations; `Reworded` clarifies scope or ambiguity; `Conditional` applies only when the triggering need exists. These labels describe how the original rules were consolidated. No original rule is rejected or silently discarded.

| Original | Consolidated ID | Disposition and justification |
| --- | --- | --- |
| R01 | ES-D01 | Merged: responsibility and cohesion are reviewed together. |
| R02 | ES-D02 | Merged: simplicity and demonstrated need constrain the same design choice. |
| R03 | ES-D02 | Merged: avoid speculative work while preserving necessity. |
| R04 | ES-D03 | Retained: control duplication without premature abstraction. |
| R05 | ES-D01 | Merged: cohesion and coupling accompany clear responsibility. |
| R06 | ES-D04 | Conditional: composition is preferred over complex inheritance, not mandatory in every case. |
| R07 | ES-D04 | Merged: SOLID remains proportional and non-mechanical. |
| R08 | ES-D05 | Retained: important parameters, effects and failures are explicit. |
| R09 | ES-A01 | Retained: ADR 0001 and architectural approval remain authoritative. |
| R10 | ES-A02 | Retained: scientific logic does not hard-code a device. |
| R11 | ES-A03 | Conditional: explicit contracts are required when alternatives are needed. |
| R12 | ES-A04 | Retained: scientific responsibilities separate when functionality exists. |
| R13 | ES-A05 | Retained: avoid unnecessary embedded environment and experiment values. |
| R14 | ES-A06 | Conditional: ADRs apply to relevant architectural changes. |
| R15 | ES-P01 | Retained: idiomatic Python and project conventions. |
| R16 | ES-P02 | Retained: useful annotations with runtime-validation distinction. |
| R17 | ES-P03 | Retained: useful documentation rather than redundant comments. |
| R18 | ES-P04 | Retained: explicit errors and no silent substitution. |
| R19 | ES-I01 | Reworded: prohibit unjustified rigid assumptions, not every absolute path. |
| R20 | ES-I02 | Retained: dependency need and compatibility are reviewed. |
| R21 | ES-T01 | Retained: acceptance criteria and tests proportional to risk. |
| R22 | ES-T02 | Retained: regression tests when technically feasible. |
| R23 | ES-T03 | Retained: relevant test levels without a rigid pyramid quota. |
| R24 | ES-T04 | Merged: execute applicable checks and report outcomes. |
| R25 | ES-T04 | Merged: skipped or blocked checks cannot be reported as passed. |
| R26 | ES-T05, ES-R03 | Retained across testing and traceability: claims require execution evidence and configuration. |
| R27 | ES-ML01 | Merged: raw data, provenance and ADR 0002 boundaries. |
| R28 | ES-ML01 | Merged: preserve train-only fit, train-only augmentation and signer separation. |
| R29 | ES-ML02 | Retained: validate tensor boundaries without redundant validators. |
| R30 | ES-R01 | Retained: record experiment inputs, environment and outputs. |
| R31 | ES-ML03 | Retained: require comparable scientific evaluation. |
| R32 | ES-ML04 | Reworded: define promotion criteria rather than leaving “sufficient” implicit. |
| R33 | ES-C01 | Retained: bounded objectives, scope and acceptance criteria. |
| R34 | ES-C02 | Retained: incremental coherent contributions. |
| R35 | ES-C03 | Reworded: human review remains, but branch/PR flow awaits approval. |
| R36 | ES-C04 | Retained: contributors explain what they introduce. |
| R37 | ES-AI01 | Retained: agent scope and edit authority. |
| R38 | ES-AI02 | Retained: inspect context before changing code. |
| R39 | ES-AI03 | Retained: report observed results and gaps. |
| R40 | ES-AI04 | Retained: human approval governs decisions and integration. |

### Additional practices

| New ID | Added practice and reason |
| --- | --- |
| ES-I03 | Separate permissions for data, code and weights prevent incorrect license inference. |
| ES-I04 | Personal data and credentials require explicit protection. |
| ES-R02 | Reproducibility and numerical determinism are distinct claims. |
| ES-ML05 | Preserve the final evaluation set from selection and tuning. |
| ES-R03 | Tie support claims to an identifiable platform, hardware and execution record. |

## Initial sequencing and evidence

Phase-3 rules in design, architecture, Python quality, dependencies, verification and agent scope apply according to their stated scope and timing; their approval does not authorize starting phase 3. Hardware-specific contracts apply in phase 4, scientific rules when data/models/experiments exist, and collaborator-oriented workflow details when collaborators join. More complex patterns, testing and tooling remain conditional on demonstrated need.

These standards draw on existing ADRs and requirements plus the prior read-only LLM Wiki consultation: B019 *Código Limpio* on responsibility, simplicity and errors; B005 *Designing Machine Learning Systems* on leakage and evaluation; B041 *Deep Learning with PyTorch*, 2nd edition, on devices and gradients; B018 *Practical MLOps* on testing; and B008 *LLM Engineer's Handbook* on reproducibility. These inventory records remain in progress and are contextual evidence, not proof of implementation. External references include [PEP 8](https://peps.python.org/pep-0008/), [PEP 20](https://peps.python.org/pep-0020/), [PEP 257](https://peps.python.org/pep-0257/), and [pytest documentation](https://docs.pytest.org/). The prior audit observed tests in [NeMo Speech at a fixed revision](https://github.com/NVIDIA-NeMo/Speech/blob/9cb0cb0296fce52fc8662bed23b20ffa6827b94a/CONTRIBUTING.md#L61-L95); the size and procedures of that project are not a mandate for See You.
