# Campus Mitigation Advisor (`d:\project2\deliverables\advisor\`)

A transparent, **rule-based and sequential optimisation engine** (no ML training; zero invented parameters or costs) that ingests any campus GHG inventory (`.json` or `.csv`) and returns:
1. Total feasible emission cuts (`Class A`, sequential — never additive),
2. Best and ranked measures with `HOW` implementation steps,
3. Phased packages (`Quick_Win < 1 yr`, `Medium 1–5 yr`, `Long_Term > 5 yr`),
4. Separated `Class B` monitoring (`0` credit enforced), `Class C` on-campus sequestration flux (`tCO2/yr`), remaining external removal need, and `1,000`-draw Monte Carlo uncertainty (`P10 / P50 / P90`) across all five candidate Grid EFs (`0.710 / 0.727 / 0.823 / 0.9185_implied / 0.919`).

---

## Files
- [mitigation_advisor.py](file:///d:/project2/deliverables/advisor/mitigation_advisor.py) — Validator, sequential engine, Monte Carlo simulator, SVG waterfall plotter, and automated check suite.
- [mitigation_catalogue.csv](file:///d:/project2/deliverables/advisor/mitigation_catalogue.csv) — Segregated catalogue (`A-01..A-12`, `B-01..B-05`, `C-01..C-04`) grounded in `T3_Intervention_Catalogue.md`, `Params_Scenarios.csv`, and `Kaul et al. (2010)` (no sourced INR costs -> ranked by `tCO2e` avoided only).
- [upes_case_a_2024_25.json](file:///d:/project2/deliverables/advisor/upes_case_a_2024_25.json) & [upes_case_a_2024_25.csv](file:///d:/project2/deliverables/advisor/upes_case_a_2024_25.csv) — Clean UPES `FY2024–25` Case A (`8,271.00 tCO2e`, `provisional, institution-wide basis`) example inputs.

---

## Usage (QGIS Python 3.12, Zero External Libraries Needed)
```powershell
# Run full automated verification checks + generate UPES Case A and SYNTHETIC worked outputs:
& "C:\Program Files\QGIS 4.0.0\apps\Python312\python.exe" "d:\project2\deliverables\advisor\mitigation_advisor.py" --run-checks

# Run on any custom campus JSON or CSV file:
& "C:\Program Files\QGIS 4.0.0\apps\Python312\python.exe" "d:\project2\deliverables\advisor\mitigation_advisor.py" --input "path\to\campus_inventory.json"
```

---

## Assumptions Requiring Review Before Final Lock
1. **Sequential PV (`A-01`) vs Efficiency (`A-03`) Interaction:** In `mitigation_catalogue.csv`, `A-01` (`15–30%`) applies sequentially to the **remaining** load after `A-03` (`10–25%`), whereas `Params_Scenarios.csv` applied `A-01` (`0.25`) to base kWh before cap. Applying all Class A fractions to remaining emissions guarantees `< 100%` line abatement uniformity across all measures.
2. **Scope 3 Behavioural Caps (`A-07b Commuting`, `A-09 Food`, `A-08b Waste`, `A-10 Travel`):** Grounded in `Params_Scenarios.csv (Scope3_Abatement_Max = 0.50)` and `UPES-GHG-Report` EFs (`EAI 2023`, `US EPA`), tagged `[ASSUMPTION]` until UPES mode-share and meal-waste audits arrive (`REQ-02b`).
3. **Unquantified Measures Dropped Cleanly:** `A-11` (`capital_goods`), `A-12` (`fire_suppression`), `C-02` (`bamboo` pending `Kaushal et al. 2016/2022` PDFs & separate slope land), `C-03` (`ANR`), and `C-04` (`biochar`) carry `0` quantified credit until primary data/PDFs arrive.
4. **No Cost Ranking:** Because `T3_Intervention_Catalogue.md` lists `DATA REQUIRED` for capex across all measures, `sourced_cost_inr_per_tco2e = NONE` everywhere and measures are ranked strictly by `tCO2e/yr avoided`.
