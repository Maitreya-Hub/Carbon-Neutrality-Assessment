# R6 (Revised): Carbon-Balance Model Inputs, CEA Grid-Factor Audit & Source-Specific Allocation

> **Mode Guardrail:** **SYNTHETIC ONLY — DO NOT LOAD INTO `REAL_VERIFIED` ENGINE MODE YET.** Stopped awaiting UPES campus-split data (`REQ-01`–`REQ-07`) and pilot-walk tree results.  
> **Provenance Tags:** `[REPORTED-IN-DOCUMENT]`, `[CALCULATED]`, `[ASSUMED]`, `[DATA REQUIRED]`, `[WEB-SECONDARY / UNVERIFIED]`.

---

## 1. Baseline Architecture: Case A (Primary) vs. Case B (`Apr 24–Mar 25` Slice Sensitivity)

| Baseline Structure | Scope 1 (`tCO2e`) | Scope 2 (`tCO2e`) | Scope 3 (`tCO2e`) | Institution Total (`Bidholi + Kandoli`) | Status & Period Alignment |
|---|---:|---:|---:|---:|---|
| **Case A — Primary Baseline** (`UPES-GHG-Report 2024-25.pdf`) | `333.50` (`4.0%`) | `4,570.30` (`55.3%`) | `3,367.20` (`40.7%`) | **`8,271.00`** `[REPORTED-IN-DOCUMENT]` | **Primary reported baseline** (`1 Apr 2024 – 31 Mar 2025`, `GHG Protocol`, `IPCC AR6`, `operational control`). Matches `RISE CAP` identically. |
| **Case B — Hybrid Sensitivity (`NOT a reported figure`)** | **`2,043.79`** *(Audit S1 w/ `Apr–Mar` DG)* | `4,570.30` *(GHG Rep S2)* | `3,367.20` *(GHG Rep S3)* | **`9,981.29`** `[CALCULATED]` | **Strictly `"hybrid sensitivity, not a reported figure"` — never cite as a finding.** Uses Audit `Apr 24–Mar 25` DG slice (`330.30`) + fallback Audit `Jun 24–May 25`/annual slices where `Apr–Mar` is unavailable (`10,022.05` if unadjusted Audit Scope 1 `2,084.55` is kept). |

### Case B Component Availability for `Apr 2024 – Mar 2025` & Audit Scope 1 Defects (`Energy Audit_0.pdf`, `pp. 6–17`)

| Scope 1 Component (Audit) | `Apr 2024 – Mar 2025` Slice Available? | Activity & `tCO2e` Used in Case B | Period / Methodological Limitation |
|---|---|---|---|
| **DG Diesel (`Annexure-1` rows 11–22, `p. 16`)** | **YES (monthly data)** | **`124,100 L`** → **`330.30 tCO2e`** (`× 0.00266155` `[CALCULATED]`; vs. `Jun 24–May 25` `139,415 L = 371.06 tCO2e`) | **Stored-diesel error (`p. 14`):** Audit states *"Diesel in liquid form which is currently stored in the generator yet to be burnt is also included"*, without giving tank stock litres — **`tCO2e` effect = `NOT QUANTIFIED IN DOCUMENT`** (`[DATA REQUIRED]` dip-stick volumes). |
| **LPG (`Annexure-1` rows 35–44, `p. 16`)** | **NO (`NOT AVAILABLE IN DOCUMENT`)** | Fallback to `Jun 24–May 25`: **`164,484 kg` → `490.96 tCO2e`** `[REPORTED-IN-DOCUMENT]` | Listed only as 10 undated batch totals tagged `Jun24-May25`; omits LPG from `Sec 01` text (`p. 4`). |
| **Refrigerants (`Annexure-1` rows 46–54, `p. 16`)** | **NO (`NOT AVAILABLE IN DOCUMENT`)** | Fallback to `Jun 24–May 25`: **`584.7 kg` refills → `1,202.74 tCO2e`** (`R-410A 563.3`, `R-134 10.8`, `R-32 7.3`, `R-22 3.2`, `R-404A 0.1`) | Annual batch only (`Jun24-May25`). Uses mixed `AR4`/`AR5` GWPs vs. `UPES-GHG-Report` **`IPCC AR6`**. *(Note: p. 10 prints `2.088` next to `R22 GWP=1810`, while p. 7 sum `1,202.74` matches exact `1.810` `[CALCULATED]`.)* |
| **Vehicles (`Annexure-1` rows 56–59, `p. 17`)** | **NO (`NOT AVAILABLE IN DOCUMENT`)** | Fallback to Audit `2024-2025`: **`19.79 tCO2e`** `[REPORTED-IN-DOCUMENT]` | Only calendar-year rows (`2024`, `2025`) printed; TTW fuel basis vs. GHG Report WTW+MAC (`23.50 tCO2e`). Audit also omits `Fire Suppression` (`2.70 tCO2e`). |
| **Audit Boundary / QA (`pp. 6–7, 11, 13`)** | Campus split unknown | Institutional electricity corroborated (`4,975.88 MWh`), but S1 campus coverage unverified | Claims `"Number of Assets = 1"`, `"for this building"`, `"Hotel space"`, `"Dehradun- Bangalore"`, `"World Trade Center, Pune"`. |

