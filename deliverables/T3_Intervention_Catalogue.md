# Task T3 (Revised): Segregated Intervention Catalogue, Interaction Rules & Priority Ranking — UPES Bidholi Campus

**Inputs used:**
- `d:\project2\deliverables\T2_Emissions_Hotspot_Analysis.md` (FY2024–25 institutional benchmark ~8,271 tCO2e; Grid electricity `4,197` + Refrigerants `1,203` = `65.3%`; Unitemised `1,897` = `22.9%`; LPG `491`; DG `371`; Air travel `92`; Vehicles `20`).
- `d:\project2\deliverables\T1_Carbon_Gap_Analysis.md` (Bidholi share placeholder `0.55–1.00`; planting default `5–15%` of unbuilt campus land).
- **Grid Emission Factor Source:** Central Electricity Authority (CEA), Ministry of Power, Govt. of India, *CO2 Baseline Database for the Indian Power Sector — Version 20.0* (December 2024; data up to FY 2023–24), [https://cea.nic.in/cdm-co2-baseline-database/?lang=en](https://cea.nic.in/cdm-co2-baseline-database/?lang=en): weighted average grid emission factor incl. RES = **`0.727 tCO2/MWh`**.
  - **Accounting basis:** `0.727 tCO2/MWh` is a **location-based** grid average factor (Scope 2 location-based). Market-based Scope 2 uses contractual renewable instruments (green tariff / open-access PPA / RECs) only where verified and retired without double-counting.
  - **Dynamic Grid Factor Requirement:** In ALL multi-year solar PV and electrification (EV, induction, heat pump) forecasts (Phase 9 / T5), **$EF_{\text{grid}}(t)$ MUST decline over time** (2025–2060) along bounded grid-decarbonisation trajectories, **never** held fixed at `0.727 tCO2/MWh` (otherwise late-year solar/electrification abatement is overstated).
- **Refrigerant GWPs (`IPCC AR STATUS: DATA REQUIRED`):** Whether UPES's published FY2024–25 institutional inventory (`1,203 tCO2e` refrigerants) was computed using **IPCC AR5** or **IPCC AR6** GWP100 factors is **`DATA REQUIRED`** until the RISE Center Climate Action Plan (`DG-01`) is inspected. All Phase 7 & T5 modeling MUST lock to **one consistent AR** (converting UPES baseline gases to AR6 if AR5 was used, or running AR5 consistently throughout). Verified AR5 vs AR6 GWP100 comparison:
  - **R-32 (HFC-32):** AR5 `677` vs. AR6 `771` (`+13.9%`)
  - **HFC-134a:** AR5 `1,300` vs. AR6 `1,530` (`+17.7%`)
  - **HCFC-22 (R-22):** AR5 `1,760` vs. AR6 `1,960` (`+11.4%`)
  - **R-410A (50/50 R-32/R-125):** AR5 `1,924` vs. AR6 `2,256` (`+17.3%`)
- **Solar Yield:** Dehradun rooftop solar profile `1,400–1,600 kWh/kWp/yr` (typical `1,440 kWh/kWp/yr`, PR `78–82%` `[REGIONAL SOLAR PROFILE — verify roof tilt/shading]`).
- **Forestry / Bamboo Rates:** Kaul et al. (2010), *Mitig Adapt Strateg Glob Change* 15: 489–510 (`10.1007/s11027-010-9230-5`); Kaushal et al. (2016), *Acta Ecologica Sinica* (`10.1016/j.chnaes.2016.07.003`); Upadhyay et al. (2025), *Plants* 14, 291 (`10.3390/plants14020291`).

> [!IMPORTANT]
> **Strict Segregation Rule:** Class A reduces $E(t)$; Class B improves measurement ONLY (**zero** direct abatement and **zero** sequestration); Class C increases $S(t)$.

---

## 1. Sequential Interaction Rule & Double-Counting Guardrails (Class A)

Class A measures **MUST be applied sequentially to residual emissions** in the strict waterfall order below — **never additively**:
$$\text{Step 1: Efficiency (A-03)} \;\longrightarrow\; \text{Step 2: On-site Solar PV (A-01) \& Green PPA (A-02)} \;\longrightarrow\; \text{Step 3: Electrification / Fuel-Switching (A-05, A-06, A-07)}$$

### Worked Numerical Example (`[HYPOTHETICAL ILLUSTRATION]` on `1,000 MWh/yr` baseline grid load at Year-0 `EF = 0.727 tCO2/MWh`)

**Full Inputs & Assumptions (`[HYPOTHETICAL EXAMPLE ONLY]`):**
- Baseline gross electricity consumption: $L_0 = \mathbf{1,000\text{ MWh/yr}}$
- Baseline location-based grid emission factor (CEA v20.0, Dec 2024): $EF_{\text{grid},0} = \mathbf{0.727\text{ tCO}_2\text{/MWh}}$ $\implies E_0 = 1,000 \times 0.727 = \mathbf{727.0\text{ tCO}_2\text{e/yr}}$
- **Step 1 (`A-03` HVAC/LED/BMS Efficiency):** Fractional kWh reduction $f_{\text{eff}} = \mathbf{20\%}$ (`0.20`)
- **Step 2a (`A-01` Rooftop Solar PV):** Behind-the-meter generation $G_{\text{PV}} = \mathbf{300\text{ MWh/yr}}$ (~`208 kWp` at `1,440 kWh/kWp/yr`)
- **Step 2b (`A-02` Green Tariff / PPA):** Contractual green-power share $f_{\text{PPA}} = \mathbf{80\%}$ (`0.80`) applied strictly to **residual metered grid import**

| Accounting Step | Calculation Formula | Physical Electricity (`MWh/yr`) | Step Abatement ($\text{tCO}_2\text{e/yr}$) | Residual Emissions ($\text{tCO}_2\text{e/yr}$) |
| :--- | :--- | :---: | :---: | :---: |
| **Baseline** | $L_0 \times EF_{\text{grid},0}$ | `1,000.0` | `0.0` | **`727.0`** |
| **Step 1: Efficiency (`A-03`)** | $\Delta L_1 = 0.20 \times 1,000 = 200$; $L_1 = 1,000 - 200$ | `800.0` residual | `200 × 0.727 =` **`145.4`** | **`581.6`** |
| **Step 2a: On-Site Solar (`A-01`)** | $L_2 = L_1 - 300 = 800 - 300$ | `500.0` residual | `300 × 0.727 =` **`218.1`** | **`363.5`** |
| **Step 2b: Green PPA (`A-02`)** | $\Delta L_{2b} = 0.80 \times L_2 = 0.80 \times 500 = 400$; $L_3 = 500 - 400$ | `100.0` fossil grid | `400 × 0.727 =` **`290.8`** | **`72.7`** |
| **CORRECT Sequential Total** | $\sum \Delta E = 145.4 + 218.1 + 290.8$ | `900.0` avoided/green | **`654.3` (`90.0%` cut)** | **`72.7` (`10.0%` left)** |
| **PROHIBITED Additive Error** | `145.4 + 218.1 + (0.80 × 727.0 = 581.6)` | *(Double-counts 400 MWh)* | **`945.1` (`130.0%` impossible!)** | `-218.1` *(Invalid)* |

*(In multi-year forecast $t$, Step 1/2a/2b carbon credits must be multiplied by the declining $EF_{\text{grid}}(t) < 0.727$, never held static at Year-0 `0.727`.)*

### Three Explicit Double-Counting Risks to Block in Phase 6/9
1. **Solar PV (`A-01`) + Green PPA (`A-02`):** Never apply a PPA % to gross baseline electricity already displaced behind-the-meter by rooftop solar; PPA applies strictly to **net metered grid import**. Also verify UPCL net-metering vs. REC retirement so solar exports are not counted twice.
2. **Induction Cooking (`A-05`) + Grid Electricity (`A-01/A-02`):** Eliminating LPG adds electric kWh to Scope 2! Net change is $\Delta E = -E_{\text{LPG,displaced}} + \Delta\text{kWh}_{\text{induction}} \times EF_{\text{grid,residual}}(t)$. If powered by coal-heavy grid (`0.727`), induction yields little/no net saving unless explicitly served by dedicated solar/PPA capacity.
3. **Biogas (`A-08`) + LPG (`A-05`):** Both target the same hostel/canteen cooking LPG (`491 tCO2e` inst.). Allocate distinct meal/water-heating fractions so combined LPG displacement never exceeds `100%` of measured kitchen LPG.

---

## 2. Class A — Emission-Reduction Technologies (Reduce $E(t)$)

| ID | Intervention | Target Source & Inst. Benchmark ($\text{tCO}_2\text{e/yr}$) | Indicative Abatement Potential (at Year-0; decays with $EF_{\text{grid}}(t)$) | Indicative Cost (INR) | Required Area ($\text{m}^2$) | Feasibility & Data Required |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **A-03** | **HVAC Chiller Opt., VFDs, BLDC Fans, LEDs & BMS** *(Step 1)* | Grid (`4,197`) | `10–25%` building kWh cut (`72.7 tCO2e` per `100 MWh` saved at Year-0) `[AUDIT REQUIRED]` | `DATA REQUIRED` | `0` (retrofit) | High feasibility; building energy audit & connected load `DATA REQUIRED` |
| **A-01** | **Rooftop & Carport Solar PV** *(Step 2a)* | Residual Grid (`4,197`) | `1.02–1.16 tCO2e/yr/kWp` at Year-0 (`1,400–1,600 kWh/kWp/yr` × `0.727`; declines as $EF_{\text{grid}}(t)$ falls) `[CALCULATED]` | `DATA REQUIRED` | `DATA REQUIRED` *(~8–10 m²/kWp)* | High feasibility; roof area, existing solar kWp & UPCL rules `DATA REQUIRED` |
| **A-02** | **Green Tariff / Open-Access PPA** *(Step 2b)* | Residual Grid Import | Up to `60–95%` of post-efficiency/post-PV grid import (market-based) `[POLICY-DEPENDENT]` | `DATA REQUIRED` | `0` (off-site) | Medium–High; contract demand, UERC banking & PPA tariff `DATA REQUIRED` |
| **A-04** | **Refrigerant Leak Control & Low-GWP Retrofit** | Refrigerants (`1,203`) | `30–70%` leak cut + `50–66%` GWP drop (R-410A `~2,256` / R-22 `1,960` $\to$ R-32 `771`) `[IPCC AR6]` | `DATA REQUIRED` | `0` | High for leak repair; chiller gas-type & top-up log (kg/yr) `DATA REQUIRED` |
| **A-05** | **Solar Thermal Water Heating & PPA-Backed Induction** *(Step 3)* | LPG (`491`) | Solar thermal displaces ~`100%` of replaced LPG; induction net benefit depends on $EF_{\text{grid}}(t)$ | `DATA REQUIRED` | `DATA REQUIRED` *(roof collectors)* | High for hostel solar thermal; hostel vs kitchen LPG split `DATA REQUIRED` |
| **A-06** | **Solar-BESS Peak Shaving / DG Displacement** *(Step 3)* | DG Diesel (`371`) | `40–80%` DG runtime displacement (charged via solar/PPA) `[FEASIBILITY-DEP.]` | `DATA REQUIRED` | `DATA REQUIRED` *(battery room)* | Medium; DG L/yr & outage log `DATA REQUIRED` |
| **A-07** | **Campus EV Shuttle & Commuting Shift** *(Step 3)* | Vehicles (`20`) + Unitemised (`1,897`) | `70–100%` fleet cut if charged with solar/PPA (decreases if grid-charged) | `DATA REQUIRED` | `DATA REQUIRED` *(chargers)* | Medium–High; fleet km & commuting survey `DATA REQUIRED` |
| **A-08** | **Canteen Biogas & STP/Pump VFDs** *(Step 3)* | Unitemised (`1,897`) + LPG (`491`) | Displaces bounded kitchen LPG share + avoided landfill $\text{CH}_4$ | `DATA REQUIRED` | `DATA REQUIRED` *(digester pad)* | Medium; daily food-waste kg & STP kWh `DATA REQUIRED` |

---

## 3. Class B — Monitoring & MRV Technologies (`0` Direct Abatement & `0` Sequestration)

| ID | Technology | MRV Function | Direct Abatement ($\text{tCO}_2\text{e/yr}$) | Direct Sequestration ($\text{tCO}_2/\text{yr}$) | Cost (`DATA REQUIRED`) | Area (`m²`) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **B-01** | GIS Tree Mapping & Nail-Free QR Tags | Prevents double-counting; zone tracking | **0** | **0** | `DATA REQUIRED` | `0` |
| **B-02** | ~100-Tree Dendrometer Band Network | `0.1–0.2 mm` girth increment precision | **0** | **0** | `DATA REQUIRED` | `0` |
| **B-03** | Drone/UAV Photogrammetry & NDVI/LiDAR | Canopy cover % & `Z08` slope verification | **0** | **0** | `DATA REQUIRED` | `0` |
| **B-04** | IoT Smart Sub-Metering (kWh/DG/HVAC) | Resolves `R-07` & Bidholi vs Kandoli split | **0** | **0** | `DATA REQUIRED` | `0` |
| **B-05** | Digital Carbon Twin / MRV Platform | Auditable ISO 14064-1 dashboard | **0** | **0** | `DATA REQUIRED` | `0` |

---

## 4. Class C — Genuine Sequestration Enhancements (Increase $S(t)$)

> [!WARNING]
> **Applicability Flag:** Literature rates below are derived from **continuous forest or plantation plots**, which **may NOT apply directly to campus planting** due to edge effects, irregular spacing, soil compaction, pruning, and urban heat/water stress.

| ID | Intervention | Literature Rate ($\text{tCO}_2/\text{ha/yr}$) & Exact Source (Table / Page) | Campus Caveat | Cost (INR) | Available Area ($\text{m}^2$) | Feasibility & Data Required |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **C-01** | **Native Multi-Tier Tree Enrichment** (`5–15%` unbuilt land) | **`3.67–7.33`** (`1.0–2.0 Mg C/ha/yr`): **Kaul et al. (2010)**, **Abstract p. 489**, **Sec. 4.1 p. 500**, **Fig. 6 p. 503** (Dehradun Sal `1.0`; Teak `2.0`; Sal 120-yr mean `0.7`, range `0.5–1.7`) | Closed-canopy forest yield tables; open/compacted campus soils may grow slower | `DATA REQUIRED` | `DATA REQUIRED` *(default `5–15%` unbuilt)* | Medium; Estate CAD unbuilt $\text{m}^2$ & irrigation `DATA REQUIRED` |
| **C-02** | **Native Bamboo Belts** (*D. strictus* on `Z08`/`Z09`) | **`1.47–3.67`** AGB (`0.4–1.0 Mg C/ha/yr`, W. Himalayas): **Kaushal et al. (2016)**, *Acta Ecol. Sin.* (`10.1016/j.chnaes.2016.07.003`); **exact table/page `UNVERIFIED — PDF needed`** | Mature unmanaged bamboo reaches equilibrium unless culms are sustainably harvested into durable uses | `DATA REQUIRED` | `DATA REQUIRED` | High on `Z08` slopes; slope $\text{m}^2$ `DATA REQUIRED` |
| **C-03** | **ANR & Understory Shrub Restoration (`Z08`)** | **`UNVERIFIED` site rate** (Note: **Upadhyay et al., 2025, Table 7, p. 8 & p. 7** measured `5.50–7.48 Mg C/ha/yr` = `20.2–27.4 tCO2/ha/yr` in high-altitude `1600–2400 m` oak/pine with 1-yr noise risk `R-04` — NOT transferable to `~670 m` Bidholi) | Doon Valley shrub/ANR flux rate requires local measurement or literature PDF | `DATA REQUIRED` | `DATA REQUIRED` | High (low capex fencing/weeding); `Z08` area `DATA REQUIRED` |
| **C-04** | **Biochar from Campus Prunings** | `DATA REQUIRED` (depends on dry pruning mass `t DM/yr`, pyrolysis yield, & stable C%) | Must NOT double-count live-tree increment | `DATA REQUIRED` | `DATA REQUIRED` | Pilot only; annual pruning `t DM/yr` `DATA REQUIRED` |

---

## 5. Priority Ranking by Abatement Potential per Unit Data Certainty

| Priority Rank | Measure(s) | Abatement / Sink Scale | Current Data Certainty | Rationale |
| :---: | :--- | :---: | :---: | :--- |
| **1** | **A-03** (LED/BMS/HVAC efficiency) + **A-01** (Rooftop Solar PV) | **Very High** (targets `50.74%` grid hotspot) | **High** (CEA v20.0 `0.727` verified; Dehradun solar profile well bounded) | Highest known abatement leverage per unit of current certainty; Step 1 shrinks Step 2 sizing. |
| **2** | **A-04** (Refrigerant leak repair & low-GWP) | **High** (targets `14.54%` hotspot `1,203 tCO2e`) | **Medium** (AR6 GWPs verified; awaits UPES chiller gas inventory) | Leak repair has immediate impact once gas types/volumes are verified. |
| **3** | **A-02** (Green Tariff / Open-Access PPA) | **Very High** (market-based Scope 2) | **Medium–Low** (depends on UPCL/UERC policy & Bidholi load share) | Largest potential lever for residual Scope 2 once contract demand & tariff are confirmed. |
| **4** | **A-05, A-06, A-07, A-08** (Solar thermal, BESS-DG, EVs, Biogas) | **Moderate** (`~10.7%` + unitemised share) | **Low** (awaits LPG split, DG diesel L, commuting & waste audits) | Require operational activity logs & grid-coupled sequencing before commitment. |
| **5** | **B-01 to B-05** (GIS, QR, Dendrometers, Sub-meters) | **0 direct** (MRV enabler) | **High** | Essential prerequisite to unlock Ranks 1–4 & verify `S(t)`, zero carbon credit claimed. |
| **6** | **C-01 to C-04** (Native planting, Bamboo, ANR, Biochar) | **Very Low** (`<1–2%` of $E_0$) | **Low–Medium** (awaits census & unbuilt $\text{m}^2$) | Vital for biodiversity, cooling & slope stability, NOT for closing campus carbon gap. |
