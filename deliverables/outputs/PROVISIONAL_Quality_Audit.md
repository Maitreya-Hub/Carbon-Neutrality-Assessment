# Task 7: Full Draft Quality Audit (`PROVISIONAL` Package Ch. 1–7)

**Scope Audited:** [PROVISIONAL_Dissertation_Draft_Ch1_to_Ch5.md](file:///d:/project2/deliverables/outputs/PROVISIONAL_Dissertation_Draft_Ch1_to_Ch5.md) and [PROVISIONAL_Dissertation_Draft_Ch6_to_Ch7.md](file:///d:/project2/deliverables/outputs/PROVISIONAL_Dissertation_Draft_Ch6_to_Ch7.md), cross-checked against all CSV outputs and `R1–R6` / `T1–T5` source logs.

---

## 1. Complete Inventory of `[CITE NEEDED]` Items Across Chapters 1–7

Every factual claim, equation, or methodological standard not directly verified inside an uploaded primary PDF carries an explicit `[CITE NEEDED]` marker:

| Location | Missing Citation / Primary Source Needed | Action to Clear Before Submission |
| :--- | :--- | :--- |
| **Ch. 1 (`§1.1`)** | Global/Indian HEI sustainability transition context & India `2070` net-zero national commitment | Add primary UNFCCC/MoEFCC Long-Term Low-Carbon Strategy & 1–2 HEI review articles |
| **Ch. 1 (`§1.3`), Ch. 2 (`§2.2`), Ch. 4 (`§4.2`)** | `Brown et al. (1989)` primary biomass equation publication (`FAO Forestry Paper` `[check exact ref]`) | Currently secondary-cited via *Sharma et al. (2021)* / *Rawat et al. (2025)*; fetch primary report |
| **Ch. 1 (`§1.2`), Ch. 4 (`§4.2`), Ch. 6 (`§6.4`)** | `Zanne et al. (2009)` / `Chave et al. (2009)` Dryad GWDD (`DOI: 10.5061/dryad.234`) & `Tropical Asia 0.570` (`Reyes et al., 1992`) | Download `GlobalWoodDensityDatabase.xls` + archive primary paper |
| **Ch. 2 (`§2.1`), Ch. 4 (`§4.3`)** | `GHG Protocol Corporate Standard` (`WRI/WBCSD`) & `ISO 14064-1:2018` (`+ ISO 14064-3` verification independence) | Verify institutional access / official clauses directly |
| **Ch. 2 (`§2.2`), Ch. 4 (`§4.2`), Ch. 6 (`§6.4`)** | `Chave et al. (2005)` (`10.1007/s00442-005-0100-x`), `Goodman et al. (2013)` (`10.1016/j.foreco.2013.09.045`), `Kaushal et al. (2022)` (`10.1038/s41598-022-11394-3`), `Kaushal et al. (2016)` (`10.1016/j.chnaes.2016.07.003`) | Upload all 4 PDFs from Task F Fetch List (`EQ-06` palm & `EQ-07` bamboo remain `HELD`) |
| **Ch. 2 (`§2.3`), Ch. 4 (`§4.2`), Ch. 6 (`§6.4`)** | `Mokany et al. (2006)` (`10.1111/j.1365-2486.2005.001043.x`), `Cairns et al. (1997)` (`10.1007/s004420050201`), `MacDicken (1997)`, `IPCC (2006 / 2019)` Vol. 4 Ch. 4, `Negi et al. (2003)` | Upload missing `Mokany`, `Cairns`, `Negi`, & `IPCC` Vol. 4 PDFs |
| **Ch. 2 (`§2.4`)** | Regional FRI/ENVIS forestry pest/invasive bulletins (*D. sissoo* *Fusarium/Lasiodiplodia*, *Hypsipyla robusta*, *Leptocybe invasa*, *Leucaena* ENVIS) | Archive official FRI / ENVIS / NBAP technical leaflets (`Rojas-Sandoval et al. 2022` already verified for *A. lebbeck*) |
| **Ch. 3 (`§3.1`)** | Survey of India / IMD Dehradun long-term climate normals & exact `30.41° N, 77.97° E` Bidholi polygon confirmation | Verify via QGIS + IMD Dehradun climate normal table |
| **Ch. 4 (`§4.1`, `§4.2`)** | `Condit (1998)` Ch. 2 (`50 cm` above-buttress rule) & `Nowak & Crane (2002)` (`10.1016/S0269-7491(01)00214-7`) | Verify exact page/chapter in `Condit (1998)` and upload `Nowak & Crane (2002)` |
| **Task 5 (`External Removals`)** | `GHG Protocol Scope 2 Guidance`, `IPCC (2019)` Biochar method, `Oxford Offsetting Principles` / third-party CDR standards | Cite primary guidance PDFs before finalizing external procurement policy |

---

## 2. Audit of Numbers Appearing in Multiple Places With Different Values

Every numeric difference across workspace reports and drafts was cross-checked:

| Concept / Metric | Apparent Variants Across Project Docs | Audit Verdict (`True Difference vs Resolved Rounding`) |
| :--- | :--- | :--- |
| **Case B Hybrid Total (`2025`)** | `9,981.35` (earlier Task A draft) vs **`9,981.29`** (`R6`, updated Task A, Ch. 4–5, Viva) | **RESOLVED IN TASK 1:** `9,981.35` came from multiplying rounded `0.9185 × 4,975.9 = 4,570.36`. Standardizing exact `EF_implied = 4,570.30 / 4,975.9` gives **`9,981.29`** everywhere. *(Note: `10,022.05` & `10,120.2` in earlier `R4`/`R6` logs used `Jun 2024–May 2025` DG `371.06` and/or Air Travel `91.74` — clearly distinct boundary definitions.)* |
| **DG Diesel Scope 1 (`tCO2e`)** | `0.00` (`UPES-GHG-Report`) vs **`330.30`** (`Apr 24–Mar 25`, `124,100 L`) vs **`371.06`** (`Jun 24–May 25`, `139,415 L`) | **VALID DIFFERENCE (Boundary/Stock):** `Case B` uses strictly the fiscal `Apr–Mar` `330.30 tCO2e` slice (`R6 §5`), leaving `+40.76 tCO2e` (`15,315 L`) transparently documented as Jun–May window + unburnt closing stock. |
| **Scope 3 Total (`FY24–25`)** | Item sum `604.6 + 35.7 + 809.6 + 1,020.2 + 33.8 + 863.2 = 3,367.1` vs reported **`3,367.20`** | **DOCUMENTED REPORT ROUNDING:** `UPES-GHG-Report p. 15` prints `3,367.2`; engine retains `S3_Other_Round = 0.10` so `Case A = 8,271.00` exactly. |
| **Grid EF (`2025`)** | `0.9185` (`implied`) vs `0.919` (`nominal CEA v19 CB`) vs `0.823` (`Audit CEA v19`) vs `0.727` (`CEA v20`) vs `0.710` (`v21 bound`) | **INTENTIONAL SENSITIVITY RANGE:** All 4–5 values are kept explicitly separated as unverified CEA candidates (`Rule 5`). |
| **Scenario Table Precision (`0.9185`)** | `6,506.60` vs `6,506.62` (`2040 BAU 0%`), `17,779.93` vs `17,779.94` (`Case B 3% 2060`) | **FIXED:** Updated `PROVISIONAL_Model_Run_Report.md` and `Ch1_to_Ch5.md` to exact CSV values (`6,506.62`, `5,164.84`, `12,967.42`, `11,021.27`, `6,875.13`, `17,779.94`, `6,156.27`). |
| **Carbon Fraction (`CF`)** | **`0.47`** (`Params P-07`, `IPCC 2006`) vs `0.50` (`Kaul 2010`, `Sharma 2021`, `Rawat 2025`, `Nandal 2026`) vs `0.475` (`Kothari 2025`, `Upadhyay 2025`) | **INTENTIONAL / CRITIQUE:** Primary model locks `0.47 [0.45–0.50]`; higher `0.50` figures belong strictly to literature summaries & historical comparisons (`0.58` permanently rejected). |
| **Campus Area & Planting Extent** | `28.15 ac` (`11.39 ha` Bidholi low) vs `40 ac` (`16.19 ha` Bidholi high) vs `42 ac` (`17.00 ha` Bidholi+Kandoli) vs `0.626 ha` (10% unbuilt Bidholi) | **RESOLVED IN TASK 4:** Separated cleanly into explicit `PA-01..PA-07` scenarios rather than conflated. |

---

## 3. Unit Consistency & Stock-vs-Flux Audit

| Risk Pair | Audit Check Result across `Ch. 1–7` & All `PROVISIONAL_*` Outputs | Status |
| :--- | :--- | :---: |
| **`t C` vs `tCO2` vs `tCO2e`** | Biomass carbon stocks expressed exclusively in `t C` and `tCO2` (`× 44/12 = 3.666667`), never `tCO2e`; multi-gas emissions and combined net balance expressed in `tCO2e` / `tCO2e/yr`. Zero occurrences of conflating stock (`tCO2`) with flux (`tCO2/yr`). | **PASS** |
| **`kg/tree` vs `t/tree` vs `t/ha`** | `EQ-01` outputs `kg/tree`; workbook converts `÷ 1,000` to `t DM`; plantation fluxes (`Kaul et al., 2010` `Mg C/ha/yr`) converted `× 44/12` to `3.67–7.33 tCO2/ha/yr` consistently (`1 Mg = 1 t`). | **PASS** |
| **`g/cm³` vs `kg/m³`** | Chave 2014 input locked strictly to `g/cm³`; `Haripriya (2000)` / `Kaul (2010)` `380–672 kg/m³` explicitly divided by `1,000` (`0.380–0.672 g/cm³`). | **PASS** |
| **`kWh` vs `MWh`** | `5,099,886 kWh = 5,099.886 MWh` (`Audit`) and `4,975,880 kWh = 4,975.9 MWh` (`GHG Report`); CEA EFs consistently applied as `tCO2e/MWh` (`= kg CO2e/kWh`). | **PASS** |
| **Retired Label Check** | `"Unitemised_Reduction_Max"` renamed to `"Scope3_Abatement_Max"` across `Params_Scenarios.csv`, `run_carbon_balance_engine.py`, `Run_Carbon_Balance_Engine.ps1`, `run_provisional_case_a.py`, `CHANGELOG.md`, and `PROVISIONAL_*` docs. `"Unitemised"` never reused as a baseline category label in Chapters 1–7. | **PASS** |
