# Mitigation Advisor Report — my_campus_example
**Stamp:** Dataset `my_campus_example` (`FY2025-26`) | Target Year: `2045` | Generated `2026-12-04` | Status: **`USER_CSV_INPUT`**

> [!IMPORTANT]
> **Potential Pathways Only — NOT Institutional Commitments:** Rule-based sequential engineering analysis. All unverified/assumed parameters are explicitly tagged. `REAL_VERIFIED` engine mode remains locked.

## 1. Plain-Language Executive Summary
For dataset 'my_campus_example' (FY2025-26, Sample Campus), rebuilt baseline emissions equal 2,500.00 tCO2e/yr (spanning 2,466.00 to 2,884.00 tCO2e/yr across the five candidate grid emission factors). Applying all quantified Class A emission-reduction measures sequentially without double-counting avoids 1,799.63 tCO2e/yr (72.0% of baseline; low-to-high sensitivity range 1,212.17 to 1,982.78 tCO2e/yr), leaving a residual emissions gap of 700.37 tCO2e/yr. The largest single reduction comes from A-02 (Green Tariff / Open-Access Renewable PPA), cutting 785.16 tCO2e/yr centrally, followed by A-03 (HVAC Chiller Opt, VFDs, BLDC Fans, LEDs & BMS) at 290.80 tCO2e/yr. All five Class B monitoring measures contribute strictly 0.00 tCO2e/yr credit, while quantified Class C on-campus native tree planting on 1.000 ha provides 5.50 tCO2/yr of genuine sequestration flux (range 3.67 to 7.33 tCO2/yr), leaving 694.87 tCO2e/yr requiring external mitigation or removals to reach net neutrality. Across 1,000 Monte Carlo draws spanning parameter and grid-factor uncertainty, total Class A reduction spans P10 = 1,620.27 to P90 = 2,109.87 tCO2e/yr (median P50 = 1,854.76) and the remaining net gap spans P10 = 712.98 to P90 = 948.05 tCO2e/yr (median P50 = 810.51); 5 measures (A-11, A-12, C-02, C-03, C-04) were excluded from totals as unquantified pending primary activity/factor data. All figures represent technical modeling potential only, not official institutional commitments.

