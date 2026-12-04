# Phase 6: Calculation Workbook Engine Architecture (Parameters & Import Tables)
**Status:** **ENGINE BUILT & VERIFIED ON `SYNTHETIC` FIXTURE ONLY (`SYNTHETIC_TEST_OUTPUT_DO_NOT_CITE`).**  
**Strict Rule:** Zero campus carbon stock, sequestration, or offset numbers are claimed as real findings until actual Time-1/Time-2 field census (`DG-05`), Dryad GWDD file (`DG-09`), and RISE/Estate data (`DG-01`–`DG-03`) are loaded into the clean `TEMPLATE` sheets.

---

## 1. Workbook & Engine File Architecture ([engine/](file:///d:/project2/deliverables/engine/))

| Component File | Role | Excel / Engine Link |
| :--- | :--- | :--- |
| [Params_Allometry_and_Model.csv](file:///d:/project2/deliverables/engine/Params_Allometry_and_Model.csv) | Master **Parameters Sheet** (`P-01` to `P-18`) | Holds `44/12`, `0.0673`, `0.976`, `R:S = 0.25 [0.20–0.28]`, `CF = 0.47 [0.45–0.50]`, Tier-4 `0.570`, CEA `0.727 tCO2/MWh`, `EF_grid(t)` decay, `Bidholi_Area`, `Plantable_Fraction`, `MC_Iterations`. |
| [Phase5_Wood_Density_Database.csv](file:///d:/project2/deliverables/Phase5_Wood_Density_Database.csv) | Taxon Density Lookup Sheet | Currently tagged **`UNVERIFIED-PRIMARY`** pending Dryad file match (`Species -> Genus -> Family -> Tropical Asia 0.570`). |
| [Import_Tree_Census_TEMPLATE.csv](file:///d:/project2/deliverables/engine/Import_Tree_Census_TEMPLATE.csv) | Clean Real-Data Vegetation Import Sheet | Empty 15-column import header ready for validated Phase 4 field census CSV export. |
| [Import_Emissions_Baseline_TEMPLATE.csv](file:///d:/project2/deliverables/engine/Import_Emissions_Baseline_TEMPLATE.csv) | Clean Real-Data Emissions Import Sheet | Empty 11-column import header ready for audited Bidholi source breakdown + IPCC AR flag. |
| [SYNTHETIC_Test_Census.csv](file:///d:/project2/deliverables/engine/SYNTHETIC_Test_Census.csv) | Synthetic Vegetation Verification Fixture (`18` stem rows) | Every record prefixed `SYN-` & `SYNTHETIC_TEST_DATA`. |
| [Run_Carbon_Balance_Engine.ps1](file:///d:/project2/deliverables/engine/Run_Carbon_Balance_Engine.ps1) | Unified Executable Calculation & Forecast Engine | Enforces `-DataMode SYNTHETIC` vs `-DataMode REAL_VERIFIED` contamination block (aborts if `SYNTHETIC` tags remain in real runs). |

---

## 2. Phase 6 Calculation & Verification Logic (`Module 1`)

1. **Automated Veg-Type Routing:**
   - `Tree_Dicot` (`DBH >= 5.0 cm`, `H > 0`): runs **Chave et al. (2014) Eq. 4** (`EQ-01`).
   - `Tree_Dicot` (`DBH >= 5.0 cm`, missing/obscured `H = 0`): routes to **Chave et al. (2014) Eq. 7** (`EQ-02`, using site bioclimatic `E`).
   - `Forked_Below_1_30`: computes each stem `>= 5.0 cm` individually and tracks `Tag_ID` stem-summed total + `D_eq` sensitivity.
   - `Sapling` (`1.0 <= DBH < 5.0 cm`): isolated into `Live_Sapling_1_to_4.9cm` via **Nogueira Junior et al. (2014) Eq. 5** (never mixed into `Tree_Main` or Chave 2014); flags `DBH < 2.0 cm`.
   - `Palm` & `Bamboo`: **hard-blocked from dicot equations**; held in `Held_NonDicots_Pending_PDF_Area` (`UNVERIFIED_PDF_REQUIRED`) until `Goodman et al. (2013)` & `Kaushal et al. (2022)` PDFs are uploaded.
   - `Climber_Area`: routed to area-based protocol (`DATA_REQUIRED`).
   - `Dead_Standing`: routed strictly to `Dead_Standing_Necromass`, **excluded from live `S(t)`**.
2. **Wood-Density Lookup Guard:** Matches `Species_Code` from [Phase5_Wood_Density_Database.csv](file:///d:/project2/deliverables/Phase5_Wood_Density_Database.csv); any uncataloged species automatically falls back cleanly to `Tier4_TropicalAsia_0.570` (`g/cm³`).
3. **Stock vs. Sequestration Separation (`Eq. 10` vs. `Eq. 11`):** Computes `C_stock (t C)` and `CO2_stock (tCO2)` at Time 1 (`R:S = 0.25`, `CF = 0.47`); annual sequestration (`tCO2/yr`) is computed **strictly** from Time-2 remeasurement differences (`(CO2_t2 - CO2_t1)/(Days/365.25)`) or tagged `TIME2_PENDING_FALLBACK` (zero `stock/age` division anywhere).
4. **Verified Mass-Balance Test on `SYNTHETIC` Fixture (`18` rows):**
   - `Live_Tree_Main + Live_Sapling == TOTAL_LIVE_WOODY_CHECK` holds to 4 decimal places.
   - All 2 `Palm`, 1 `Bamboo`, and 1 `Climber_Area` rows were cleanly quarantined (`HELD`), 1 `Dead_Standing` row stayed outside live `S(t)`, 1 missing-`H` row routed to `EQ-02`, and 1 unknown species triggered `Tier4_TropicalAsia_0.570`.

---

## 3. Hand-Calculated Verification Case (a): Dicot Tree `SYN-001` (*Syzygium cumini*)
**Acceptance Rule:** Engine output MUST match hand calculation to printed decimal precision before any `REAL_VERIFIED` run is trusted.

- **Inputs (`SYNTHETIC_Test_Census.csv` row `SYN-001`):** $D = 28.5\text{ cm}$, $H = 11.2\text{ m}$, $\rho = 0.650\text{ g/cm}^3$ (`UNVERIFIED-PRIMARY`), $R\!:\!S = 0.25$, $\text{CF} = 0.47$, $44/12 = 3.666667$.

| Step | Formula | Hand-Calculated Result | Engine Output (`SYNTHETIC_Out_Phase6_Tree_Results.csv` row 1) | Verification Status |
| :---: | :--- | :---: | :---: | :---: |
| **1** | $\rho \cdot D^2 \cdot H = 0.65 \times (28.5)^2 \times 11.2 = 0.65 \times 812.25 \times 11.2$ | `5,913.1800` | *(intermediate)* | — |
| **2** | $\text{AGB}_1 = 0.0673 \times (5913.18)^{0.976}$ | **`323.0818 kg`** | **`323.08`** | **EXACT MATCH** |
| **3** | $\text{BGB}_1 = 0.25 \times 323.0818$ | **`80.7704 kg`** | **`80.77`** | **EXACT MATCH** |
| **4** | $C_{\text{stock}} = \frac{323.0818 + 80.7704}{1000} \times 0.47 = 0.403852 \times 0.47$ | **`0.189811 t C`** | **`0.1898`** | **EXACT MATCH** |
| **5** | $\text{CO}_{2,\text{stock}} = 0.189811 \times \frac{44}{12}$ | **`0.695972 tCO}_2`** | **`0.696`** | **EXACT MATCH** |
