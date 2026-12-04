# Task T1 (Revised): Provisional Carbon-Gap Analysis — UPES Bidholi Campus

**Status:** APPROVED WITH REVISIONS (Provisional until Bidholi-disaggregated GHG boundary & primary tree census)
**Inputs used:**
- User Research Brief & T1 Approval Revisions (FY2024–25 institutional benchmark ~8,271 tCO2e; itemised: grid electricity 4,197; refrigerants 1,203; LPG 491; diesel generators 371; air travel 92; vehicles 20; unitemised ~1,897 tCO2e; Scope 1 ~4.0%, Scope 2 ~55.3%, Scope 3 ~40.7%; campus area ~28 acres [web] vs ~40 acres [earlier docs] UNVERIFIED).
- `d:\project2\deliverables\Phase1_Framing_and_Logs.md`
- `d:\project2\Campus Tree Carbon Inventory & Net Carbon Balance — Project Plan, UPES Bidholi.pdf` (actual content: **Kaul, Mohren & Dadhwal, 2010**, *Mitig Adapt Strateg Glob Change* 15: 489–510, DOI: `10.1007/s11027-010-9230-5`).

---

## 1. Emissions Baseline & Bidholi Allocation Key Sensitivity

**Source audit of campus area & `0.64` share:** UPES online cites Bidholi at `28.15 acres` (~11.4 ha) and a low-quality web directory (`collegekikhoj.com`) cites combined UPES Bidholi + Kandoli at `~44 acres` (~17.8 ha), giving an area ratio `28.15 / 44 = 0.6398` (~`0.64`). Earlier UPES documents cite `~40 acres` (~16.2 ha) for Bidholi. **`28.15 acres`, `40 acres`, and `44 acres` are all `[UNVERIFIED against Estate Office CAD]`, and `0.64` is retained strictly as `[PLACEHOLDER ONLY]`.**

Because organizational boundary (Bidholi-only vs. Bidholi + Kandoli) is unverified, we test multiple transparent allocation keys ($f_{\text{Bidholi}}$) for $E_{\text{Bidholi}} = f_{\text{Bidholi}} \times 8,271.0$:

| Allocation Key | Share $f_{\text{Bidholi}}$ | Implied Bidholi $E_0$ ($\text{tCO}_2\text{e/yr}$) | Provenance / Status |
| :--- | :---: | :---: | :--- |
| **Area key (`28.15 / 44` low-quality web dir.)** | 0.64 | **5,293.44** | `[PLACEHOLDER ONLY; LOW-QUALITY WEB DIR: UNVERIFIED]` |
| **Floor-area key ($A_{\text{floor,Bid}} / A_{\text{floor,tot}}$)** | `[DATA REQUIRED]` *(sensitivity: 0.55–0.85)* | `4,549.05 – 7,030.35` | `[DATA REQUIRED from Estate Office]` |
| **Headcount key ($N_{\text{FTE,Bid}} / N_{\text{FTE,tot}}$)** | `[DATA REQUIRED]` *(sensitivity: 0.55–0.85)* | `4,549.05 – 7,030.35` | `[DATA REQUIRED from Registrar / HR]` |
| **Metered electricity key ($\text{kWh}_{\text{Bid}} / \text{kWh}_{\text{tot}}$)** | `[DATA REQUIRED]` | `[DATA REQUIRED]` | `[DATA REQUIRED from Facilities]` |
| **Arbitrary central placeholder** | **0.75** *(arbitrary)* | **6,203.25** | `[ASSUMED / ARBITRARY PLACEHOLDER]` |
| **Upper bound (100% Bidholi)** | 1.00 | **8,271.00** | `[ASSUMED / UPPER ENVELOPE]` |

---

## 2. Provisional Vegetation Annual Sequestration ($S_0$) — Placeholder

No usable field vegetation data exist. Per approved revision #4, existing-vegetation sequestration is set everywhere to the provisional placeholder:
- **Central:** **`25 tCO2/yr`** `[PLACEHOLDER — PROVISIONAL until census]`
- **Range:** **`6 – 83 tCO2/yr`** `[PLACEHOLDER — PROVISIONAL until census]`

