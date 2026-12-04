# Phase 5: Wood-Density Database & Vegetation Allometry Framework
**Project:** Carbon Neutrality Analysis of the UPES Bidholi Campus (Dehradun, India)  
**Purpose:** Lock vegetation-type-specific biomass models, replace provisional Phase 4 wood densities with verified **Global Wood Density Database (GWDD)** values (`g/cm³`), document the 4-tier lookup hierarchy, list all remaining unverified taxa/coefficients, and eliminate every prior-survey methodological defect.  
**Data Status Flag:** Species table (`Phase5_Wood_Density_Database.csv`) covers the **36 expected campus species** (`EXPECTED LIST - NOT DATA`) pending the 1-day pilot walk and Time-1 census.

---

## 1. Wood-Density Framework & GWDD Replacement (`g/cm³`)

### 1.1 Units & Source Standard
- **Strict unit:** Oven-dry mass per fresh green volume ($\rho$, **`g/cm³`**), matching Chave et al. (2014) Eq. 4 input requirements. Any literature figure published in $\text{kg/m}^3$ (e.g., `672 kg/m³`) is converted by dividing by `1,000` (`0.672 g/cm³`).
- **Primary database & `UNVERIFIED-PRIMARY` status:** **Global Wood Density Database (GWDD)** — Zanne et al. (2009) / Chave et al. (2009), Dryad Digital Repository (`DOI: 10.5061/dryad.234`) `[LITERATURE: Zanne et al., 2009]`. **CRITICAL AUDIT NOTE:** All 31 dicot wood densities currently populated in [Phase5_Wood_Density_Database.csv](file:///d:/project2/deliverables/Phase5_Wood_Density_Database.csv) are flagged **`UNVERIFIED-PRIMARY`** because they reflect interim web-snippet/secondary records rather than direct line-by-line extraction from the primary Dryad GWDD file. Once the user uploads the Dryad GWDD file, each species row will be directly matched and stamped with its exact `Dryad_Match_Level_Actual` (`Species` / `Genus` / `Family` / `Tropical Asia default`) and `Dryad_Region_Subset_Actual` (`India` / `Tropical Asia` / `Global`).
- **Provisional cross-check record:** Local Dehradun values (`Sharma et al., 2016`; `Kaul et al., 2010`) are retained in a separate `Local_Dehradun_or_Lit_WD_g_cm3` column strictly for post-Dryad sensitivity comparison.

### 1.2 Four-Tier GWDD Lookup Hierarchy
Following **Chave et al. (2014, p. 3180)** (whose global validation resolved `59%` of stems via direct/species match, `26%` species, `13%` genus, and `2%` family fallback):

| Tier | Match Level Code | Rule | Uncertainty Treatment in Monte Carlo (Phase 9) |
| :--- | :--- | :--- | :--- |
| **Tier 1** | `Species_GWDD` | Exact accepted binomial match in GWDD (`Tropical Asia` subset prioritized if multi-continent spread is large). | Sample across intraspecific GWDD `[min, max]` or species `SD` (`±10–15%`). |
| **Tier 2** | `Genus_GWDD` | Arithmetic mean across all GWDD species in the same genus (used if a newly recorded census species is absent from GWDD). | Inflate `SD` to genus-level empirical dispersion (`±15–20%` `[ASSUMED — verify on CSV]`). |
| **Tier 3** | `Family_GWDD` | Arithmetic mean across all GWDD records in the same botanical family. | Inflate `SD` to family dispersion (`±20–25%`). |
| **Tier 4** | `Regional_Default_TropicalAsia` | **`0.57 g/cm³`** — Tropical Asia regional mean (`[LITERATURE: Chave et al., 2009; Reyes et al., 1992]`). | Wide bounded range (`0.35–0.85 g/cm³`); flag tree for increment/wood-literature check. |

### 1.3 Species Where Wood Density Remains `UNVERIFIED-PRIMARY`
1. **ALL 31 Dicot Taxa (`UNVERIFIED-PRIMARY` — Direct Dryad File Pending):** All 31 woody dicot species in [Phase5_Wood_Density_Database.csv](file:///d:/project2/deliverables/Phase5_Wood_Density_Database.csv) currently carry **`UNVERIFIED-PRIMARY`** interim values until matched directly inside the uploaded `GlobalWoodDensityDatabase.xls` (`10.5061/dryad.234`), recording matched level (`Species` / `Genus` / `Family`) and regional subset (`Tropical Asia` / `India` / `Global`).
2. **Eight Dicots with High Spread or Interim-GWDD-vs-Dehradun Divergence (Priority Dryad Check):**
   - *Vachellia nilotica* (`0.86` GWDD vs. `0.660` Sharma et al. 2016 Mohand Dehradun; spread `0.65–0.86`).
   - *Eucalyptus tereticornis* (`0.83` mature GWDD vs. `0.716` Sharma et al. 2016 vs. `0.495` Kaul et al. 2010 — juvenile/short-rotation wood is substantially lighter than mature heartwood).
   - *Shorea robusta* (`0.72` GWDD vs. `0.672` Kaul et al. 2010 / Haripriya 2000).
   - *Terminalia arjuna* (`0.68` GWDD vs. `0.620` Sharma et al. 2016 Mohand).
   - *Tectona grandis* (`0.60` GWDD vs. `0.643` Kaul et al. 2010).
   - *Ficus benjamina* (`0.46` compiled mean vs. `0.42–0.65` entry spread).
   - *Neolamarckia cadamba* (`0.33–0.36` entries across *Anthocephalus* synonyms).
   - *Leucaena leucocephala* (`0.64` point entry; wide `0.45–0.84` global range).
3. **Five Non-Dicot Taxa (`N/A` — GWDD Dicot Density Must NEVER Be Applied):**
   - Palms: *Roystonea regia*, *Phoenix dactylifera* (`N/A_Palm`; reject Nandal et al. 2026 erroneous `0.82 g/cm³` assignment to *R. regia*).
   - Bamboo: *Dendrocalamus strictus*, *Bambusa vulgaris* (`N/A_Bamboo`).
   - Climber: *Ficus pumila* (`N/A_Area`).
4. **Unobserved Field Species & Earlier-Survey Check:** Any additional woody species encountered during the 1-day pilot walk, Time-1 census, or uploaded earlier class survey (`DG-05`) are currently `UNVERIFIED` and will be mapped through Tiers 1–4 before Phase 6.
5. **Permanently Rejected Anomalous Literature Densities (Nandal et al., 2026 Table 2):** *Ficus benghalensis* (`0.20`), *Grevillea robusta* (`0.30`), *Populus deltoides* (`0.63`), and *Roystonea regia* (`0.82`).

---

## 2. Vegetation-Type-Specific Allometric Equations & Decision Tree

### 2.1 Master Decision Tree
```text
Field Record (Z01–Z09)
  ├─ Dead_Standing / Snag ──────────────▶ Separate Necromass Pool (Wood volume × decay class × ρ; NOT live sequestration)
  ├─ Climber / Shrub / Hedge / Turf ────▶ Eq. (8) Area-Based Cover/Quadrat Factor × m²  [Factors DATA REQUIRED]
  ├─ Bamboo Clump (Poaceae) ────────────▶ Eq. (7) Culm-Based Model (Kaushal 2022 / 2016 / Yuen 2017) [PDFs REQUIRED]
  ├─ Palm (Arecaceae) ──────────────────▶ Eq. (6) Palm-Specific Model (Goodman et al., 2013) [PDF REQUIRED]
  └─ Woody Dicot / Conifer
        ├─ DBH < 5.0 cm (Sapling Stratum) ─▶ Eq. (5) Young-Tree Sensitivity (Nogueira Jr 2014 Eq. 5); report separately
        └─ DBH >= 5.0 cm (Tree_Main)
              ├─ Forked below 1.30 m ──────▶ Sum Eq. (1) across all stems >= 5 cm + Eq. (4) D_eq sensitivity
              ├─ Reliable H measured ──────▶ Eq. (1) PRIMARY: Chave et al. (2014) Eq. 4
              └─ Broken top / No H ────────▶ Eq. (2) Chave et al. (2014) Eq. 7 (bioclimatic E)
```

### 2.2 Numbered Equations & Parameter Governance

#### Eq. (1) — Primary Woody Tree Model (`EQ-01`, Chave et al., 2014 Eq. 4, p. 3180)
$$\text{AGB}_i = 0.0673 \times \left(\rho_i \, D_i^2 \, H_i\right)^{0.976}$$
- **Inputs & units:** $\rho_i$ = wood density (`g/cm³`), $D_i$ = DBH at `1.30 m` (`cm`; valid calibration range `5–212 cm`, `n = 4,004` trees across 58 sites), $H_i$ = total tree height (`m`).
- **Output & units:** $\text{AGB}_i$ = oven-dry aboveground biomass (`kg/tree`; divide by `1,000` for `t DM` = `Mg DM`).
- **Uncertainty:** Residual standard error $\sigma = 0.357$; single-tree CV `56.5%`, plot-level CV `5–10%` at `1 ha`; global bias `+5.31%` (note `-20%` negative bias documented for giant trees `>30 Mg`, `Chave et al., 2014, p. 3180`) `[LITERATURE: Chave et al., 2014]`.

#### Eq. (2) — Height-Independent Woody Model (`EQ-02`, Chave et al., 2014 Eq. 7, p. 3183)
$$\text{AGB}_i = \exp\!\left[-1.803 - 0.976\,E + 0.976\,\ln(\rho_i) + 2.673\,\ln(D_i) - 0.0299\,(\ln D_i)^2\right]$$
- **Site stress factor:** $E = (0.178\,\text{TS} - 0.938\,\text{CWD} - 6.61\,\text{PS}) \times 10^{-3}$, where $\text{TS}$ is temperature seasonality, $\text{CWD}$ is climatic water deficit, and $\text{PS}$ is precipitation seasonality (`[DATA REQUIRED — extract gridded E for UPES Bidholi 30.41° N, 77.97° E in Phase 6]`). Residual error $\sigma = 0.413$.
- **Use:** Applied to trees with damaged/obscured crowns (`Crown_Intact = N` or `Height_Reliable = N`) and as a structural sensitivity check against Eq. (1).

#### Eq. (3) — Sensitivity Models for Woody Trees (`EQ-02` / `EQ-03`)
Used **only** in multi-model structural uncertainty bands (Phase 6/9), never as replacement for Eq. (1):
1. **Chave et al. (2005)** Tropical Dry & Moist forest equations (`DOI: 10.1007/s00442-005-0100-x`): verify exact dry-forest $(\ln D)^3$ coefficient (`-0.0281`) from original Chave 2005 PDF (`Salunkhe et al., 2023` misprinted it as `-0.281` on p. 4).
2. **Nogueira Junior et al. (2014) Eq. 5** (p. 4–5, young open-grown restoration trees, $n=60$, `D = 2–33 cm`, `H = 2.7–15.8 m`, $\rho = 0.23–0.61\text{ g/cm}^3$):
   $$\ln(\text{AGB}_i) = -1.305 + 1.055\,\ln(D_i^2) + 0.340\,\ln(H_i) + 1.077\,\ln(\rho_i)$$
   *(Note: published as `log` referring to natural log `ln`, without printed Baskerville back-transformation correction $\exp(\sigma^2/2)$; Brazilian calibration — sensitivity check only for young open-grown avenue/campus trees.)*
3. **Brown et al. (1989)** (`AGB = 34.4703 - 8.0671 D + 0.6589 D^2`): strictly a benchmark comparison against older Indian campus studies (`Sharma et al., 2021`; `Rawat et al., 2025`), because it omits $\rho$ and $H$.
4. **Rejected models:** Sharma et al. (2016) cylindrical volume (`EQ-04`) and Kothari et al. (2025) imperial/metric hybrid rule (`EQ-05`).

#### Eq. (4) — Multi-Stem & Forked-Below-1.30 m Aggregation (`Nogueira Junior et al., 2014, p. 2`)
- **Primary method:** Sum Eq. (1) across every live stem $k$ with $D_k \ge 5.0\text{ cm}$ at `1.30 m`: $\text{AGB}_{\text{tree}} = \sum_{k=1}^{m} \text{AGB}(D_k, H_{\text{tree}}, \rho_i)$.
- **Sensitivity metric ($D_{\text{eq}}$):** $D_{\text{eq}} = \sqrt{\sum_{k=1}^{m} D_k^2}$ (for basal-area summary and young-tree sensitivity check).

#### Eq. (5) — Saplings (`1.0 <= DBH < 5.0 cm`, `Size_Stratum = Sapling`)
- Reported strictly as a **separate stratum** so Eq. (1) is never extrapolated below its `D >= 5.0 cm` calibration bound.
- Estimate sapling AGB provisionally via **Nogueira Junior et al. (2014) Eq. 5** (`D = 2.0–4.9 cm` inside its `2–33 cm` range; `D = 1.0–1.9 cm` flagged outside calibration) and evaluate local Himalayan sapling/shrub equations if needed before Phase 6.

#### Eq. (6) — Palms (*Roystonea regia*, *Phoenix dactylifera*, etc. — `EQ-06`)
- **Model family:** **Goodman et al. (2013)** (*Forest Ecology and Management* 310: 994–1004, `DOI: 10.1016/j.foreco.2013.09.045`, `n = 136` harvested arborescent palms), which estimates palm dry $\text{AGB}$ (`kg`) from stem height ($H_{\text{stem}}$, `m`) and stem diameter at `1.30 m` (`D`, `cm`).
- **Status:** **`EXACT EQUATION COEFFICIENTS UNVERIFIED — upload Goodman et al. (2013) PDF before Phase 6`** (`DG-09` / `R-06`). Family-level vs. genus-level palm equations will be applied and spread reported once PDF tables are verified.

#### Eq. (7) — Bamboo Clumps (*Dendrocalamus strictus*, *Bambusa vulgaris* — `EQ-07`)
- **Clump scaling equation:**
  $$\text{AGB}_{\text{clump}} = \sum_{a} N_{\text{culms},a} \times \overline{\text{AGB}}_{\text{culm}}(D_{\text{culm}}, H_{\text{culm}}, a)$$
  Where $N_{\text{culms},a}$ is counted live culms by age class $a$ (current-year vs. older culms) and $\overline{\text{AGB}}_{\text{culm}}$ is estimated from the 10-culm stratified DBH/height subsample (`Phase 3 §5`).
- **Source models:** **Kaushal et al. (2022)** (*Scientific Reports*, `DOI: 10.1038/s41598-022-11394-3`, seven Indian bamboo species in the western Himalayan foothills), **Kaushal et al. (2016)** (`DOI: 10.1016/j.chnaes.2016.07.003`, *D. strictus* in Doon Valley), and **Yuen et al. (2017)** (`DOI: 10.1016/j.foreco.2017.01.017`).
- **Status:** **`EXACT CULM COEFFICIENTS UNVERIFIED — upload Kaushal et al. (2016), Kaushal et al. (2022), and Yuen et al. (2017) PDFs before Phase 6`**.

#### Eq. (8) — Climbers, Hedges, Shrubs & Turf (`Area_Based`)
$$\text{AGB}_{\text{patch}} = A_{\text{patch}} \times 10^{-4} \times B_{\text{lit}}$$
Where $A_{\text{patch}}$ is measured cover area (`m²`) and $B_{\text{lit}}$ is literature dry biomass density (`t DM/ha`) `[Factors DATA REQUIRED]`. Managed turfgrass (`Z01–Z09`) is reported strictly as a separate sensitivity note unless direct SOC change is measured, because mown grass exports/decomposes clip biomass annually and approaches zero net annual stock gain.

---

## 3. Belowground Biomass (`BGB`), Carbon Fraction (`CF`), Stock vs. Sequestration

#### Eq. (9) — Belowground Biomass (`EQ-08`)
$$\text{BGB}_i = R\!:\!S \times \text{AGB}_i$$
- **Central parameter & exact source locations:** **$R\!:\!S = 0.25$** (`[LITERATURE: Nogueira Junior et al., 2014, p. 5, destructive harvest R:S = 0.25]`), evaluated alongside two forest meta-analyses:
  - **Mokany et al. (2006)** (*Global Change Biology* 12: 84–96, `DOI: 10.1111/j.1365-2486.2005.001043.x`, **Tables 1–2, pp. 87–91**; exact sub-table row verification `UNCONFIRMED — upload PDF`): tropical/subtropical forest factors **`0.205`** ($\text{AGB} \le 125\text{ Mg ha}^{-1}$) and **`0.235`** ($\text{AGB} > 125\text{ Mg ha}^{-1}$).
  - **Cairns et al. (1997)** (*Oecologia* 111: 1–11, `DOI: 10.1007/s004420050201`, **Table 3, p. 8**, exponential $\text{RBD}$ regressions from $\ln(\text{ABD})$, stand age & latitude): exact intercept/slope coefficients **`UNCONFIRMED — upload PDF`**.
  - **Indian campus/dry-forest benchmark:** `0.26` (`Salunkhe et al., 2023`; `Nandal et al., 2026`).
- **Applicability to open-grown, pruned urban/campus trees:** **No — neither Mokany et al. (2006) nor Cairns et al. (1997) was calibrated on open-grown, pruned, or pavement-constrained urban trees.** Both synthesized closed-canopy natural and managed upland/tropical forest stands. Open-grown trees allocate proportionally more biomass to wide structural crowns (`38%` branch mass in `Nogueira Junior et al., 2014`) and experience altered lateral rooting near buildings/pavements. Consequently, Phase 6 & Phase 9 treat **$R\!:\!S \in [0.20,\, 0.28]$** strictly as a bounded sensitivity range around `0.25`, rather than assuming closed-forest R:S ratios are exact for campus stems.

#### Eq. (10) — Biomass to Carbon & $\text{CO}_2$ Stock (`EQ-09`, `EQ-10`)
$$C_{\text{stock},i} = \frac{\text{AGB}_i + \text{BGB}_i}{1000} \times \text{CF} \quad [\text{t C}]$$
$$\text{CO}_{2,\text{stock},i} = C_{\text{stock},i} \times \frac{44}{12} \quad [\text{tCO}_2]$$
- **Carbon Fraction ($\text{CF}$):** **`0.47`** central (`[LITERATURE: IPCC 2006 Vol. 4 Ch. 4]`), tested across **`0.45–0.50`** (`Negi et al., 2003`; `0.475` in `Salunkhe et al., 2023` & `Upadhyay et al., 2025`; `0.50` in `Kaul et al., 2010` & `Nandal et al., 2026`).
- **Prohibited parameter:** `0.58` soil organic matter (SOM) factor (`Arul Pragasan & Karthick, 2013`) is permanently **excluded**.

#### Eq. (11) — Annual Carbon Sequestration (`tCO2/yr`, Strict Separation from Stock)
$$\Delta C_{\text{seq},i} = \frac{C_{\text{stock},i}(t_2) - C_{\text{stock},i}(t_1)}{(t_2 - t_1)/365.25} \times \frac{44}{12} \quad [\text{tCO}_2\text{/yr}]$$
- **Track B (if deadline $\ge$ Feb 2028):** Computed directly from 12-month Time-1 → Time-2 census remeasurement (`Eq. 11`) plus `~100`-tree dendrometer increments.
- **Track A fallback (if deadline $<$ Feb 2028):** Computed from species/cohort dynamic growth curves (`Kaul et al., 2010` CO2FIX v3.1 net annual C flux + campus planting/mortality balance), tagged `[LITERATURE FALLBACK]`. **Never** computed as $\text{CO}_{2,\text{stock}} / \text{age}$.
