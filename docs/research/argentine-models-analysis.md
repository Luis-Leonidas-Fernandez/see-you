# Argentine Models: Research and Evidence

## Objective

Preserve the recovered research on Argentine sign language (LSA) translation and identify an informed, **preliminary** architectural reference for See You. KeypointsModel-LSA is the current candidate for study, not an accepted architecture or a demonstrated best model. This document does not authorize neural implementation, data acquisition, or changes to [E00](../../experiments/E00/README.md).

## Recovered sources and evidence levels

| Source | Evidence and scope |
| --- | --- |
| [LSA-T paper (Dal Bianco et al., 2022)](https://arxiv.org/abs/2211.15481) | Primary publication for the original continuous LSA dataset. |
| [GloSL-LSAT dataset card](https://huggingface.co/datasets/pedroodb/glosl-lsat/blame/main/README.md) | Maintainer's description of a derived dataset and its pose sets and splits; individual samples and licenses have not been audited here. |
| [Signformer original](https://github.com/EtaEnding/Signformer) and [author clarification](https://github.com/EtaEnding/Signformer/issues/2) | Original repository and author's explanation that its visual features are pre-extracted. |
| [SignformerAdaptation-LSA, audited revision](https://github.com/juanbratti/SignformerAdaptation-LSA/tree/c5d4694a7bb1121619704f89a4f45fc6a303f28a) | Static source evidence at commit `c5d4694a7bb1121619704f89a4f45fc6a303f28a`; no execution is implied. |
| [KeypointsModel-LSA](https://github.com/juanbratti/KeypointsModel-LSA) | Public README describes a keypoint-to-text Transformer and names `keypoints_cleaned.h5` and `meta.csv`. The model source and its exact revision were not verified during this consolidation. |
| Original LSA master plan and See You roadmap v3 | Historical local documents described below; they are secondary evidence, not verified model code. |
| International research and repository reports; previous laboratory and Signformer audits | Recovered historical analyses. Their claims must retain their original scope and revision; they are not reproduced experiments. |

The locally recovered sources are outside this repository and are not portable dependencies: `~/Desktop/Plan_investigacion_LSA_v1.md`, `~/Desktop/PROYECTOS/señas/starter-model/See_You_hoja_de_ruta_investigacion_v3.docx`, the reports in `~/Desktop/PROYECTOS/señas/research/discovery/`, and `~/Desktop/PROYECTOS/ai-reverse-engineering/investigations/signformer-lsa/feasibility/`. The roadmap v3 references below use nonempty paragraph ordinals, not printed page numbers. The laboratory audit refers to `~/Desktop/PROYECTOS/lsa_lab_v0.1.zip`; its datasets and checkpoints were not present in the archive.

## Architectures, datasets, and controls

| Resource | Category and task | Representation or baseline | Evidence and limitation |
| --- | --- | --- | --- |
| Signformer | International neural architecture for sign-language translation | Uses pre-extracted visual features according to its author; training its model from scratch does not establish a raw-video pipeline trained from scratch. | [Author clarification](https://github.com/EtaEnding/Signformer/issues/2); current code revision and performance were not audited here. |
| SignformerAdaptation-LSA | Argentine adaptation for translation | Audited configuration: input 1,086, width 256, 2 encoder and 6 decoder layers. | [Pinned configuration](https://github.com/juanbratti/SignformerAdaptation-LSA/blob/c5d4694a7bb1121619704f89a4f45fc6a303f28a/configs/lsa_t_config.yaml); static evidence only. |
| KeypointsModel-LSA | Argentine candidate neural reference for keypoints to text | Roadmap v3 P103 reports 543 × 2 inputs, width 256, 2 encoder and 6 decoder layers, 8 heads, and about 16.68M parameters dependent on vocabulary. | Historical report, not a verified source revision or independent parameter count. Its README identifies a Transformer, but does not establish all of these details. |
| LSA-T | Dataset and original publication for continuous LSA translation | The 2022 paper reports 14,880 sentence-level videos. | [Publication](https://arxiv.org/abs/2211.15481); access rights, selected release and splits require verification. |
| GloSL-LSAT | Dataset derived from LSA-T, not a model | The card reports 8,459 clips and 22.58 hours; MediaPipe 543-point and RTMPose 133-point pose sets. | [Dataset card](https://huggingface.co/datasets/pedroodb/glosl-lsat/blame/main/README.md); the reason for the difference in counts has not been established. |
| B00 | Historical experimental controls, not a neural architecture | Most-frequent training phrase and nearest neighbor over temporal pose descriptors. | Original plan lines 42–43; historical synthetic results do not demonstrate linguistic generalization. |
| B01 | Historical, original laboratory Transformer for translation | 9 body and 42 hand points × `(x, y, mask)` = 153 values per frame; encoder–decoder trained from scratch. | Original plan lines 44 and 53; not an accepted architecture for See You. |

### Architectural diagrams

These are study-level summaries, not implementation specifications. Bracketed projection stages are unverified historical claims.

```text
KeypointsModel-LSA (historical report; source revision unverified)
  pose keypoints → [reported projection stages: unverified]
                 → Transformer encoder → Transformer decoder → text

SignformerAdaptation-LSA (pinned configuration; static evidence)
  1,086 input features → model encoder → model decoder → text
                         2 layers        6 layers; width 256

Laboratory B01 (original plan / historical audit)
  body + hands → 153 values per frame → Transformer encoder–decoder → characters

B00: training data → most-frequent phrase / nearest-neighbor control
LSA-T and GloSL-LSAT: datasets → inputs for separately defined experiments
```

The proposed KeypointsModel Conv1D sequence `1086 → 1024 → 512 → 256` was recalled in the request but could not be tied to a verified primary source or the recovered roadmap. It must not be treated as confirmed.

## Technical findings and revisions

### KeypointsModel-LSA

Roadmap v3 P99 records a historical preference for KeypointsModel-LSA because its reported structure was more direct for learning pose-to-text translation. This is **not** proof of superior accuracy, a completed benchmark, or approval of its implementation. The roadmap also treats it as distinct from SignformerAdaptation-LSA; no evidence establishes that it is a corrected version of the latter.

Roadmap v3 P105–107 reports possible vocabulary, split and padding-mask issues. The underlying independent audit and a pinned source revision were not recovered. Verify these as historical claims, not current confirmed defects. The reported absence of a verifiable checkpoint is likewise a historical finding, not proof that no checkpoint exists anywhere.

### SignformerAdaptation-LSA

The following are static observations at commit `c5d4694a7bb1121619704f89a4f45fc6a303f28a`, supported by the previous feasibility evidence:

- The branch named `adamw` constructs `torch.optim.Adam`, not AdamW ([source](https://github.com/juanbratti/SignformerAdaptation-LSA/blob/c5d4694a7bb1121619704f89a4f45fc6a303f28a/main/builders.py#L94-L102)).
- The active and archived configurations differ on CoPE ([active](https://github.com/juanbratti/SignformerAdaptation-LSA/blob/c5d4694a7bb1121619704f89a4f45fc6a303f28a/configs/lsa_t_config.yaml#L88), [archived](https://github.com/juanbratti/SignformerAdaptation-LSA/blob/c5d4694a7bb1121619704f89a4f45fc6a303f28a/lsa_t_model/config.yaml#L88)). Both specify learning rate `0.0003`; a discrepancy against the thesis remains unverified.
- The [Sophia import](https://github.com/juanbratti/SignformerAdaptation-LSA/blob/c5d4694a7bb1121619704f89a4f45fc6a303f28a/main/builders.py#L15) differs from the spelling described in the repository README. No runtime failure has been established.
- The runtime and bundled verifier describe different prepared-pickle structures; the actual external split format was not inspected ([runtime](https://github.com/juanbratti/SignformerAdaptation-LSA/blob/c5d4694a7bb1121619704f89a4f45fc6a303f28a/main/dataset.py#L14-L24), [verifier](https://github.com/juanbratti/SignformerAdaptation-LSA/blob/c5d4694a7bb1121619704f89a4f45fc6a303f28a/data/LSA-T/verify_converted_files.py#L16-L31)).
- The prior audit did not find the named prepared inputs and checkpoints in the audited tree. A clip-level split helper does not prove signer independence. See the local feasibility evidence ledger E13–E16; neither finding establishes what exists outside that tree.

### Data and leakage boundaries

GloSL-LSAT's card reports episode-disjoint splits. **Episode-disjoint is not signer-disjoint**; signer identities and overlap remain to be verified. The card distinguishes its code license from data without a declared license. No permission to use or redistribute the data is inferred. The existing [data ADR](../adr/0002-data-and-experiment-boundaries.md) continues to require signer-disjoint splits, training-only fitted statistics, and training-only augmentation.

## Apple Silicon and reproducibility

See You targets a MacBook Pro M4 Pro with 24 GB unified memory. Neither KeypointsModel-LSA nor the pinned Signformer adaptation has been demonstrated here on that machine; historical laboratory verification was reported on Linux CPU. Model size, CUDA-specific dependencies, sequence length, preprocessing and MPS operator support need version-specific validation and actual measurement. Do not infer feasibility or training time from parameter counts alone. [ADR 0003](../adr/0003-future-dependency-management.md) remains the policy for a future environment.

## Limitations and unresolved claims

- Confirm KeypointsModel's exact revision, Conv1D sequence, configuration, parameter count, tokenizer, padding masks, split logic, checkpoints, license and actual data contract from primary evidence.
- Locate the underlying KeypointsModel and GloSL audit reports referenced by roadmap v3; distinguish reported issues from independently verified defects.
- Resolve the difference between LSA-T and GloSL-LSAT counts by version and provenance, verify rights, and audit actual signer identities and splits.
- Compare any reported Signformer learning-rate discrepancy with the cited thesis and pinned configurations; establish whether any claimed correction exists with an exact revision and diff.
- Verify all source and weight licenses, pretraining provenance, reproducibility, MPS behavior and memory against the chosen research task.
- Keep published scores, historical synthetic software checks, and results reproduced by See You separate. No real-data experimental result is claimed here.

## Relationship to B00/B01 and next steps

B00/B01 remain historical references and possible future comparators, not an adopted solution. The prior laboratory audit found synthetic verification records but no archived dataset or checkpoint; this does not establish LSA learning. The existing E00 remains planned and unchanged.

Follow the [four-phase roadmap](../roadmap.md): first ingest and validate relevant papers in LLM Wiki, then verify only outstanding repository claims, select a reference for study, and trace its components to scientific and pedagogical foundations. Complete [ADR 0004](../adr/0004-neural-architecture-reference.md) with evidence and present the final decision for user approval **before neural implementation**.
