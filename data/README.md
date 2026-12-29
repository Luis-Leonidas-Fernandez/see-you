# Data

- `raw/`: original data, preserved as received rather than overwritten by transformations.
- `interim/`: intermediate representations produced during preparation.
- `processed/`: prepared data intended for a particular experiment or evaluation.

Preserve provenance: record each source and version, acquisition details, applicable terms, and the transformations and parameters linking outputs to inputs. Data files are excluded from Git; no data has been downloaded.

## Rules for future datasets

- Keep original data immutable and record how each derived artifact was produced.
- Assign signers to disjoint training, validation, and test splits; document and verify the assignment before evaluation.
- Fit any learned preprocessing statistics using training data only. Apply augmentation only to training data, not validation or test data.
- Record dataset and split versions with each experiment. Consider privacy, consent, and dataset terms before obtaining or using recordings.

These are requirements for future implementations, not guarantees provided by existing code. See [architecture](../docs/architecture/README.md) for responsibility boundaries.
