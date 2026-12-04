# Mitigation Advisor Report — UPES_CaseA_FY2024_25_Institution_Wide
**Stamp:** Dataset `UPES_CaseA_FY2024_25_Institution_Wide` (`FY2024-25`) | Target Year: `2045` | Generated `2026-12-04` | Status: **`PROVISIONAL INSTITUTION-WIDE PUBLISHED INVENTORY (NOT BIDHOLI-ONLY REAL DATA)`**

> [!IMPORTANT]
> **Potential Pathways Only — NOT Institutional Commitments:** Rule-based sequential engineering analysis. All unverified/assumed parameters are explicitly tagged. `REAL_VERIFIED` engine mode remains locked.

## 1. Plain-Language Executive Summary
For dataset 'UPES_CaseA_FY2024_25_Institution_Wide' (FY2024-25, UPES Institution-Wide (Bidholi + Kandoli, Provisional Basis)), rebuilt baseline emissions equal 8,271.00 tCO2e/yr (spanning 7,233.59 to 8,273.55 tCO2e/yr across the five candidate grid emission factors). Applying all quantified Class A emission-reduction measures sequentially without double-counting avoids 5,658.70 tCO2e/yr (68.4% of baseline; low-to-high sensitivity range 3,730.21 to 6,254.81 tCO2e/yr), leaving a residual emissions gap of 2,612.30 tCO2e/yr. The largest single reduction comes from A-02 (Green Tariff / Open-Access Renewable PPA), cutting 2,467.96 tCO2e/yr centrally, followed by A-07b (Electric Commuter Shuttle, Carpool & Active-Mode Shift) at 914.90 tCO2e/yr. All five Class B monitoring measures contribute strictly 0.00 tCO2e/yr credit, while quantified Class C on-campus native tree planting on 0.626 ha provides 3.45 tCO2/yr of genuine sequestration flux (range 2.30 to 4.59 tCO2/yr), leaving 2,608.85 tCO2e/yr requiring external mitigation or removals to reach net neutrality. Across 1,000 Monte Carlo draws spanning parameter and grid-factor uncertainty, total Class A reduction spans P10 = 4,251.86 to P90 = 5,504.77 tCO2e/yr (median P50 = 4,838.45) and the remaining net gap spans P10 = 2,572.79 to P90 = 3,260.02 tCO2e/yr (median P50 = 2,884.43); 5 measures (A-11, A-12, C-02, C-03, C-04) were excluded from totals as unquantified pending primary activity/factor data. All figures represent technical modeling potential only, not official institutional commitments.

