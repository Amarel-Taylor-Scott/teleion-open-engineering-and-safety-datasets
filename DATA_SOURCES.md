# Data from other sources

The MIT licence in this repository covers our own code and our own tables only.

It does not grant rights in the material below. Each source keeps its own terms. Check them before reuse. This file states facts and sources. It is not legal advice. The terms were read on 2026-12-24.

## datasets/mined_public_dot_epa_clauses.parquet (3,036 rows)

Source: text copied from public transport agency and EPA documents, listed below. Rights stay with the publishing agency. State agency documents are not automatically in the public domain. We have not collected each state or federal agency's own terms. Check the document and the agency before reuse.

For EPA, the source states (https://www.epa.gov/web-policies-and-procedures/epa-disclaimers): "These documents may be freely distributed and used for non-commercial, scientific and educational purposes. Commercial use of the documents available from the EPA websites may be protected under the U.S. and Foreign Copyright Laws."

| Agency | Source document | Rows |
|---|---|---|
| CALTRANS | CALTRANS_STANDARD_PLANS_01_2026-implementation-memo_const_contract_std--signed-a11y.pdf | 2 |
| CALTRANS | CALTRANS_STANDARD_PLANS_02_implementation-memo-2025-const-contract-std-signed-a11y.pdf | 1 |
| CALTRANS | CALTRANS_STANDARD_PLANS_03_implementation-of-integrated-construction-contract-standards-071124---a11y.pdf | 1 |
| CDOT | CDOT_CONSTRUCTION_SPECS_01_style-guide-for-writing-specifications.pdf | 44 |
| EPA | EPA_STORMWATER_NPDES_01_2026-15656.pdf | 84 |
| EPA | EPA_STORMWATER_NPDES_02_2025-06320.pdf | 75 |
| FDOT | FDOT_STD_PLANS_03_abbrevaiations.pdf | 8 |
| FDOT | FDOT_STD_PLANS_04_rcontent.pdf | 10 |
| FDOT | FDOT_STD_PLANS_05_revisionsloge.pdf | 24 |
| FDOT | FDOT_STD_PLANS_06_spi-revisions.pdf | 3 |
| FDOT | FDOT_STD_PLANS_07_rmiscellaneous.pdf | 18 |
| FHWA | FHWA_DESIGN_STANDARDS_02_county.pdf | 31 |
| FHWA | FHWA_DESIGN_STANDARDS_03_HAR0803.pdf | 249 |
| MNDOT | MNDOT_STD_SPECS_01_MnDOT-Spect-Book-order-form-May-2025.pdf | 2 |
| NYSDOT | NYSDOT_STANDARD_SHEETS_01_CrosswalkTable.pdf | 8 |
| NYSDOT | NYSDOT_STANDARD_SHEETS_22_604-0202_010809_E2_0.pdf | 14 |
| NYSDOT | NYSDOT_STANDARD_SHEETS_23_606-02_090612e1.pdf | 12 |
| NYSDOT | NYSDOT_STANDARD_SHEETS_24_606-0402_010120.pdf | 12 |
| ODOT | ODOT_STD_DRAWINGS_01_ADM%2005-09-01.pdf | 5 |
| ODOT | ODOT_STD_DRAWINGS_02_ODOTPermitInventoryCatalogue.pdf | 34 |
| ODOT | ODOT_STD_DRAWINGS_03_2024_STD_Jan%202026_Update.pdf | 600 |
| ODOT | ODOT_STD_DRAWINGS_05_2024_Standard_Drawing_July%202026.pdf | 412 |
| ODOT | ODOT_STD_DRAWINGS_07_Discontinued_Drawings.pdf | 7 |
| VDOT | VDOT_ROAD_BRIDGE_STANDARDS_02_June_2026_Road_and_Bridge_Revision_Letter.pdf | 32 |
| VDOT | VDOT_ROAD_BRIDGE_STANDARDS_03_Table_of_Contents.pdf | 6 |
| VDOT | VDOT_ROAD_BRIDGE_STANDARDS_06_TOC_Section_100.pdf | 180 |
| VDOT | VDOT_ROAD_BRIDGE_STANDARDS_07_CS100.pdf | 600 |
| VDOT | VDOT_ROAD_BRIDGE_STANDARDS_08_TOC_Section_200.pdf | 2 |
| VDOT | VDOT_ROAD_BRIDGE_STANDARDS_09_CS200.pdf | 72 |
| VDOT | VDOT_ROAD_BRIDGE_STANDARDS_10_TOC_Section_300.pdf | 14 |
| WISDOT | WISDOT_STD_DETAIL_DRAWINGS_01_sdd442.pdf | 388 |
| WISDOT | WISDOT_STD_DETAIL_DRAWINGS_03_sd-00-00toc.pdf | 3 |
| WSDOT | WSDOT_STD_PLANS_03_Standard-Plan-Manual-October2026-Revision-Summary.pdf | 48 |
| WSDOT | WSDOT_STD_PLANS_04_B-5.20.pdf | 11 |
| WSDOT | WSDOT_STD_PLANS_05_StandardPlansDisclaimer.pdf | 2 |
| WSDOT | WSDOT_STD_PLANS_06_a10.10-00_e.pdf | 9 |
| WSDOT | WSDOT_STD_PLANS_08_a10.20-00_e.pdf | 11 |
| WSDOT | WSDOT_STD_PLANS_10_a10.30-00_e.pdf | 2 |

## datasets/moleculenet_real_molecules.parquet (15,851 rows)

Source: the MoleculeNet benchmark collection. Subsets: BBBP (2,050), ESOL (1,128), FreeSolv (642), Lipophilicity (4,200), Tox21 (7,831). Each subset comes from its own published study. We have not found one licence stated for all of them.

## datasets/pubchem_industrial_molecules.parquet (255 rows)

Source: PubChem, National Library of Medicine, https://pubchem.ncbi.nlm.nih.gov/

The source states (https://www.ncbi.nlm.nih.gov/home/about/policies/): "All persons reproducing, redistributing, or making commercial use of this information are expected to adhere to the terms and conditions asserted by the copyright holder."

## datasets/elements_periodic_table.parquet (119 rows)

Source: the element summaries match Periodic-Table-JSON, https://github.com/Bowserinator/Periodic-Table-JSON (103 of 119 word for word, all 119 in their first 60 characters). That project says its summaries are from Wikipedia.

The source's licence file states: Creative Commons Attribution-ShareAlike 3.0 Unported, https://creativecommons.org/licenses/by-sa/3.0

## datasets/inorganic_crystals_and_potentials.parquet (200 rows)

The column source_dataset names two sources, 100 rows each.

Materials Project, https://materialsproject.org/ . Its terms are at https://materialsproject.org/about/terms . We could not read that page automatically, so they are not quoted here.

MatPES, https://matpes.ai . The dataset page https://huggingface.co/datasets/materialyze/matpes marks it BSD-3-Clause.

## datasets/industrial_chemical_compounds_db.parquet (4,141 rows)

The column source_table names two source tables: chemicals_user_db (2,326 rows) and chemicals_pubchem_small (1,815 rows). They carry the names of two data files of the open Python library `chemicals`, https://github.com/CalebBell/chemicals (MIT licence): `chemical identifiers example user db.tsv` and `chemical identifiers pubchem small.tsv`. We have not traced where the library got these values or what terms apply to them. Do not assume the MIT licence covers this file.

Read two column names with care. The column `name` holds the CAS number. The column `cas_or_pubchem` holds the PubChem number (25 rows of chemicals_user_db have -1 there). The chemical name is the last part of `smiles_or_props`.

Taken out on 2026-12-25: the 79,291 rows of the table chemicals_common_chemistry. We had never checked the terms of their source, and the rows stood under wrong column names (68,872 had an empty formula and 61,698 had a bare number where the name should be). The table carries the name of the library's file `Misc/common_chemistry_data.tsv`, which holds values from CAS Common Chemistry. CAS states at https://commonchemistry.cas.org/ (read on 2026-12-25): "CAS Common Chemistry is provided under the Creative Commons CC BY-NC 4.0 license. By using CAS Common Chemistry, you agree to the terms and conditions of this license." The rows remain in the older commits of this repository.
