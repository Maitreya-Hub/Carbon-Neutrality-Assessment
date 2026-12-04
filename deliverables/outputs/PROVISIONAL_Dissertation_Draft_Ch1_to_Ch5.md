# PROVISIONAL Dissertation Draft: Chapters 1–5 (`NOT REAL DATA`)

> [!CAUTION]
> **PROVISIONAL DRAFT — `NOT REAL DATA`**  
> **Title:** *Carbon Neutrality Analysis of the UPES Bidholi Campus (Dehradun, India): Vegetation Carbon Sequestration, Campus GHG Emissions, and Predictive Pathways to Carbon Neutrality*  
> **Author:** Prabuddha Maitreya | **Mentors:** Dr. Sanjay Bhutani, Dr. Balendu Shekhar Giri  
> **Boundary Notice:** All quantitative emission and scenario results in Chapter 5 are **`PROVISIONAL`** and reported on a **`provisional, institution-wide basis`** (`UPES-GHG-Report 2024-25.pdf` Case A baseline, `8,271.00 tCO2e`, `Bidholi + Kandoli`) with fallback Bidholi scaling (`0.50–0.80` `[PLACEHOLDER]`) and placeholder vegetation flux (`25 tCO2/yr` `[PLACEHOLDER]`) until field census and `REQ-01`–`REQ-07` institutional data arrive.  
> **Citation Rule:** Only documents directly inspected in the workspace are cited natively; un-uploaded classic standards, peer-reviewed papers pending download, and external background claims are flagged **`[CITE NEEDED]`**.

---

## Chapter 1: Introduction

### 1.1 Background and Rationale
Higher education institutions (HEIs) operate as semi-autonomous micro-cities combining academic buildings, high-density hostels, food services, backup diesel generation, HVAC refrigeration, commuting corridors, and managed urban green space `[CITE NEEDED]`. Under national long-term decarbonisation commitments `[CITE NEEDED — India Panchamrit 2070 Net-Zero pledge]`, Indian universities increasingly report greenhouse gas (GHG) inventories and net-zero pledges `[CITE NEEDED]`. At UPES (Dehradun, Uttarakhand), institutional climate disclosures recently consolidated a multi-campus GHG inventory (*UPES Greenhouse Gas (GHG) Emissions Report 2024–25*, hereafter `UPES-GHG-Report 2024-25.pdf`) reporting total institutional emissions of **`8,271.0 tCO2e`** for `FY 2024–25` across Scope 1 (`333.5 tCO2e`, `4.0%`), Scope 2 (`4,570.3 tCO2e`, `55.3%`), and Scope 3 (`3,367.2 tCO2e`, `40.7%`) `[PUBLISHED]`, alongside an institutional `2060` net-zero roadmap (`UPES Climate Action Plan _ RISE Center.pdf`) `[PUBLISHED]`.

However, institutional headlines conceal three methodological and operational gaps that hinder credible campus-level neutrality planning at the **Bidholi Campus**:
1. **Boundary Mixing & Inventory Contradictions:** Both `UPES-GHG-Report 2024-25.pdf` (`8,271.0 tCO2e`, `Apr 2024–Mar 2025`) and the supporting `Energy Audit_0.pdf` (`6,373.50 tCO2e`, `Jun 2024–May 2025`) aggregate UPES's **Bidholi and Kandoli** campuses without separating campus-level activity totals `[PUBLISHED: UPES-GHG-Report, pp. 4, 7, 10]`. Worse, direct reconciliation exposes a `−1,751.05 tCO2e` Scope 1 gap because `UPES-GHG-Report` omits diesel generators (`0` vs `371.06 tCO2e` Jun–May / `330.30 tCO2e` Apr–Mar in `Energy Audit_0.pdf`), uses a `5%` screening leakage estimate on `HFC-32` alone (`8.80 tCO2e`) instead of recorded `584.7 kg` refrigerant refills (`1,202.74 tCO2e` in `Energy Audit_0.pdf`), and omits air travel (`91.74 tCO2e`), while `Energy Audit_0.pdf` excludes `3,367.2 tCO2e` of upstream Scope 3 categories `[PUBLISHED / CALCULATED]`. Additionally, grid emission factors diverge across institutional documents (`0.919`/`0.9185` in `UPES-GHG-Report` vs `0.823` in `Energy Audit_0.pdf` vs `0.727` in `CEA v20.0` `[UNVERIFIED in primary CEA PDFs]`).
2. **Methodological Weaknesses in Campus Biomass Literature:** Previous Indian university tree-carbon assessments frequently rely on DBH-only equations omitting tree height and wood density (`Sharma et al., 2021`; `Rawat et al., 2025`), misapply soil organic-matter factors (`0.58`) to wood biomass (`Arul Pragasan & Karthick, 2013`), run non-dicot palms and bamboo through dicot equations (`Sharma et al., 2021`; `Kothari et al., 2025`; `Nandal et al., 2026`), confuse imperial and metric units (`Kothari et al., 2025`), or treat standing $\text{CO}_2$ stock (or `stock / tree age`) as annual carbon sequestration (`Sharma, Patel & Kumar, 2016`; `Sharma et al., 2021`; `Rawat et al., 2025`; `Kothari et al., 2025`). Meanwhile, UPES's unverified infrastructure claim of `"50% green cover in non-roof areas with 1150+ trees across two campuses"` (`UPES-GHG-Report 2024-25.pdf`, p. 27) provides neither campus-separated counts nor biometric biomass/flux estimates.
3. **Lack of Coupled Forecast Uncertainty:** Static baseline snapshots cannot evaluate whether campus biological sinks can offset growing academic emissions or quantify how grid decarbonisation, green power purchase agreements (PPAs), refrigerant management, student enrollment growth, and Scope 3 commuting/procurement interact through `2060`.