![Waterfall Chart](file:///D:/project2/deliverables/advisor/outputs/UPES_CaseA_FY2024_25_Institution_Wide_Waterfall_2026-12-04.svg)

## 2. Source-Line Mitigation Summary (`Class A` Sequential Only, `tCO2e/yr`)
*(Total Rebuilt Baseline = `8,271.00 tCO2e/yr`; Stated = `8,271.00 tCO2e/yr`; Diff = `0.000%`; `Ranking Basis: tCO2e avoided ONLY — zero sourced capex costs exist in catalogue`.)*

| Source Line | Scope | Baseline (`tCO2e/yr`) | Best Measure | Avoided Low | Avoided Central | Avoided High | Residual (Central) |
| :--- | :---: | ---: | :--- | ---: | ---: | ---: | ---: |
| `electricity` | S2 | 4,570.30 | `A-02` | 3,171.79 | **4,296.08** | 4,450.33 | 274.22 |
| `lpg` | S1 | 298.50 | `A-05` | 70.15 | **179.10** | 235.81 | 119.40 |
| `diesel` | S1 | 0.00 | `A-06` | 0.00 | **0.00** | 0.00 | 0.00 |
| `refrigerants` | S1 | 8.80 | `A-04a` | 3.87 | **5.94** | 7.30 | 2.86 |
| `vehicles` | S1 | 23.50 | `A-07a` | 7.05 | **16.45** | 21.15 | 7.05 |
| `fire_suppression` | S1 | 2.70 | `NONE (unquantified)` | 0.00 | **0.00** | 0.00 | 2.70 |
| `commuting` | S3 | 1,829.80 | `A-07b` | 365.96 | **914.90** | 1,189.37 | 914.90 |
| `food` | S3 | 604.60 | `A-09` | 90.69 | **211.61** | 302.30 | 392.99 |
| `waste` | S3 | 33.90 | `A-08b` | 13.56 | **20.34** | 27.12 | 13.56 |
| `business_travel` | S3 | 35.70 | `A-10` | 7.14 | **14.28** | 21.42 | 21.42 |
| `capital_goods` | S3 | 863.20 | `NONE (unquantified)` | 0.00 | **0.00** | 0.00 | 863.20 |
| **TOTAL (`Class A`)** | **1+2+3** | **8,271.00** | *Sequential Waterfall* | **3,730.21** | **5,658.70** | **6,254.81** | **2,612.30** |

## 3. Implementation Packages by Lead Time (`Cumulative Sequential Rollout`)
| Package | Lead Time | Measures Included | Package Cut (Low / Central / High `tCO2e/yr`) | Cumulative Cut (Central) | Residual After Package (`tCO2e/yr`) |
| :--- | :---: | :--- | :---: | ---: | ---: |
| **Quick_Win** | < 1 year | `A-03, A-09, A-08b, A-10, A-04a` | 570.18 / **1,163.37** / 1,497.82 | 1,163.37 | 7,107.63 |
| **Medium** | 1-5 years | `A-02, A-07b, A-01, A-05, A-08a, A-07a, A-04b, A-06` | 3,160.03 / **4,495.33** / 4,756.99 | 5,658.70 | 2,612.30 |
| **Long_Term** | > 5 years | `None quantified` | 0.00 / **0.00** / 0.00 | 5,658.70 | 2,612.30 |

## 4. Segregated Classes: Monitoring (`Class B`), On-Campus Sequestration (`Class C`) & Neutrality Gap
- **Post-Class-A Residual Gap (`tCO2e/yr`):** Central **`2,612.30`** *(optimistic high-cut `2,016.19` to conservative low-cut `4,540.79`)*.
- **Class B Monitoring Measures (`0` Direct Credit Enforced):** All `5` Class B MRV measures (`B-04, B-01, B-02, B-03, B-05`) return strictly **`0.00 tCO2e/yr`** abatement and **`0.00 tCO2/yr`** sequestration.
- **Class C Genuine On-Campus Planting (`0.626 ha`, annual flux ONLY — never mixed with standing stock):** `C-01` yields **`3.45 tCO2/yr`** *(range `2.30–4.59 tCO2/yr` via Kaul et al., 2010)*.
- **Remaining External Removal Need (`tCO2e/yr` to reach net zero):** Central **`2,608.85 tCO2e/yr`** *(range `2,011.60–4,538.49 tCO2e/yr`)*.

## 5. Multi-Grid-EF Sensitivity & 1,000-Trial Monte Carlo Uncertainty (`NOT SILENTLY PICKED`)

| Grid EF Candidate (`UNVERIFIED`) | Baseline (`tCO2e/yr`) | Class A Avoided Central | Post-Class-A Residual | Class C Planting (`tCO2/yr`) | External Removal Needed |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `0.710` (`0.7100`) | 7,233.59 | 4,683.54 | 2,550.05 | 3.45 | 2,546.61 |
| `0.727` (`0.7270`) | 7,318.18 | 4,763.05 | 2,555.13 | 3.45 | 2,551.68 |
| `0.823` (`0.8230`) | 7,795.87 | 5,212.08 | 2,583.79 | 3.45 | 2,580.34 |
| `0.9185_implied` (`0.9185`) | 8,271.00 | 5,658.70 | 2,612.30 | 3.45 | 2,608.85 |
| `0.919` (`0.9190`) | 8,273.55 | 5,661.10 | 2,612.45 | 3.45 | 2,609.01 |

- **Monte Carlo at Selected/Input EF (`N = 1000`, seed `20261204`):** Total Reduction `P10 / P50 / P90` = **`4,927.35` / `5,324.58` / `5,652.69 tCO2e/yr`**; Net External Gap `P10 / P50 / P90` = **`2,615.08` / `2,943.03` / `3,339.93 tCO2e/yr`**.
- **Monte Carlo Across ALL Five Grid EFs (`N = 1000` joint draws):** Total Reduction `P10 / P50 / P90` = **`4,251.86` / `4,838.45` / `5,504.77 tCO2e/yr`**; Net External Gap `P10 / P50 / P90` = **`2,572.79` / `2,884.43` / `3,260.02 tCO2e/yr`**.

## 6. Ordered Action Plan (`HOW`, Interactions, Sources & Data Needed)
| Rank | ID & Measure | Class | Line Hit | Central Cut (`tCO2e/yr`) | Lead Time | HOW (Execution Step) | Assumptions / Source | Data Needed to Firm It Up |
| :---: | :--- | :---: | :--- | ---: | :---: | :--- | :--- | :--- |
| **1** | `A-02` Green Tariff / Open-Access Renewable PPA | A | `electricity` | **2,467.96** | 2.0 yr | Execute open-access solar/wind PPA or UPCL green-tariff procurement for remaining grid electricity demand after behind-the-meter PV. | `60-90-95%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A02) [POLICY-DEPENDENT]) | UPCL contract demand MW, UERC open-access banking rules & Bidholi vs Kandoli meter IDs (REQ-01c, REQ-02a) |
| **2** | `A-07b` Electric Commuter Shuttle, Carpool & Active-Mode Shift | A | `commuting` | **914.90** | 3.0 yr | Launch Dehradun-city electric shuttle routes, staggered bus passes, EV two-wheeler incentives, and safe campus pedestrian/cycle paths. | `20-50-65%` (Params_Scenarios.csv (Scope3_Abatement_Max=0.50) & T3 A-07 [ASSUMPTION]) | Annual employee & student commute mode/km survey separated by Bidholi vs Kandoli (REQ-02b, REQ-06) |
| **3** | `A-03` HVAC Chiller Opt, VFDs, BLDC Fans, LEDs & BMS | A | `electricity` | **914.06** | 0.75 yr | Replace legacy fluorescent lights with LEDs, retrofit AHU/pump motors with VFDs, upgrade ceiling fans to BLDC, optimize chiller setpoints via BMS. | `10-20-25%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A03) [ASSUMPTION]) | Building connected-load audit, chilled-water delta-T logs & operating hours (REQ-02) |
| **4** | `A-01` Rooftop & Carport Solar PV Expansion | A | `electricity` | **914.06** | 1.5 yr | Install grid-tied rooftop and parking-carport solar PV arrays behind existing campus utility meters. | `15-25-30%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A01) [ASSUMPTION]) | Structural roof load survey, usable unshaded roof m2 (REQ-05) & UPCL net-metering limit |
| **5** | `A-09` Low-Carbon Plant-Forward Canteen Menu & Zero-Waste Procurement | A | `food` | **211.61** | 0.75 yr | Increase plant-forward default meal options, optimize portion planning, and source local seasonal produce. | `15-35-50%` (UPES-GHG-Report 2024-25.pdf p.34 & Params_Scenarios (Scope3_Abatement_Max) [ASSUMPTION]) | Mess/canteen daily meal counts by veg vs non-veg & Bidholi share (REQ-02b) |
| **6** | `A-05` Hostel Solar Thermal Water Heating & PPA-Backed Induction | A | `lpg` | **149.25** | 2.0 yr | Expand evacuated-tube solar water heaters on hostel roofs and transition suitable canteen batch boilers to solar/PPA induction. | `15-50-70%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A05) [ASSUMPTION]) | Hostel water-heating vs mess cooking LPG invoice split (kg/yr) per campus (REQ-03a) |
| **7** | `A-08a` Canteen Anaerobic Biogas Replacement of Kitchen LPG | A | `lpg` | **29.85** | 2.0 yr | Route segregated campus canteen organic food waste into biodigesters piping scrubbed biomethane to kitchen burners. | `10-20-30%` (T3_Intervention_Catalogue.md §2 (A-08) [ASSUMPTION]) | Daily hostel/canteen food waste kg/day & burner retrofitting audit (REQ-02b, REQ-03a) |
| **8** | `A-08b` Organic Waste Composting, Recycling & Landfill Methane Avoidance | A | `waste` | **20.34** | 0.75 yr | Enforce 3-bin source segregation, expand on-campus composting pits for food/garden waste, and divert dry recyclables. | `40-60-80%` (UPES-GHG-Report 2024-25.pdf p.34 & T3 A-08 [ASSUMPTION]) | Monthly waste tonnage (MT) by stream (food, organics, recyclables) per campus (REQ-02b) |
| **9** | `A-07a` Campus-Owned Vehicle Fleet Electrification | A | `vehicles` | **16.45** | 2.0 yr | Replace aging petrol/diesel campus fleet vans and buses with electric vehicles coupled to on-campus solar chargers. | `30-70-90%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A07) [ASSUMPTION]) | Fleet km/fuel logs (petrol/diesel L/yr) by campus & vehicle duty cycle (REQ-03c) |
| **10** | `A-10` Virtual Conferencing & Rail-First Business Travel Policy | A | `business_travel` | **14.28** | 0.5 yr | Mandate virtual attendance for routine academic/admin meetings and prioritize rail/EVs for regional travel. | `20-40-60%` (T2_Emissions_Hotspot_Analysis.md Tier 3 [ASSUMPTION]) | Annual faculty/admin road & air travel logs (km & ticket class) per campus (REQ-02b, Energy Audit) |
| **11** | `A-04a` HVAC Refrigerant Leak Detection & Preventative Repair | A | `refrigerants` | **3.08** | 0.5 yr | Conduct ultrasonic/electronic leak checks across VRF, split AC & chiller pipework; tighten flare joints and log every kg recharged. | `20-35-50%` (T3_Intervention_Catalogue.md §2 (A-04 lower/leak-cut band) [ASSUMPTION]) | Chiller & AC nameplate kg charge and annual top-up log by gas (R-410A, R-32, R-134a) per campus (REQ-04) |
| **12** | `A-04b` Low-GWP Refrigerant Retrofit (R-410A/R-22 to R-32/Low-GWP) | A | `refrigerants` | **2.86** | 2.5 yr | Phase out legacy high-GWP units during lifecycle replacement toward R-32 or lower-GWP inverter chillers with recovery cylinders. | `30-50-66%` (T3_Intervention_Catalogue.md §2 (A-04) & IPCC AR6 GWPs [CALCULATED/ASSUMPTION]) | Chiller age profile, HVAC capital replacement schedule & AR6 inventory check (REQ-04) |
| **13** | `A-06` Solar-BESS Peak Shaving & DG Runtime Displacement | A | `diesel` | **0.00** | 2.5 yr | Deploy stationary lithium BESS + automatic transfer switching to cover short grid outages and cap DG runtimes. | `40-60-75%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A06) [ASSUMPTION]) | Hourly grid outage log & actual burnt DG litres/yr excl. closing tank stock (REQ-03b) |
| *MRV* | `B-04` IoT Smart Utility Sub-Metering (UPCL Meters, DG, HVAC Logs) | **B** | `electricity` | **0.00** | 0.5 yr | Install automated smart meters on Bidholi feeders, DG runtime loggers, and HVAC refrigerant mass weigh-scales. | T3_Intervention_Catalogue.md §3 (B-04) (ZERO credit) | Meter list & campus electrical single-line diagram (REQ-02a, REQ-03, REQ-04) |
| *MRV* | `B-01` GIS Vegetation Mapping & Nail-Free QR Tree Tagging | **B** | `on_campus_land` | **0.00** | 0.25 yr | Delineate Z01-Z09 GIS boundaries and attach expandable nail-free QR collars/paint bands at 1.30 m. | T3_Intervention_Catalogue.md §3 (B-01) (ZERO credit) | 1-day pilot reconnaissance walk & Horticulture access clearance (REQ-07) |
| *MRV* | `B-02` 100-Tree Stainless-Steel Dendrometer Band Subsample | **B** | `on_campus_land` | **0.00** | 0.25 yr | Install 0.1 mm precision spring-tension bands on ~100 stratified campus trees for quarterly increment reading. | T3_Intervention_Catalogue.md §3 (B-02) & Upadhyay et al. (2025) (ZERO credit) | Time-1 census completion & Track A/B deadline decision |
| *MRV* | `B-03` UAV / Drone Canopy Cover & Z08 Slope Photogrammetry | **B** | `on_campus_land` | **0.00** | 0.5 yr | Fly grid UAV RGB/multispectral survey over Z01-Z09 to measure canopy cover % and steep perimeter boundaries. | T3_Intervention_Catalogue.md §3 (B-03) (ZERO credit) | Estate flight permission & DGCA campus clearance |
| *MRV* | `B-05` Digital Carbon Ledger & Auditable GHG/Biomass MRV Platform | **B** | `electricity` | **0.00** | 1.0 yr | Deploy centralized audit workbook linking monthly utility invoices, GWDD densities, and verification logs. | T3_Intervention_Catalogue.md §3 (B-05) (ZERO credit) | Institutional data governance sign-off (REQ-01..REQ-07) |
| *Sink* | `C-01` Native Multi-Tier Tree Enrichment on Available Campus Land (3.67-7.33 tCO2/ha/yr) | **C** | `on_campus_land` | **3.45 tCO2/yr** | 8.0 yr | Plant T4 native species (Syzygium cumini, Azadirachta indica, Cassia fistula, Albizia lebbeck, FRI-DS-14 Dalbergia sissoo) on verified unbuilt plantable land. | Kaul, Mohren & Dadhwal (2010) 1.0-2.0 Mg C/ha/yr & T4 MCDA [LITERATURE] | Verified Estate CAD unbuilt plantable ha (REQ-05) & FRI horticulturist soil review |

