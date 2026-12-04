# UPES Bidholi Carbon-Balance & Predictive Model Engine — Reproducibility README

This directory contains **two identically parameterized audit engines** (Python 3 + Windows PowerShell 5.1) reading the exact same CSV parameter and import sheets so you and your mentors (Dr. Sanjay Bhutani, Dr. Balendu Shekhar Giri) can independently verify every equation and output.

> [!CAUTION]
> **SYNTHETIC Guardrail:** Never cite any output prefixed `SYNTHETIC_` as a real UPES campus finding. Both engines require `-DataMode` / `--data-mode` (`SYNTHETIC` or `REAL_VERIFIED`), and `REAL_VERIFIED` aborts if any `SYNTHETIC` flag or `SYN-` ID remains in the inputs.

---

## 1. How to Run the Python 3 Engine Locally (`Zero External Packages Required`)

**Prerequisite:** Python **3.8+** (`python --version`). Uses only standard-library modules (`csv`, `math`, `argparse`, `pathlib`) — no `pip install` needed.

### Exact Commands (Verify on `SYNTHETIC` Test Files)

If plain `python` triggers the Windows Store alias on your PC, run directly with the **QGIS Python 3.12 interpreter** already installed on this machine (or add it to `PATH`):
```powershell
cd d:\project2\deliverables\engine
& "C:\Program Files\QGIS 4.0.0\apps\Python312\python.exe" run_carbon_balance_engine.py --data-mode SYNTHETIC
```
*(On machines with Python 3 on `PATH`, run `python run_carbon_balance_engine.py --data-mode SYNTHETIC`.)*

**What you will see printed in the terminal:**
```text
PYTHON ENGINE COMPLETE | MODE=SYNTHETIC_TEST_OUTPUT_DO_NOT_CITE | Live_CO2=8.7770 tCO2 | Dead_CO2=0.4332 tCO2 | Held(Palm=2,Bamboo=1,Area=1)
```

### Exact Expected Outputs to Verify (`SYNTHETIC_PyOut_*`)
Open the two generated CSVs and check these exact benchmark values against our hand-verified calculations:

1. **Vegetation Engine Check (`SYNTHETIC_PyOut_Phase6_Tree_Results.csv` — Row `SYN-001`):**
   - Inputs: *Syzygium cumini*, `DBH = 28.5 cm`, `H = 11.2 m`, interim $\rho = 0.65\text{ g/cm}^3$, $R\!:\!S = 0.25$, $\text{CF} = 0.47$.
   - Expected row values:
     - `Equation_Used`: `EQ-01_Chave2014_Eq4`
     - **`AGB_t1_kg`: `323.08`** *(matches hand calculation `323.0818 kg`)*
     - **`CO2_stock_tCO2`: `0.696`** *(from `BGB = 80.77 kg`, `C = 0.1898 t C`, `CO2 = C × 44/12`)*
     - `Annual_Seq_tCO2_yr`: `0.0415`
   - Also check routing rows: `SYN-005` (`EQ-02_Chave2014_Eq7_NoH`), `SYN-012/013` (`HELD_Goodman2013_PDF_Needed`), `SYN-014` (`HELD_Kaushal2022_PDF_Needed`), `SYN-015` (`HELD_Area_Protocol_DATA_REQUIRED`), `SYN-016` (`Dead_Standing` $\to$ `CO2_stock_tCO2 = 0`, excluded from live pool).

2. **Emissions Waterfall Check (`SYNTHETIC_PyOut_T5_Trajectory_2025_2060.csv` — `Scenario_ID = SCEN-E2`, `Year = 2030`):**
   - Expected row values:
     - `EF_Grid_tCO2_MWh`: **`0.6179`** *(`0.727 × (1 - 0.032)^5`)*
     - `Resid_Fossil_MWh`: **`2314.49`** *(after sequential `A-03` eff $\to$ `A-01` solar $\to$ coupled fuel-switch kWh $\to$ `A-02` `30%` PPA on residual)*
     - **`E_t_tCO2e`: `3538.54`** *(matches hand calculation `3,538.5363 tCO2e`)*
     - `R_t_tCO2_yr`: **`0`** (`R = 0` strictly enforced on `SCEN-E2`)

---

## 2. Windows PowerShell Cross-Check Engine (`Built-In Windows`)
```powershell
cd d:\project2\deliverables\engine
powershell -NoProfile -ExecutionPolicy Bypass -File .\Run_Carbon_Balance_Engine.ps1 -DataMode SYNTHETIC
```
- **Cross-check status:** **BOTH** `Run_Carbon_Balance_Engine.ps1` and `run_carbon_balance_engine.py` (via `C:\Program Files\QGIS 4.0.0\apps\Python312\python.exe`) have been executed live and verified to produce **exact identical matches** (`SYN-001` `323.08 kg` AGB / `0.696 tCO2`; `SCEN-E2` `2030` `EF_Grid = 0.6179`, `Resid_Fossil = 2314.49 MWh`, `E_t = 3538.54 tCO2e/yr`).

---

## 3. Running With Real Campus Data (Phase 7 Onward)
1. Update [Phase5_Wood_Density_Database.csv](file:///d:/project2/deliverables/Phase5_Wood_Density_Database.csv) from your uploaded Dryad GWDD file (`10.5061/dryad.234`).
2. Populate [Import_Tree_Census_TEMPLATE.csv](file:///d:/project2/deliverables/engine/Import_Tree_Census_TEMPLATE.csv) and [Import_Emissions_Baseline_TEMPLATE.csv](file:///d:/project2/deliverables/engine/Import_Emissions_Baseline_TEMPLATE.csv) (zero `SYNTHETIC` tags).
3. Execute:
   ```bash
   python run_carbon_balance_engine.py --data-mode REAL_VERIFIED
   ```
