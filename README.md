# Open Engineering, Materials Science, Physical-AI Supply-Chain & Safety Datasets

The 19 Parquet files contain **202,658 verified zero-PII rows** spanning engineering specifications, chemical elements, inorganic crystals, JANAF thermophysical gas species, industrial molecules, MoleculeNet benchmarks, semiconductor thermal packaging substrates (`4H-SiC`, `AlSiC` metal-matrix composites, `AlN`, `Diamond-Cu`), 10-tier Physical-AI manufacturing supply-chain bottlenecks, and document/entity-resolution stress tests.

[Interactive Physical-AI Supply-Chain & Materials Lab](https://amarel-taylor-scott.github.io/playgrounds/physical-ai-supply-chain-and-materials-lab/) · [Multi-Silo Analog 0-100 Org Brain](https://teleionlabs.com/examples/github-org-brain) · [Browse on Kaggle](https://www.kaggle.com/datasets/taylorsamarel/fieldops-matrixbench-v2-open-datasets) · [Manifest](datasets/manifest.json)

Some files hold data from outside sources, each under its own terms: see [DATA_SOURCES.md](DATA_SOURCES.md).

## Read before evaluating

The synthetic evaluation files include answer keys. The original SVG status banner and color can reveal the answer, and stored rotation error is a derived field; exclude all three when testing geometry. Keep public development records and close variants out of private evaluation sets.

Run `python3 scripts/verify_datasets.py` with PyArrow installed to verify all 19 SHA-256 hashes, row counts, and zero-PII / zero-secret invariants.

| File | Rows | Scope |
|---|---:|---|
| [matrixbench_synthetic_public_v2.parquet](datasets/matrixbench_synthetic_public_v2.parquet) | 8,000 | Hardened anti-overfitting synthetic matrix (4 tracks x train/public_dev/ood_stress; 0 sealed rows) |
| [matrixbench_perturbation_twins_v2.parquet](datasets/matrixbench_perturbation_twins_v2.parquet) | 160 | Matched 8-operator perturbation invariance twins (clean to Unicode obfuscation) |
| [matrixbench_er_scale_50k_v2.parquet](datasets/matrixbench_er_scale_50k_v2.parquet) | 50,000 | 50,000-entity adversarial resolution graph (250 commercial hubs, 600 phoenix rings, 1,200 typo pairs) |
| [mined_public_dot_epa_clauses.parquet](datasets/mined_public_dot_epa_clauses.parquet) | 3,036 | Real public specification clauses mined from 61 Federal/State DOT and EPA PDFs (agency emails redacted) |
| [multimodal_cad_dxf_svg_2000.parquet](datasets/multimodal_cad_dxf_svg_2000.parquet) | 2,000 | Parametric CAD DXF, SVG, and bill-of-materials engineering contradiction packets across 10 domains |
| [cognitive_procedures_supervisors_12000.parquet](datasets/cognitive_procedures_supervisors_12000.parquet) | 12,000 | Structured operating procedure DAGs, blocking checklists, diagnostic questions, and 6-supervisor adjudications |
| [engineering_details_6000.parquet](datasets/engineering_details_6000.parquet) | 6,000 | Parametric structural, mechanical, electrical, and civil engineering detail records |
| [engineering_materials_6000.parquet](datasets/engineering_materials_6000.parquet) | 6,000 | Material specification, unit tolerance, and certification requirement records |
| [engineering_tests_6000.parquet](datasets/engineering_tests_6000.parquet) | 6,000 | Inspection, laboratory, and acceptance test procedures with exact pass/fail thresholds |
| [engineering_cross_linked_7000.parquet](datasets/engineering_cross_linked_7000.parquet) | 7,000 | Cross-linked detail, material, and test audit preference pairs |
| [multi_role_field_scenarios_1200.parquet](datasets/multi_role_field_scenarios_1200.parquet) | 1,200 | Multi-role operational handoff scenarios spanning 10 roles and 12 safety checks |
| [unseen_5vertical_500_packets.parquet](datasets/unseen_5vertical_500_packets.parquet) | 500 | Unseen five-industry engineering evaluation packets for zero-shot generalization testing |
| [elements_periodic_table.parquet](datasets/elements_periodic_table.parquet) | 119 | Periodic table chemical, physical, electronic, and crystallographic properties (119 elements) |
| [inorganic_crystals_and_potentials.parquet](datasets/inorganic_crystals_and_potentials.parquet) | 200 | Inorganic crystal structures, lattice systems, formation energies, and interatomic potentials |
| [janaf_thermophysical_gas_species.parquet](datasets/janaf_thermophysical_gas_species.parquet) | 889 | NIST-JANAF thermophysical gas & condensed-phase enthalpy, entropy, and heat-capacity records |
| [pubchem_industrial_molecules.parquet](datasets/pubchem_industrial_molecules.parquet) | 255 | PubChem industrial & electronic precursor molecules with formulas, molecular weights, and structure keys |
| [moleculenet_real_molecules.parquet](datasets/moleculenet_real_molecules.parquet) | 15,851 | Open MoleculeNet benchmark molecular structures and physical-chemistry property targets |
| [industrial_chemical_compounds_db.parquet](datasets/industrial_chemical_compounds_db.parquet) | 83,432 | Large-scale industrial chemical compounds, physical constants, and process reference properties |
| [physical_ai_semiconductor_substrates_and_supply_chain_tiers.parquet](datasets/physical_ai_semiconductor_substrates_and_supply_chain_tiers.parquet) | 16 | Semiconductor thermal packaging substrates (4H-SiC, AlSiC, AlN, Diamond-Cu, Cu, ABF) and 10 Physical-AI manufacturing supply-chain bottleneck tiers |

## Citation

```bibtex
@dataset{amarel2026teleion,
  author = {Amarel, Taylor},
  title = {Open Engineering, Materials Science, Physical-AI Supply-Chain and Safety Datasets},
  year = {2026},
  url = {https://github.com/Amarel-Taylor-Scott/teleion-open-engineering-and-safety-datasets}
}
```
