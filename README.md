# Teleion Open Engineering, Entity Resolution, and Safety Datasets

[![License: CC-BY 4.0 / MIT](https://img.shields.io/badge/License-CC--BY_4.0_%2F_MIT-14532D.svg)](LICENSE)
[![Verified Rows: 101,896](https://img.shields.io/badge/Parquet_Rows-101%2C896_Zero_PII-1B365D.svg)](datasets/manifest.json)
[![Live Explorer](https://img.shields.io/badge/Explorer-app.teleionlabs.com-18181B.svg)](https://app.teleionlabs.com/matrixbench)

This repository hosts **101,896 verified, Zstandard-compressed Apache Parquet records** across 12 open public datasets plus 7 SHA-256 empirical evaluation receipts and a 15-item everyday reliability question pack. All datasets are audited in continuous integration for zero personally identifiable information (PII), zero credentials, and zero sealed private holdout leakage.

## What is included

Every file under [`datasets/`](datasets/) is ready to query directly with DuckDB, PyArrow, or Pandas:

| Dataset file | Rows | Size | What it contains |
|---|---:|---:|---|
| `matrixbench_er_scale_50k_v2.parquet` | 50,000 | 1,167.8 KB | Synthetic adversarial entity-resolution graph with 250 commercial registered-agent street hubs, 600 three-company phoenix shell rings, and 1,200 harmless spelling variations |
| `cognitive_procedures_supervisors_12000.parquet` | 12,000 | 139.0 KB | Structured standard operating procedure directed acyclic graphs, blocking checklist gates, diagnostic question lenses, and 6-supervisor veto adjudications |
| `matrixbench_synthetic_public_v2.parquet` | 8,000 | 1,319.0 KB | Anti-overfitting multi-axis benchmark records across four tracks and three strictly disjoint public splits (`train`, `public_dev`, `ood_stress`; zero sealed holdout rows) |
| `engineering_cross_linked_7000.parquet` | 7,000 | 288.0 KB | Cross-linked engineering detail, material specification, and test inspection preference records |
| `engineering_details_6000.parquet` | 6,000 | 76.5 KB | Parametric structural, mechanical, electrical, and civil engineering detail specifications |
| `engineering_materials_6000.parquet` | 6,000 | 108.5 KB | Material specifications, dimensional unit tolerances, and certificate traceability rules |
| `engineering_tests_6000.parquet` | 6,000 | 77.4 KB | Laboratory and field acceptance test specifications with exact pass and fail thresholds |
| `mined_public_dot_epa_clauses.parquet` | 3,036 | 167.1 KB | Real public regulatory clauses extracted from 61 federal and state Department of Transportation (DOT) and Environmental Protection Agency (EPA) PDFs (agency contact emails redacted) |
| `multimodal_cad_dxf_svg_2000.parquet` | 2,000 | 36.7 KB | Multimodal Computer-Aided Design (CAD) DXF, SVG, and bill-of-materials contradiction packets across 10 engineering domains |
| `multi_role_field_scenarios_1200.parquet` | 1,200 | 64.0 KB | Multi-role field handoff scenarios spanning 10 operational roles and 12 deterministic safety checks |
| `unseen_5vertical_500_packets.parquet` | 500 | 19.8 KB | Five unseen industrial verticals built for zero-shot out-of-distribution testing |
| `matrixbench_perturbation_twins_v2.parquet` | 160 | 25.6 KB | Twenty matched groups across eight perturbation operators (clean text through Unicode zero-width obfuscation and distractor injection) |
| `humanitys_first_exam_15_items.json` | 15 | 10.4 KB | Fifteen everyday reliability questions spanning clean approval, missing-fact abstention, minor clerical fixes, critical limits, and two-fact contradictions |

See [`datasets/manifest.json`](datasets/manifest.json) for exact SHA-256 hashes and column counts, and [`telemetry/`](telemetry/) for all 7 dated empirical experiment receipts (including honest negative controls).

## Sealed private holdout policy

No sealed private holdout tasks, answers, or entity pools appear anywhere in this repository. The `matrixbench_synthetic_public_v2.parquet` file contains only the `train`, `public_dev`, and `ood_stress` splits (`0/129` entity overlap with private holdouts). Continuous integration enforces that no file containing `sealed` or `private_holdout` can be merged.

## Quickstart with Python and DuckDB

Load any Parquet dataset in two lines:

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

Run the automated integrity and privacy audit locally:

```bash
python3 scripts/verify_datasets.py
```

## Related repositories and live studios

- **Containerized Harbor 0.20.0 benchmark suite:** [Amarel-Taylor-Scott/matrixbench-5axis-harbor](https://github.com/Amarel-Taylor-Scott/matrixbench-5axis-harbor)
- **Live MatrixBench explorer:** [https://app.teleionlabs.com/matrixbench](https://app.teleionlabs.com/matrixbench)
- **Live engineering corpus forge:** [https://app.teleionlabs.com/corpus-forge](https://app.teleionlabs.com/corpus-forge)
- **DueCare migrant-worker safety dataset (74,640 scenarios):** [TaylorAmarelTech/duecare](https://github.com/TaylorAmarelTech/duecare)
- **SQL entity-resolution engine:** [TaylorAmarelTech/bq-entity-resolution](https://github.com/TaylorAmarelTech/bq-entity-resolution)
- **Teleion Labs Meta AI Developer Hackathon (#4607):** [Cerebral Valley Gallery](https://cerebralvalley.ai/e/meta-ai-developer-hackathon/hackathon/gallery?q=teleion&project=4607) and [ta-amps/teleionlabs-teleion-fabric](https://github.com/ta-amps/teleionlabs-teleion-fabric)
- **Hermes Agent Hackathon submissions:** [aidonerightcorp/continuum](https://github.com/aidonerightcorp/continuum) and [aidonerightcorp/omni-fabric-runtime](https://github.com/aidonerightcorp/omni-fabric-runtime)
- **Live Kaggle Dataset Mirror:** [https://www.kaggle.com/datasets/taylorsamarel/fieldops-matrixbench-v2-open-datasets](https://www.kaggle.com/datasets/taylorsamarel/fieldops-matrixbench-v2-open-datasets)
- **Custom Domain Benchmarks Portal:** [https://benchmarks.teleionlabs.com/](https://benchmarks.teleionlabs.com/)
- **Contact:** Taylor Amarel (`taylor@teleionlabs.com` · `amarel.taylor.s@gmail.com`)