### 1.2 Aim and Specific Objectives
The **aim** of this study is to establish a rigorous, fully auditable baseline of vegetation carbon stocks (`t C`, `tCO2`) and annual sequestration (`tCO2/yr`) alongside Scope 1, 2, and 3 GHG emissions (`tCO2e/yr`) for the UPES Bidholi Campus, and to evaluate uncertainty-bounded pathways toward carbon neutrality through `2060`. Five specific objectives operationalize this aim:
1. Execute a standardized multi-strata vegetation inventory across nine mapped zones (`UPES-BID-Z01` to `Z09`) using non-invasive tagging (`1.30 m` point of measurement) and distinct protocols for dicots, saplings, palms, bamboo, and area-based ground cover.
2. Quantify standing biomass (`AGB`, `BGB`), carbon stocks (`t C`, `tCO2`), and annual carbon sequestration (`tCO2/yr`) using Global Wood Density Database values (`[CITE NEEDED — GWDD PDF/XLS pending]`) and multi-model allometric sensitivity checks (`Chave et al., 2014`; `Nogueira Junior et al., 2014`).
3. Reconcile institutional GHG inventories (`UPES-GHG-Report 2024-25.pdf` vs `Energy Audit_0.pdf` vs `RISE CAP`) and construct a Bidholi-scoped Scope 1–3 emissions baseline (`Case A` primary + `Case B` sensitivity across four grid emission factors).
4. Compute the baseline net carbon balance ($\text{Net}_0 = E_0 - S_0$) and vegetation offset share ($S_0 / E_0 \times 100$) with Monte Carlo uncertainty bounds.
5. Simulate `2025–2060` emission and removal trajectories under scenarios `S0–S4` (`SCEN-BAU`, `E1`, `E2`, `S1`, `COMB-ON`, `COMB-EXT`), isolate key sensitivity drivers, and design a native species planting strategy via multi-criteria decision analysis (MCDA).

### 1.3 Research Questions and Hypotheses
- **RQ1 (Allometric & Guild Sensitivity):** *How sensitive are campus standing carbon stocks (`t C`, `tCO2`) to allometric model selection (`Chave et al., 2014` Eq. 4 vs Eq. 7 vs `Brown et al., 1989` `[CITE NEEDED]`) and separation of palms/bamboo from dicots?*  
  - $H_1$: Model choice and taxonomic separation produce statistically significant differences in estimated standing carbon ($\alpha = 0.05$); $H_0$: No significant difference exists.
- **RQ2 (Emissions Accounting & Boundary Uncertainty):** *What is the source-wise Scope 1–3 GHG footprint (`tCO2e/yr`), and how sensitive is it to Scope 1 refrigerant/DG reporting (`Case A` vs `Case B`), grid emission factors (`0.710–0.919`), and Bidholi boundary allocation?*
- **RQ3 (Biological Offset Ceiling):** *What fraction of annual campus GHG emissions is offset by current and planned campus vegetation?*  
  - $H_1$: Current annual campus vegetation sequestration offsets a minor fraction (`< 15%`, provisional `< 1%`) of annual emissions ($S_0 \ll E_0$); $H_0$: $S_0 \ge E_0$.
- **RQ4 (Native vs. Exotic Taxonomic Structure):** *Do native Doon Valley/Indian tree species exhibit higher mean DBH, basal area, and per-tree carbon stock than exotic ornamentals on campus (following `Nandal et al., 2026`)?*  
  - $H_1$: Native taxa hold significantly higher mean DBH/carbon stock than exotics; $H_0$: No difference exists.

---

## Chapter 2: Literature Review

### 2.1 University Campus GHG Accounting and Boundary Reconciliation
Organizational GHG inventories for universities typically follow the Corporate Accounting and Reporting Standard (`GHG Protocol` `[CITE NEEDED — primary standard PDF not uploaded]`) or ISO 14064-1 `[CITE NEEDED]`, categorizing direct fuels/fugitives (Scope 1), purchased electricity (Scope 2), and value-chain flows (Scope 3) under operational control. Within UPES's institutional disclosures, `UPES-GHG-Report 2024-25.pdf` (`p. 4, 7, 10`) explicitly adopts operational control across both Bidholi and Kandoli campuses using `IPCC AR6` GWPs (`2023`, e.g., `HFC-32 = 771`), whereas `Energy Audit_0.pdf` (`pp. 7, 16–17`) inventories direct utility bills, bulk LPG (`164,484 kg`), diesel generator fuel (`139,415 L` `Jun 2024–May 2025`), and `584.7 kg` of HVAC refrigerant refills alongside air travel (`91.74 tCO2e`). Such discrepancies between screening-based GHG reports and engineering energy audits illustrate why secondary institutional benchmarks require line-by-line activity reconciliation prior to predictive decarbonisation modeling.

### 2.2 Aboveground Biomass Allometry and Common Methodological Pitfalls
Generalized pantropical allometric equations by **Chave et al. (2014, p. 3180)** calibrated across `4,004` destructively harvested trees (`DBH 5–212 cm`, `58` sites) establish that integrating trunk diameter ($D$, `cm` at `1.30 m`), total height ($H$, `m`), and wood specific gravity ($\rho$, `g/cm³`) via Model 4 ($\text{AGB} = 0.0673\,(\rho D^2 H)^{0.976}$, $\text{RSE} = 0.357$, plot-level CV `5–10%` at `1 ha`, `+5.31%` global bias) minimizes site bias compared to single-variable DBH models (`Chave et al., 2014, p. 3180, 3183`). Where tree height cannot be measured reliably, **Chave et al. (2014, Eq. 7, p. 3183)** replaces $H$ using a bioclimatic stress factor $E = (0.178\,\text{TS} - 0.938\,\text{CWD} - 6.61\,\text{PS}) \times 10^{-3}$ ($\sigma = 0.413$). Earlier **Chave et al. (2005)** (`[CITE NEEDED — PDF missing]`) dry-forest models remain useful for structural comparison (`Salunkhe et al., 2023`), provided printing typos—such as Salunkhe et al.'s (2023, Eq. 2, p. 4) misprinted `-0.281 (ln D)^3` instead of `-0.0281`—are corrected.