## 7. Unquantified Measures (Dropped From Totals — Missing Sourced Factors)
| ID & Measure | Class | Target Line | Reason Dropped / Status | Exact Data Required to Quantify |
| :--- | :---: | :--- | :--- | :--- |
| `A-11` Low-Carbon Construction Materials & Circular IT Procurement | A | `capital_goods` | `UNQUANTIFIED` — Excluded from quantified totals: no UPES supplier EPD or multi-year CapEx baseline exists yet. | Multi-year capital expenditure ledger (INR) by asset class & supplier EPDs (REQ-02b) |
| `A-12` Fire-Suppression Clean-Agent Conversion (HCFC-123 to FK-5-1-12) | A | `fire_suppression` | `UNQUANTIFIED` — Excluded from quantified totals: existing cylinder masses and leak schedules are absent from public disclosures. | Fire-extinguisher / suppression system asset register & refill mass kg/yr (REQ-04) |
| `C-02` Native Bamboo Slope Belts (D. strictus, 1.47-3.67 tCO2/ha/yr) | C | `on_campus_land` | `UNQUANTIFIED` — UNQUANTIFIED in default sum (Kaushal et al. 2016 primary PDF pending [CITE NEEDED]) and avoids double-counting C-01 land area. | Kaushal et al. (2016/2022) PDFs & Z08 slope area m2 |
| `C-03` Assisted Natural Regeneration & Understory Shrubs (Z08) | C | `on_campus_land` | `UNQUANTIFIED` — Excluded from quantified flux: temperate oak/pine Upadhyay et al. (2025) rates are not transferable to 670 m Bidholi. | Doon Valley shrub growth rate study or quadrat harvest |
| `C-04` Durable Biochar from Prunings & Woody Litter | C | `on_campus_land` | `UNQUANTIFIED` — Excluded from quantified flux: annual dry pruning biomass t DM/yr and pyrolysis stability unknown. | Annual dry pruning mass (t DM/yr), pyrolysis yield & IPCC stable C% [CITE NEEDED] |