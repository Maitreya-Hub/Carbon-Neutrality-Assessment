# Mentor Decision Memo: Treatment of Capital Goods (`Scope 3 Cat 2`) Across 2025–2060

**To:** Dr. Sanjay Bhutani, Dr. Balendu Shekhar Giri *(Dissertation Mentors)*  
**From:** Prabuddha Maitreya | **Status:** **`PROVISIONAL — NOT REAL DATA`** *(institution-wide Case A basis, `N0 = 18,638`)*  
**Full Output Data:** [PROVISIONAL_CapGoods_Comparison.csv](file:///d:/project2/deliverables/outputs/PROVISIONAL_CapGoods_Comparison.csv)

---

## 1. Issue Requiring Decision
In `UPES-GHG-Report 2024-25.pdf` (`p. 15, 17`), **Scope 3 Category 2 (`Capital Goods`)** rose `+129%` year-over-year in spend — jumping from **`507.30 tCO2e`** (`FY 2023–24`, `19.5%` of S3) to **`863.20 tCO2e`** (`FY 2024–25`, `25.6%` of S3) `[PUBLISHED]`. Unlike recurring food or commuter travel, capital construction/IT procurement is **lumpy**, creating three divergent long-run modeling choices that are NOT adjudicated by `Params_Scenarios.csv`.

| Option | Mathematical Rule (`2026–2060`) | Conceptual Basis |
| :--- | :--- | :--- |
| **Option 1 (`Web Constant 685`)** | `863.20` in `2025`; **`685.00 tCO2e/yr`** fixed thereafter | Equals exact 2-year historical mean: $(507.3 + 863.2)/2 = 685.25 \approx 685\text{ tCO}_2\text{e/yr}$ `[PUBLISHED/CALCULATED]` — treats `FY24–25` as a spike above steady maintenance CapEx. |
| **Option 2 (`Engine Flat 863.20`)** | **`863.20 tCO2e/yr`** held flat through `2060` | Holds reported base-year `FY24–25` institutional CapEx constant (zero expansion inflation, zero reversion to `FY23–24`). |
| **Option 3 (`Headcount-Scaled`)** | **$863.20 \times (1 + g)^{t - 2025}$** | Assumes capital additions (classrooms, IT, labs) expand proportionally with student/staff enrollment growth ($g$). |

---

## 2. Quantitative Impact Across `S0–S4` (`2040`, `2060` & Neutrality Probability, `NOT REAL DATA`)

*(Shown for `EF0 = 0.727` [CEA v20.0 nominal] and `0.9185` [implied GHG report EF]; full 5-EF sweep in CSV.)*

| CapGoods Option | Grid EF0 | Growth `g` | `SCEN-BAU` `2040` | `SCEN-E1` `2040` | `SCEN-E2 / COMB-ON` `2040` | `COMB-ON` `2060` Gross | `P(Neutral R=0)` | `P(Neutral Cap=2k Ext)` | `P(Neutral Scen-Ext)` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Opt 1: `685` after 2025** | `0.727` | `0.0%` | `5,743.44` | `4,722.46` | `2,159.55` | `2,099.42` | `0.0%` | **`28.3%`** (`26.8%` E2) | **`100.0%`** (`S4b`) |
| **Opt 2: `863.20` flat** | `0.727` | `0.0%` | `5,921.64` | `4,900.66` | `2,337.75` | `2,277.62` | `0.0%` | `0.0%` | `100.0%` (`S4b`) |
| **Opt 3: `863.20` scaled** | `0.727` | `0.0%` | `5,921.64` | `4,900.66` | `2,337.75` | `2,277.62` | `0.0%` | `0.0%` | `100.0%` (`S4b`) |
| **Opt 1: `685` after 2025** | `0.727` | `3.0%` | `8,565.88` | `6,975.23` | `2,982.30` | `4,664.97` | `0.0%` | `0.0%` | `100.0%` (`S4b`) |
| **Opt 2: `863.20` flat** | `0.727` | `3.0%` | `8,744.08` | `7,153.43` | `3,160.50` | `4,843.17` | `0.0%` | `0.0%` | `100.0%` (`S4b`) |
| **Opt 3: `863.20` scaled** | `0.727` | `3.0%` | `9,225.72` | `7,635.07` | `3,642.14` | `6,408.90` | `0.0%` | `0.0%` | `100.0%` (`S4b`) |
| **Opt 1: `685` after 2025** | `0.9185` | `0.0%` | `6,328.42` | `5,052.87` | `2,192.67` | `2,116.70` | `0.0%` | **`22.3%`** (`20.6%` E2) | `100.0%` (`S4b`) |
| **Opt 2: `863.20` flat** | `0.9185` | `0.0%` | `6,506.62` | `5,231.07` | `2,370.87` | `2,294.90` | `0.0%` | `0.0%` | `100.0%` (`S4b`) |
| **Opt 3: `863.20` scaled** | `0.9185` | `3.0%` | `10,137.10` | `8,149.84` | `3,693.74` | `6,457.53` | `0.0%` | `0.0%` | `100.0%` (`S4b`) |

*(Note: Under `SCEN-S1` [bio planting only], gross emissions equal `SCEN-BAU` above, with `-3.45 tCO2/yr` additional on-campus sink; `0.0%` reach neutrality on-campus under any option.)*

### Key Takeaways (No Option Pre-Selected)
1. **At `g = 0%` Growth:** Option 2 and Option 3 are mathematically identical, while **Option 1 (`685`)** trims annual emissions by **`178.20 tCO2e/yr`** (`2040`–`2060`) — just enough to lift **`22.3%–28.3%`** of `SCEN-COMB-ON` trials into neutrality under a `2,000 tCO2/yr` external removal cap (vs `0.0%` under `863.20`).
2. **At `g = 3.0%` Growth:** Option 3 (`scaled`) adds **`+481.64 tCO2e`** above Option 2 in `2040` (`+659.84 tCO2e` above Option 1) and **`+1,565.73 tCO2e`** above Option 2 by `2060` (`+1,743.93 tCO2e` above Option 1).
3. **Under On-Campus Rules (`R = 0`):** Zero options alter the qualitative outcome (`0.0%` on-campus neutrality everywhere).

---

## 3. Exact Institutional Data Required to Settle the Choice
1. **Multi-Year Capital Spend History (`FY 2019–20` to `FY 2024–25`, via `REQ-02(b)` / Finance):** Separating one-off campus building/infrastructure construction (`7.8%` of S3 in `FY24–25` vs `0.2%` in `FY23–24`) from recurring annual IT, lab, and furniture replacement.
2. **Bidholi vs. Kandoli CapEx Split (`REQ-02(b)` + `REQ-05`):** Confirming which campus hosted the `FY24–25` infrastructure build surge (`+129%`) and UPES's `2025–2035` Master Plan construction pipeline.
3. **Methodological Boundary Decision (Mentors):** Whether the Bidholi dissertation adopts **operational boundary accounting** (`ex-CapGoods` sensitivity) or retains **cradle-to-gate capital formation** (`863.20` base / multi-year amortized CapEx).