In contrast, Indian campus carbon studies reveal recurring methodological errors that bias estimates upward or downward:
- **Omission of $H$ and $\rho$:** Both **Sharma et al. (2021)** (`n = 1,997`, Amity Noida) and **Rawat et al. (2025)** (`n = 1,264`, Gurukula Kangri Haridwar) apply the DBH-only dry equation of `Brown et al. (1989)` `[CITE NEEDED]`, ignoring architectural slenderness and `3×` species variation in wood density, and exhibit severe table arithmetic inconsistencies (e.g., Rawat et al., 2025 reported BGB `167,189.5 kg` $\neq 15\%$ of AGB `1,653,919 kg`, and C `790,743.9 kg` $\neq 50\%$ of TB `1,821,108.5 kg`).
- **Cylindrical Form and Unit Errors:** **Sharma, Patel & Kumar (2016)** (Mohand Range, Dehradun) assume cylindrical trunk volume ($\text{BA} \times H \times \rho$), omitting stem taper form factors and branch/root pools while yielding inflated fixed-carbon values (`48.75–56.68%`) by subtracting fresh moisture directly in a misprinted fixed-carbon formula. **Kothari et al. (2025)** (`n = 1,052`, West Bengal) mix imperial inputs ($D$ in inches, $H$ in feet) into a metric denominator `(0.25 D^2 H)/2000`, producing short tons rather than metric tonnes alongside abstract-vs-table contradictions.
- **Misclassification of Non-Dicots and Young Open-Grown Trees:** **Sharma et al. (2021)**, **Kothari et al. (2025)**, and **Nandal et al. (2026)** (`n = 5,742`, MDU Rohtak; `403` palms incl. `359` *Roystonea regia* assigned `0.82 g/cm³`) apply woody dicot allometries to palms and bamboo despite absence of secondary woody cambium. Dedicated palm models (`Goodman et al., 2013` `[CITE NEEDED]`) and Himalayan bamboo culm models (`Kaushal et al., 2022`; `Kaushal et al., 2016` `[CITE NEEDED]`) are required instead. For young restored open-grown trees (`2–33 cm` DBH, `11–12 yr`), **Nogueira Junior et al. (2014)** demonstrated destructively that branches represent `38%` of total biomass (`stem 33%`, `roots 20%`, `leaves 8%`) and `Chave (2005)` underestimated young stand AGB, supporting Eq. 5 as a sensitivity comparator for campus saplings (`1.0–4.9 cm` DBH).

### 2.3 Belowground Biomass, Carbon Fraction, and Stock-vs-Flux Conflation
Because destructive root excavation on active campuses is infeasible, belowground biomass (BGB) relies on root-to-shoot ratios (`R:S`). Direct excavation of mixed subtropical plantings by **Nogueira Junior et al. (2014, p. 1, 6)** yielded `R:S = 0.25` (`roots = 20%` of total biomass), broadly bounded by `Mokany et al. (2006)` (`[CITE NEEDED — PDF missing]`) and `Cairns et al. (1997)` (`[CITE NEEDED — PDF missing]`) across `0.20–0.28`, whereas fixed `0.15` (`MacDicken 1997` `[CITE NEEDED]`) understates root allocation in young/subtropical stands. For biomass-to-carbon conversion, **IPCC (2006)** (`0.47` default `[CITE NEEDED]`) and Indian tissue determinations (`Negi et al., 2003` `[CITE NEEDED]`, `~0.45–0.49`) justify `CF = 0.47` (`0.45–0.50` bounds), explicitly rejecting the `0.58` Van Bemmelen soil organic-matter factor misused by **Arul Pragasan & Karthick (2013)** (inflating plant wood carbon to `56.1–57.7%`).

Crucially, **Sharma, Patel & Kumar (2016)**, **Sharma et al. (2021)** (`139.86 tCO2` stock mislabelled *"annual CO2 sequestered"*), **Rawat et al. (2025)** (`3,332.32 tCO2` stock mislabelled *"annual carbon sequestration potential"*), and **Kothari et al. (2025)** (`Total CO2 / Age`) conflate cumulative standing stocks (`tCO2`) with annual sequestration rates (`tCO2/yr`). Valid annual sequestration must instead come from either (a) dynamic process/yield models parameterized locally—such as **Kaul, Mohren & Dadhwal (2010)** (`CO2FIX v3.1` in Dehradun Sal/Eucalyptus/Poplar/Teak stands yielding net annual ecosystem flux of `1.0–2.0 Mg C/ha/yr` for `120-yr` Sal and `30-yr` Teak up to `6–8 Mg C/ha/yr` in short-rotation monocultures, while carrying closed-stand caveats for open urban campuses)—or (b) direct repeat tagged remeasurement ($\Delta C = C_{t_2} - C_{t_1}$), as implemented by **Upadhyay et al. (2025)** (`5.50–7.48 Mg C/ha/yr` in temperate Binsar forests), while recognizing Upadhyay et al.'s cautionary lesson that 1-year tape-measurement noise on rough bark can artificially inflate single-year diameter increments unless supplemented with high-precision dendrometer bands.

### 2.4 Species Composition, Native Advantage, and Campus Ecology
Recent campus inventory work by **Nandal et al. (2026)** across `5,742` trees (`56` species: `57.1%` native, `42.9%` exotic) confirmed statistically greater mean DBH and basal area in native vs exotic trees (`t`-test / Mann-Whitney frameworks). Multi-criteria selection for North Indian campuses must additionally screen against regional pest/disease epidemics—such as *Dalbergia sissoo* wilt (*Fusarium solani* / *Lasiodiplodia theobromae*), *Toona ciliata* shoot borer (*Hypsipyla robusta*), and *Eucalyptus* gall wasp (*Leptocybe invasa*) (`[CITE NEEDED — FRI / ENVIS primary bulletins]`)—and exclude invasive aliens such as *Leucaena leucocephala* while correctly retaining indigenous Himalayan-foothill species like *Albizia lebbeck* (**Rojas-Sandoval, Datiles & Acevedo-Rodríguez, 2022**, confirming native status across mainland India and Himalayan foothills).

