# Phase 4: Data Model, Validation Rules & Species Reference Architecture — UPES Bidholi Campus

**Inputs used:**
- `d:\project2\deliverables\Phase3_Field_Protocol_and_Census_SOP.md` (zones `Z01–Z09`, `1.30 m` POM, `Sapling` vs `Tree_Main` strata, `Native_Uttarakhand / Native_India / Exotic`, non-nail tags, dendrometer subsample, KoboToolbox validation).
- `d:\project2\deliverables\Phase1_Framing_and_Logs.md` (Equation-Decision Log `EQ-01` to `EQ-11`).
- Uploaded Indian campus studies (`Rawat et al. 2025`, `Sharma et al. 2021`, `Nandal et al. 2026`, `Sharma et al. 2016`, `Kaul et al. 2010`) + verified GWDD lookups (Zanne et al., 2009).
- Companion CSVs generated:
  - [Phase4_Master_Inventory_Template.csv](file:///d:/project2/deliverables/Phase4_Master_Inventory_Template.csv)
  - [Phase4_Species_Reference_Table.csv](file:///d:/project2/deliverables/Phase4_Species_Reference_Table.csv)

---

## 1. Relational Workbook / CSV Data Architecture

To maintain an auditable chain (`Raw Field Data -> Species/WD Lookup -> Biomass -> C -> CO2 -> Annual Increment`), the master dataset uses **five linked tables** (tabs in Excel, or relational CSVs keyed by `Record_ID` / `Species_Code`):

1. **`01_Master_Inventory`** ([Phase4_Master_Inventory_Template.csv](file:///d:/project2/deliverables/Phase4_Master_Inventory_Template.csv)): One row per tree, palm, bamboo clump, or area-quadrat (`43` strictly typed columns).
2. **`02_Species_Reference`** ([Phase4_Species_Reference_Table.csv](file:///d:/project2/deliverables/Phase4_Species_Reference_Table.csv)): Controlled species vocabulary (`Species_Code`), POWO-verified binomials, family, `Veg_Type`, `Origin_Class`, wood density ($\text{g/cm}^3$) with source & confidence flag, and `Preferred_Equation_ID`.
3. **`03_Bamboo_Culm_Subsample`**: Linked via `Parent_ID = UPES-BID-Zxx-Bnnn`; stores `Culm_ID`, `Culm_Age_Class` (`1yr_Green`, `Mature_Gt1yr`, `Dead`), `Culm_DBH_cm` (`1.30 m`), and `Culm_H_m` for the $\ge 10$ sampled culms per clump.
4. **`04_Dendrometer_Log`**: Linked via `Record_ID`; stores `Band_Install_Date`, `Band_Settle_Date`, `Band_T0_mm`, quarterly vernier readings (`T3_mm`, `T6_mm`, `T9_mm`, `T12_mm`), and seasonal flags.
5. **`05_QA_Blind_Audit`**: Linked via `Record_ID`; stores independent verifier `Audit_GBH_cm`, `Audit_H_m`, `Audit_Species_Code`, absolute/% diffs, and automatic `PASS / FAIL` flags against Phase 3 tolerances.

---

## 2. Master Inventory Data Dictionary & Excel/CSV Validation Rules

| Column | Type & Units | Allowed Values / Range Constraint | Automated Validation Rule |
| :--- | :--- | :--- | :--- |
| `Record_ID` | Text | Unique `UPES-BID-Z0[1-9]-...` | Duplicate check + regex `UPES-BID-Z0[1-9]-(\d{3}\|B\d{3}\|Q\d{3})(-S\d+)?` |
| `Parent_ID` | Text | Blank unless multi-stem `-S#` or culm | Must exist in `Record_ID` if non-blank |
| `Survey_Date_YYYY_MM_DD` | Date | `2026-10-01` to `2028-12-31` | Valid ISO date `<= TODAY()` |
| `Zone_ID` | Controlled List | `UPES-BID-Z01` .. `UPES-BID-Z09` | Drop-down list (`Z10` prohibited — saplings use `Size_Stratum`) |
| `Size_Stratum` | Controlled List | `Sapling`, `Tree_Main`, `N_A_Area` | `Sapling` if `1.0 <= Calc_DBH_cm < 5.0`; `Tree_Main` if `Calc_DBH_cm >= 5.0` |
| `Veg_Type` | Controlled List | `Tree_Dicot`, `Tree_Conifer`, `Palm`, `Bamboo`, `Climber_Area`, `Shrub_Area`, `Turf` | Locks allowed equation class (`Tree_*` $\to$ Chave/allom; `Palm` $\to$ `EQ-06`; `Bamboo` $\to$ `EQ-07`) |
| `Species_Code` | Foreign Key | Must match `02_Species_Reference` | `VLOOKUP` / `XLOOKUP` into `Species_Reference` (or `UNKNOWN` triggering photo check) |
| `Origin_Class` | Controlled List | `Native_Uttarakhand`, `Native_India`, `Exotic` | Auto-populated from `02_Species_Reference` |
| `Latitude_WGS84`, `Longitude_WGS84` | Decimal (deg) | Dehradun bounding box (`30.2–30.6 N`, `77.8–78.2 E`) | Flag outside campus bounding box; `GPS_Accuracy_m <= 5.0` |
| `Form_Flag` | Controlled List | `Normal`, `Buttressed`, `Leaning`, `Forked_Above`, `Forked_Below`, `Dead` | If `Buttressed`, requires `POM_m > 1.30`; if `Normal`, `POM_m = 1.30` |
| `POM_m` | Decimal (m) | `0.50 – 4.00 m` (default `1.30 m`) | Mandatory for all Trees/Palms |
| `Raw_Meas_Type` | Controlled List | `GBH_cm` or `DBH_cm` | Prevents mixed-column entry |
| `Raw_GBH_cm`, `Raw_DBH_cm` | Decimal (cm) | `GBH: 3.14–800`; `DBH: 1.0–250` | Exactly ONE populated for Tree/Palm; never both |
| `Calc_DBH_cm` | Formula (cm) | `=IF(Raw_Meas_Type="GBH_cm", Raw_GBH_cm/PI(), Raw_DBH_cm)` | Formula-driven using `PI()`, never `3.14` |
| `H1_m`, `H2_m`, `H3_m`, `Mean_H_m` | Decimal (m) | `1.3 – 60.0 m` | Require `H3_m` if `ABS(H1-H2) > MAX(0.5, 0.05*AVERAGE(H1,H2))`; warn if `Mean_H_m / (Calc_DBH_cm/100)` `< 20` or `> 200` |
| `Palm_H_Stem_m`, `Palm_Frond_Count` | Decimal (m) / Int | `H_stem: 0.3–40`; `Fronds: 1–60` | Required iff `Veg_Type = "Palm"`; blank otherwise |
| `Bamboo_Culms_Total`, `Bamboo_Subsample_n` | Integer | `Total >= 1`; `Subsample >= MIN(10, Total)` | Required iff `Veg_Type = "Bamboo"`; blank otherwise |
| `Area_m2`, `Cover_Pct`, `Thickness_cm` | Decimal | `Area > 0`; `Cover 1–100%`; `Thickness > 0` | Required iff `Veg_Type` in `*_Area` or `Turf` |
| `Condition_Code`, `Decay_Class` | Integer | `Condition: 1–5`; `Decay: 1–3` | `Decay_Class` required iff `Condition_Code = 5` |
| `Dendro_Band_YN`, `Band_T0_mm` | `Y/N`, Decimal | `0.0 – 300.0 mm` | `Band_T0_mm` required iff `Dendro_Band_YN = "Y"` |
| `Tag_Method` | Controlled List | `Cable_Tie_QR`, `Spring_Collar_QR`, `Paint_Stencil`, `Ground_Stake`, `Adjacent_Post_QR`, `Polygon_ID` | Nails prohibited (not in allowed list) |

---

## 3. Species Reference Table Notes ([Phase4_Species_Reference_Table.csv](file:///d:/project2/deliverables/Phase4_Species_Reference_Table.csv))

- **Current Seed Scope (`36` expected species) — `EXPECTED LIST - NOT DATA`:** Seeded from Dehradun/Uttarakhand & North Indian campus studies (`Kaul 2010`, `Sharma 2016`, `Rawat 2025`, `Nandal 2026`, `Sharma 2021`), plus *Ficus pumila* from the brief's prior-survey lessons. **This table is strictly an EXPECTED LIST - NOT DATA and will be replaced/expanded after receipt of the earlier class survey and the 1-day pilot reconnaissance walk.**
- **Wood Density Audit Built In:**
  - `g/cm³` only (Rule 3).
  - Flagged anomalies from literature (`Ficus benghalensis` in Nandal 2026 = `0.20` vs GWDD `0.49`; `Roystonea regia` in Nandal 2026 = `0.82` inapplicable to palms).
  - *Ficus benjamina* wood density marked **`UNVERIFIED`** pending Phase 5 GWDD CSV lookup; `Provisional_Campus_Lit` species flagged for Phase 5 GWDD cross-check.
  - Non-dicot taxa (`Roystonea regia`, `Phoenix dactylifera`, `Dendrocalamus strictus`, `Bambusa vulgaris`, `Ficus pumila`) explicitly assigned `N/A` wood density and non-dicot equations (`EQ-06`, `EQ-07`, area-based).
