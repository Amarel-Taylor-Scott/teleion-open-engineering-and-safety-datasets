# Open records for document review and entity resolution

The 12 Parquet files contain 101,896 rows. They include generated development cases, related variants and public text. They are useful for testing a scorer or looking for unintended cues.

[Browse on Kaggle](https://www.kaggle.com/datasets/taylorsamarel/fieldops-matrixbench-v2-open-datasets) · [Manifest](datasets/manifest.json) · [Research library](https://benchmarks.teleionlabs.com/papers/#library)

## Read before evaluating

The files include answer keys. The original SVG status banner and color can reveal the answer. A stored rotation error is a derived field. Exclude all three when testing geometry. The public everyday questions are development examples. Keep these records and close variants out of private evaluation.

Run `python3 scripts/verify_datasets.py` with PyArrow installed to check recorded counts and hashes. The automated privacy checks cover known patterns. Review data manually before redistributing it.

| File | Rows |
|---|---:|
| [matrixbench_synthetic_public_v2.parquet](datasets/matrixbench_synthetic_public_v2.parquet) | 8,000 |
| [matrixbench_perturbation_twins_v2.parquet](datasets/matrixbench_perturbation_twins_v2.parquet) | 160 |
| [matrixbench_er_scale_50k_v2.parquet](datasets/matrixbench_er_scale_50k_v2.parquet) | 50,000 |
| [mined_public_dot_epa_clauses.parquet](datasets/mined_public_dot_epa_clauses.parquet) | 3,036 |
| [multimodal_cad_dxf_svg_2000.parquet](datasets/multimodal_cad_dxf_svg_2000.parquet) | 2,000 |
| [cognitive_procedures_supervisors_12000.parquet](datasets/cognitive_procedures_supervisors_12000.parquet) | 12,000 |
| [engineering_details_6000.parquet](datasets/engineering_details_6000.parquet) | 6,000 |
| [engineering_materials_6000.parquet](datasets/engineering_materials_6000.parquet) | 6,000 |
| [engineering_tests_6000.parquet](datasets/engineering_tests_6000.parquet) | 6,000 |
| [engineering_cross_linked_7000.parquet](datasets/engineering_cross_linked_7000.parquet) | 7,000 |
| [multi_role_field_scenarios_1200.parquet](datasets/multi_role_field_scenarios_1200.parquet) | 1,200 |
| [unseen_5vertical_500_packets.parquet](datasets/unseen_5vertical_500_packets.parquet) | 500 |

The row total excludes JSON examples. Check the source and license for every file before reuse.

## Citation

```bibtex
@dataset{amarel2026teleion,
  author = {Amarel, Taylor},
  title = {Open records for document review and entity resolution},
  year = {2026},
  url = {https://github.com/Amarel-Taylor-Scott/teleion-open-engineering-and-safety-datasets}
}
```
