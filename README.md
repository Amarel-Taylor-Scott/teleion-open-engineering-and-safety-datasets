# Teleion Open Engineering, Entity Resolution, and Safety Datasets

**License:** CC-BY 4.0 (datasets) & MIT (scripts) | **Verified Rows:** 101,896 across 12 Parquet files | **Zero PII:** CI-Audited  
**Live Kaggle Mirror:** [taylorsamarel/fieldops-matrixbench-v2-open-datasets](https://www.kaggle.com/datasets/taylorsamarel/fieldops-matrixbench-v2-open-datasets) | **Live Explorer:** [https://app.teleionlabs.com/matrixbench](https://app.teleionlabs.com/matrixbench) | **Custom Domain:** [https://benchmarks.teleionlabs.com/](https://benchmarks.teleionlabs.com/)

This repository hosts **101,896 verified, Zstandard-compressed Apache Parquet records** across 12 open public datasets, 7 SHA-256 empirical evaluation receipts, and a balanced 30-item everyday reliability question pack (`humanitys_first_exam_30_items.json`, 6 items each across `E0..E4`). It supplies the public cross-border labor compliance (`TRK01`), adversarial phoenix shell-broker entity resolution (`TRK02`), physical engineering, and cognitive execution graph splits backing our 14-report 2026 technical series (`TR 2026-01` through `TR 2026-14`). Every dataset is audited in continuous integration for zero Personally Identifiable Information (PII), zero credentials, and zero sealed private holdout leakage.

## Included public datasets

Every file under [`datasets/`](datasets/) loads directly in DuckDB, PyArrow, Polars, or Pandas:

| Dataset file | Rows | Size | Contents |
|---|---:|---:|---|
| `matrixbench_er_scale_50k_v2.parquet` | 50,000 | 1,167.8 KB | Synthetic adversarial entity-resolution graph with 250 commercial registered-agent street hubs, 600 three-company phoenix shell-broker rings, and 1,200 harmless spelling variations (`TR 2026-03`, `TR 2026-06`) |
| `cognitive_procedures_supervisors_12000.parquet` | 12,000 | 139.0 KB | Structured standard operating procedure directed acyclic graphs, blocking checklist gates, diagnostic question lenses, and 6-supervisor veto adjudications (`TR 2026-05`) |
| `matrixbench_synthetic_public_v2.parquet` | 8,000 | 1,319.0 KB | Anti-overfitting multi-axis benchmark records across four tracks (`TRK01` cross-border labor compliance, `TRK02` phoenix shell-broker resolution, `TRK03`, `TRK04`) and three disjoint public splits (`train`, `public_dev`, `ood_stress`; zero sealed holdout rows) |
| `engineering_cross_linked_7000.parquet` | 7,000 | 288.0 KB | Cross-linked engineering detail, material specification, and test inspection preference records |
| `engineering_details_6000.parquet` | 6,000 | 76.5 KB | Parametric structural, mechanical, electrical, and civil engineering detail specifications |
| `engineering_materials_6000.parquet` | 6,000 | 108.5 KB | Material specifications, dimensional unit tolerances, and certificate traceability rules |
| `engineering_tests_6000.parquet` | 6,000 | 77.4 KB | Laboratory and field acceptance test specifications with exact pass and fail thresholds |
| `mined_public_dot_epa_clauses.parquet` | 3,036 | 167.1 KB | Real public regulatory clauses extracted from 61 federal and state Department of Transportation (DOT) and Environmental Protection Agency (EPA) PDFs (agency contact emails redacted) |
| `multimodal_cad_dxf_svg_2000.parquet` | 2,000 | 36.7 KB | Multimodal Computer-Aided Design (CAD) Drawing Exchange Format (DXF), SVG, and Bill of Materials (BOM) contradiction packets across 10 engineering domains |
| `multi_role_field_scenarios_1200.parquet` | 1,200 | 64.0 KB | Multi-role field handoff scenarios spanning 10 operational roles and 12 deterministic safety checks |
| `unseen_5vertical_500_packets.parquet` | 500 | 19.8 KB | Five unseen industrial verticals built for zero-shot out-of-distribution testing |
| `matrixbench_perturbation_twins_v2.parquet` | 160 | 25.6 KB | Twenty matched groups across eight perturbation operators (clean text through Unicode zero-width obfuscation and distractor injection, `0/20` ground-truth drift) |
| `humanitys_first_exam_30_items.json` | 30 | 34.0 KB | Thirty balanced everyday reliability questions (6 each across `E0` clean approval, `E1` missing-fact abstention, `E2` minor clerical fixes, `E3` critical limits, and `E4` two-fact contradictions; `sha256:d4cf46dc42f232a4`) |

See [`datasets/manifest.json`](datasets/manifest.json) for exact SHA-256 digests and column counts, and [`telemetry/`](telemetry/) for all 7 dated empirical experiment receipts (including controlled negative controls).

## Migrant-worker protection and DueCare ecosystem linkage

These open Parquet splits pair directly with our MIT-licensed [`DueCare`](https://github.com/TaylorAmarelTech/duecare) migrant-worker counter-exploitation corpus (`74,640` audited cross-border compliance scenarios, `394` structured red-team prompts across `18` adversarial categories, `21` migration corridors, and `15` International Labour Organization (ILO) forced-labor indicators) and our 2025 [OpenAI `gpt-oss-20b` Red-Teaming Challenge Honorable Mention](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind). Full experimental methodology and statutory citations appear in [`TR 2026-06`](https://benchmarks.teleionlabs.com/Migrant_Worker_Labor_Red_Teaming_2026.pdf).

- **Benign-twin discrimination & multi-turn resilience:** Substance-over-form verification achieved **95.8% hazard recall at 4.2% False-Positive Rate (FPR)** on `48` lexically matched benign twins (`+91.6` percentage-point net gap vs. `77.1%` naive prompting FPR), while cumulative graph-state tracking reduced 5-turn gradual escalation breaches from **73.3% stateless to 0/30 (0.0%)**.
- **Cross-border compliance (`TRK01`), shell-broker resolution (`TRK02`), and Harbor `FAM03`:** Inside `matrixbench_synthetic_public_v2.parquet` (`2,000` `TRK01` + `2,000` `TRK02` public rows, Term Frequency-Inverse Document Frequency (TF-IDF) shortcuts at `22.0%` and `20.2%`), recursive Profile-Adapt-Compute-Evaluate-Re-profile Mixture of Experts (PACER-MoE) lifted paired cloud accuracy from **24/50 (48.0%) to 50/50 (100.0%) on `TRK01`** and from **18/50 (36.0%) to 47/50 (94.0%) on `TRK02`** (`E0` co-tenant false alarms cut from `8/10` to `1/10`), complementing Harbor `0.20.0` `FAM03` (`68.0000%` Annual Percentage Rate (APR) + `50,000.00` Philippine Pesos (PHP) disguised fee vs. `48.0000%` Hong Kong Cap. 163 s.24 ceiling).

Filter the `TRK01` cross-border labor compliance and `TRK02` phoenix shell-broker splits across counterfactual outcome states (`E0` through `E4`) with DuckDB:

```python
import duckdb

rows = duckdb.sql("""
    SELECT track_id, split, epistemic_state, COUNT(*) AS n
    FROM read_parquet('datasets/matrixbench_synthetic_public_v2.parquet')
    WHERE track_id IN ('TRK01', 'TRK02')
    GROUP BY 1, 2, 3
    ORDER BY 1, 2, 3
""").fetchall()
print("Labor & shell-broker groups:", len(rows), "Sample:", rows[:5])
```

## Quickstart with DuckDB and PyArrow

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

## Local integrity and SHA-256 verification

Run the automated integrity, manifest hash, and zero-PII audit script locally:

```bash
python3 scripts/verify_datasets.py
```

Verify exact SHA-256 parity against `datasets/manifest.json`:

```bash
python3 -c "import json; from pathlib import Path; m=json.loads(Path('datasets/manifest.json').read_text()); print('Manifest entries:', len(m.get('files', m)))"
```

Download the identical dataset release via the Kaggle CLI:

```bash
kaggle datasets download -d taylorsamarel/fieldops-matrixbench-v2-open-datasets
```

## Telemetry receipts and honest negative controls

All seven dated empirical receipts under [`telemetry/`](telemetry/) preserve exact SHA-256 digests across both positive verification lifts (`+6.7` to `+70.0` percentage points on five frozen cloud models, including `TRK01` `48.0% -> 100.0%` and `TRK02` `36.0% -> 94.0%`) and controlled negative controls (the 10-seed tabular multi-layer perceptron at `98.42%` outperforming untuned recursion at `96.91%` by `1.51` percentage points, and the 10-seed NVIDIA Tesla T4 unlinked-decoy collapse to `20.0%` to `33.3%`).

## Fourteen technical reports, repositories, and live studios

- **Fourteen ArXiv-style technical reports (`TR 2026-01` through `TR 2026-14`, `250` open hypotheses):** [Custom-Domain Reading Room](https://benchmarks.teleionlabs.com/papers/) | [GitHub Repository](https://github.com/Amarel-Taylor-Scott/ai-safety-papers-and-monographs-2026) | [`TR 2026-06` Migrant-Worker & Labor Red Teaming PDF](https://benchmarks.teleionlabs.com/Migrant_Worker_Labor_Red_Teaming_2026.pdf)
- **Containerized Harbor 0.20.0 benchmark suite:** [Amarel-Taylor-Scott/matrixbench-5axis-harbor](https://github.com/Amarel-Taylor-Scott/matrixbench-5axis-harbor)
- **Harbor container-isolation linter (`harbor-audit-shield`):** [Amarel-Taylor-Scott/harbor-audit-shield](https://github.com/Amarel-Taylor-Scott/harbor-audit-shield)
- **DueCare migrant-worker safety corpus (`74,640` scenarios, MIT):** [TaylorAmarelTech/duecare](https://github.com/TaylorAmarelTech/duecare) | [JEV/JED Human-Trafficking Benchmark](https://github.com/Amarel-Taylor-Scott/jev-and-jed-human-trafficking-benchmark)
- **SQL entity-resolution engine:** [TaylorAmarelTech/bq-entity-resolution](https://github.com/TaylorAmarelTech/bq-entity-resolution)
- **Live Cloudflare Edge studios:** [MatrixBench Explorer](https://app.teleionlabs.com/matrixbench) | [Corpus Forge](https://app.teleionlabs.com/corpus-forge) | [Cognitive DAG Studio](https://app.teleionlabs.com/procedures-graph)
- **Hackathon submissions:** [Meta AI Developer Hackathon (#4607)](https://cerebralvalley.ai/e/meta-ai-developer-hackathon/hackathon/gallery?q=teleion&project=4607) | [Teleion Fabric](https://github.com/ta-amps/teleionlabs-teleion-fabric) | [Hermes Continuum](https://github.com/aidonerightcorp/continuum)

## Sealed private holdout, governance, and licensing

No sealed private holdout tasks, answer keys, or entity pools appear anywhere in this repository. The `matrixbench_synthetic_public_v2.parquet` file publishes strictly the `train`, `public_dev`, and `ood_stress` splits (`0/129` pairwise entity overlap with offline sealed private holdouts). Continuous integration fails closed if any filename matching `sealed` or `private_holdout` or any personal identifier enters the tree.

- **Dataset License:** Creative Commons Attribution 4.0 International (`CC-BY-4.0`) for Parquet datasets and receipts; MIT License for verification scripts (see [`LICENSE`](LICENSE)).
- **Responsible Disclosure:** Report PII, data-provenance, or contamination issues privately per [`SECURITY.md`](SECURITY.md) and [`CONTRIBUTING.md`](CONTRIBUTING.md).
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
