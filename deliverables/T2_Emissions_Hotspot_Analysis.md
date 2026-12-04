# Task T2: Emissions Hotspot Analysis (Institutional Benchmark & Allocation Sensitivity) — UPES Bidholi Campus

**Status:** PROVISIONAL (pending real RISE Center Climate Action Plan, Bidholi-disaggregated utility data, and denominator counts)
**Inputs used:**
- `d:\project2\deliverables\T1_Carbon_Gap_Analysis.md` (Revised T1 baseline & allocation keys)
- User Research Brief (FY2024–25 institutional benchmark ~8,271 tCO2e; itemised: grid electricity 4,197; refrigerants 1,203; LPG 491; diesel generators 371; air travel 92; vehicles 20; unitemised ~1,897 tCO2e; reported institutional Scope 1 ~4.0%, Scope 2 ~55.3%, Scope 3 ~40.7%).

---

## 1. Source-Wise Emissions Hotspot Ranking

All percentage shares are invariant under uniform linear allocation ($E_{\text{Bid,i}} = f_{\text{Bid}} \times E_{\text{inst,i}}$); absolute Bidholi values vary across allocation keys. **Note:** Source-specific Bidholi metering (e.g., actual Bidholi kWh vs. Kandoli kWh) will replace uniform scaling in Phase 7 once utility bills are obtained.

| Rank | Emission Source | Institutional FY2024–25 ($\text{tCO}_2\text{e/yr}$) | Share of Total (%) | Share of Itemised (%) | Bidholi $f=0.64$ *Area* ($\text{tCO}_2\text{e/yr}$) | Bidholi $f=0.75$ *Arbitrary* ($\text{tCO}_2\text{e/yr}$) | Bidholi $f=1.00$ *Upper* ($\text{tCO}_2\text{e/yr}$) | Hotspot Priority & Control Lever |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | **Grid Electricity** | 4,197.0 | **50.74%** | 65.85% | 2,686.08 | 3,147.75 | 4,197.00 | **Tier 1 (Critical):** Solar PV, green tariff PPA, HVAC/lighting efficiency |
| **2** | **Unitemised Remainder** | 1,897.0 | **22.94%** | — | 1,214.08 | 1,422.75 | 1,897.00 | **Tier 1 (Opaque):** Must disaggregate (likely commuting, waste, water, procurement) |
| **3** | **Refrigerants** | 1,203.0 | **14.54%** | 18.87% | 769.92 | 902.25 | 1,203.00 | **Tier 1 (High leverage):** Leak detection, chiller maintenance, low-GWP transition |
| **4** | **LPG** | 491.0 | **5.94%** | 7.70% | 314.24 | 368.25 | 491.00 | **Tier 2:** Hostel/canteen induction & solar thermal water heating |
| **5** | **Diesel Generators (DG)** | 371.0 | **4.49%** | 5.82% | 237.44 | 278.25 | 371.00 | **Tier 2:** Battery BESS / solar-hybrid peak shaving & grid reliability |
| **6** | **Air Travel** | 92.0 | **1.11%** | 1.44% | 58.88 | 69.00 | 92.00 | **Tier 3:** Virtual conferencing policy / travel carbon budget |
| **7** | **Campus Vehicles** | 20.0 | **0.24%** | 0.31% | 12.80 | 15.00 | 20.00 | **Tier 3:** Campus EV shuttle & fleet electrification |
| — | **Total** | **8,271.0** | **100.00%** | **100.00%** | **5,293.44** | **6,203.25** | **8,271.00** | Grid electricity + refrigerants = **65.28% (~65.3%)** of baseline; **22.94% (~22.9%)** is unitemised/unknown |

*Provenance:* Institutional column `[INSTITUTIONAL BENCHMARK]`; shares and Bidholi columns `[CALCULATED / PLACEHOLDER]`.

---

## 2. Scope Reconciliation Audit (DO NOT Present Scope Split as Established)

> [!CAUTION]
> **Critical Discrepancy (`R-07`):** Under GHG Protocol Corporate Standard / ISO 14064-1:2018, the itemised numbers **cannot** be reconciled with the reported institutional Scope 1/2/3 percentages (`4.0% / 55.3% / 40.7%`). **No Scope 1/2/3 split may be treated as established until the real RISE Center Climate Action Plan is audited.**