![Waterfall Chart](file:///D:/project2/deliverables/advisor/outputs/my_campus_example_Waterfall_2026-12-04.svg)

## 2. Source-Line Mitigation Summary (`Class A` Sequential Only, `tCO2e/yr`)
*(Total Rebuilt Baseline = `2,500.00 tCO2e/yr`; Stated = `2,500.00 tCO2e/yr`; Diff = `0.000%`; `Ranking Basis: tCO2e avoided ONLY — zero sourced capex costs exist in catalogue`.)*

| Source Line | Scope | Baseline (`tCO2e/yr`) | Best Measure | Avoided Low | Avoided Central | Avoided High | Residual (Central) |
| :--- | :---: | ---: | :--- | ---: | ---: | ---: | ---: |
| `electricity` | S2 | 1,454.00 | `A-02` | 1,009.08 | **1,366.76** | 1,415.83 | 87.24 |
| `lpg` | S1 | 89.40 | `A-05` | 21.01 | **53.64** | 70.63 | 35.76 |
| `diesel` | S1 | 53.20 | `A-06` | 21.28 | **31.92** | 39.90 | 21.28 |
| `refrigerants` | S1 | 90.24 | `A-04a` | 39.71 | **60.91** | 74.90 | 29.33 |
| `vehicles` | S1 | 13.30 | `A-07a` | 3.99 | **9.31** | 11.97 | 3.99 |
| `commuting` | S3 | 400.00 | `A-07b` | 80.00 | **200.00** | 260.00 | 200.00 |
| `food` | S3 | 150.00 | `A-09` | 22.50 | **52.50** | 75.00 | 97.50 |
| `waste` | S3 | 23.20 | `A-08b` | 9.28 | **13.92** | 18.56 | 9.28 |
| `business_travel` | S3 | 26.66 | `A-10` | 5.33 | **10.66** | 16.00 | 16.00 |
| `capital_goods` | S3 | 200.00 | `NONE (unquantified)` | 0.00 | **0.00** | 0.00 | 200.00 |
| **TOTAL (`Class A`)** | **1+2+3** | **2,500.00** | *Sequential Waterfall* | **1,212.17** | **1,799.63** | **1,982.78** | **700.37** |

## 3. Implementation Packages by Lead Time (`Cumulative Sequential Rollout`)
| Package | Lead Time | Measures Included | Package Cut (Low / Central / High `tCO2e/yr`) | Cumulative Cut (Central) | Residual After Package (`tCO2e/yr`) |
| :--- | :---: | :--- | :---: | ---: | ---: |
| **Quick_Win** | < 1 year | `A-03, A-09, A-04a, A-08b, A-10` | 200.56 / **399.47** / 518.18 | 399.47 | 2,100.53 |
| **Medium** | 1-5 years | `A-02, A-01, A-07b, A-05, A-06, A-04b, A-07a, A-08a` | 1,011.61 / **1,400.16** / 1,464.61 | 1,799.63 | 700.37 |
| **Long_Term** | > 5 years | `None quantified` | 0.00 / **0.00** / 0.00 | 1,799.63 | 700.37 |

## 4. Segregated Classes: Monitoring (`Class B`), On-Campus Sequestration (`Class C`) & Neutrality Gap
- **Post-Class-A Residual Gap (`tCO2e/yr`):** Central **`700.37`** *(optimistic high-cut `517.22` to conservative low-cut `1,287.83`)*.
- **Class B Monitoring Measures (`0` Direct Credit Enforced):** All `5` Class B MRV measures (`B-04, B-01, B-02, B-03, B-05`) return strictly **`0.00 tCO2e/yr`** abatement and **`0.00 tCO2/yr`** sequestration.
- **Class C Genuine On-Campus Planting (`1.000 ha`, annual flux ONLY — never mixed with standing stock):** `C-01` yields **`5.50 tCO2/yr`** *(range `3.67–7.33 tCO2/yr` via Kaul et al., 2010)*.
- **Remaining External Removal Need (`tCO2e/yr` to reach net zero):** Central **`694.87 tCO2e/yr`** *(range `509.89–1,284.16 tCO2e/yr`)*.

## 5. Multi-Grid-EF Sensitivity & 1,000-Trial Monte Carlo Uncertainty (`NOT SILENTLY PICKED`)

| Grid EF Candidate (`UNVERIFIED`) | Baseline (`tCO2e/yr`) | Class A Avoided Central | Post-Class-A Residual | Class C Planting (`tCO2/yr`) | External Removal Needed |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `0.710` (`0.7100`) | 2,466.00 | 1,767.67 | 698.33 | 5.50 | 692.83 |
| `0.727` (`0.7270`) | 2,500.00 | 1,799.63 | 700.37 | 5.50 | 694.87 |
| `0.823` (`0.8230`) | 2,692.00 | 1,980.11 | 711.89 | 5.50 | 706.39 |
| `0.9185_implied` (`0.9185`) | 2,882.97 | 2,159.62 | 723.35 | 5.50 | 717.85 |
| `0.919` (`0.9190`) | 2,884.00 | 2,160.59 | 723.41 | 5.50 | 717.91 |

- **Monte Carlo at Selected/Input EF (`N = 1000`, seed `20261204`):** Total Reduction `P10 / P50 / P90` = **`1,582.14` / `1,699.08` / `1,792.72 tCO2e/yr`**; Net External Gap `P10 / P50 / P90` = **`701.62` / `795.04` / `912.08 tCO2e/yr`**.
- **Monte Carlo Across ALL Five Grid EFs (`N = 1000` joint draws):** Total Reduction `P10 / P50 / P90` = **`1,620.27` / `1,854.76` / `2,109.87 tCO2e/yr`**; Net External Gap `P10 / P50 / P90` = **`712.98` / `810.51` / `948.05 tCO2e/yr`**.

## 6. Ordered Action Plan (`HOW`, Interactions, Sources & Data Needed)
| Rank | ID & Measure | Class | Line Hit | Central Cut (`tCO2e/yr`) | Lead Time | HOW (Execution Step) | Assumptions / Source | Data Needed to Firm It Up |
| :---: | :--- | :---: | :--- | ---: | :---: | :--- | :--- | :--- |
| **1** | `A-02` Green Tariff / Open-Access Renewable PPA | A | `electricity` | **785.16** | 2.0 yr | Execute open-access solar/wind PPA or UPCL green-tariff procurement for remaining grid electricity demand after behind-the-meter PV. | `60-90-95%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A02) [POLICY-DEPENDENT]) | UPCL contract demand MW, UERC open-access banking rules & Bidholi vs Kandoli meter IDs (REQ-01c, REQ-02a) |
| **2** | `A-03` HVAC Chiller Opt, VFDs, BLDC Fans, LEDs & BMS | A | `electricity` | **290.80** | 0.75 yr | Replace legacy fluorescent lights with LEDs, retrofit AHU/pump motors with VFDs, upgrade ceiling fans to BLDC, optimize chiller setpoints via BMS. | `10-20-25%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A03) [ASSUMPTION]) | Building connected-load audit, chilled-water delta-T logs & operating hours (REQ-02) |
| **3** | `A-01` Rooftop & Carport Solar PV Expansion | A | `electricity` | **290.80** | 1.5 yr | Install grid-tied rooftop and parking-carport solar PV arrays behind existing campus utility meters. | `15-25-30%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A01) [ASSUMPTION]) | Structural roof load survey, usable unshaded roof m2 (REQ-05) & UPCL net-metering limit |
| **4** | `A-07b` Electric Commuter Shuttle, Carpool & Active-Mode Shift | A | `commuting` | **200.00** | 3.0 yr | Launch Dehradun-city electric shuttle routes, staggered bus passes, EV two-wheeler incentives, and safe campus pedestrian/cycle paths. | `20-50-65%` (Params_Scenarios.csv (Scope3_Abatement_Max=0.50) & T3 A-07 [ASSUMPTION]) | Annual employee & student commute mode/km survey separated by Bidholi vs Kandoli (REQ-02b, REQ-06) |
| **5** | `A-09` Low-Carbon Plant-Forward Canteen Menu & Zero-Waste Procurement | A | `food` | **52.50** | 0.75 yr | Increase plant-forward default meal options, optimize portion planning, and source local seasonal produce. | `15-35-50%` (UPES-GHG-Report 2024-25.pdf p.34 & Params_Scenarios (Scope3_Abatement_Max) [ASSUMPTION]) | Mess/canteen daily meal counts by veg vs non-veg & Bidholi share (REQ-02b) |
| **6** | `A-05` Hostel Solar Thermal Water Heating & PPA-Backed Induction | A | `lpg` | **44.70** | 2.0 yr | Expand evacuated-tube solar water heaters on hostel roofs and transition suitable canteen batch boilers to solar/PPA induction. | `15-50-70%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A05) [ASSUMPTION]) | Hostel water-heating vs mess cooking LPG invoice split (kg/yr) per campus (REQ-03a) |
| **7** | `A-06` Solar-BESS Peak Shaving & DG Runtime Displacement | A | `diesel` | **31.92** | 2.5 yr | Deploy stationary lithium BESS + automatic transfer switching to cover short grid outages and cap DG runtimes. | `40-60-75%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A06) [ASSUMPTION]) | Hourly grid outage log & actual burnt DG litres/yr excl. closing tank stock (REQ-03b) |
| **8** | `A-04a` HVAC Refrigerant Leak Detection & Preventative Repair | A | `refrigerants` | **31.58** | 0.5 yr | Conduct ultrasonic/electronic leak checks across VRF, split AC & chiller pipework; tighten flare joints and log every kg recharged. | `20-35-50%` (T3_Intervention_Catalogue.md §2 (A-04 lower/leak-cut band) [ASSUMPTION]) | Chiller & AC nameplate kg charge and annual top-up log by gas (R-410A, R-32, R-134a) per campus (REQ-04) |
| **9** | `A-04b` Low-GWP Refrigerant Retrofit (R-410A/R-22 to R-32/Low-GWP) | A | `refrigerants` | **29.33** | 2.5 yr | Phase out legacy high-GWP units during lifecycle replacement toward R-32 or lower-GWP inverter chillers with recovery cylinders. | `30-50-66%` (T3_Intervention_Catalogue.md §2 (A-04) & IPCC AR6 GWPs [CALCULATED/ASSUMPTION]) | Chiller age profile, HVAC capital replacement schedule & AR6 inventory check (REQ-04) |
| **10** | `A-08b` Organic Waste Composting, Recycling & Landfill Methane Avoidance | A | `waste` | **13.92** | 0.75 yr | Enforce 3-bin source segregation, expand on-campus composting pits for food/garden waste, and divert dry recyclables. | `40-60-80%` (UPES-GHG-Report 2024-25.pdf p.34 & T3 A-08 [ASSUMPTION]) | Monthly waste tonnage (MT) by stream (food, organics, recyclables) per campus (REQ-02b) |
| **11** | `A-10` Virtual Conferencing & Rail-First Business Travel Policy | A | `business_travel` | **10.66** | 0.5 yr | Mandate virtual attendance for routine academic/admin meetings and prioritize rail/EVs for regional travel. | `20-40-60%` (T2_Emissions_Hotspot_Analysis.md Tier 3 [ASSUMPTION]) | Annual faculty/admin road & air travel logs (km & ticket class) per campus (REQ-02b, Energy Audit) |
| **12** | `A-07a` Campus-Owned Vehicle Fleet Electrification | A | `vehicles` | **9.31** | 2.0 yr | Replace aging petrol/diesel campus fleet vans and buses with electric vehicles coupled to on-campus solar chargers. | `30-70-90%` (T3_Intervention_Catalogue.md §2 & Params_Scenarios.csv (A07) [ASSUMPTION]) | Fleet km/fuel logs (petrol/diesel L/yr) by campus & vehicle duty cycle (REQ-03c) |
| **13** | `A-08a` Canteen Anaerobic Biogas Replacement of Kitchen LPG | A | `lpg` | **8.94** | 2.0 yr | Route segregated campus canteen organic food waste into biodigesters piping scrubbed biomethane to kitchen burners. | `10-20-30%` (T3_Intervention_Catalogue.md §2 (A-08) [ASSUMPTION]) | Daily hostel/canteen food waste kg/day & burner retrofitting audit (REQ-02b, REQ-03a) |
| *MRV* | `B-04` IoT Smart Utility Sub-Metering (UPCL Meters, DG, HVAC Logs) | **B** | `electricity` | **0.00** | 0.5 yr | Install automated smart meters on Bidholi feeders, DG runtime loggers, and HVAC refrigerant mass weigh-scales. | T3_Intervention_Catalogue.md §3 (B-04) (ZERO credit) | Meter list & campus electrical single-line diagram (REQ-02a, REQ-03, REQ-04) |
| *MRV* | `B-01` GIS Vegetation Mapping & Nail-Free QR Tree Tagging | **B** | `on_campus_land` | **0.00** | 0.25 yr | Delineate Z01-Z09 GIS boundaries and attach expandable nail-free QR collars/paint bands at 1.30 m. | T3_Intervention_Catalogue.md §3 (B-01) (ZERO credit) | 1-day pilot reconnaissance walk & Horticulture access clearance (REQ-07) |
| *MRV* | `B-02` 100-Tree Stainless-Steel Dendrometer Band Subsample | **B** | `on_campus_land` | **0.00** | 0.25 yr | Install 0.1 mm precision spring-tension bands on ~100 stratified campus trees for quarterly increment reading. | T3_Intervention_Catalogue.md §3 (B-02) & Upadhyay et al. (2025) (ZERO credit) | Time-1 census completion & Track A/B deadline decision |
| *MRV* | `B-03` UAV / Drone Canopy Cover & Z08 Slope Photogrammetry | **B** | `on_campus_land` | **0.00** | 0.5 yr | Fly grid UAV RGB/multispectral survey over Z01-Z09 to measure canopy cover % and steep perimeter boundaries. | T3_Intervention_Catalogue.md §3 (B-03) (ZERO credit) | Estate flight permission & DGCA campus clearance |
| *MRV* | `B-05` Digital Carbon Ledger & Auditable GHG/Biomass MRV Platform | **B** | `electricity` | **0.00** | 1.0 yr | Deploy centralized audit workbook linking monthly utility invoices, GWDD densities, and verification logs. | T3_Intervention_Catalogue.md §3 (B-05) (ZERO credit) | Institutional data governance sign-off (REQ-01..REQ-07) |
| *Sink* | `C-01` Native Multi-Tier Tree Enrichment on Available Campus Land (3.67-7.33 tCO2/ha/yr) | **C** | `on_campus_land` | **5.50 tCO2/yr** | 8.0 yr | Plant T4 native species (Syzygium cumini, Azadirachta indica, Cassia fistula, Albizia lebbeck, FRI-DS-14 Dalbergia sissoo) on verified unbuilt plantable land. | Kaul, Mohren & Dadhwal (2010) 1.0-2.0 Mg C/ha/yr & T4 MCDA [LITERATURE] | Verified Estate CAD unbuilt plantable ha (REQ-05) & FRI horticulturist soil review |

## 7. Unquantified Measures (Dropped From Totals — Missing Sourced Factors)
| ID & Measure | Class | Target Line | Reason Dropped / Status | Exact Data Required to Quantify |
| :--- | :---: | :--- | :--- | :--- |
| `A-11` Low-Carbon Construction Materials & Circular IT Procurement | A | `capital_goods` | `UNQUANTIFIED` — Excluded from quantified totals: no UPES supplier EPD or multi-year CapEx baseline exists yet. | Multi-year capital expenditure ledger (INR) by asset class & supplier EPDs (REQ-02b) |
| `A-12` Fire-Suppression Clean-Agent Conversion (HCFC-123 to FK-5-1-12) | A | `fire_suppression` | `UNQUANTIFIED` — Excluded from quantified totals: existing cylinder masses and leak schedules are absent from public disclosures. | Fire-extinguisher / suppression system asset register & refill mass kg/yr (REQ-04) |
| `C-02` Native Bamboo Slope Belts (D. strictus, 1.47-3.67 tCO2/ha/yr) | C | `on_campus_land` | `UNQUANTIFIED` — UNQUANTIFIED in default sum (Kaushal et al. 2016 primary PDF pending [CITE NEEDED]) and avoids double-counting C-01 land area. | Kaushal et al. (2016/2022) PDFs & Z08 slope area m2 |
| `C-03` Assisted Natural Regeneration & Understory Shrubs (Z08) | C | `on_campus_land` | `UNQUANTIFIED` — Excluded from quantified flux: temperate oak/pine Upadhyay et al. (2025) rates are not transferable to 670 m Bidholi. | Doon Valley shrub growth rate study or quadrat harvest |
| `C-04` Durable Biochar from Prunings & Woody Litter | C | `on_campus_land` | `UNQUANTIFIED` — Excluded from quantified flux: annual dry pruning biomass t DM/yr and pyrolysis stability unknown. | Annual dry pruning mass (t DM/yr), pyrolysis yield & IPCC stable C% [CITE NEEDED] |