# E1 & E2: Published UPES Emissions Extraction & Boundary Verification

> **Status:** `E1` (Extraction Table) & `E2` (Boundary Verdict) only — **Awaiting user approval before E3–E6.**  
> **Strict Rule Adherence:** Every figure is extracted strictly from the uploaded PDFs in `d:\project2\emissiondata\`. Absent items are marked `NOT STATED IN DOCUMENT`. Provenance tags: `[REPORTED-IN-DOCUMENT]`, `[CALCULATED]`, `[ASSUMED]`, `[DATA REQUIRED]`. `CO2`, `CO2e`, and `C` are kept separate.

---

## 0. Inventory of Uploaded Files & Document Audit

All 7 PDFs placed in `d:\project2\emissiondata\` were read across all pages, alongside verification against pre-existing files in `d:\project2\`:

| # | Exact Filename (`d:\project2\emissiondata\`) | Pages | Document Identity & Period | Audit Status / Mismatch Flag |
|---|---|---|---|---|
| 1 | `Energy Audit_0.pdf` | 18 pp. | **Colliers / En3 Services and Technologies**, *"UPES Campus @ Dehradun: GHG- Final Report"*, `Jul-2025` (covers `Jun 2023 – May 2025`) | **Core quantitative audit**, but contains severe boilerplate/QA defects (`"Hotel space"`, `"Dehradun- Bangalore"`, `"World Trade Center, Pune"`, `R22` emission-factor cell bug `2.088`, stored diesel counted as burnt). |
| 2 | `UPES Climate Action Plan _ RISE Center.pdf` | 5 pp. | **UPES RISE Center**, *"RISE Center/Sustainability Projects/Climate Action Plan/V1.0"* (baseline `FY 2024-25`) | **Core CAP document**, but HTML print-to-PDF captured **Phase 1 (2025–2027) only**; interactive tabs for Phase 2 & Phase 3 were **not captured**. |
| 3 | `13.2 Cutting emissions on campus _ UPES SDG 13.pdf` | 3 pp. | **UPES SDG 13 web export**, *"13.2 Cutting emissions on campus"* (`2024-25` & targets) | **Valid summary web page**, but cites **both** `8,271 tonnes CO2e` (RISE CAP) and `Energy Audit_0.pdf` without reconciling them. |
| 4 | `Measuring emissions _ UPES SDG 13.pdf` | 2 pp. | **UPES SDG 13 web export**, *"Measuring emissions"* (`ISO 14064-1` scope overview) | **Valid summary web page**; qualitative mirror of `Energy Audit_0.pdf` scopes + `SDG 13.2` links. |
| 5 | `SDG 13_ Climate Action _ UPES.pdf` | 21 pp. | **UPES SDG 13 Report** (`2025-26`; embeds Section 13.2 on pp. 5–7 and sources on pp. 18–21) | **Valid SDG report**, repeats Section 13.2 data without extra itemised breakdown. |
| 6 | `SDG 7_ Affordable and Clean Energy _ UPES.pdf` | 50 pp. | **UPES SDG 7 Report** (`AY 24-25`; RISE Center, Gold Leaf, energy/audit links pp. 14–22, 45, 47) | **Critical corroboration & contradiction**: links both PDFs (p. 47) and states `"total floor area not yet available"` (pp. 22, 45), contradicting En3's `1,337,146 sft`. |
| 7 | `climatePlan.pdf` | 11 pp. | Legacy web/Facebook blog compilation (`CEESS`, `STI Forum 2023`, `Green Up Club`, `2021` posts) | **WRONG / OUTDATED DOCUMENT** if intended as Climate Action Plan — contains **zero** quantitative GHG inventory or baseline totals. |
| *Flag* | Root `d:\project2\UPES Climate Action Plan _ RISE Center.pdf` | — | Upadhyay et al. (2025), *Plants* article (pre-existing in root workspace) | **STILL MISMATCHED** in root folder; superseded by #2 in `emissiondata\`. |
| *Missing* | **`UPES GHG Emissions Report` / `GHG Emissions Report 2024-25`** (referenced in `RISE CAP` p. 2 & `SDG 7` pp. 14–15 with Aspire Impact) | — | Underlying report behind `8,271 tCO2e` and `4.0% / 55.3% / 40.7%` split | **MISSING DOCUMENT `[DATA REQUIRED]`** — explains why secondary sources had `8,271 tCO2e` while `Energy Audit_0.pdf` reports `6,373.50 tCO2e`. |

---

## E1. Complete Extraction Table

Because `emissiondata\` contains **two distinct FY 2024–25 baselines** that are nowhere reconciled in the documents, both are extracted explicitly side-by-side without merging or assuming equivalence. *(All C stock values = `NOT STATED IN DOCUMENT` across every uploaded PDF.)*

| Parameter | Document Value & Unit | Provenance Tag | Source, Page / Section / Table | Exact Short Phrase / Notes |
|---|---|---|---|---|
| **Document 1: Reporting Period (FY 24–25)** | `June 2024 - May 2025` (plus prior year `June 2023 - May 2024`) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, p. 6 (middle table), p. 12 (Sec 4) | `"1st June 2024 to 31st May 2025"` |
| **Document 2: Reporting Period** | `FY 2024-25` / `2024-25` | `[REPORTED-IN-DOCUMENT]` | `UPES CAP (RISE)` pp. 1–2; `13.2 Cutting emissions` | `"Emissions baseline for FY 2024-25"` |
| **Doc 1 Total Emissions (2024–25)** | `6,373.50` Mt/tons `CO2e` (`6,374` rounded) | `[REPORTED-IN-DOCUMENT]` / `[CALCULATED]` | `Energy Audit_0.pdf`, p. 7 (Excel screenshot) & p. 6 sum | Exact table sum `6373.50`; rounded lines sum to `6,374` `[CALCULATED]` |
| **Doc 1 Total Emissions (2023–24)** | `6,398.75` Mt/tons `CO2e` | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, p. 7 (Excel screenshot) | `"6398.75 [2023-2024]"` |
| **Doc 1 2-Year Cumulative Total** | `12,772` Mt `CO2e` (exact sum `12,772.25`) | `[REPORTED-IN-DOCUMENT]` / `[CALCULATED]` | `Energy Audit_0.pdf`, p. 7, p. 9 (Roadmap Scenario-2) | `"Total Mt CO2e = 12772"` |
| **Doc 2 Total Baseline Emissions (FY 24–25)** | `8,271` `tCO2e` | `[REPORTED-IN-DOCUMENT]` | `UPES CAP (RISE)` pp. 1–2; `13.2 Cutting emissions` | `"8,271 tCO2e"` / `"8,271 tonnes CO2e baseline, 2024-25"` |
| **Doc 1 Scope 1 Total (2024–25)** | `2,085` (table p. 6 says `Tonnes CO2`; p. 7 `CO2e` exact = `2,084.55`, `32.7%` of `6,373.50`) | `[REPORTED-IN-DOCUMENT]` / `[CALCULATED]` | `Energy Audit_0.pdf`, p. 6 (middle table) & p. 7 sum | Unit ambiguity: `"GHG emissions (Tonnes CO2)"` p. 6 vs `"tons CO2e"` p. 6–7 |
| **Doc 1 Scope 1 Total (2023–24)** | `2,599` `Tonnes CO2` / `tCO2e` (`32.7%` in 24–25; `40.6%` in 23–24 `[CALCULATED]`) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, p. 6 (middle table) | Sum of DG `297` + LPG `480` + Veh `16` + Refrig `1806` = `2,599` |
| **Doc 1 Scope 2 Total (2024–25)** | `4,197` (`4,197.21` exact `tCO2e`; `65.9%` of `6,373.50`) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 6–7 | `"Scope-2 (EB)"` (`65.9%` printed on p. 7) |
| **Doc 1 Scope 2 Total (2023–24)** | `3,718` `Tonnes CO2` / `tCO2e` | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, p. 6 | `"3718"` |
| **Doc 1 Scope 3 Total (2024–25)** | `92` (`91.74` exact `tCO2e`; `1.4%` of `6,373.50`) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 6–7 | `"actual air travels alone are included"` (p. 4) |
| **Doc 1 Scope 3 Total (2023–24)** | `82` `Tonnes CO2` / `tCO2e` | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, p. 6 | `"82"` |
| **Doc 2 Scope Splits (FY 24–25)** | Scope 1: `4.0%`; Scope 2: `55.3%`; Scope 3: `40.7%` (no absolute scope tCO2e printed) | `[REPORTED-IN-DOCUMENT]` | `UPES CAP (RISE)` p. 2 (`02 Our Starting Point`); `SDG 7` p. 15 | `"Direct fuel use, etc.: 4.0%"`, `"Purchased electricity: 55.3%"`, `"Commutes, procurement, etc.: 40.7%"` |
| **Itemised: DG Set (Diesel)** | 24–25: `371.06 tCO2e` (`371` rounded, `5.8%`), `139,416 L`; 23–24: `297 tCO2e`; 2-yr: `251,004 L = 668 tCO2e` (`Scope 1`) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 6–7, 9, 16 | `"Scope-1 (DG)"`; note p. 14 includes unburnt diesel in tank |
| **Itemised: LPG** | 24–25: `490.96 tCO2e` (`491` rounded, `7.7%`), `164,484 kg` `[CALCULATED from 10 rows]`; 23–24: `480 tCO2e`; 2-yr: `325,314 kg = 971 tCO2e` (`Scope 1`) | `[REPORTED-IN-DOCUMENT]` / `[CALCULATED]` | `Energy Audit_0.pdf`, pp. 6–7, 9, 16 | `"Scope-1 (LPG)"` (omitted from Sec 01 narrative p. 4) |
| **Itemised: Company Vehicles** | 24–25: `19.79 tCO2e` (`20` rounded, `0.3%`); 23–24: `16 tCO2e`; 2-yr: `12,886 L = 35 tCO2e` (`Scope 1`) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 4, 6–7, 9 | `"company -owned vehicles"` / `"Scope-1 (Vehicle)"` |
| **Itemised: Refrigerants** | 24–25: `1,202.74 tCO2e` (`1,203` rounded, `18.9%`), refill sum `R410A 563.3 + R404A 0.1 + R134 10.8 + R32 7.3 + R22 3.2 kg`; 23–24: `1,806 tCO2e`; 2-yr: `1,583 kg = 3,009 tCO2e` (`Scope 1`) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 4, 6–7, 9, 16 | `"refrigerant refill data"` / `"Scope-1 (Refrigerant)"` |
| **Itemised: Purchased Electricity (EB)** | 24–25: `4,197.21 tCO2e` (`4,197` rounded, `65.9%`), `5,099,886 kWh` (`51 lakh kWh`); 23–24: `3,718 tCO2e`, `4,517,588 kWh`; 2-yr: `9,617,474 kWh = 7,915 tCO2e` (`Scope 2`) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 6–7, 9, 17; `SDG 7` pp. 19, 22 | `"Scope-2 (EB)"`; common-area pumps/STP cited on p. 4 |
| **Itemised: Air Travel** | 24–25: `91.74 tCO2e` (`92` rounded, `1.4%`); 23–24: `82 tCO2e`; 2-yr: `174 tCO2e` (`Scope 3`) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 4, 6–7, 9 | `"actual air travels alone are included"` (p. 4) |
| **Doc 2 Itemised Breakdown** | `NOT STATED IN DOCUMENT` (only `%` scope shares & Phase 1 project savings in `UPES CAP` p. 3: `S1-A 96`, `S1-B 8.52`, `S1-C 2.8`, `S1-D 2.68`, `S2-A 180–275 tCO2e/yr`) | `[REPORTED-IN-DOCUMENT]` | `UPES CAP (RISE)` pp. 2–3 | No physical consumption or source table in RISE CAP |
| **Grid Electricity EF & Source** | `0.000823 tCO2e/kWh` (`0.823 tCO2/MWh`); **CEA User Guide Version 19.0 (Jan 2024)** (`V19-2024`); **NOT** `v20.0 (0.727)` | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 10, 12–13 | `"CEA Emission Factor – 2024"` / `User_Guide_Version_19.0.pdf` |
| **DG Set Diesel EF** | `CO2 = 2.62818`, `CH4 = 0.00029`, `N2O = 0.03308` → `2.66155 kg CO2e/L`; `DEFRA (2025)` & `IPCC (2006)` cited | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 10, 12 | `Total kg CO2e/unit = 2.66155` (note: verified `139,416 L × 0.00266155 = 371.06` `[CALCULATED]`) |
| **LPG EF** | `CO2 = 2.98463`, `CH4 = 0.0002365`, `N2O = 0.00000473` → `2.98487123 kg CO2e/kg` | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, p. 10 | Verified `164,484 kg × 0.00298487123 = 490.96` `[CALCULATED]` |
| **Refrigerant GWPs & EF Bug** | `R410A = 2088`, `R404A = 3943`, `HFC-134a = 1430`, `R32 = 677`, `R22 = 1810` (table col `Total kg CO2e/unit` for `R22` erroneously shows `2.088000000000`) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, p. 10 | Mixed IPCC AR GWPs (`1430`, `1810` = AR4; `677` = AR5) + `R22` formula copy-paste error |
| **GWP Set Stated** | **NOT STATED** as an explicit AR version (`AR4`/`AR5`/`AR6` name absent in all PDFs; `Energy Audit_0.pdf` p. 10 uses mixed AR4/AR5 numbers) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, p. 10; `RISE CAP` | `NOT STATED IN DOCUMENT` (implicit mixed AR4/AR5 in En3) |
| **Standards Followed** | `ISO 14064- Part 1 (2006)` and `GHG Protocol` | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, p. 11; `Measuring emissions` p. 1 | RISE CAP states alignment with India `"Panchamrit"` & `2070` net-zero; standard `NOT STATED` in CAP itself |
| **Base Year** | `2024-2025` (`1st June 2024 to 31st May 2025` in En3 p. 9, 12; `FY 2024-25` in RISE CAP pp. 1–2; `"chosen as 2024"` boilerplate p. 13) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 9, 12–13; `UPES CAP` pp. 1–2 | `"Base Year = 2024-2025"` |
| **Intensity Figures** | `0.009551685` `tons CO2e/Sq Ft/Yr` (`12,772.25 / 1,337,146.21` — divides **2-year** cumulative `tCO2e` by sft!); `Electricity EUI = 7 Kwh/Sqft` (`9,617,474 / 1,337,146`, also 2-yr!) | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 7, 9 | `SDG 7` pp. 22, 45 states EUI not yet reported because `"total floor area not yet available"` |
| **Targets & Net-Zero Year** | **Doc 2 (RISE CAP / SDG 13.2):** `20-25%` GHG reduction by `2030`; `30-40%` renewable electricity by `2030`; Net-Zero by `2060`. **Doc 1 (En3 Roadmap):** Scenario-1 `15%` Scope 1 cut (`600 kWp`); Scenario-2 `15%` total cut (`1,650 kWp`); Scenario-3 Net-Zero by `2031` (`11,000 kWp`). | `[REPORTED-IN-DOCUMENT]` | `UPES CAP` p. 1; `13.2` p. 1; `Energy Audit_0.pdf` p. 9; `SDG 7` p. 19 | Two conflicting Net-Zero dates (`2060` university CAP vs `2031` consultant roadmap scenario) |
| **On-Site Renewables (Context)** | `100 kW` rooftop solar installed (`~8%` of electricity), `300-400 kW` planned, `61,500 L` solar water heating | `[REPORTED-IN-DOCUMENT]` | `13.2 Cutting emissions` p. 1; `SDG 7` p. 19 | Large rooftop scarcity noted in both En3 p. 9 and `SDG 7` p. 19 |
| **Organizational Boundary & Consolidation** | `control approach (operational)` in En3; `NOT STATED IN DOCUMENT` in RISE CAP / SDG 7 / SDG 13 | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, p. 11 | `"control approach (operational)"` |
| **Campuses / Facilities Covered** | En3: `"UPES CAMPUS"` / `"UPES Academy, Dehradun"` (`Number of Assets = 1`, `1,337,146 sft`, `"Construction Year: 2006-2019"`), contaminated by template text `"Hotel space"` (p. 11), `"Dehradun- Bangalore"` (p. 13), `"World Trade Center, Pune"` (p. 13). RISE CAP / SDG 7: `"UPES"`, `"the campus"`, `"its campuses"` (p. 22). **Neither Bidholi nor Kandoli is named.** | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, pp. 6–7, 11, 13; `UPES CAP` pp. 1–5; `SDG 7` pp. 19, 22 | **Ambiguous / Undetermined** — see E2 verdict below |
| **Exclusions** | En3 p. 4 excludes other Scope 3 (`"actual air travels alone are included"`); common-area non-tenanted energy included (`"STP plant, motors, and pumps etc."`); Phase 2–3 CAP omitted from PDF export | `[REPORTED-IN-DOCUMENT]` | `Energy Audit_0.pdf`, p. 4; `UPES CAP` p. 3 | No explicit list of excluded campuses or buildings |

---

## E2. Boundary Verdict & Bidholi Allocation Plan

### Verdict: **(3) CANNOT BE DETERMINED** *(from uploaded documents alone)*

Neither campus (`Bidholi` nor `Kandoli`) is named anywhere in any of the 7 uploaded PDFs. While `Energy Audit_0.pdf` appears structured around a single physical campus/asset in Dehradun and `RISE CAP` / `SDG 7` appear institutional, conflicting statements prevent assigning either inventory exclusively to Bidholi without primary campus-level confirmation.

### Exact Evidence by Document & Page

1. **`Energy Audit_0.pdf` (supports a single Dehradun asset, but omits campus name and contains contradictions):**
   - **p. 6 (Asset table):** `"Asset Name: UPES CAMPUS"`, `"Location: UTTARKHAND"`, `"Property Type: College/University"`, `"Construction Year: 2006-2019"`, `"Gross Floor area (sft): 1337146"`.
   - **p. 7 (Excel summary):** `"Company: UPES Academy, Dehradun"`, `"Number of Assets: 1"`, `"Sq Ft of Assets: 1337146.21"`; notes `"actual consumption ... for this building"`.
   - **p. 11 (Scope/Facility):** `"UPES Campus @ Dehradun - comprises of operational Hotel space with a total built-up area of approx. 1337146 Sq. Ft."` *(boilerplate typo `"Hotel space"` reduces trust in asset metadata)*.
   - **p. 13 (QA Section 5):** `"In case of UPES Campus, Dehradun- Bangalore, the base year has been chosen as 2024"` and `"accounts for all facilities of World Trade Center, Pune"` *(severe copy-paste contamination from another Colliers/En3 client)*.
   - **pp. 16–17 (`Annexure-2`):** Lists three DG sets (`DG Set 1_750KVA`, `DG Set 2_500KVA`, `DG Set 3_250KVA`) — checking physical nameplate/asset register on Bidholi vs Kandoli will settle immediately whether `Energy Audit_0.pdf` is Bidholi-only!
2. **`UPES Climate Action Plan _ RISE Center.pdf`:**
   - **pp. 1–5:** Uses `"UPES"`, `"the university"`, `"UPES campus"` singular, and does **not** state organizational boundary, consolidation approach, or campus split (`Bidholi` vs `Kandoli` absent).
3. **`SDG 7_ Affordable and Clean Energy _ UPES.pdf`:**
   - **p. 22 & p. 45:** Uses plural `"how much energy its campuses use each year"` while citing `"51 lakh kWh"` (exact match to En3's `5,099,886 kWh`), AND states `"total floor area not yet available"` / `"Energy use per square metre will be reported once total floor area is confirmed"` — directly contradicting En3's claimed `1,337,146 sft`!

### Data Required to Verify & Allocate to Bidholi

| # | Required Verification Item | Purpose | Likely Owner |
|---|---|---|---|
| 1 | **UPCL electricity consumer IDs & bills (`Jun 2024–May 2025`)** reconciled against `5,099,886 kWh` | Proves whether `Energy Audit_0.pdf` covers Bidholi-only meters or Bidholi + Kandoli meters | UPES Estate / Engineering |
| 2 | **DG set inventory check (`750 / 500 / 250 kVA`)** and fuel/LPG/refrigerant log location | Instant physical verification of whether `Annexure-2` equals Bidholi campus plant | UPES Facility / Maintenance |
| 3 | **Missing `UPES GHG Emissions Report (2024-25)`** (RISE / Aspire Impact) | Needed to isolate `8,271 tCO2e` Scope 1–3 items and campus boundary | UPES RISE Center |
| 4 | **Campus split metrics (Bidholi vs Kandoli)**: built-up floor area (`m²` / `sft`), student+staff headcount, building count, and campus-wise metered `kWh` | Parameterises allocation factor $k_{\text{Bidholi}} \in [0, 1]$ if either report is institution-wide | Estate / Registrar / RISE Center |

### Proposed Allocation Keys & Sensitivity Range `[ASSUMED / DATA REQUIRED]`

- **Case A (If `Energy Audit_0.pdf` is verified Bidholi-only via UPCL meters & DG `750/500/250 kVA` sets):** Bidholi allocation key $k_{\text{En3}} = \mathbf{1.00}$ (`[DATA REQUIRED]` to confirm; **do NOT assume `1.00` until verified**).
- **Case B (If institution-wide across Bidholi + Kandoli, e.g., `8,271 tCO2e` RISE CAP or if En3 combines meters):** Use a multi-key bounding range $[0.50, 0.80]$ `[ASSUMED — pending campus split data]` with four candidate allocation keys (listed in descending physical fidelity):
  1. **Direct Metered Electricity Load (`kWh_Bidholi / kWh_Total`) — Primary Key (Scope 2 & DG/Refrigerant proxy):** Best reflects cooling, lab, hostel, and academic energy intensity.
  2. **Built-Up Gross Floor Area (`GFA_Bidholi / GFA_Total`):** Standard GHG Protocol physical allocation key when sub-metering is incomplete (also checks En3's `1,337,146 sft`).
  3. **Campus Headcount (`FTE_Students+Staff_Bidholi / FTE_Total`):** Best key for **Scope 3** (`commuting`, `air travel`, `LPG mess/canteen` proxy, `procurement`).
  4. **Building Count (`Buildings_Bidholi / Buildings_Total`):** Coarse fallback check only (unweighted for building size).
- **Recommended Sensitivity Envelope (prior to receiving campus shares):** Test **$k_{\text{Bidholi}} \in \{0.50\text{ (low)}, \; 0.65\text{ (central)}, \; 0.80\text{ (high)}, \; 1.00\text{ (if Bidholi-only confirmed)}\}$** `[ASSUMED]` for institution-wide baselines, keeping Scope 1/2/3 allocation keys unmerged once primary split ratios arrive.
