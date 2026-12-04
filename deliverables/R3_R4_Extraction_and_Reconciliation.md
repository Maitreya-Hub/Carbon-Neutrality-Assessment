# R3 & R4: `UPES-GHG-Report 2024-25.pdf` Extraction & Cross-Document Reconciliation

> **Scope of this deliverable:** Tasks **R3** and **R4** only (stopping before **R5–R6** for user approval).  
> **Role Assignment (Provisional pending post-R4 decision):** `UPES-GHG-Report 2024-25.pdf` (`8,271.0 tCO2e`, `FY 2024–25`, `Apr–Mar`) = **Primary Inventory Candidate**; `Energy Audit_0.pdf` (`6,373.50 tCO2e`, `Jun 2024–May 2025`) = **Supporting Activity Data**.  
> **Provenance Tags:** `[REPORTED-IN-DOCUMENT]`, `[CALCULATED]`, `[ASSUMED]`, `[DATA REQUIRED]`.

---

## 0. Current File Inventory in `d:\project2\emissiondata\`

*(Checked prior to R3/R4 execution; total `8` files.)*

| # | Filename (`d:\project2\emissiondata\`) | Pages (PDF) | Role / Status |
|---|---|---:|---|
| 1 | `UPES-GHG-Report 2024-25.pdf` | `36` (`01–30` + 6 unnumbered) | **Primary Inventory Candidate** (UPES & Aspire Impact, `FY 23–24` & `FY 24–25`) |
| 2 | **Impact Assessment Report (`[FILENAME]` placeholder)** | — | **MISSING `[DATA REQUIRED]`** — Not yet placed in `d:\project2\emissiondata\`; required before **R5** |
| 3 | `Energy Audit_0.pdf` | `18` | **Supporting Activity Data** (Colliers / En3 Services, `Jun 2023–May 2025`) |
| 4 | `UPES Climate Action Plan _ RISE Center.pdf` | `5` | RISE CAP `V1.0` (Phase 1 only; root `d:\project2\` duplicate remains mismatched) |
| 5 | `13.2 Cutting emissions on campus _ UPES SDG 13.pdf` | `3` | SDG 13 web summary |
| 6 | `Measuring emissions _ UPES SDG 13.pdf` | `2` | SDG 13 web summary |
| 7 | `SDG 13_ Climate Action _ UPES.pdf` | `21` | SDG 13 Report (`2025-26`) |
| 8 | `SDG 7_ Affordable and Clean Energy _ UPES.pdf` | `50` | SDG 7 Report (`AY 24-25`) |
| 9 | `climatePlan.pdf` | `11` | **WRONG / OUTDATED** (`2021–2023` promotional web compilation) |

---

## R3. Complete Quantitative Extraction (`UPES-GHG-Report 2024-25.pdf`)

### 3.1 Totals & Scope Summary (`FY 2024–25` and `FY 2023–24`)

*(Note governance limitation: the Assessment Partner co-authoring this report — **Aspire Impact** — and the assurance provider signing the `Independent GHG Verification Statement` on PDF p. 7 — **Aspire Impact Assurance Private Limited**, signatories `Ravi Kumar Antil` & `Sayan Debnath`, also thanked in development Acknowledgements p. 35 — are the **same firm and individuals**, limiting verifier independence.)*

| Metric | FY 2024–25 (`tCO2e`, `%`) | FY 2023–24 (`tCO2e`, `%`) | YoY Change | Tag & PDF Page (`Printed`) |
|---|---:|---:|---:|---|
| **Total GHG Emissions (Scopes 1+2+3)** | **`8,271.0`** (`100%`) | **`6,882.2`** (`100%`) | `+20.2%` | `[REPORTED-IN-DOCUMENT]` p. 10 (`05`), p. 11 (`06`) |
| **Total Scope 1 (Direct)** | **`333.5`** (`4%` table/bar; `4.0%` donut) | **`296.9`** (`4.3%`) | `+12.3%` | `[REPORTED-IN-DOCUMENT]` pp. 10–12 (`05–07`) *(Note p. 12 typo labels this header `"Total Scope 2 Emissions"`)* |
| **Total Scope 2 (Indirect — Location-Based)** | **`4,570.3`** (`55.3%`) | **`3,982.3`** (`57.9%`) | `+14.7%` table (`+14.8%` chart) | `[REPORTED-IN-DOCUMENT]` pp. 10–11, 14 (`05–06, 09`) |
| **Total Scope 3 (Other Indirect)** | **`3,367.2`** (`40.7%`) | **`2,603`** (`37.8%`) | `+29.4%` table (`+29.2%` text) | `[REPORTED-IN-DOCUMENT]` pp. 10–11, 15, 17 (`05–06, 10, 12`) *(FY 24–25 item sum = `3,367.1` `[CALCULATED]`, `0.1` rounding)* |

### 3.2 Source & Category Breakdown, Activity Data & Emission Factors (`PDF pp. 11–18, 32–34`)

| Scope & Category | FY 24–25 (`tCO2e`) | FY 23–24 (`tCO2e`) | Activity Data Reported (`[REPORTED-IN-DOCUMENT]` unless noted) | Emission Factor & Exact Source / Version |
|---|---:|---:|---|---|
| **S1.1 Stationary Combustion — LPG** | `298.5` (`89.5%` S1) | `268.7` (`90.5%` S1) | **LPG mass (`kg`): `NOT STATED IN DOCUMENT`** (YoY activity `+11%` p. 13; implied `[CALCULATED]`: `~100,168 kg` `24–25`, `~90,168 kg` `23–24`) | `2.98 kg CO2e/kg LPG` — `GHG Platform India (2019)` (p. 32 / `27`) |
| **S1.x Stationary Combustion — Diesel Generators (DG)** | **`0` / ABSENT** | **`0` / ABSENT** | **`NOT STATED IN DOCUMENT` — DG sets are completely omitted from Scope 1 & Methodology without stated reason** *(Glossary p. 30 mentions generators generically, never quantified)* | `NOT STATED IN DOCUMENT` |
| **S1.2 Mobile Sources (Company-Owned)** | `23.5` (`6.7` Car + `0.8` Freight + `16.1` Bus = `23.6` rounded, p. 12) | `23` (`6.1` + `0.8` + `16.1` = `23.0`) | **`km` / fuel: `NOT STATED IN DOCUMENT`** (`+0.3%` Car, `0%` Freight/Bus YoY `km`, p. 13) | `India Default GHG Values V1.0 (2015)` (`0.23` MUV petrol, `0.210` SUV diesel, `0.307` LDV freight, `0.111` small car, `0.015` bus `/pax-km`) × `GLEC v3.01 (2025)` WTW (`1.320` petrol, `1.301` diesel) + `IPCC (2006)` MAC `0.01 kg CO2e/km` (p. 32) |
| **S1.3 Refrigeration & AC Equipment** | `8.8` (`2.6%` S1) | `2.5` (`0.9%` S1) | **Refrigerant masses by gas (`kg`): `NOT STATED IN DOCUMENT`** (Methodology cites **`HFC-32` only** via screening `5%` annual + `1%` assembly default leakage × charge; YoY charge `+262%`, p. 13) | `IPCC AR6 (2023)` `HFC-32 GWP = 771`; `IPCC GPG (2000)` `5%` annual leakage / `1%` assembly (p. 32) |
| **S1.4 Fire Suppression Systems** | `2.7` (`0.8%` S1) | `2.7` (`0.9%` S1) | **Refill mass (`kg`): `NOT STATED IN DOCUMENT`** (`0%` YoY refill change, p. 13) | `IPCC AR6 (2023)` `HCFC-123 GWP = 90` *(written `"HFC-123"` on p. 28)*, `FK-5-1-12 GWP < 1` (p. 32) |
| **S2.1 Purchased Electricity (`Location-Based`)** | **`4,570.3`** (`55.3%`) | **`3,982.3`** (`57.9%`) | **FY 24–25:** Grid `4,975.9 MWh` + On-site solar `15.8 MWh` = `4,991.7 MWh` total. **FY 23–24:** Grid `4,335.7 MWh` + Solar `22.8 MWh` = `4,358.5 MWh` total (`25 kW` solar removed for renovation, p. 14) | **Stated EF:** `919 kg CO2e/MWh` (`0.919 tCO2e/MWh`) — `CEA CO2 Baseline Database V19.0 (2023), adjusted for cross-country electricity transfers` (p. 32). **Implied EF `[CALCULATED]`:** `0.9185 tCO2e/MWh` both years |
| **S3 Cat 1 Purchased Goods (On-Campus Food)** | `604.6` (`18%` S3: `12%` Veg, `6%` Non-veg) | `465.1` (`17.9%` S3: `11.9%` Veg, `6%` Non-veg) | **Person-days / meals: `NOT STATED IN DOCUMENT`** (`+30%` YoY `persons consumed`, p. 17) | `EAI (2023)`: Male Veg `0.72`, Female Veg `0.58`, Male Non-veg `1.08`, Female Non-veg `0.86 kg CO2e/day/person` (p. 34) |
| **S3 Cat 2 Capital Goods (cradle-to-gate)** | `863.2` (`25.6%` S3; Infra `7.8%`, Furn `5.5%`, Prof `5.0%`, IT `2.5%`, AV `2.0%`, Sci `1.7%`, Misc `1%`) | `507.3` (`19.5%` S3; Furn `14.6%`, Sci `1.6%`, IT `1.4%`, Misc `1%`, AV `0.5%`, Infra `0.2%`, Prof `0.2%`) | **INR spend: `NOT STATED IN DOCUMENT`** (`+129%` YoY `rupees spend`, p. 17) | `US EPA Supply Chain GHG Factors v1.3 (NAICS-6, 2024)` (`0.074–0.246 kg CO2e/2022 USD`), INR at `₹75.8071/USD` (`31 Mar 2022 NSE`) (p. 33) |
| **S3 Cat 6 Business Travel (Road only; air absent)** | `35.7` (`1%` S3; `0.9%` Petrol, `0.5%` Diesel p. 17) | `39.7` (`1.5%` S3; `1.1%` Petrol, `0.4%` Diesel) | **`km` travelled: `NOT STATED IN DOCUMENT`** (`-8%` YoY `km`, p. 17; **air travel `NOT STATED`**) | `India Default V1.0 (2015)` (`0.153`, `0.216`, `0.226 kg/km`) × `GLEC v3.01` WTW + `IPCC (2006)` MAC (p. 33) |
| **S3 Cat 7 Employee Commute** | `809.6` (`24%` S3) | `688.2` (`26.4%` S3) | **`km` / mode split: `NOT STATED` by Emp vs Stu** (`+18%` YoY `km` each; combined S3 shares: `Petrol 40.2%/44.2%`, `Diesel 13.4%/14.7%`, `EV 0.8%/0.8%`, p. 17) | `India Default V1.0 (2015)` (`0.153`, `0.131 kg/km`) × `GLEC v3.01` WTW + `Niti Aayog e-Amrit EV 0.85 kg CO2e/kWh` + `IPCC 2006` MAC (p. 33) |
| **S3 Cat 7 Student Commute** | `1,020.2` (`30.3%` S3) | `867.2` (`33.3%` S3) | *(See above)* | *(See above)* |
| **S3 Cat 5 Waste from Operations (Landfill)** | `33.8` (`1.1%` S3; Recyc `0.6%`, Org `0.2%`, Food `0.1%` p. 18) | `35.5` (`1.4%` S3; Recyc `0.9%`, Org `0.3%`, Food `0.2%`) | **Waste tonnage (`MT`): `NOT STATED IN DOCUMENT`** (`-5%` YoY `MT`, p. 17) | `US EPA GHG calculation tool` landfill: Mixed Organics `540`, Food Waste `680`, Mixed Recyclables `750 kg CO2e/MT` (p. 34) |
| *Memo: Events (`5` events)* | *`120.6` (`1.5%` total, incl. above)* | *`105.5` (`1.5%` total, incl. above)* | *Assumes `2%` of total energy (`91.4`/`79.6`), `10%` of waste (`3.4`/`3.6`), food scaled from Total Football (`20.3`/`16.2`), travel (`5.5`/`6.1`)* | *(Uses Scope 2 & 3 methods above; p. 19 / `14`)* |

### 3.3 Base Year, Targets, Intensities, Capita Denominators & Tree Claim

- **Base Year:** Exact phrase `"base year"` = **`NOT STATED IN DOCUMENT`**; report states `FY 2023–24` & `FY 2024–25` serve `"as a baseline for future sustainability planning"` (p. 4).
- **Reduction Targets (`PDF pp. 14, 28–29`):** Bottom-up strategy target = **`~2,000 tCO2e/year`** (`~1,600 tCO2e/yr` currently quantified across phases): Short-term (`2025–27`) `110 tCO2e/yr (~5.5%)`; Medium-term (`2027–30`) `965–1,290 tCO2e/yr (~49–66%)`; Long-term (`2030+`) `230–265 tCO2e/yr (~14–23%)`, including `250 kW` solar by end of `2026` (p. 14) and `100 kW -> 300–400 kW` rooftop solar (p. 29). *(Net-zero year `2060` and `20–25%` 2030 % target appear in `UPES CAP (RISE)` rather than this report.)*
- **Intensity Figures & Per-Capita Denominators (`PDF p. 10 / 05`, `pp. 20–22`):**
  - `FY 2024–25`: **`44.4 tCO2e / 100 capita`** (`8,271.0 / 186.38 = 44.38`) and **`196.9 tCO2e / acre`** (`8,271.0 / 42 = 196.93`); Scope-wise `/100 cap` & `/acre`: S1 `1.8` & `7.9`; S2 `24.5` & `108.8`; S3 `18.1` & `80.2` *(note p. 16 mislabels Scope 3/acre chart title as `"Scope 2 Intensity/acre"`).*
  - `FY 2023–24`: **`44.5 tCO2e / 100 capita`** (`6,882.2 / 154.72 = 44.48`) and **`163.9 tCO2e / acre`** (`6,882.2 / 42 = 163.86`); Scope-wise: S1 `1.9` & `7.1`; S2 `25.7` & `94.8`; S3 `16.8` & `62`.
  - **Denominators (`PDF p. 10`):** **`18,638` (`FY 24–25`)**, **`15,472` (`FY 23–24`)** (`employees+students`), and **`42 acres`** (`campus area`). **How `18,638` and `15,472` were computed (student vs employee FTE or Bidholi vs Kandoli split): `NOT STATED IN DOCUMENT`** *(p. 2 bio states `"16,000+ students and 1,500+ faculty and staff"` = `17,500+`)*.
- **Campus-level emissions split (`Bidholi` vs `Kandoli`):** **`NOT STATED IN DOCUMENT`**.
- **Campus Vegetation Claim (`PDF p. 27 / 22`, *Institutional Infrastructure and Climate-Ready Operations*):**
  - Exact text: **`"50% green cover in non-roof areas with 1150+ trees across two campuses."`**
  - Context: Single qualitative infrastructure bullet alongside wastewater systems (`300 KLD Kandoli & 350 KLD Bidholi`), solar water heating (`61,500 L / 100 kW`), and rainwater pits. **Inclusion of palms, bamboo, or saplings, DBH threshold, measurement year, and Bidholi-vs-Kandoli split are `NOT STATED IN DOCUMENT`. Status: `UNVERIFIED` for census planning and biomass modeling.**

---

## R4. Reconciliation Audit (`UPES-GHG-Report 2024-25` vs `Energy Audit_0.pdf` vs `RISE CAP`)

### 4.1 Test of Campus-Boundary Inference & Scope-by-Scope Comparison (`FY 2024–25`)

| Dimension | `UPES-GHG-Report 2024-25.pdf` (`Apr 24–Mar 25`) | `Energy Audit_0.pdf` (`Jun 24–May 25`) | `Difference (GHG − Audit)` | Evidence & Audit Diagnosis |
|---|---:|---:|---:|---|
| **Grid Electricity (`MWh`)** | **`4,975.9`** grid (+ `15.8` solar = `4,991.7` total) | **`5,099.886`** (`5,099,886 kWh`); **exact `Apr 24–Mar 25` slice = `4,975.880 MWh` (`4,975.9` rounded)** `[CALCULATED]` | `-123.99 MWh` (`Jun–May` vs `Apr–Mar`), **`+0.02 MWh` on matched `Apr 24–Mar 25` months** | **CORROBORATES TWO-CAMPUS INFERENCE FOR ELECTRICITY:** Monthly bills on `Energy Audit_0.pdf` p. 17 for `Apr 24–Mar 25` match `UPES-GHG-Report` p. 14 (`4,975.9 MWh`) to **`0.0004%`**, proving both reports drew on the **exact same utility meter set** (`Bidholi + Kandoli` per Aspire's Reasonable Verification, p. 7; `[DATA REQUIRED]` UPCL meter IDs to rule out incomplete metering). |
| **Grid Emission Factor (`tCO2e/MWh`)** | **Stated:** `0.919` (`CEA v19.0` cross-border adj., p. 32). **Implied `[CALCULATED]`:** **`0.9185`** (`4,570.3 / 4,975.9`; `FY 23–24`: `3,982.3 / 4,335.7 = 0.9185`) | **Stated:** **`0.823`** (`CEA V19-2024`, pp. 10, 12–13). **Implied:** `4,197.21 / 5,099.886 = 0.8230` | **`+0.0955` (`+11.6%`)** | Both use **CEA v19.0**, but `UPES-GHG-Report` uses cross-border adjusted `0.9185/0.919` while Audit uses `0.823` (and our Phase 6/T3 engine uses newer `CEA v20.0 = 0.727`). |
| **Scope 2 Total (`tCO2e`)** | **`4,570.30`** | **`4,197.21`** | **`+373.09`** | Decomposes cleanly `[CALCULATED]`: **`+475.13 tCO2e`** (EF `0.9185` vs `0.823` on `4,975.9 MWh`) **`-102.04 tCO2e`** (`123.99 MWh` window shift × `0.823`). |
| **Scope 1: LPG** | **`298.50`** (`~100,168 kg` implied at `2.98`, p. 32) | **`490.96`** (`164,484 kg` actual, pp. 7, 16) | **`-192.46`** (`-64,316 kg` implied) | Audit `Annexure-1` shows 10 bulk LPG entries (`164.5 t`); GHG Report covers only `~61%` of Audit's LPG mass (`[DATA REQUIRED]` — unclear if missing campus or vendor kitchens). |
| **Scope 1: Refrigerants** | **`8.80`** (`5%` default leakage on **`HFC-32` only**, `GWP 771` AR6, p. 32) | **`1,202.74`** (`584.7 kg` actual refills: `R-410A 563.3`, `R-134a 10.8`, `R-32 7.3`, `R-22 3.2`, `R-404A 0.1`, p. 16) | **`-1,193.94`** | `UPES-GHG-Report` uses a screening default on `HFC-32` charge alone and misses `563.3 kg` `R-410A` (`~1,176 tCO2e`) + `R-22`/`R-134a` refill records documented in Audit p. 16. |
| **Scope 1: DG Diesel** | **`0.00` (ABSENT)** | **`371.06`** (`139,415 L` summed `Jun 24–May 25`; `124,100 L` = `330.30 tCO2e` in `Apr 24–Mar 25`, pp. 7, 16) | **`-371.06`** | Omitted from `UPES-GHG-Report` without explanation despite `3` DG sets (`750/500/250 KVA`, Audit p. 17; note Audit p. 14 includes unburnt tank stock). |
| **Scope 1: Vehicles** | **`23.50`** (`distance × WTW + MAC`, p. 12, 32) | **`19.79`** (`fuel volume` L, pp. 7, 17) | **`+3.71`** | Consistent within WTW uplift (`1.301–1.320` vs TTW) + `MAC` allowance. |
| **Scope 1: Fire Suppression** | **`2.70`** (`HCFC-123` / `FK-5-1-12`, p. 11, 32) | **`0.00` (ABSENT)** | **`+2.70`** | Tracked only in `UPES-GHG-Report`. |
| **Scope 1 Total (`tCO2e`)** | **`333.50`** (`4.0%`) | **`2,084.55`** (`2,085` rounded, `32.7%`) | **`-1,751.05`** | Sum of exact item gaps: `-1,193.94 - 371.06 - 192.46 + 3.71 + 2.70` = **`-1,751.05 tCO2e`** `[CALCULATED]`. |
| **Scope 3 Total (`tCO2e`)** | **`3,367.20`** (`40.7%`: Stu Comm `1,020.2`, Cap Goods `863.2`, Emp Comm `809.6`, Food `604.6`, Travel `35.7`, Waste `33.8`) | **`91.74`** (`92` rounded, `1.4%`: **Air Travel alone**) | **`+3,275.46`** | Different category boundaries: Audit covers **air travel only** (omitted from GHG Report); GHG Report covers **5 upstream categories** (excluding air travel & Cat 13 vendors). |
| **TOTAL (`tCO2e`)** | **`8,271.00`** | **`6,373.50`** | **`+1,897.50`** | Exact identity `[CALCULATED]`: `-1,751.05 (S1) + 373.09 (S2) + 3,275.46 (S3)` = **`+1,897.50 tCO2e`**. |

### 4.2 Reconciliation with `UPES Climate Action Plan _ RISE Center.pdf` (`8,271 tCO2e` & `4.0 / 55.3 / 40.7%`)

- **Do the percentages match absolute `tCO2e`?** **YES — exact identity (`[CALCULATED]` from `UPES-GHG-Report 2024-25.pdf` p. 10–11):**
  - Total: `8,271.0 tCO2e` = `8,271 tCO2e` in `RISE CAP` pp. 1–2.
  - Scope 1: `333.5 / 8,271.0 = 4.032%` → **`4.0%`** (`RISE CAP` p. 2 & GHG Report p. 10 donut).
  - Scope 2: `4,570.3 / 8,271.0 = 55.257%` → **`55.3%`** (`RISE CAP` p. 2 & GHG Report pp. 10–11).
  - Scope 3: `3,367.2 / 8,271.0 = 40.711%` → **`40.7%`** (`RISE CAP` p. 2 & GHG Report pp. 10–11).
- Furthermore, Phase 1 abatement initiatives (`S1-A 96`, `S1-B 8.52`, `S1-C 2.8`, `S1-D 2.68`, `S2-A 180–275 tCO2e/yr`) in `RISE CAP` p. 3 match `UPES-GHG-Report` pp. 28–29 (`23–24`) verbatim.

### 4.3 Decision After R4 (Provisional Synthesis Structure for User Sign-Off)

- **Confirming Item 1:** Neither published report is self-sufficient alone:
  - **`UPES-GHG-Report 2024-25.pdf` (`8,271.0 tCO2e`)** is confirmed as the **primary structural inventory** (it supplies Scope 2, WTW Vehicles, Fire Suppression, and all `3,367.2 tCO2e` of upstream Scope 3 categories, and matches `RISE CAP` identically),
  - **`Energy Audit_0.pdf`** is essential as **supporting primary Scope 1 & Air Travel activity data** because `UPES-GHG-Report` omitted `DG Diesel (371.06 tCO2e / 139,415 L)`, replaced `584.7 kg` actual refrigerant refills (`1,202.74 tCO2e`) with `5%` `HFC-32` screening (`8.80 tCO2e`), captured `192.46 tCO2e` less LPG (`298.5` vs `490.96`), and omitted `Air Travel (91.74 tCO2e)`.
  - **`UPES-GHG-Report 2024-25.pdf`** (`8,271.0 tCO2e`, `FY 2024–25`, `Apr–Mar`) = **Primary Inventory Candidate**; `Energy Audit_0.pdf` (`6,373.50 tCO2e`, `Jun 2024–May 2025`) = **Supporting Activity Data**; `UPES Climate Action Plan _ RISE Center.pdf` (`8,271 tCO2e`, `4.0/55.3/40.7%`) = **Target & Governance Companion** (`R5` skipped because Impact Assessment Report is not available yet).
  - Notice that combining `UPES-GHG-Report` (`S2 4,570.30 + Vehicles 23.50 + Fire 2.70 + S3 3,367.20`) with `Energy Audit_0.pdf` primary logs (`DG 371.06 + LPG 490.96 + Refrig 1,202.74 + Air Travel 91.74`) yields a **hybrid institution-wide magnitude of `~10,120.2 tCO2e`** `[CALCULATED]` (or **`~10,079.4 tCO2e`** if DG is restricted to `Apr 24–Mar 25` `330.30 tCO2e`) prior to Bidholi allocation `k_Bidholi` and harmonizing Grid EF (`0.919` vs `0.823` vs `0.727`) and Refrigerant GWP (`AR6` vs mixed `AR4/AR5`).

---

## Addendum: Every URL & Link Text in UPES SDG 7 and SDG 13 PDFs Pointing to GHG Reports or Impact Assessment Reports

*(Verified across both visible text and raw PDF `/URI` link annotations across all pages of all 4 SDG 7 / SDG 13 PDFs in `d:\project2\emissiondata\`.)*

- **Direct URL to `UPES-GHG-Report 2024-25.pdf` (`UPES Greenhouse Gas (GHG) Emissions Report 2024-25`):** **NONE (`0` links)** in any SDG 7 or SDG 13 PDF.
- **Direct URL to any standalone Impact Assessment Report PDF:** **NONE (`0` links)** in any SDG 7 or SDG 13 PDF.
- **Every relevant URL & link text found (with exact PDF page numbers):**

| Source PDF | PDF Page | Exact Link Text | Target URL (`[REPORTED-IN-DOCUMENT]`) | What It Actually Points To |
|---|---:|---|---|---|
| `SDG 7_ Affordable and Clean Energy _ UPES.pdf` | p. 15 & p. 47 (`#15`) | `UPES earns Gold sustainability impact certification (GUS news)` | `https://www.globaluniversitysystems.com/news/institutions/upes-becomes-first-indian-university-to-earn-gold-sustainability-impact-certification` | **GUS news article (`20 April 2026`)** whose embedded screenshot on p. 15 explicitly mentions *"UPES also released its Impact Assessment Report 2024-25 and GHG Emissions Report"*. |
| `SDG 7_ Affordable and Clean Energy _ UPES.pdf` | p. 19 | `Energy audit and GHG inventory (PDF)` | `https://upeswebsitecdn-prod-hphqfhc0b8h2ffhf.a02.azurefd.net/drupal-data/2026-09/Energy%20Audit_0.pdf` | Colliers / En3 Services `Energy Audit_0.pdf` (**not** `UPES-GHG-Report 2024-25.pdf`). |
| `SDG 7_ Affordable and Clean Energy _ UPES.pdf` | p. 22 | `Energy audit and greenhouse gas inventory (PDF)` | `https://upeswebsitecdn-prod-hphqfhc0b8h2ffhf.a02.azurefd.net/drupal-data/2026-09/Energy%20Audit_0.pdf` | Colliers / En3 Services `Energy Audit_0.pdf`. |
| `SDG 7_ Affordable and Clean Energy _ UPES.pdf` | p. 47 (`#17`) | `Energy audit and GHG inventory (PDF)` *(plus printed URL text)* | `https://upeswebsitecdn-prod-hphqfhc0b8h2ffhf.a02.azurefd.net/drupal-data/2026-09/Energy%20Audit_0.pdf` | Colliers / En3 Services `Energy Audit_0.pdf`. |
| `SDG 13_ Climate Action _ UPES.pdf` | p. 6 | `Measuring emissions.` | `https://www.upes.ac.in/sustainable-development/initiatives/upes-sdg13-measuring-emissions` | Web initiative page summarizing `Energy Audit_0.pdf`. |
| `SDG 13_ Climate Action _ UPES.pdf` | p. 7 & p. 20 | `Energy audit and GHG inventory (PDF)` (p. 7) / `Energy audit and GHG inventory` (p. 20) | `https://upeswebsitecdn-prod-hphqfhc0b8h2ffhf.a02.azurefd.net/drupal-data/2026-09/Energy%20Audit_0.pdf` | Colliers / En3 Services `Energy Audit_0.pdf`. |
| `13.2 Cutting emissions on campus _ UPES SDG 13.pdf` | p. 1 | `Measuring emissions.` | `https://www.upes.ac.in/sustainable-development/initiatives/upes-sdg13-measuring-emissions` | Web initiative page summarizing `Energy Audit_0.pdf`. |
| `13.2 Cutting emissions on campus _ UPES SDG 13.pdf` | p. 2 | `Energy audit and GHG inventory (PDF)` | `https://upeswebsitecdn-prod-hphqfhc0b8h2ffhf.a02.azurefd.net/drupal-data/2026-09/Energy%20Audit_0.pdf` | Colliers / En3 Services `Energy Audit_0.pdf`. |
| `Measuring emissions _ UPES SDG 13.pdf` | p. 1 | `Energy audit and GHG inventory (PDF)` | `https://upeswebsitecdn-prod-hphqfhc0b8h2ffhf.a02.azurefd.net/drupal-data/2026-09/Energy%20Audit_0.pdf` | Colliers / En3 Services `Energy Audit_0.pdf`. |
| `SDG 7` / `SDG 13` / `13.2` / `Measuring emissions` | `SDG 7` pp. 17, 18, 31, 47 (`#16`); `SDG 13` pp. 7, 18; `13.2` p. 2; `Meas.` p. 1 | `Climate Action Plan, RISE Centre (PDF)` / `Climate Action Plan` | `https://upeswebsitecdn-prod-hphqfhc0b8h2ffhf.a02.azurefd.net/drupal-data/2025-10/Climate%20Action%20Plan-RISE%20Center.pdf` | **RISE CAP PDF** (cites `8,271 tCO2e` & `UPES GHG Emissions Report` qualitatively, no direct GHG PDF link). |
| `SDG 7` / `SDG 13` / `13.2` / `Measuring emissions` | `SDG 7` pp. 14, 18, 47 (`#13`); `SDG 13` pp. 6, 19; `13.2` p. 2; `Meas.` p. 1 | `RISE Centre at UPES` | `https://www.upes.ac.in/rise` | Institutional RISE Centre hub (hosted with Aspire Impact). |
| `SDG 7_ Affordable and Clean Energy _ UPES.pdf` | p. 2 | `4. Managing and reducing carbon` / `6. Energy reviews and audits` | `https://www.upes.ac.in/sustainable-development/upes-sdg7-carbon` / `.../upes-sdg7-review` | Internal SDG 7 section links covering carbon plan & audits. |
| `SDG 13_ Climate Action _ UPES.pdf` | p. 5 & p. 18 | `UPES Climate Plan (PDF)` / `UPES Climate Plan` | `https://www.upes.ac.in/assets/pdf/climatePlan.pdf` | Legacy `2021–2023` qualitative web compilation (`climatePlan.pdf`; not a GHG or impact assessment report). |