*(Physical cross-check using `S = A_campus × f_canopy × r_seq` and Kaul et al. 2010 `CO2FIX` rates: Low `11.4 ha × 0.15 × 3.67 tCO2/ha/yr ≈ 6.3 tCO2/yr`; Central `13.8 ha × 0.25 × 7.33 tCO2/ha/yr ≈ 25.3 tCO2/yr`; High `16.2 ha × 0.35 × 14.67 tCO2/ha/yr ≈ 83.2 tCO2/yr` — rounded to `25 (6–83) tCO2/yr`.)*

---

## 3. Carbon-Gap Results (Provisional, $R_0 = 0$ On-Campus Definition)

> [!NOTE]
> The first and third rows below are **envelope bounds** (pairing extreme $S_0$ and extreme $E_0$), **not** likely cases. External verified removals $R_0 = 0\text{ tCO}_2\text{e/yr}$ `[DATA REQUIRED]`.

| Case / Bound | Emissions $E_0$ ($\text{tCO}_2\text{e/yr}$) | Sequestration $S_0$ ($\text{tCO}_2/\text{yr}$) | Offset % ($S_0 / E_0 \times 100$) | Carbon Gap $\text{Net}_0 = E_0 - S_0$ ($\text{tCO}_2\text{e/yr}$) |
| :--- | :---: | :---: | :---: | :---: |
| **Low-Offset Envelope Bound** ($S_{\text{low}}$ vs $E_{\text{high}}$) | 8,271.00 (`f=1.00`) | 6 `[PLACEHOLDER]` | **0.07%** | **8,265.00** |
| **Central Placeholder** ($S_{\text{central}}$ vs $E_{\text{arb=0.75}}$) | 6,203.25 (`f=0.75`, *arbitrary*) | 25 `[PLACEHOLDER]` | **0.40%** | **6,178.25** |
| **Area-Key Central Veg** ($S_{\text{central}}$ vs $E_{\text{area=0.64}}$) | 5,293.44 (`f=0.64`, *UNVERIFIED*) | 25 `[PLACEHOLDER]` | **0.47%** | **5,268.44** |
| **High-Offset Envelope Bound** ($S_{\text{high}}$ vs $E_{\text{low-area}}$) | 5,293.44 (`f=0.64`) | 83 `[PLACEHOLDER]` | **1.57%** | **5,210.44** |
| **Extended Allocation Sensitivity** ($S_{\text{central}}=25$ across $f=0.55–0.85$) | 4,549.05 – 7,030.35 | 25 `[PLACEHOLDER]` | **0.36% – 0.55%** | **4,524.05 – 7,005.35** |

---

## 4. Order-of-Magnitude Plantation Area to Close Gap (vs. Campus Area)

Using $A_{\text{needed}} = \text{Gap} / r_{\text{plantation}}$ with rates from **Kaul et al. (2010)** (`CO2FIX v3.1`, Dehradun & Terai):

| Plantation System (Kaul et al., 2010) | Rate ($\text{Mg C/ha/yr}$) | Rate ($\text{tCO}_2/\text{ha/yr}$) | $A_{\text{needed}}$ Low Gap `5,210.44` (ha) | $A_{\text{needed}}$ Central Gap `6,178.25` (ha) | $A_{\text{needed}}$ High Gap `8,265.00` (ha) | Multiple of Campus Area (`11.4–16.2 ha`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Native Sal (*S. robusta*, Dehradun)** | 1.0 | 3.67 | 1,421.03 | 1,684.98 | 2,254.09 | **88× – 198×** |
| **Teak (*T. grandis*)** | 2.0 | 7.33 | 710.51 | 842.49 | 1,127.05 | **44× – 99×** |
| **Eucalyptus (*E. tereticornis*, 9-yr 1st rot.)*** | 6.0 | 22.00 | 236.84 | 280.83 | 375.68 | **15× – 33×** |
| **Poplar (*P. deltoides*, 9-yr 1st rot.)*** | 8.0 | 29.33 | 177.63 | 210.62 | 281.76 | **11× – 25×** |

*\*Short-rotation rates (`6–8 Mg C/ha/yr`) apply only to dense commercial stands during years 1–9 before saturation (Kaul et al., 2010, p. 505).*
**Plain finding:** Existing vegetation offsets **~0.07%–1.57%** (central **~0.40%**) of campus emissions; closing the gap via planting alone is physically impossible on campus (`11×–198×` campus area required).