---

## Chapter 3: Study Area

### 3.1 Location, Climate, and Institutional Context
UPES Bidholi Campus is situated in the western Doon Valley foothills near Prem Nagar, Dehradun, Uttarakhand (`30.41° N, 77.97° E` `[COORDINATE TO VERIFY IN GIS]` `[CITE NEEDED — official Survey of India / IMD Dehradun climate normals]`), within a subtropical sub-humid monsoon climate characterized by warm wet summers and cool dry winters (comparable regionally to Haridwar's `1,174.3 mm/yr`, `6.1–39.2 °C` reported by `Rawat et al., 2025` and Dehradun Sal belt studied by `Kaul, Mohren & Dadhwal, 2010`).

### 3.2 Campus Spatial Boundary and Physical Denominators
A strict spatial audit of secondary vs institutional disclosures shows unresolved campus-area definitions that remain **`[DATA REQUIRED]`** via UPES Estate CAD (`REQ-05`):
- **Institutional Two-Campus Area (`UPES-GHG-Report 2024-25.pdf`, p. 10):** `42 acres` (`~17.00 ha`) combined across **Bidholi + Kandoli** `[PUBLISHED]`.
- **Provisional Bidholi Area Bracket:** Unverified institutional web/directory references place Bidholi between **`28.15 acres` (`11.39 ha`)** and **`40 acres` (`16.19 ha`)** (`Params_Allometry_and_Model.csv`, `P-12`). Until Estate CAD files (`REQ-05`) arrive, dynamic planting area defaults to `11.39 ha × 0.55 unbuilt × 0.10 plantable = 0.626 ha` (bounded across `11.39–16.19 ha` and `5–15%` plantable in Monte Carlo).
- **Institutional Headcount Denominators (`UPES-GHG-Report 2024-25.pdf`, p. 10):** `18,638` (`FY 2024–25`) and `15,472` (`FY 2023–24`) combined students + employees `[PUBLISHED]`; campus-split Bidholi headcount and gross floor area (`1,337,146 sft` institutional vs Kandoli share in `Energy Audit_0.pdf`) remain **`[DATA REQUIRED: REQ-05, REQ-06]`**.
- **Utility Infrastructure Mentioned (`UPES-GHG-Report 2024-25.pdf`, pp. 14, 27):** Bidholi operates a `350 KLD` zero-discharge wastewater plant (alongside `300 KLD` at Kandoli); institutional rooftop solar generated `15.8 MWh` (`FY 2024–25`, down from `22.8 MWh` in `FY 2023–24` due to `25 kW` renovation removal) against `4,975.9 MWh` imported grid electricity `[PUBLISHED]`.
- **Vegetation Status:** `UPES-GHG-Report 2024-25.pdf` (`p. 27`) cites `"50% green cover in non-roof areas with 1150+ trees across two campuses"` without DBH threshold, taxonomic mix, or Bidholi share (`UNVERIFIED`). Pending Time-1 field census, all campus biomass modeling treats existing vegetation via placeholder `25 tCO2/yr` `[PLACEHOLDER]`.

### 3.3 Operational Enumeration Zones (`UPES-BID-Z01` to `Z09`)
To isolate Bidholi-only vegetation systematically without edge spillover into adjacent village/forest lands, the campus is partitioned into nine mutually exclusive functional strata (`Phase3_Field_Protocol_and_Census_SOP.md`):
- **`UPES-BID-Z01`:** Academic Blocks & Central Quadrangles
- **`UPES-BID-Z02`:** Administration, Library & Auditorium Precinct
- **`UPES-BID-Z03`:** Hostels & Dining Precinct
- **`UPES-BID-Z04`:** Main Gate, Internal Roads & Parking Lots
- **`UPES-BID-Z05`:** Sports Grounds & Recreational Buffers
- **`UPES-BID-Z06`:** Utility Yards (Substation, DG, STP, Solar Arrays)
- **`UPES-BID-Z07`:** Herbal, Botanical & Nursery Gardens
- **`UPES-BID-Z08`:** Undeveloped & Sloped Peripheral Green Belts
- **`UPES-BID-Z09`:** Dedicated Bamboo & Palm Groves

*(Note: Saplings `1.0–4.9 cm` DBH are captured across all nine zones via `Size_Stratum = Sapling`, not as a separate zone.)*

---

## Chapter 4: Methodology

### 4.1 Field Reconnaissance, Tree Census Protocol, and QA/QC
1. **Pre-Census Pilot Walk:** A structured 1-day reconnaissance across `Z01–Z09` establishes visual stem counts ($N_{\text{est}}$), winter deciduous leaf-off fraction, access/safety hazards, and two timed `60-minute` measurement runs (`r_obs` in `trees/crew-day`) to lock crew sizing.
2. **Standard Breast Height & Stratification:** All diameters are measured strictly at **`1.30 m` (`130 cm`)** uphill ground height (`Chave et al., 2014, p. 3179`), classifying stems into `Sapling` (`1.0–4.9 cm` DBH) and `Tree_Main` (`>= 5.0 cm` DBH, with `>= 10.0 cm` flagged for comparative literature). Raw `GBH` or `DBH` is logged via KoboToolbox/ODK validation rules (`Calc_DBH = GBH / pi`). Total height ($H$) uses dual laser-rangefinder readings (third reading triggered if discrepancy `> 0.5 m` or `> 5%`).
3. **Form-Specific Protocols:** Buttressed stems are measured `50 cm` above buttress flare (`Chave et al., 2014, p. 3179` & `[CITE NEEDED — Condit 1998]`); stems forked below `1.30 m` record every live stem `>= 5.0 cm` individually (`Nogueira Junior et al., 2014, p. 2`); palms record `H_stem` and `Frond_Count`; bamboo clumps count total live/dead culms with `>= 10` measured culms per clump; dead snags (`Condition = 5`) are routed to necromass and excluded from live sinks.
4. **Non-Invasive Tagging & Dendrometers:** Strictly nail-free aluminum/QR expandable collars (`< 25 cm` DBH), non-toxic painted stencils (`>= 25 cm`), ground stakes for palms/bamboo, a `2-cm` painted POM band at `1.30 m`, plus stainless-steel spring-tension dendrometer bands (`0.1–0.2 mm` vernier resolution) on a stratified `~100`-tree subsample, backed by a `5–10%` blind QA/QC audit (`±0.3 cm` DBH, `±1.0 m` or `±7%` $H$, `100%` species accuracy).

### 4.2 Wood Density Lookup and Vegetation-Specific Biomass Equations
1. **Four-Tier Wood Density Hierarchy:** Oven-dry green-volume wood density ($\rho$, `g/cm³`) is assigned strictly from the Dryad Global Wood Density Database (`[CITE NEEDED — Zanne et al. 2009 / Chave et al. 2009]`, `10.5061/dryad.234`) following `Chave et al. (2014, p. 3180)`: Tier 1 exact binomial (`Tropical Asia` prioritized), Tier 2 genus mean, Tier 3 family mean, Tier 4 Tropical Asia default (`0.570 g/cm³`, `[0.35–0.85]` `[CITE NEEDED]`). Non-dicot palms, bamboo, and climbers receive `N/A` and never enter dicot equations. Currently all 31 expected dicot entries remain tagged `UNVERIFIED-PRIMARY` pending direct Dryad spreadsheet ingestion.
2. **Allometric Equations (`EQ-01` to `EQ-11`):**
   - **Dicot/Conifer `Tree_Main` with $H$ (`EQ-01`, Primary):** `Chave et al. (2014) Eq. 4`:
     $$\text{AGB}_i = 0.0673 \times \left(\rho_i\,D_i^2\,H_i\right)^{0.976}\quad (\text{kg/tree};\; \sigma = 0.357)$$
   - **Dicot/Conifer missing/broken $H$ (`EQ-02`):** `Chave et al. (2014) Eq. 7` using gridded site climatic stress $E$ (`[DATA REQUIRED]` at `30.41° N, 77.97° E`).
   - **Multi-Model Structural Sensitivities (`EQ-03`, `EQ-05`):** Corrected `Chave et al. (2005)` (`[CITE NEEDED]`), `Brown et al. (1989)` (`[CITE NEEDED]`), and `Nogueira Junior et al. (2014) Eq. 5` (`Sapling` & young-tree sensitivity).
   - **Multi-Stem Aggregation (`EQ-04`):** Sum `EQ-01` across all stems $\ge 5.0\text{ cm}$, with equivalent diameter $D_{\text{eq}} = \sqrt{\sum D_k^2}$ sensitivity (`Nogueira Junior et al., 2014, p. 2`).
   - **Palms (`EQ-06`) & Bamboo (`EQ-07`):** Currently **`HELD`** in engine until `Goodman et al. (2013)` (`[CITE NEEDED]`) and `Kaushal et al. (2022)` / `Kaushal et al. (2016)` (`[CITE NEEDED]`) PDFs are uploaded.
   - **Belowground Biomass & Carbon Stocks (`EQ-09`, `EQ-10`):** $\text{BGB}_i = R\!:\!S \times \text{AGB}_i$ using `R:S = 0.25` (`0.20–0.28`, `Nogueira Junior et al., 2014` & `[CITE NEEDED — Mokany et al. 2006 / Cairns et al. 1997]`); Carbon Stock $C_i = (\text{AGB}_i + \text{BGB}_i)/1000 \times \text{CF}$ (`CF = 0.47 [0.45–0.50]`, `[CITE NEEDED — IPCC 2006 / Negi et al. 2003]`); $\text{CO}_{2,i} = C_i \times (44/12)$.
3. **Dual-Track Annual Sequestration Design:** If thesis submission occurs **before February 2028 (Track A)**, Time-1 reports `[MEASURED]` standing stocks cleanly and annual flux ($S_{\text{exist}}$) uses a `[LITERATURE GROWTH MODEL]` fallback (`Kaul, Mohren & Dadhwal, 2010` Dehradun bounds `3.67–7.33 tCO2/ha/yr` + `[CITE NEEDED — Nowak & Crane 2002]`, never `stock/age`). If submission is **February 2028 or later (Track B)**, a 12-month Time-2 remeasurement (`EQ-11`) plus quarterly dendrometer logs yields directly measured $\Delta \text{CO}_2 / (\Delta \text{days}/365.25)$.

### 4.3 Institutional GHG Inventory Synthesis and Sensitivity Structure
Per GHG Protocol operational control `[CITE NEEDED]` and `UPES-GHG-Report 2024-25.pdf` (`p. 4, 7`), **Case A (`8,271.00 tCO2e`, `N0 = 18,638` headcount)** forms the primary `FY2024–25` baseline, paired with a structural **Treatment 2 (`Case B Hybrid`)** substituting `Energy Audit_0.pdf` primary `Apr 2024–Mar 2025` Scope 1 activity (`LPG 490.96`, `DG 124,100 L = 330.30`, `Refrig 584.7 kg = 1,202.74`, `Veh 19.79`, `Fire 0.00` $\rightarrow$ `Scope 1 = 2,043.79 tCO2e`, institutional hybrid `9,981.29 tCO2e` using exact reported `Scope 2 = 4,570.30 tCO2e` [`EF_implied = 4,570.30 / 4,975.9 ≈ 0.9185`], strictly labelled `"hybrid sensitivity, not a reported figure"`). Because primary Indian CEA PDFs remain unverified, Scope 2 (`4,975.9 MWh`) is swept uniformly across four candidate grid factors (`0.710`, `0.727`, `0.823`, `0.919` + `0.9185` implied). Bidholi-only attribution uses source-specific allocation (`UPCL kWh` for Scope 2, fuel invoices for Scope 1, headcount for food/commute, GFA for waste/buildings) when `REQ-01`–`REQ-06` arrive, and provisionally reports **`0.50 / 0.65 / 0.80`** fallback keys stamped **`"provisional, institution-wide basis"`**.

### 4.4 Carbon Balance and 2025–2060 Predictive Simulation Engine
Annual net balance is evaluated as:
$$\text{Net}_{\text{on}}(t) = E_{\text{total}}(t) - \left[S_{\text{exist}}(t) + S_{\text{plant}}(t)\right], \qquad \text{Net}_{\text{total}}(t) = \text{Net}_{\text{on}}(t) - R_{\text{ext}}(t)$$
Recurring operational drivers (`Scope 1`, `Scope 2 kWh`, `Scope 3 recurring = 2,504.00 tCO2e`) scale by per-capita population growth $(1 + g)^{t - 2025}$ (`g in {0.0%, 1.5%, 3.0%}/yr` `[ASSUMPTION]`), while lumpy `Scope 3 Capital Goods` (`863.20 tCO2e`, `+129% YoY`) is held constant (`flat`) in primary runs and tested in `scaled` and `ex-CapGoods` sensitivities. Under scenarios `S0–S4` (`Params_Scenarios.csv`), electricity decarbonisation follows a non-double-counting sequential waterfall: (1) efficiency (`L1 = L0*(1 - f_eff*p)`), (2) rooftop solar PV (`L2 = max(0, L1 - L0*f_pv*p)`), (3) fuel-switching electricity coupling (`+ 1.45*ΔLPG + 1.10*ΔDG + 1.25*ΔVeh MWh`), (4) residual Green PPA (`L_fossil = L_resid*(1 - f_ppa*p)`), and (5) background grid decay `EF(t) = EF0*(1 - d)^(t - 2025)` (`d = 0.032 [0.015–0.045]`). Biological planting (`SCEN-S1`, `COMB-ON`, `COMB-EXT`) ramps linearly `2027–2036` across `0.626 ha` at `5.50 tCO2/ha/yr` (`3.67–7.33`, `Kaul, Mohren & Dadhwal, 2010`, `+3.45 tCO2/yr` at maturity). `1,000`-trial Monte Carlo sweeps (`seed = 20261204`) propagate grid decay (`0.015–0.045`), site area (`11.39–16.19 ha`), plantable share (`0.05–0.15`), planting flux (`3.67–7.33`), existing-sink uncertainty (`25.0 ± 25%`), and emission baseline uncertainty (`±8%`) to derive `P10/P50/P90` neutrality years under both on-campus (`R = 0`) and external removals (`R > 0`).

### 4.5 Multi-Criteria Species Selection (MCDA)
Seventeen candidate species are evaluated using a `40%` Carbon Score (`C4–C7`) and `60%` Campus Suitability Score (`C1–C3, C8–C12`) with hard exclusion gates for Indian invasive species (`C9 = 1`) and `10 m` structural root setback (`C11 = 1`), stress-tested across `5,000` joint Monte Carlo trials (`weights ±50%` and integer `scores ±1`) (`T4_Species_Scoring_and_Recommendations.md`).

---

## Chapter 5: Results (`PROVISIONAL SKELETON — NOT REAL DATA`)

> [!WARNING]
> **STRICT PROVISIONAL NOTICE:** Tables `5.1–5.3` and Figures `5.1–5.2` await real Time-1 census data (`[DATA REQUIRED]`). Tables `5.4–5.8` and Figures `5.3–5.6` contain **ONLY `PROVISIONAL` (`NOT REAL DATA`) modeling outputs** on a **`provisional, institution-wide basis`** (`Case A = 8,271.00 tCO2e`, `S_exist = 25 tCO2/yr [PLACEHOLDER]`).

### 5.1 Planned Field Vegetation & Allometric Results (`TIME-1 DATA REQUIRED`)
- **Table 5.1 (Planned): Campus Vegetation Inventory Summary by Zone (`UPES-BID-Z01` to `Z09`) & Growth Form (`NOT POPULATED — TIME-1 CENSUS REQUIRED`)**
  - *Required Columns:* `Zone_ID` | `Stem Count Tree_Main (>=5 cm)` | `Saplings (1–4.9 cm)` | `Palms` | `Bamboo Clumps` | `Mean DBH (cm)` | `Mean H (m)` | `Basal Area (m²/ha)` | `AGB (t DM)` | `BGB (t DM)` | `C Stock (t C)` | `CO2 Stock (tCO2)` | `Zone Share (%)`.
- **Table 5.2 (Planned): Allometric Model Sensitivity (`RQ1`) & Native-vs-Exotic Comparison (`RQ4`) (`NOT POPULATED — TIME-1 CENSUS REQUIRED`)**
  - *Required Columns:* `Model (EQ-01 Chave14_H, EQ-02 Chave14_E, EQ-03 Chave05_corr, Brown89, Nogueira14)` | `Total AGB (t)` | `% Diff vs Primary` | `ANOVA / Wilcoxon p-value`; plus `Native_Uttarakhand` vs `Native_India` vs `Exotic` mean DBH, BA, and Mann-Whitney U `p-value`.
- **Table 5.3 (Planned): Campus Annual Carbon Sequestration Estimate (`Track A Fallback` vs `Track B Time-2 Measured`) (`NOT POPULATED`)**
  - *Status:* Currently represented exclusively by `[PLACEHOLDER] = 25.0 tCO2/yr` (`±25%` MC band `18.75–31.25 tCO2/yr`).
- **Figure 5.1 (Planned):** Spatial GIS carbon stock density map (`tCO2/ha`) overlaid on `Z01–Z09` boundaries + DBH size-class distribution histogram (`1–4.9`, `5–15`, `15–30`, `30–60`, `>60 cm`).
- **Figure 5.2 (Planned):** Species dominance rank-abundance vs cumulative carbon stock Pareto chart + allometric equation box-whisker comparison (`RQ1`).

### 5.2 Institutional Baseline & Allocation Sensitivity (`PROVISIONAL — INSTITUTION-WIDE BASIS`)

**Table 5.4: Institutional `FY2024–25` Baseline Range & Provisional Bidholi Proxies (`NOT REAL DATA` — `provisional, institution-wide basis`)**  
*(Data source: [PROVISIONAL_Bidholi_Fallback_Sensitivity.csv](file:///d:/project2/deliverables/outputs/PROVISIONAL_Bidholi_Fallback_Sensitivity.csv) & [PROVISIONAL_T5_Summary_Matrix.csv](file:///d:/project2/deliverables/outputs/PROVISIONAL_T5_Summary_Matrix.csv).)*

| Baseline Case & Label | Grid EF0 (`tCO2e/MWh`) `[UNVERIFIED]` | Inst. Scope 1 (`tCO2e/yr`) | Inst. Scope 2 (`4,975.9 MWh × EF0`) | Inst. Scope 3 (`tCO2e/yr`) | Inst. Total (`tCO2e/yr`) | Inst. `ex-CapGoods` (`tCO2e/yr`) | Bidholi Proxy `f=0.50` `[PLACEHOLDER]` | Bidholi Proxy `f=0.65` `[PLACEHOLDER]` | Bidholi Proxy `f=0.80` `[PLACEHOLDER]` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Treat 1: Case A (Primary)** | `0.710` | `333.50` | `3,532.89` | `3,367.20` | **`7,233.59`** | `6,370.39` | `3,616.79` | `4,701.83` | `5,786.87` |
| **Treat 1: Case A (Primary)** | `0.727` | `333.50` | `3,617.48` | `3,367.20` | **`7,318.18`** | `6,454.98` | `3,659.09` | `4,756.82` | `5,854.54` |
| **Treat 1: Case A (Primary)** | `0.823` | `333.50` | `4,095.17` | `3,367.20` | **`7,795.87`** | `6,932.67` | `3,897.93` | `5,067.31` | `6,236.69` |
| **Treat 1: Case A (Implied Report)** | `0.9185` | `333.50` | `4,570.30` | `3,367.20` | **`8,271.00`** *(exact reported)* | `7,407.80` | `4,135.50` | `5,376.15` | `6,616.80` |
| **Treat 1: Case A (CEA v19 CB)** | `0.919` | `333.50` | `4,572.85` | `3,367.20` | **`8,273.55`** | `7,410.35` | `4,136.78` | `5,377.81` | `6,618.84` |
| **Treat 2: Case B Hybrid** *(hybrid sensitivity, not a reported figure)* | `0.727` | `2,043.79` | `3,617.48` | `3,367.20` | **`9,028.47`** | `8,165.27` | `4,514.23` | `5,868.51` | `7,222.78` |
| **Treat 2: Case B Hybrid** *(hybrid sensitivity, not a reported figure)* | `0.9185` | `2,043.79` | `4,570.30` | `3,367.20` | **`9,981.29`** | `9,118.09` | `4,990.65` | `6,487.84` | `7,985.03` |

### 5.3 Provisional Baseline Carbon Gap & Offset Ceiling (`RQ3`)

**Table 5.5: Provisional Baseline Vegetation Offset Share (`25.0 tCO2/yr [PLACEHOLDER]` vs Gross Institutional Emissions, `NOT REAL DATA`)**

| Treatment | Grid EF0 (`0.710–0.919`) | `2025` Gross Range (`tCO2e/yr`) | Provisional Sink (`25 tCO2/yr`) | `2025` Veg. Offset `%` (`RQ3`) | `2025` Net On-Campus Deficit (`tCO2e/yr`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Treat 1: Case A** | `0.710 – 0.919` | `7,233.59 – 8,273.55` | `25.00` `[PLACEHOLDER]` | **`0.302% – 0.346%`** | `7,208.59 – 8,248.55` |
| **Treat 2: Case B Hybrid** | `0.710 – 0.919` | `8,943.88 – 9,983.84` | `25.00` `[PLACEHOLDER]` | **`0.250% – 0.280%`** | `8,918.88 – 9,958.84` |

*(Supports $H_1$ under RQ3 provisionally: current vegetation offsets `< 0.4%` — well below the `15%` test threshold — even prior to resolving Bidholi-only boundaries; even under `0.50` Bidholi proxy `3,617–4,992 tCO2e`, a `25 tCO2/yr` sink offsets `< 0.7%`.)*

### 5.4 Predictive Neutrality Pathways (`2025–2060`) & Cross-Check (`PROVISIONAL — NOT REAL DATA`)

**Table 5.6: `2040` and `2060` Provisional Scenario Outcomes & Neutrality Years (`Case A Primary`, `CapGoods` Flat, `NOT REAL DATA` — `provisional, institution-wide basis`)**

| Grid EF0 | Growth `g` | Scenario (`S0–S4`) | `2040` Gross (`tCO2e`) | `2060` Gross (`tCO2e`) | `2060` Sink (`tCO2/yr`) | `2060` Veg. Offset `%` | `2060` Net On-Campus (`R=0`) | On-Campus NY `P10/P50/P90` | Scen-Ext (`R>0`) NY `P10/P50/P90` | `2060` Ext. Removal Req. (`tCO2/yr`) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.727` | `0.0%` | `SCEN-BAU` (`S0`) | `5,921.64` | `4,859.59` | `25.00` | `0.514%` | `4,834.59` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.727` | `0.0%` | `SCEN-E1` (`S1-Tech`) | `4,900.66` | `4,300.80` | `25.00` | `0.581%` | `4,275.80` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.727` | `0.0%` | `SCEN-E2` (`S2-Deep`) | `2,337.75` | `2,277.62` | `25.00` | `1.098%` | `2,252.62` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.727` | `0.0%` | `SCEN-S1` (`S3-Bio`) | `5,921.64` | `4,859.59` | `28.45` | `0.585%` | `4,831.14` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.727` | `0.0%` | `SCEN-COMB-ON` (`S4a`) | `2,337.75` | `2,277.62` | `28.45` | **`1.249%`** | `2,249.17` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.727` | `0.0%` | `SCEN-COMB-EXT` (`S4b`) | `2,337.75` | `2,277.62` | `28.45` | `1.249%` | `2,249.17` | `>2060 / >2060 / >2060` | **`2045 / 2045 / 2045`** | `2,249.17` |
| `0.727` | `1.5%` | `SCEN-COMB-ON` (`S4a`) | `2,706.73` | `3,244.91` | `28.45` | `0.877%` | `3,216.46` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.727` | `3.0%` | `SCEN-BAU` (`S0`) | `8,744.08` | `12,108.50` | `25.00` | `0.206%` | `12,083.50` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.727` | `3.0%` | `SCEN-COMB-ON` (`S4a`) | `3,160.50` | `4,843.17` | `28.45` | `0.587%` | `4,814.72` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.9185` | `0.0%` | `SCEN-BAU` (`S0`) | `6,506.62` | `5,164.84` | `25.00` | `0.484%` | `5,139.84` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.9185` | `0.0%` | `SCEN-COMB-ON` (`S4a`) | `2,370.87` | `2,294.90` | `28.45` | `1.240%` | `2,266.45` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.9185` | `3.0%` | `SCEN-BAU` (`S0`) | `9,655.46` | `12,967.42` | `25.00` | `0.193%` | `12,942.42` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.9185` | `3.0%` | `SCEN-E1` (`S1-Tech`) | `7,668.20` | `11,021.27` | `25.00` | `0.227%` | `10,996.27` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.9185` | `3.0%` | `SCEN-E2` (`S2-Deep`) | `3,212.10` | `4,891.81` | `25.00` | `0.511%` | `4,866.81` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.9185` | `3.0%` | `SCEN-COMB-ON` (`S4a`) | `3,212.10` | `4,891.81` | `28.45` | `0.581%` | `4,863.36` | `>2060 / >2060 / >2060` | `>2060` | `0` |
| `0.9185` | `3.0%` | `SCEN-COMB-EXT` (`S4b`) | `3,212.10` | `4,891.81` | `28.45` | `0.581%` | `4,863.36` | `>2060 / >2060 / >2060` | **`2045 / 2045 / 2045`** | `4,863.36` |

**Table 5.7: Structural Sensitivity (`Treatment 2: Case B Hybrid`, `Cap = 2,000 tCO2/yr` External Removals, & `ex-CapGoods` Sensitivity, `NOT REAL DATA`)**
- Under **Treatment 2 (`Case B Hybrid`, *"hybrid sensitivity, not a reported figure"*, `0.9185 EF`, `9,981.29 tCO2e` base)**, `2060` gross emissions span `6,875.13` (`0%` growth) to `17,779.94 tCO2e` (`3%` growth) in `SCEN-BAU`, and `2,744.27` to `6,156.27 tCO2e` in `SCEN-COMB-ON` (`0.462%–1.037%` vegetation offset; `0.0%` on-campus neutrality).
- Under a **`2,000 tCO2/yr` capped external removal constraint**, `0.0%` of trials reach neutrality across all `180` primary runs when `CapGoods = 863.20` is retained (`Net_On_2060 >= 2,247.6 > 2,000`), corroborating cross-check diagnostics showing `< 5%` neutrality requires excluding CapGoods or widening growth/reduction tails.

### 5.5 Campus Planting MCDA Ranking (`T4` Framework Summary)

**Table 5.8: Top-Recommended Native Species (`5,000`-Trial Joint MCDA Stability, `T4_Species_Scoring_and_Recommendations.md`)**
- **Tier 1 Core Species (`5,000` Joint `Weight ±50% & Score ±1` trials):** *Syzygium cumini* (`Base 4.50`, Top-5 stability `75.2%`), *Dalbergia sissoo* (`4.45`, `69.8%`, strictly restricted to well-drained slopes with wilt-tolerant *FRI-DS-14* clones), *Azadirachta indica* (`4.40`, `62.9%`), *Cassia fistula* (`4.35`, `45.2%`), *Albizia lebbeck* (`4.25`, `42.2%`), *Dendrocalamus strictus* (`4.25`, `36.9%`), *Terminalia arjuna* (`4.25`, `36.2%`), and *Phyllanthus emblica* (`4.25`, `33.4%`).
- **Excluded / Disqualified for New Planting:** *Leucaena leucocephala* (Indian invasive gate `C9 = 1`), *Eucalyptus tereticornis* (`Suitability = 2.67`, water/gall wasp), *Populus deltoides* (`9-yr` rotation), and expansion of *Roystonea regia* / *Ficus benjamina* (`0.0%` Top-5; all existing healthy individuals strictly retained).

### 5.6 Planned Results Figures (`PROVISIONAL SPECIFICATIONS`)
- **Figure 5.3:** Institutional Baseline Tornado & Scope Reconciliation Waterfall (`Case A` `8,271` vs `Audit` `6,373.5` vs `Case B Hybrid` `9,981` across Grid EFs `0.710–0.919`, **`NOT REAL DATA — PROVISIONAL`**).
- **Figure 5.4:** Multi-Scenario Decarbonisation & Net Balance Trajectories (`2025–2060`, `SCEN-BAU`, `E1`, `E2`, `S1`, `COMB-ON`, `COMB-EXT`) at `0%, 1.5%, 3.0%/yr` growth (`PROVISIONAL_T5_Trajectories_2025_2060.csv`, **`NOT REAL DATA`**).
- **Figure 5.5:** Monte Carlo `P10 / P50 / P90` Neutrality Envelope comparing On-Campus (`R = 0`), `2,000 t/yr` External Cap, and Uncapped External Removal Demand (`2045–2060`, **`NOT REAL DATA`**).
- **Figure 5.6:** Species Carbon-vs-Suitability Quadrant Scatter Plot (`40% Carbon` vs `60% Suitability`, highlighting Tier 1 natives vs *Eucalyptus* / *Leucaena* exclusion).
