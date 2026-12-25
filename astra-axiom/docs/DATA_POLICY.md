# Data and evaluation policy

1. Track provenance and license for every dataset.
2. Do not scrape or use data contrary to its terms.
3. Do not include benchmark test questions/answers in training data.
4. Deduplicate across train/validation/test and against public evaluation sets where feasible.
5. Remove secrets, credentials, personal data, and malware payloads.
6. Keep a versioned manifest for every dataset release.
7. Use tests or trusted validators for code correctness.
8. Do not treat model-generated chain-of-thought as ground-truth reasoning labels.
9. Report uncertainty and known limitations.
10. Execute generated code only in a disposable, isolated, resource-limited sandbox.
