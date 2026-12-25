# Dataset workspace

Do not commit large datasets or model artifacts to Git. Store data in approved storage and commit manifests, preprocessing code, and documentation.

## Required provenance for every source

- Dataset name and version/revision
- Canonical source URL
- License and usage restrictions
- Collection date
- Allowed purpose (research, training, redistribution)
- Preprocessing and filtering steps
- Deduplication method
- Train/validation split method
- Known contamination risks

Never assume that publicly downloadable code is automatically licensed for model training or redistribution.
