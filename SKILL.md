---
name: teleion-open-engineering-and-safety-datasets
description: Verify 202K+ engineering, materials, crystal, and supply-chain Parquet rows.
version: 0.2.0
author: Taylor Scott Amarel (Amarel-Taylor-Scott), Teleion Labs
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [datasets, parquet, materials-science, supply-chain, engineering, benchmarks]
---

# Teleion Open Engineering, Materials Science & Supply-Chain Datasets

Columnar Parquet corpus (`202,658` verified zero-PII rows across `19` tables) covering engineering details/materials/tests, periodic elements, inorganic crystals, JANAF thermophysical species, MoleculeNet & PubChem industrial molecules, semiconductor thermal substrates (`4H-SiC`, `AlSiC`, `AlN`), and 10-tier Physical-AI manufacturing supply-chain bottlenecks.

## When to Use

- Benchmarking entity resolution, document contradiction auditing, materials property lookup, or Physical-AI supply-chain bottleneck models over SHA-256-pinned Parquet files.
- Don't use for: Private holdout contamination or live financial trading decisions.

## Procedure

1. Read `datasets/manifest.json` via `read_file` to inspect row counts, column counts, and `sha256_16` digests.
2. Run `python3 scripts/verify_datasets.py` via `terminal` and confirm `DATASETS_AUDIT_GREEN`.

## Verification

Confirm `python3 scripts/verify_datasets.py` exits `0` with zero PII, zero secrets, and exact SHA-256 parity.
