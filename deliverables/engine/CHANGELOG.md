# Engine CHANGELOG — UPES Bidholi Carbon-Balance & Predictive Model

All dates recorded in IST (`UTC+05:30`).

---

## `2026-12-04` — Rev 6: Column Rename (`Scope3_Abatement_Max`) & Case B Exact Reconciliation
- **Schema Rename:** Renamed `Unitemised_Reduction_Max` to `Scope3_Abatement_Max` across [Params_Scenarios.csv](file:///d:/project2/deliverables/engine/Params_Scenarios.csv), [run_carbon_balance_engine.py](file:///d:/project2/deliverables/engine/run_carbon_balance_engine.py), [Run_Carbon_Balance_Engine.ps1](file:///d:/project2/deliverables/engine/Run_Carbon_Balance_Engine.ps1), [run_provisional_case_a.py](file:///d:/project2/deliverables/engine/run_provisional_case_a.py), and provisional docs, retiring `"unitemised"` (formerly applied to the `1,897 tCO2e` audit-vs-report gap prior to R4 reconciliation).
- **Zero Numeric Change to `SYNTHETIC` Engine:** Only the CSV column lookup key changed; `SYNTHETIC_Test_Census.csv`, `SYNTHETIC_Test_Emissions.csv`, `Regression_Expected_SYNTHETIC.csv`, and all `SYNTHETIC` equations remain unaltered (`7/7` `REGRESSION_TEST: PASS`).
- **Case B Hybrid Reconciliation (`9,981.29` vs `9,981.35`):** Standardized `EF_implied` inside [run_provisional_case_a.py](file:///d:/project2/deliverables/engine/run_provisional_case_a.py) to exact `4570.30 / 4975.9` (`0.9184871...`, formatted `0.9185` for display), eliminating the `+0.06` rounding artifact (`4,570.36 − 4,570.30`) so **Case A = `8,271.00`** and **Case B Hybrid = `9,981.29 tCO2e`** consistently everywhere.

## `2026-12-03` — Rev 5: Built-In Regression Suite & Changelog
- Added [Regression_Expected_SYNTHETIC.csv](file:///d:/project2/deliverables/engine/Regression_Expected_SYNTHETIC.csv) (`7` golden checks covering `SYN-001` [`AGB = 323.08 kg`, `BGB = 80.77 kg`, `C = 0.1898 t C`, `CO2 = 0.696 tCO2`] and `SCEN-E2 Year 2030` [`EF_Grid = 0.6179 tCO2/MWh`, `Resid_Fossil = 2,314.49 MWh`, `E = 3,538.54 tCO2e`]).
- Added automated `REGRESSION_TEST: PASS / FAIL` verification gates to both [run_carbon_balance_engine.py](file:///d:/project2/deliverables/engine/run_carbon_balance_engine.py) and [Run_Carbon_Balance_Engine.ps1](file:///d:/project2/deliverables/engine/Run_Carbon_Balance_Engine.ps1) when running in `SYNTHETIC` mode (non-zero exit code `1` on mismatch).
- Created this `CHANGELOG.md`.

## `2026-12-03` — Rev 4: Python Output Column Parity Fix (`BGB_t1_kg`, `C_stock_tC`, `Dead_Necromass_tCO2`)
- **Bug fixed in `run_carbon_balance_engine.py`:** `bgb1` and `c1` were computed internally in `run_engine()`, but `BGB_t1_kg` (`80.77 kg` for `SYN-001`) and `C_stock_tC` (`0.1898 t C` for `SYN-001`) were omitted from the `tree_rows` dictionaries written to `SYNTHETIC_PyOut_Phase6_Tree_Results.csv`.
- **Resolution:** Added `BGB_t1_kg`, `C_stock_tC`, and `Dead_Necromass_tCO2` columns across all output branches (`Tree_Dicot`/`Sapling`, `Dead_Standing`, `Palm`, `Bamboo`, `Climber_Area`) for 100% schema parity with PowerShell `Phase6_Tree_Results.csv`.

## `2026-12-03` — Rev 3: Local Python 3.12 Verification & `README.md` Update
- Located system QGIS Python `3.12.13` (`C:\Program Files\QGIS 4.0.0\apps\Python312\python.exe`) after plain `python` triggered the Windows Store alias.
- Updated [README.md](file:///d:/project2/deliverables/engine/README.md) with the exact QGIS Python 3.12 execution command and expected hand-verification values (`323.08 kg` / `3538.54 tCO2e`).

## `2026-12-03` — Rev 2: Pure-Python 3 Engine Mirror
- Created [run_carbon_balance_engine.py](file:///d:/project2/deliverables/engine/run_carbon_balance_engine.py) (zero third-party package dependencies) and initial [README.md](file:///d:/project2/deliverables/engine/README.md) mirroring `Run_Carbon_Balance_Engine.ps1`.

## `2026-12-03` — Rev 1: Initial Phase 6 & T5 Parameterized Engine Architecture
- Created [Params_Allometry_and_Model.csv](file:///d:/project2/deliverables/engine/Params_Allometry_and_Model.csv), [Params_Scenarios.csv](file:///d:/project2/deliverables/engine/Params_Scenarios.csv), empty clean import templates (`Import_Tree_Census_TEMPLATE.csv`, `Import_Emissions_Baseline_TEMPLATE.csv`), `SYNTHETIC` test fixtures (`SYNTHETIC_Test_Census.csv`, `SYNTHETIC_Test_Emissions.csv`), and [Run_Carbon_Balance_Engine.ps1](file:///d:/project2/deliverables/engine/Run_Carbon_Balance_Engine.ps1) with `-DataMode SYNTHETIC | REAL_VERIFIED` contamination guards, veg-type routing, sequential Class A waterfall, coupled electrification loads, declining $EF_{\text{grid}}(t)$, and 1,000-trial Monte Carlo wrapper.
