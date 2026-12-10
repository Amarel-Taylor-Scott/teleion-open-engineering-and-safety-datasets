# Contributing to `teleion-open-engineering-and-safety-datasets`

Thank you for contributing to `teleion-open-engineering-and-safety-datasets`. All contributions are reviewed for factual accuracy, reproducibility, zero personally identifiable information (PII), and clean continuous-integration checks.

## Scope

Contributions are welcome for additional privacy-audited open Parquet slices, schema validators, and DuckDB analysis notebooks.

## Local Setup & Verification

Before opening a pull request, run the local verification commands cleanly:

```bash
python3 scripts/verify_datasets.py
```

## Pull Request Standards

1. Keep diffs minimal and focused on one logical change per pull request.
2. Do not introduce hardcoded operational magic literals where declarative configuration grids govern thresholds or rules.
3. Keep all public prose in clear standard technical English (avoid promotional adjectives and em dashes).
4. Confirm zero personal data, zero API keys, and zero sealed private holdout paths appear anywhere in the diff.
5. Reference any related issue number or technical report (`TR 2026-01` through `TR 2026-05`) in the PR summary.

## Contact

For benchmark co-design, dataset errata, or research collaboration, contact **Taylor Amarel** at `taylor@teleionlabs.com`.
