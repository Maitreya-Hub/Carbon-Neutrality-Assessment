# Task 3: Global Sensitivity & Data-Priority Analysis (`NOT REAL DATA`)

> [!CAUTION]
> **NOT REAL DATA — PROVISIONAL DIAGNOSTIC ONLY**  
> Evaluates how uncertainty across all **7 model inputs** drives **`2040` Net On-Campus Emissions** (`SCEN-COMB-ON` baseline framework) using **One-at-a-Time (OAT) Tornado Swings** and **Saltelli-Sobol Variance Decomposition (`N = 4,000` samples; `36,000` evaluations)**, mapping each rank directly to `REQ-01`–`REQ-07`. Data: [PROVISIONAL_Data_Priority_Sensitivity.csv](file:///d:/project2/deliverables/outputs/PROVISIONAL_Data_Priority_Sensitivity.csv).

---

## 1. Sensitivity Design & Variable Domains
*(Global `SCEN-COMB-ON` reference point: Mean `Net_2040 = 5,249.23 tCO2e`, `SD = 1,569.91 tCO2e`; OAT central anchor: `EF0 = 0.823`, `g = 1.5%/yr`, `CapGoods = 863.20 flat`, `Case A S1`, `S3 abatement = 25%`, `Delay = +5 yr`, `S_exist = 25 tCO2/yr`, `Net_2040 = 4,556.96 tCO2e`.)*

- **Neutrality Year Variance Note:** Across all `8,000` global base draws (`A, B`) paired with a `2,000 tCO2/yr` external cap, **`0.0%` of trials reached neutrality by `2060`** (every joint draw capped at `>2060`), yielding `Sobol_ST_NY = 0.0%` under strict neutrality-year censoring. Consequently, **`Net_OnCampus_2040` (`tCO2e/yr`)** serves as the continuous, non-degenerate distance-to-neutrality metric ranking every input cleanly.

---

## 2. Ranked Data-Priority Table (Variance-Based Sobol + OAT Tornado)

| Priority Rank (`ST`) | Model Input | Input Range Tested | Sobol Total-Order `S_Ti` (`2040 Net`) | Sobol First-Order `S_1i` (`2040 Net`) | OAT Swing (`tCO2e` at `2040`) | OAT Range (`Low – High`) | Target UPES Record (`REQ`) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **1** | **Reduction Delay** | `0 yr` (`2040`) vs `+5 yr` vs `+10 yr` ramp | **`66.08%`** | `75.04%` | **`2,423.25`** | `3,481.69 – 5,904.94` | **`REQ-01(d)`** *(RISE CAP Phase 2–3 schedule & capex commitment)* |
| **2** | **Headcount Growth (`g`)** | `0.0%` to `3.0%/yr` | **`16.39%`** | `11.87%` | **`1,661.19`** | `3,811.96 – 5,473.15` | **`REQ-06`** *(Registrar/HR enrollment forecast & Bidholi split)* |
| **3** | **Scope 1 Treatment** | `Case A (333.50)` vs `Case B Hybrid (2,043.79)` | **`15.11%`** | `12.97%` | **`1,154.04`** | `4,556.96 – 5,710.99` | **`REQ-01(a), REQ-03, REQ-04`** *(DG omission, LPG kg, HVAC gas refills)* |
| **4** | **Scope 3 Abatement** | `0%` vs `50%` recurring S3 cut | **`4.45%`** | `7.40%` | **`1,043.53`** | `4,035.19 – 5,078.72` | **`REQ-02(b), REQ-01(d)`** *(Commuting/Food/Waste baseline & policy)* |
| **5** | **Capital Goods (`Cat 2`)** | `685 const` / `863.2 flat` / `863.2 scaled` | **`1.29%`** | `1.54%` | **`394.20`** | `4,378.76 – 4,772.96` | **`REQ-02(b)`** *(Multi-year CapEx ledger & construction pipeline)* |
| **6** | **Grid EF (`EF0`)** | `0.710` to `0.919 tCO2e/MWh` | **`0.33%`** | `0.17%` | **`226.96`** | `4,434.25 – 4,661.21` | **`REQ-01(b), REQ-02(a)`** *(Primary CEA PDFs; note `2025` base swing is `1,039.96` before 90% PPA!)* |
| **7** | **Tree Placeholder (`S_exist`)** | `10` to `100 tCO2/yr` (`10×` range!) | **`0.03%`** | `0.04%` | **`90.00`** | `4,481.96 – 4,571.96` | **`REQ-07` & Time-1/Time-2 Field Census** *(Critical for Ch. 5 biomass RQ1/RQ4, negligible for 2040 deficit)* |

---

## 3. Recommended UPES Follow-Up Order (Driven Strictly by Variance Leverage)

If policy timing (`Reduction_Delay`) is treated as a scenario assumption while ordering pure **empirical UPES data requests**, UPES follow-up should target uncertainty strictly in this descending sequence:
1. **Priority 1 — `REQ-01(a)` + `REQ-03` + `REQ-04` (HVAC Refrigerants, DG Diesel, LPG — `15.1%` global variance; `1,710 tCO2e` in `2025`, `1,154 tCO2e` in delayed `2040`):** Resolving the `Case A vs Case B Hybrid` Scope 1 gap is the single highest-value historical accounting fix. Ask RISE/Estate for signed DG exclusion justification (`REQ-01a`) and Bidholi vs Kandoli `R-410A / R-32` refill + diesel burnt logs (`REQ-03/04`) first.
2. **Priority 2 — `REQ-06` & `REQ-02(a)` (Headcount Growth & Campus Meters — `16.4%` global variance; `1,661 tCO2e` OAT swing):** Obtain Bidholi-vs-Kandoli enrollment/staff counts (`FY23–25` + 5-yr admission cap) and UPCL campus meter splits so per-capita projections (`REQ-06`) and campus boundary isolation (`REQ-02a`) lock cleanly.
3. **Priority 3 — `REQ-01(d)` & `REQ-02(b)` (RISE CAP Timeline, Scope 3 Activity & Capital Goods — `66.1%` timing variance + `5.7%` S3/CapEx):** Request written Phase 2–3 CAP start/completion dates (`REQ-01d`) plus multi-year CapEx and student/staff commuting survey logs (`REQ-02b`).
4. **Priority 4 — `REQ-01(b)` + CEA PDF Verification (`0.33%` in `2040` PPA world, but `1,040 tCO2e` in `2025` base year):** Vital to reconcile UPES's `FY24–25` base inventory accurately (`0.710–0.919`), though largely neutralized long-term once `90%` Green PPA is achieved.
5. **Priority 5 (Parallel Academic Field Track) — `REQ-07` & Census (`0.03%` variance on net deficit):** Field tree measurements are **essential for dissertation Objectives 1–2 (`RQ1`, `RQ4`)**, yet even a `10×` swing (`10–100 tCO2/yr`) shifts `2040` net emissions by only `90 tCO2e/yr`. **Do NOT stall UPES utility follow-ups waiting on tree measurements, and vice versa.**
