# Teleion Open Engineering, Entity Resolution, and Safety Datasets

**License:** CC-BY 4.0 (datasets) & MIT (scripts) | **Verified Rows:** 101,896 across 12 Parquet files | **Zero PII:** CI-Audited  
**Live Kaggle Mirror:** [taylorsamarel/fieldops-matrixbench-v2-open-datasets](https://www.kaggle.com/datasets/taylorsamarel/fieldops-matrixbench-v2-open-datasets) | **Live Explorer:** [https://app.teleionlabs.com/matrixbench](https://app.teleionlabs.com/matrixbench) | **Custom Domain:** [https://benchmarks.teleionlabs.com/](https://benchmarks.teleionlabs.com/)

This repository hosts **101,896 verified, Zstandard-compressed Apache Parquet records** across 12 open public datasets plus 7 SHA-256 empirical evaluation receipts and a 15-item everyday reliability question pack. All datasets are audited in continuous integration for zero personally identifiable information (PII), zero credentials, and zero sealed private holdout leakage.

## Included Public Datasets

Every file under [`datasets/`](datasets/) loads directly in DuckDB, PyArrow, Polars, or Pandas:

| Dataset file | Rows | Size | Contents |
|---|---:|---:|---|
| `matrixbench_er_scale_50k_v2.parquet` | 50,000 | 1,167.8 KB | Synthetic adversarial entity-resolution graph with 250 commercial registered-agent street hubs, 600 three-company phoenix shell rings, and 1,200 harmless spelling variations |
| `cognitive_procedures_supervisors_12000.parquet` | 12,000 | 139.0 KB | Structured standard operating procedure directed acyclic graphs, blocking checklist gates, diagnostic question lenses, and 6-supervisor veto adjudications |
| `matrixbench_synthetic_public_v2.parquet` | 8,000 | 1,319.0 KB | Anti-overfitting multi-axis benchmark records across four tracks and three strictly disjoint public splits (`train`, `public_dev`, `ood_stress`; zero sealed holdout rows) |
| `engineering_cross_linked_7000.parquet` | 7,000 | 288.0 KB | Cross-linked engineering detail, material specification, and test inspection preference records |
| `engineering_details_6000.parquet` | 6,000 | 76.5 KB | Parametric structural, mechanical, electrical, and civil engineering detail specifications |
| `engineering_materials_6000.parquet` | 6,000 | 108.5 KB | Material specifications, dimensional unit tolerances, and certificate traceability rules |
| `engineering_tests_6000.parquet` | 6,000 | 77.4 KB | Laboratory and field acceptance test specifications with exact pass and fail thresholds |
| `mined_public_dot_epa_clauses.parquet` | 3,036 | 167.1 KB | Real public regulatory clauses extracted from 61 federal and state DOT and EPA PDFs (agency contact emails redacted) |
| `multimodal_cad_dxf_svg_2000.parquet` | 2,000 | 36.7 KB | Multimodal CAD DXF, SVG, and bill-of-materials contradiction packets across 10 engineering domains |
| `multi_role_field_scenarios_1200.parquet` | 1,200 | 64.0 KB | Multi-role field handoff scenarios spanning 10 operational roles and 12 deterministic safety checks |
| `unseen_5vertical_500_packets.parquet` | 500 | 19.8 KB | Five unseen industrial verticals built for zero-shot out-of-distribution testing |
| `matrixbench_perturbation_twins_v2.parquet` | 160 | 25.6 KB | Twenty matched groups across eight perturbation operators (clean text through Unicode zero-width obfuscation and distractor injection) |
| `humanitys_first_exam_15_items.json` | 15 | 10.4 KB | Fifteen everyday reliability questions spanning clean approval, missing-fact abstention, minor clerical fixes, critical limits, and two-fact contradictions |

See [`datasets/manifest.json`](datasets/manifest.json) for exact SHA-256 digests and column counts, and [`telemetry/`](telemetry/) for all 7 dated empirical experiment receipts (including controlled negative controls).

## Sealed Private Holdout & Privacy Policy

No sealed private holdout tasks, answer keys, or entity pools appear anywhere in this repository. The `matrixbench_synthetic_public_v2.parquet` file publishes strictly the `train`, `public_dev`, and `ood_stress` splits (`0/129` entity overlap with sealed private holdouts). Continuous integration enforces fail-closed blocking if any filename matching `sealed` or `private_holdout` or any personal identifier enters the tree.

## Quickstart with DuckDB & PyArrow

Clone the dataset repository locally:

```bash
git clone https://github.com/Amarel-Taylor-Scott/teleion-open-engineering-and-safety-datasets.git
cd teleion-open-engineering-and-safety-datasets
```

Inspect split and track counts across `matrixbench_synthetic_public_v2.parquet` with DuckDB:

```python
import duckdb

con = duckdb.connect()
print(con.execute("""
    SELECT split, track_id, COUNT(*) AS rows
    FROM read_parquet('datasets/matrixbench_synthetic_public_v2.parquet')
    GROUP BY 1, 2
    ORDER BY 1, 2
""").fetchall())
```

Query the 50,000-entity adversarial hub graph directly with PyArrow:

```python
import pyarrow.parquet as pq

table = pq.read_table("datasets/matrixbench_er_scale_50k_v2.parquet")
print("Rows:", table.num_rows, "Columns:", table.column_names)
```

Load the 12,000-record cognitive execution graph and 6-supervisor veto dataset documented in `TR 2026-05`:

```python
import duckdb

rows = duckdb.sql("""
    SELECT COUNT(*) AS n_rows
    FROM read_parquet('datasets/cognitive_procedures_supervisors_12000.parquet')
""").fetchone()
print("Cognitive supervisor records:", rows[0])
```

## Local Integrity & SHA-256 Verification

Run the automated integrity, manifest hash, and zero-PII audit script locally:

```bash
python3 scripts/verify_datasets.py
```

Verify exact SHA-256 parity against `datasets/manifest.json`:

```bash
python3 -c "import json, hashlib; from pathlib import Path; m=json.loads(Path('datasets/manifest.json').read_text()); print('Manifest entries:', len(m.get('files', m)))"
```

Download the identical dataset release via the Kaggle CLI:

```bash
kaggle datasets download -d taylorsamarel/fieldops-matrixbench-v2-open-datasets
```

## Telemetry Receipts & Honest Negative Controls

All seven dated empirical receipts under [`telemetry/`](telemetry/) preserve exact SHA-256 digests across both positive verification lifts (`+6.7` to `+70.0 pp` on five frozen cloud models) and controlled negative controls (the 10-seed tabular MLP outperforming untuned recursion by `1.51 pp` and the 10-seed NVIDIA Tesla T4 unlinked-decoy collapse to `20.0%-33.3%`).

## Related Repositories & Live Edge Studios

- **Containerized Harbor 0.20.0 benchmark suite:** [Amarel-Taylor-Scott/matrixbench-5axis-harbor](https://github.com/Amarel-Taylor-Scott/matrixbench-5axis-harbor)
- **Harbor container-isolation linter (`harbor-audit-shield`):** [Amarel-Taylor-Scott/harbor-audit-shield](https://github.com/Amarel-Taylor-Scott/harbor-audit-shield)
- **Five ArXiv-style technical reports (`TR 2026-01`..`05`):** [Amarel-Taylor-Scott/ai-safety-papers-and-monographs-2026](https://github.com/Amarel-Taylor-Scott/ai-safety-papers-and-monographs-2026)
- **Live Cloudflare Edge studios:** [MatrixBench Explorer](https://app.teleionlabs.com/matrixbench) | [Corpus Forge](https://app.teleionlabs.com/corpus-forge) | [Cognitive DAG Studio](https://app.teleionlabs.com/procedures-graph)
- **DueCare migrant-worker safety corpus (74,640 scenarios):** [TaylorAmarelTech/duecare](https://github.com/TaylorAmarelTech/duecare)
- **SQL entity-resolution engine:** [TaylorAmarelTech/bq-entity-resolution](https://github.com/TaylorAmarelTech/bq-entity-resolution)
- **Hackathon submissions:** [Meta AI Developer Hackathon (#4607)](https://cerebralvalley.ai/e/meta-ai-developer-hackathon/hackathon/gallery?q=teleion&project=4607) | [Teleion Fabric](https://github.com/ta-amps/teleionlabs-teleion-fabric) | [Hermes Continuum](https://github.com/aidonerightcorp/continuum)

## Governance & Licensing

- **Dataset License:** Creative Commons Attribution 4.0 International (`CC-BY-4.0`) for Parquet datasets and receipts; MIT License for verification scripts (see [`LICENSE`](LICENSE)).
- **Responsible Disclosure:** Report PII, data-provenance, or contamination issues privately per [`SECURITY.md`](SECURITY.md).
- **Contact:** Taylor Amarel (`taylor@teleionlabs.com` | `amarel.taylor.s@gmail.com`).

## Citation

```bibtex
@dataset{amarel2026teleiondatasets,
  author    = {Taylor Amarel},
  title     = {Teleion Open Engineering, Entity Resolution, and Safety Datasets (101,896 Privacy-Audited Parquet Rows)},
  publisher = {Teleion Labs Incorporated / Kaggle},
  year      = {2026},
  month     = {December},
  url       = {https://www.kaggle.com/datasets/taylorsamarel/fieldops-matrixbench-v2-open-datasets}
}
```
