# PROVISIONAL Carbon-Balance Model Run Report (Case A Primary & Case B Sensitivity, 2025–2060)

> [!CAUTION]
> **NOT REAL DATA — STRICTLY PROVISIONAL OUTPUT**  
> `REAL_VERIFIED` execution mode remains **LOCKED** (`run_provisional_case_a.py --real` aborts cleanly with exit code 2).  
> Every campus sink parameter (`25 tCO2/yr` existing trees `[PLACEHOLDER]`), Bidholi allocation fallback (`0.50 / 0.65 / 0.80`), headcount growth (`0%, 1.5%, 3.0%/yr` `[ASSUMPTION]`), and Grid EF (`0.710 / 0.727 / 0.823 / 0.919 [0.9185]` `[UNVERIFIED in primary CEA PDFs]`) is provisional. All Bidholi proxy values below are **`provisional, institution-wide basis`** until UPES campus-separated files (`REQ-01` to `REQ-07`) and field census data arrive.

**Engine & Output Files (`NOT REAL DATA`):**
- Runner: [run_provisional_case_a.py](file:///d:/project2/deliverables/engine/run_provisional_case_a.py) (reads `Params_Scenarios.csv` & `Params_Allometry_and_Model.csv` read-only; `MC = 1,000` trials, `seed = 20261204`)
- Summary Matrix (`180` scenario-sensitivity runs): [PROVISIONAL_T5_Summary_Matrix.csv](file:///d:/project2/deliverables/outputs/PROVISIONAL_T5_Summary_Matrix.csv)
- Annual Trajectories (`2025–2060`, `6,480` rows): [PROVISIONAL_T5_Trajectories_2025_2060.csv](file:///d:/project2/deliverables/outputs/PROVISIONAL_T5_Trajectories_2025_2060.csv)
- Bidholi Fallback Proxies (`0.50 / 0.65 / 0.80`): [PROVISIONAL_Bidholi_Fallback_Sensitivity.csv](file:///d:/project2/deliverables/outputs/PROVISIONAL_Bidholi_Fallback_Sensitivity.csv)

---

## 1. Baseline Specification & Sensitivity Range (`FY2024–25`, Institution-Wide)

All baseline figures apply to **UPES Institution-Wide (`Bidholi + Kandoli`, headcount `N0 = 18,638` `[PUBLISHED]`)**, separating recurring operational drivers (`Scope 1 + Scope 2 + Scope 3 recurring`) from lumpy Capital Goods (`863.20 tCO2e`, held flat in primary runs).

| Treatment | Grid EF0 (`tCO2e/MWh`) `[UNVERIFIED]` | Scope 1 (`tCO2e/yr`) | Scope 2 (`4,975.9 MWh × EF0`) | Scope 3 (`tCO2e/yr`, incl. CapGoods) | Institutional Total (`tCO2e/yr`) | `ex-CapGoods` (`−863.20`) | Baseline Veg. Offset (`25 tCO2/yr [PLACEHOLDER]`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Treat 1: Case A (Primary Reported)** | `0.710` | `333.50` `[PUBLISHED]` | `3,532.89` `[CALCULATED]` | `3,367.20` `[PUBLISHED]` | **`7,233.59`** | `6,370.39` | **`0.346%`** |
| **Treat 1: Case A (Primary Reported)** | `0.727` | `333.50` `[PUBLISHED]` | `3,617.48` `[CALCULATED]` | `3,367.20` `[PUBLISHED]` | **`7,318.18`** | `6,454.98` | **`0.342%`** |
| **Treat 1: Case A (Primary Reported)** | `0.823` | `333.50` `[PUBLISHED]` | `4,095.17` `[CALCULATED]` | `3,367.20` `[PUBLISHED]` | **`7,795.87`** | `6,932.67` | **`0.321%`** |
| **Treat 1: Case A (Implied Report EF)** | `0.9185` | `333.50` `[PUBLISHED]` | `4,570.30` `[PUBLISHED/CALC]` | `3,367.20` `[PUBLISHED]` | **`8,271.00`** *(exact reported)* | `7,407.80` | **`0.302%`** |
| **Treat 1: Case A (CEA v19.0 Cross-Border)** | `0.919` | `333.50` `[PUBLISHED]` | `4,572.85` `[CALCULATED]` | `3,367.20` `[PUBLISHED]` | **`8,273.55`** | `7,410.35` | **`0.302%`** |
| **Treat 2: Case B Hybrid** *(hybrid sensitivity, not a reported figure)* | `0.710` | `2,043.79` `[PUBLISHED/CALC]` | `3,532.89` `[CALCULATED]` | `3,367.20` `[PUBLISHED]` | **`8,943.88`** | `8,080.68` | **`0.280%`** |
| **Treat 2: Case B Hybrid** *(hybrid sensitivity, not a reported figure)* | `0.727` | `2,043.79` `[PUBLISHED/CALC]` | `3,617.48` `[CALCULATED]` | `3,367.20` `[PUBLISHED]` | **`9,028.47`** | `8,165.27` | **`0.277%`** |
| **Treat 2: Case B Hybrid** *(hybrid sensitivity, not a reported figure)* | `0.823` | `2,043.79` `[PUBLISHED/CALC]` | `4,095.17` `[CALCULATED]` | `3,367.20` `[PUBLISHED]` | **`9,506.16`** | `8,642.96` | **`0.263%`** |
| **Treat 2: Case B Hybrid** *(hybrid sensitivity, not a reported figure)* | `0.9185` | `2,043.79` `[PUBLISHED/CALC]` | `4,570.30` `[PUBLISHED/CALC]` | `3,367.20` `[PUBLISHED]` | **`9,981.29`** | `9,118.09` | **`0.250%`** |

### Provisional Bidholi Fallback Proxy (`provisional, institution-wide basis` — `[PLACEHOLDER]`)
*Using fallback shares `0.50 / 0.65 / 0.80` purely as temporary sensitivity until Bidholi meter (`REQ-02`), fuel (`REQ-03`), HVAC (`REQ-04`), GFA (`REQ-05`), and headcount (`REQ-06`) keys arrive:*
- **`f = 0.50`:** Case A `3,616.79 – 4,136.78 tCO2e/yr` (`Case B hybrid: 4,471.94 – 4,991.92 tCO2e/yr`; at `0.9185` implied: `4,135.50` / `4,990.65`).
- **`f = 0.65`:** Case A `4,701.83 – 5,377.81 tCO2e/yr` (`Case B hybrid: 5,813.52 – 6,489.50 tCO2e/yr`; at `0.9185` implied: `5,376.15` / `6,487.84`).
- **`f = 0.80`:** Case A `5,786.87 – 6,618.84 tCO2e/yr` (`Case B hybrid: 7,155.10 – 7,987.07 tCO2e/yr`; at `0.9185` implied: `6,616.80` / `7,985.03`).

*(Derivation of `9,981.29`: `Case B Scope 1 (490.96 LPG + 1,202.74 Refrig + 330.30 Apr–Mar 124,100 L DG + 19.79 Veh + 0.00 Fire = 2,043.79)` + `Reported Scope 2 (4,570.30)` + `Reported Scope 3 (3,367.20)` = `9,981.29 tCO2e`, matching `EF_implied = 4,570.30 / 4,975.9 ≈ 0.918487` rather than rounded `0.9185 × 4,975.9 = 4,570.36`.)*

---

## 2. Scenario Results Summary (`S0–S4`, 2025–2060, `NOT REAL DATA`)

### Table A1: Treatment 1 (Case A Primary) — Key Scenarios Across Growth & Grid EF (`0.710` vs `0.9185`)
*(All values directly read from `PROVISIONAL_T5_Summary_Matrix.csv`; `CapGoods = 863.20` held constant at base level.)*

| Grid EF0 | Growth `g` | Scenario (`Params_Scenarios.csv`) | `2025` Gross | `2040` Gross | `2060` Gross | `2060` Veg. Offset `%` | On-Campus (`R=0`) Neutrality `P10 / P50 / P90` | Scen-Ext (`100%` resid.) `P10 / P50 / P90` | `2,000 t` Ext-Cap `%` Neutral |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.710` | `0.0%` | `SCEN-BAU` (`S0`) | `7,233.59` | `5,869.70` | `4,832.49` | `0.517%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.710` | `0.0%` | `SCEN-E1` (`S1-Tech`) | `7,233.59` | `4,871.33` | `4,285.49` | `0.583%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.710` | `0.0%` | `SCEN-E2` (`S2-DeepDecarb`) | `7,233.59` | `2,334.81` | `2,276.08` | `1.098%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.710` | `0.0%` | `SCEN-S1` (`S3-BioOnly`) | `7,233.59` | `5,869.70` | `4,832.49` | `0.589%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.710` | `0.0%` | `SCEN-COMB-ON` (`S4a`, `R=0`) | `7,233.59` | `2,334.81` | `2,276.08` | **`1.250%`** | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.710` | `0.0%` | `SCEN-COMB-EXT` (`S4b`, `R>0`) | `7,233.59` | `2,334.81` | `2,276.08` | `1.250%` | `>2060 / >2060 / >2060` | **`2045 / 2045 / 2045`** *(needs `2,248 t/yr`)* | `0.0%` |
| `0.710` | `3.0%` | `SCEN-BAU` (`S0`) | `7,233.59` | `8,663.17` | `12,032.25` | `0.208%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.710` | `3.0%` | `SCEN-COMB-ON` (`S4a`, `R=0`) | `7,233.59` | `3,155.92` | `4,838.86` | `0.588%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.710` | `3.0%` | `SCEN-COMB-EXT` (`S4b`, `R>0`) | `7,233.59` | `3,155.92` | `4,838.86` | `0.588%` | `>2060 / >2060 / >2060` | **`2045 / 2045 / 2045`** *(needs `4,810 t/yr`)* | `0.0%` |
| `0.9185` | `0.0%` | `SCEN-BAU` (`S0`) | `8,271.00` | `6,506.62` | `5,164.84` | `0.484%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.9185` | `0.0%` | `SCEN-E1` (`S1-Tech`) | `8,271.00` | `5,231.07` | `4,473.21` | `0.559%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.9185` | `0.0%` | `SCEN-E2` (`S2-DeepDecarb`) | `8,271.00` | `2,370.87` | `2,294.90` | `1.089%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.9185` | `0.0%` | `SCEN-S1` (`S3-BioOnly`) | `8,271.00` | `6,506.62` | `5,164.84` | `0.551%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.9185` | `0.0%` | `SCEN-COMB-ON` (`S4a`, `R=0`) | `8,271.00` | `2,370.87` | `2,294.90` | `1.240%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.9185` | `0.0%` | `SCEN-COMB-EXT` (`S4b`, `R>0`) | `8,271.00` | `2,370.87` | `2,294.90` | `1.240%` | `>2060 / >2060 / >2060` | **`2045 / 2045 / 2045`** *(needs `2,266 t/yr`)* | `0.0%` |
| `0.9185` | `1.5%` | `SCEN-BAU` (`S0`) | `8,271.00` | `7,918.78` | `8,106.65` | `0.308%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.9185` | `1.5%` | `SCEN-COMB-ON` (`S4a`, `R=0`) | `8,271.00` | `2,748.14` | `3,274.01` | `0.869%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.9185` | `3.0%` | `SCEN-BAU` (`S0`) | `8,271.00` | `9,655.46` | `12,967.42` | `0.193%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.9185` | `3.0%` | `SCEN-E1` (`S1-Tech`) | `8,271.00` | `7,668.20` | `11,021.27` | `0.227%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.9185` | `3.0%` | `SCEN-E2` (`S2-DeepDecarb`) | `8,271.00` | `3,212.10` | `4,891.81` | `0.511%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.9185` | `3.0%` | `SCEN-COMB-ON` (`S4a`, `R=0`) | `8,271.00` | `3,212.10` | `4,891.81` | `0.581%` | `>2060 / >2060 / >2060` | `>2060` | `0.0%` |
| `0.9185` | `3.0%` | `SCEN-COMB-EXT` (`S4b`, `R>0`) | `8,271.00` | `3,212.10` | `4,891.81` | `0.581%` | `>2060 / >2060 / >2060` | **`2045 / 2045 / 2045`** *(needs `4,863 t/yr`)* | `0.0%` |

### Table A2: Treatment 2 (`Case B Hybrid` Sensitivity) Highlights (`EF=0.727` and `0.9185`)
*(Labelled strictly: **"hybrid sensitivity, not a reported figure"**.)*

| Grid EF0 | Growth `g` | Scenario | `2025` Gross | `2040` Gross | `2060` Gross | `2060` Veg. Offset `%` | On-Campus `P10/P50/P90` | Scen-Ext `P10/P50/P90` |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.727` | `0.0%` | `SCEN-BAU` | `9,028.47` | `7,631.92` | `6,569.88` | `0.381%` | `>2060` | `>2060` |
| `0.727` | `0.0%` | `SCEN-COMB-ON` | `9,028.47` | `2,793.69` | `2,723.90` | `1.044%` | `>2060` | `>2060` |
| `0.727` | `3.0%` | `SCEN-BAU` | `9,028.47` | `11,408.65` | `16,921.02` | `0.148%` | `>2060` | `>2060` |
| `0.727` | `3.0%` | `SCEN-COMB-ON` | `9,028.47` | `3,870.85` | `6,098.91` | `0.466%` | `>2060` | `>2060` |
| `0.9185` | `0.0%` | `SCEN-BAU` | `9,981.29` | `8,216.91` | `6,875.13` | `0.364%` | `>2060` | `>2060` |
| `0.9185` | `0.0%` | `SCEN-COMB-ON` | `9,981.29` | `2,832.75` | `2,744.27` | `1.037%` | `>2060` | `>2060` |
| `0.9185` | `3.0%` | `SCEN-BAU` | `9,981.29` | `12,320.04` | `17,779.94` | `0.141%` | `>2060` | `>2060` |
| `0.9185` | `3.0%` | `SCEN-COMB-ON` | `9,981.29` | `3,931.69` | `6,156.27` | `0.462%` | `>2060` | `>2060` |
| `0.9185` | `3.0%` | `SCEN-COMB-EXT` | `9,981.29` | `3,931.69` | `6,156.27` | `0.462%` | `>2060` | **`2045 / 2045 / 2045`** *(needs `6,128 t/yr`)* |

---

## 3. Core Analytical Conclusions (Provisional Basis Only)

1. **Biological Sequestration Ceiling:** Campus vegetation offsets **`0.25%–0.35%`** of `FY2024–25` gross institutional emissions at baseline and reaches only **`0.14%–1.25%`** by `2060` under all on-campus planting scenarios (`0.626 ha` new native planting adding `3.45 tCO2/yr` at Yr 10 to the `25 tCO2/yr` placeholder).
2. **Zero On-Campus Neutrality Across All 180 Combinations:** Under `R = 0` (`SCEN-BAU`, `E1`, `E2`, `S1`, `COMB-ON`), `0.0%` of Monte Carlo trials reach carbon neutrality by `2060` (`P10/P50/P90 = >2060`) because residual Scope 3 (`2,276–4,892 tCO2e/yr` in Case A) dominates remaining emissions.
3. **Growth Sensitivity Outweighs Decarbonisation Over Time:** At `3.0%/yr` headcount growth, per-capita scaling (`1.558×` in `2040`, `2.814×` in `2060`) drives `SCEN-COMB-ON` emissions *back up* after `2040` (`3,212 -> 4,892 tCO2e/yr` in Case A), making permanent Scope 3 structural shifts (zero-carbon commuting/food procurement + CapGoods policy) decisive alongside Scope 1–2 elimination.
4. **Grid EF (`0.710–0.919`) Controls Near-Term Level, While Headcount Growth + Scope 3 Controls Long-Term Neutrality:** At `2025`, switching from `0.919` to `0.710` cuts Case A emissions by `1,040 tCO2e/yr`; by `2040` under `SCEN-COMB-ON` (`90%` Green PPA + PV + efficiency), residual Scope 2 shrinks to `< 250 tCO2e/yr`, collapsing the initial Grid EF spread to `< 36 tCO2e/yr`.