---

## 2. CEA Grid Emission Factor Audit (`0.919`, `0.823`, `0.727` & Newer `v21.0`)

### 2.1 Resolving the `"Table S-1"` Attribute (`0.823` vs `0.919`) & Primary Verification Status

Both **`0.823`** and **`0.919`** appear in secondary summaries of **CEA `CO2 Baseline Database for the Indian Power Sector — User Guide Version 19.0` (published Jan 2024, covering `FY 2022–23` grid data)** because summary tables in CEA User Guides place multiple emission-factor columns side-by-side (`Weighted Average Emission Rate`, `Simple Operating Margin`, `Build Margin`, and `Combined Margin`) within the same summary table (`Table S-1` / `Table 5` `[WEB-SECONDARY]`).  
**CRITICAL HONESTY FLAG:** Because primary CEA User Guide PDFs (`User_Guide_Version_19.0.pdf`, `Version_20.0.pdf`, `Version_21.0.pdf`) are **NOT present in the workspace (`d:\project2\`)**, exact CEA table numbers, column headers, and PDF page numbers are **`UNVERIFIED` in primary PDFs** `[WEB-SECONDARY / UNVERIFIED — DATA REQUIRED]`. Consequently, `UPES-GHG-Report`'s `0.919` (`919 kg CO2e/MWh`) is **not** labelled incorrect; instead, its exact basis (`CEA V19.0` Combined Margin vs. Weighted Average) is requested directly under `REQ-01` and evaluated via Scope 2 sensitivity below.

### 2.2 Comparison Across CEA Versions (Including Newer `Version 21.0` for `FY 2024–25`)

| Factor (`tCO2e/MWh`) | CEA Document, Version & Data Year | Metric Classification | Table / Column / Page Verification | Scope 2 on `4,975.9 MWh` (`tCO2e`) | Swing vs. `4,570.30` |
|---:|---|---|---|---:|---:|
| **`0.919`** *(implied `0.9185`)* | CEA `CO2 Baseline Database`, **`Version 19.0`** (`FY 2022–23` data, Jan 2024; GHG Report p. 32 cites `V19.0 (2023)`) | Reported as `"Emission Factor (adjusted for cross-country electricity transfers)"`; web summaries classify `0.919` as **Combined Margin (`CM`, 50:50 OM `0.971` + BM `0.867`)** `[WEB-SECONDARY]` | Value `919 kg/MWh` `[REPORTED-IN-DOCUMENT]` (p. 32); **exact CEA table, column & page = `UNVERIFIED` in primary PDF** `[DATA REQUIRED]` | **`4,572.85`** (`4,570.30` at `0.9185`) `[CALCULATED]` | **`+2.55`** (`+0.06%`) |
| **`0.823`** | CEA `CO2 Baseline Database`, **`Version 19.0`** (`FY 2022–23` data, Jan 2024; Audit p. 12 links `User_Guide_Version_19.0.pdf`) | Web summaries classify `0.823` as **Weighted Average** (excl. RES, adjusted for cross-border transfers) `[WEB-SECONDARY]` | Value `0.000823 tCO2e/kWh` `[REPORTED-IN-DOCUMENT]` (Audit p. 10); **exact CEA table, column & page = `UNVERIFIED` in primary PDF** `[DATA REQUIRED]` | **`4,095.17`** `[CALCULATED]` | **`−475.13`** (`−10.40%`) |
| **`0.727`** | CEA `CO2 Baseline Database`, **`Version 20.0`** (`FY 2023–24` data, Dec 2024) | Web summaries classify `0.727` as **Weighted Average (incl. RES)** (OM `0.962`, BM `0.552`, CM `0.757`) `[WEB-SECONDARY]` | **Primary `User_Guide_Version_20.0.pdf` not in workspace — Table (`Table S`), column & page = `UNVERIFIED`** `[WEB-SECONDARY / UNVERIFIED]` | **`3,617.48`** `[CALCULATED]` | **`−952.82`** (`−20.85%`) |
| **`0.710`** *(Newer!)* | CEA `CO2 Baseline Database`, **`Version 21.0`** (`FY 2024–25` data, Nov 2025) | Web summaries identify `0.710 tCO2/MWh` as **Weighted Average Emission Factor (incl. RES) for `FY 2024–25`** `[WEB-SECONDARY]` — **most chronologically matched factor for `FY 2024–25`** | **Primary `Version 21.0` PDF not in workspace — Table, column & page = `UNVERIFIED`** `[WEB-SECONDARY / UNVERIFIED]` | **`3,532.89`** `[CALCULATED]` | **`−1,037.41`** (`−22.70%`) |

---

## 3. Model Drivers: Per-Capita Intensities × Projected Headcount + Separate Capital Goods

Future operational emissions follow the two-part formulation:
$$E_{\text{proj}}(t) = \left[\sum_{i \neq \text{CapGoods}} I_{i,\text{cap}}(t_0) \times N(t) \times \phi_i(t)\right] + E_{\text{CapGoods}}(t)$$
where $N(t)$ is projected campus headcount (`15,472` in `FY 23–24`, `18,638` in `FY 24–25`), $I_{i,\text{cap}}(t_0)$ is source-specific base intensity (`tCO2e/capita`), $\phi_i(t)$ is technology & Grid EF$(t)$ abatement, and **$E_{\text{CapGoods}}(t)$ is modeled separately as a lumpy CapEx pulse** (not scaled with enrolment).

| Source | FY 24–25 `tCO2e` | FY 24–25 `/cap` | FY 23–24 `tCO2e` | FY 23–24 `/cap` | YoY `/cap` | Modeling Treatment |
|---|---:|---:|---:|---:|---:|---|
| `S1: LPG` | `298.5` | `0.0160` | `268.7` | `0.0174` | `−7.8%` | Per-capita driver × $N(t)$ × fuel-switching $\phi$ |
| `S1: Mobile Sources` | `23.5` | `0.0013` | `23.0` | `0.0015` | `−15.2%` | Per-capita / quasi-fixed fleet × EV transition |
| `S1: Refrig. & AC` | `8.8` | `0.0005` | `2.5` | `0.0002` | `+192.2%` | Per-capita / GFA proxy (`Case B` `1,202.74`) |
| `S1: Fire Suppression` | `2.7` | `0.0001` | `2.7` | `0.0002` | `−17.0%` | Quasi-fixed stock × `FK-5-1-12` phase-in |
| `S2: Purchased Electricity` | `4,570.3` | `0.2452` | `3,982.3` | `0.2574` | `−4.7%` | Per-capita load × $N(t)$ × efficiency/solar/PPA × `EF_grid(t)` |
| `S3: Food (Canteens)` | `604.6` | `0.0324` | `465.1` | `0.0301` | `+7.9%` | Per-capita × $N(t)$ × low-carbon dining $\phi$ |
| `S3: Business Travel` | `35.7` | `0.0019` | `39.7` | `0.0026` | `−25.4%` | Per-capita × $N(t)$ (`+91.74` Air high sensitivity) |
| `S3: Employee Commute` | `809.6` | `0.0434` | `688.2` | `0.0445` | `−2.3%` | Per-capita × $N(t)$ × EV/transit mode shift |
| `S3: Student Commute` | `1,020.2` | `0.0547` | `867.2` | `0.0560` | `−2.3%` | Per-capita × $N(t)$ × hostel/transit mode shift |
| `S3: Waste (Landfill)` | `33.8` | `0.0018` | `35.5` | `0.0023` | `−21.0%` | Per-capita × $N(t)$ × diversion/composting |
| **Subtotal Recurring (EX CapGoods)** | **`7,407.8`** | **`0.3975`** | **`6,374.9`** | **`0.4120`** | **`−3.5%`** | Operational intensity base (`39.75` vs `41.20 /100 cap`) |
| **`S3: Capital Goods` (Separate Item)** | **`863.2`** | **`0.0463`** | **`507.3`** | **`0.0328`** | **`+41.3%`** | **Lumpy CapEx (`+129%` spend YoY) — modeled separately** |
| **TOTAL (WITH CapGoods)** | **`8,271.0`** | **`0.4438`** | **`6,882.2`** | **`0.4448`** | **`−0.2%`** | Headline total (`44.38` vs `44.48 /100 cap`) |

---

## 4. Source-Specific Bidholi Allocation Keys (Replacing Single Share)

Single uniform sharing is retired. Until primary source records arrive, **`0.50 / 0.65 / 0.80` (`[ASSUMED — FALLBACK PLACEHOLDER ONLY]`)** is retained **strictly as an interim fallback label**:

| Emission Source | Primary Source-Specific Allocation Key | Exact Data Required (`[DATA REQUIRED]`) | Fallback Only (`[ASSUMED]`) |
|---|---|---|---|
| **S2: Purchased Electricity** | **Metered `kWh` by campus** (`kWh_Bidholi / kWh_Total`) | UPCL consumer IDs & `Apr 24–Mar 25` monthly bills (`4,975.9 MWh` grid + `15.8 MWh` solar) | `0.50 / 0.65 / 0.80` |
| **S1: Stationary LPG** | **LPG invoices by campus** (`kg_Bidholi / kg_Total`) | Canteen/mess/hostel LPG cylinder & bulk invoices per campus | `0.50 / 0.65 / 0.80` |
| **S3: Student & Employee Commute, Food, Business Travel** | **Headcount by campus** (`Cap_Bidholi / Cap_Total`) | Registrar/HR day-scholar, hosteller & staff FTE split matching `18,638` (`FY24–25`) | `0.50 / 0.65 / 0.80` |
| **S1: Refrig./Fire + S3: Waste & Building CapGoods (`Infra/Furn`)** | **Floor area (`GFA`) by campus** (`GFA_Bidholi / GFA_Total`) | Estate gross built-up `m²`/`sft` per campus (+ equipment nameplate & waste logs) | `0.50 / 0.65 / 0.80` |
| **S1: DG Diesel, Mobile Sources; S3: Non-building CapGoods (`IT/Sci/Prof`), Air Travel** | **Campus-specific logs (`DATA REQUIRED`)** | DG fuel/nameplate (`750/500/250 kVA`), fleet logs, IT/lab procurement & flight bookings by campus | `0.50 / 0.65 / 0.80` |

---

## 5. R6 Model-Input Table (`FY 2024–25` — Measurement & Factor Uncertainty Only)

> **Rule #1 Compliance:** Capital Goods (`863.20 tCO2e`) is **INCLUDED in Low, Central, and High** below so the Low–High span reflects **only measurement and emission-factor uncertainty**. Definitional exclusion of Capital Goods appears separately in Section 5.1. Engine remains locked in `SYNTHETIC` mode.

| Source | Scope | Inst. Low (`tCO2e`) | Inst. Central (`Case A`) | Inst. High (`tCO2e`) | Provenance Tag | Measurement / Factor Uncertainty Basis | Bidholi Allocation Key *(Fallback `0.50–0.80` `[ASSUMED]`)* |
|---|---|---:|---:|---:|---|---|---|
| **LPG** | S1 | `298.50` | **`298.50`** | `490.96` | `[REPORTED]` / `[REPORTED Audit]` | Central = GHG Report; High = Audit `164,484 kg` (`Jun–May`, `Apr–Mar` unavailable) | LPG invoices per campus (`DATA REQUIRED`) |
| **DG Diesel** | S1 | `0.00` | **`0.00`** | `330.30` | `[REPORTED]` / `[CALC Audit Apr–Mar]` | Central = omitted in Case A; High = Audit `124,100 L` **`Apr 24–Mar 25` slice** (stored-diesel error `NOT QUANTIFIED`) | Campus DG fuel logs (`DATA REQUIRED`) |
| **Mobile Sources** | S1 | `19.79` | **`23.50`** | `23.50` | `[REPORTED Audit]` / `[REPORTED]` | Low = Audit TTW fuel (`2024–25`, `Apr–Mar` N/A); Central/High = GHG Report WTW+MAC | Campus vehicle logs (`DATA REQUIRED`) |
| **Refrigeration & AC** | S1 | `8.80` | **`8.80`** | `1,202.74` | `[REPORTED]` / `[REPORTED Audit]` | Central = Case A `5%` `HFC-32` screening; High = Audit `584.7 kg` refills (`Jun–May`, `Apr–Mar` N/A, mixed `AR4/AR5`) | Floor area + HVAC charge/refill logs (`DATA REQUIRED`) |
| **Fire Suppression** | S1 | `0.00` | **`2.70`** | `2.70` | `[REPORTED]` | Low = omitted in Audit; Central/High = GHG Report `AR6` (`HCFC-123` / `FK-5-1-12`) | Floor area / safety logs (`DATA REQUIRED`) |
| **Purchased Electricity (`4,975.9 MWh`)** | S2 | `3,532.89` *(CEA v21.0 `0.710`)* | **`4,570.30`** *(implied `0.9185`)* | `4,572.85` *(stated `0.919`)* | `[CALC v21]` / `[REPORTED]` / `[CALC 0.919]` | Factor uncertainty (`UNVERIFIED` primary CEA PDFs): `0.710` (`v21.0 FY24–25`, `3,532.89`), `0.727` (`v20.0`, `3,617.48`), `0.823` (`v19.0`, `4,095.17`), `0.9185` (`4,570.30`), `0.919` (`4,572.85`) | **Metered `kWh` by campus** (`DATA REQUIRED`) |
| **Purchased Food** | S3 | `604.60` | **`604.60`** | `604.60` | `[REPORTED]` | `EAI (2023)` factors; meal-count uncertainty `[DATA REQUIRED]` | **Headcount by campus** (`DATA REQUIRED`) |
| **Capital Goods (Included)** | S3 | `863.20` | **`863.20`** | `863.20` | `[REPORTED]` | Held constant across L/C/H (spend uncertainty `[DATA REQUIRED]`; definitional exclusion tested separately in §5.1) | **Floor area** (Infra/Furn) + CapEx register (`DATA REQUIRED`) |
| **Business Travel** | S3 | `35.70` | **`35.70`** | `127.44` | `[REPORTED]` / `[CALC + Audit Air]` | Central = road WTW (`35.70`); High adds Audit `Air Travel` (`91.74`, excluded in Case A) | **Headcount / travel bookings** (`DATA REQUIRED`) |
| **Employee Commute** | S3 | `809.60` | **`809.60`** | `809.60` | `[REPORTED]` | `India V1.0` × `GLEC v3.01` + `e-Amrit EV`; survey error `[DATA REQUIRED]` | **Employee headcount by campus** (`DATA REQUIRED`) |
| **Student Commute** | S3 | `1,020.20` | **`1,020.20`** | `1,020.20` | `[REPORTED]` | Same; day-scholar vs. hosteller split `[DATA REQUIRED]` | **Student headcount by campus** (`DATA REQUIRED`) |
| **Waste (Landfill)** | S3 | `33.80` | **`33.80`** | `33.80` | `[REPORTED]` | `US EPA` landfill EFs; waste tonnage `[DATA REQUIRED]` | **Floor area / waste logs** (`DATA REQUIRED`) |
| **TOTAL `FY 2024–25` (Measurement & Factor Uncertainty)** | **1+2+3** | **`7,227.18`** *(`7,233.59` w/ Case A S1)* | **`8,271.00`** *(Case A reported)* | **`10,081.99`** *(`10,075.58` pure Audit S1)* | `[REPORTED]` (Cent) / `[CALCULATED]` (L/H) | Using `CEA v20.0 (0.727)` for Low gives `7,318.18` (Case A S1); Case B (`Apr–Mar` DG `2,043.79` @ reported S2, excl. Air) = **`9,981.29`** | Fallback range (`0.50–0.80` `[ASSUMED]`): Case A = `4,135.5`–`6,616.8`; Case B = `4,990.6`–`7,985.0` |

### 5.1 Separate Definitional Sensitivity: Excluding Capital Goods (`−863.20 tCO2e` in `FY 24–25`)

| Variant (`FY 2024–25`) | Total WITH Capital Goods (`tCO2e`) | Total EXCLUDING Capital Goods (`tCO2e`) | Change (`tCO2e`, `%`) |
|---|---:|---:|---:|
| **Low (Case A S1 min + `CEA v21.0 0.710` + Report S3)** | `7,227.18` | **`6,363.98`** (`6,370.39` w/ Case A S1 `333.5`) | `−863.20` (`−11.9%`) |
| **Case A `@ CEA v20.0 (0.727)`** | `7,318.18` | **`6,454.98`** | `−863.20` (`−11.8%`) |
| **Case A `@ CEA v19.0 Weighted Avg (0.823)`** | `7,795.87` | **`6,932.67`** | `−863.20` (`−11.1%`) |
| **Case A Primary Reported (`8,271.00`)** | **`8,271.00`** | **`7,407.80`** (`39.75 tCO2e/100 cap`) | `−863.20` (`−10.4%`) |
| **Case B Hybrid Sensitivity (`Apr–Mar` DG, reported S2)** | `9,981.29` | **`9,118.09`** | `−863.20` (`−8.6%`) |
| **High (Case B + Fire/WTW + `0.919` + Air)** | `10,081.99` | **`9,218.79`** | `−863.20` (`−8.6%`) |

---

## 6. Superseded Assumptions Register (Summary)
1. **`"~1,897 tCO2e unitemised remainder"` (`DG-02`):** Superseded by R4 reconciliation (`S1 −1,751.05 + S2 +373.09 + S3 +3,275.46 = +1,897.50`).
2. **`"6,374 tCO2e Audit as primary baseline"` & `R-01`:** Superseded (`Case A = 8,271.00`; Audit = supporting activity data in `Case B = 9,981.29`).
3. **`A-06`, `A-12`, `A-21` (`"44 acres"`, `0.64`, Verdict `3`):** Superseded by Verdict `(2)` (`Bidholi + Kandoli`, `42 acres` `[REPORTED-IN-DOCUMENT]`) & source-specific keys (`0.50/0.65/0.80` fallback only).
4. **`A-14` (`"0.727 applies directly to reported baseline"`):** Updated — `UPES-GHG-Report` uses `0.9185/0.919` (`CEA v19.0`), Audit uses `0.823` (`CEA v19.0`), `0.727` (`CEA v20.0`), and newer **`0.710` (`CEA v21.0`, `FY 24–25`)** exists (`UNVERIFIED` primary CEA PDFs).
5. **First R6 `"ex-CapEx as Low bound"` & `"0.919 misuse"` wording:** Revised — Low/Central/High reflects measurement/factor uncertainty only; ex-CapGoods is separated; `0.919` is not called incorrect while primary CEA PDFs remain `UNVERIFIED`.