| Scope (GHG Protocol / ISO 14064-1) | Reported Institutional % & Implied $\text{tCO}_2\text{e}$ | Standard Mapping of Itemised Lines ($\text{tCO}_2\text{e}$) | Discrepancy ($\text{Reported} - \text{Itemised}$) | Diagnostic Hypotheses to Test on Real Report |
| :--- | :---: | :---: | :---: | :--- |
| **Scope 1** (Direct) | 4.0% $\rightarrow$ **330.84** | Refrigerants (1,203) + LPG (491) + DG (371) + Vehicles (20) = **2,085.00** (25.21%) | **-1,754.16** | Even `DG + Vehicles = 391` exceeds `330.84`; refrigerants or LPG may have been omitted from the 4.0% figure, or the `%` split reflects a different boundary/FY. |
| **Scope 2** (Purchased Electricity) | 55.3% $\rightarrow$ **4,573.86** | Grid electricity = **4,197.00** (50.74%) | **+376.86 (~377)** | Difference of **~377 $\text{tCO}_2\text{e}$** could reflect grid T&D losses, purchased chilled water/steam, a different campus/year, or green-tariff adjustment. |
| **Scope 3** (Indirect Value Chain) | 40.7% $\rightarrow$ **3,366.30** | Air travel (92) + up to all Unitemised (1,897) = **1,989.00 max** (24.05%) | **+1,377.30** | Implies `~1,377 tCO2e` of itemised sources (or different boundary totals) sit inside reported Scope 3, or itemised numbers are partial/different FY. |
| **Total** | **100.0% $\rightarrow$ 8,271.00** | **8,271.00** | **0.00** | Sums match total, proving internal category definitions differ from standard GHG Protocol mapping. |

---

## 3. Allocation Key Sensitivity (When Bidholi-Specific Data Are Disaggregated)

Once Estate, Registrar/HR, and Facilities provide Bidholi vs. Kandoli denominators, Bidholi emissions will be allocated source-by-source rather than uniformly. Until then, the sensitivity across plausible allocation keys ($f \in [0.55, 1.00]$) is:

| Allocation Key Basis | Share $f_{\text{Bidholi}}$ | Grid Elec. ($\text{tCO}_2\text{e/yr}$) | Refrigerants ($\text{tCO}_2\text{e/yr}$) | LPG + DG + Veh. ($\text{tCO}_2\text{e/yr}$) | Air Travel + Unitemised ($\text{tCO}_2\text{e/yr}$) | Total Bidholi $E_0$ ($\text{tCO}_2\text{e/yr}$) | Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Floor-area / Headcount Low bound | 0.55 | 2,308.35 | 661.65 | 485.10 | 1,093.95 | **4,549.05** | `[DATA REQUIRED: parametric]` |
| Low-quality web dir. ratio (`28.15/44`) | 0.64 | 2,686.08 | 769.92 | 564.48 | 1,272.96 | **5,293.44** | `[PLACEHOLDER ONLY; UNVERIFIED]` |
| Arbitrary central placeholder | 0.75 | 3,147.75 | 902.25 | 661.50 | 1,491.75 | **6,203.25** | `[ASSUMED / ARBITRARY]` |
| Floor-area / Headcount High bound | 0.85 | 3,567.45 | 1,022.55 | 749.70 | 1,690.65 | **7,030.35** | `[DATA REQUIRED: parametric]` |
| Institutional upper bound | 1.00 | 4,197.00 | 1,203.00 | 882.00 | 1,989.00 | **8,271.00** | `[INSTITUTIONAL BENCHMARK]` |

---

## 4. Intensity Metrics Framework (Populated Once Data Exist)

Per Rule 1, no student headcount, employee FTE, or built-up $\text{m}^2$ are assumed. The formulas below are ready for immediate Phase 7 population:

| Intensity Metric | Formula | Units | Required Denominator & Source | Current Value |
| :--- | :--- | :---: | :--- | :--- |
| **Per-Student Emissions** | $I_{\text{student}} = E_{\text{Bidholi}} / N_{\text{students,Bid}}$ | $\text{tCO}_2\text{e / student / yr}$ | Bidholi enrolled headcount (`[DATA REQUIRED: Registrar]`) | `DATA REQUIRED` |
| **Per-Employee Emissions** | $I_{\text{emp}} = E_{\text{Bidholi}} / N_{\text{FTE,Bid}}$ | $\text{tCO}_2\text{e / employee / yr}$ | Bidholi faculty + staff FTE (`[DATA REQUIRED: HR]`) | `DATA REQUIRED` |
| **Per-Capita Campus Emissions** | $I_{\text{cap}} = E_{\text{Bidholi}} / (N_{\text{students,Bid}} + N_{\text{FTE,Bid}})$ | $\text{tCO}_2\text{e / person / yr}$ | Combined Bidholi daily campus population (`[DATA REQUIRED]`) | `DATA REQUIRED` |
| **Per-$\text{m}^2$ Built-Up Area** | $I_{\text{bua}} = (E_{\text{Bidholi}} \times 1,000) / A_{\text{built,m}^2}$ | $\text{kg CO}_2\text{e / m}^2\text{ / yr}$ | Bidholi gross floor area ($\text{m}^2$) (`[DATA REQUIRED: Estate Office]`) | `DATA REQUIRED` |
| **Per-ha Campus Area** | $I_{\text{ha}} = E_{\text{Bidholi}} / A_{\text{campus,ha}}$ | $\text{tCO}_2\text{e / ha / yr}$ | Verified Bidholi land area (currently `11.4 vs 16.2 ha UNVERIFIED`) | `326.8 – 725.5` *(provisional range across $E_0$ & area)* |
