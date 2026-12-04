# T4 (Revised): Multi-Criteria Species Scoring & Campus Planting Recommendations
**Project:** Carbon Neutrality Analysis of the UPES Bidholi Campus (Dehradun, India)  
**Purpose:** Evaluate candidate tree, bamboo, and palm species using a 12-criterion weighted rubric separating **Carbon Score** from **Campus Suitability Score**, testing rank stability via **5,000-trial Monte Carlo weight perturbation**, incorporating **disease/pest & Indian invasive-species checks**, and stating strict governance rules.  
**Provenance & Verification Flags:**
- Wood densities (`g/cm³`) are `[INTERIM GWDD WEB/LIT — UNVERIFIED-PRIMARY]` until matched in the uploaded Dryad GWDD file (`10.5061/dryad.234`).
- Per-species single-tree campus sequestration rates ($\text{tCO}_2\text{/tree/yr}$) are **`DATA REQUIRED`** (forest-stand rates from Kaul et al., 2010 are reported per hectare `Mg C/ha/yr`, not per open-grown urban stem).
- Rubric scores and weights are `[ASSUMED MCDA RUBRIC]`; Monte Carlo rank stability is `[CALCULATED: 5,000 trials]`.

> [!IMPORTANT]
> **Governance Guardrails (Mandatory):**
> 1. **No Removal of Existing Palms or Trees:** Low scores below apply **exclusively to selecting new species for future campus planting**. Existing healthy campus palms (*Roystonea regia*, *Phoenix dactylifera*) and ornamentals (*Ficus benjamina*, etc.) **must NOT be removed or felled**.
> 2. **Mandatory Local Expert Review Before Planting:** Before any species list or nursery order is finalized, this selection matrix **must be reviewed and signed off by a local Dehradun forestry/botanical expert (Forest Research Institute [FRI] Dehradun, Uttarakhand Forest Department, or University Horticulturist)** to validate soil/drainage matching and clonal disease resistance.

---

## 1. Scoring Framework: Separated Carbon vs. Suitability Sub-Indices

Each species is scored `1` (poor/high risk) to `5` (optimal) across **12 criteria**:
- **Carbon Score (`40%` of total, rescaled `1.00–5.00`):**
  $$\text{Carbon Score}_i = \frac{s_{i,4} + s_{i,5} + s_{i,6} + s_{i,7}}{4}$$
  Combines Growth/Sequestration potential (`C4`), Mature Biomass (`C5`), Wood Density (`C6`, `UNVERIFIED-PRIMARY`), and Carbon Longevity (`C7`).
- **Campus Suitability Score (`60%` of total, rescaled `1.00–5.00`):**
  $$\text{Suitability Score}_i = \frac{0.10(s_{i,1} + s_{i,2} + s_{i,3} + s_{i,8}) + 0.05(s_{i,9} + s_{i,10} + s_{i,11} + s_{i,12})}{0.60}$$
  Combines Native Status (`C1`), Dehradun Climate/Soil Fit (`C2`), Field Survival (`C3`), Low Water Demand (`C8`), Non-Invasiveness (`C9`, `5%`), Low Maintenance (`C10`, `5%`), Root/Infrastructure Safety (`C11`, `5%`), and Biodiversity/Co-benefits (`C12`, `5%`).
- **Combined Baseline Score (`1.00–5.00`):**
  $$\text{Total MCDA}_i = 0.40 \times \text{Carbon Score}_i + 0.60 \times \text{Suitability Score}_i$$

**Hard Exclusion / Site Gates:**
- **Invasive Alien Gate (`C9 = 1`):** Disqualified from new planting regardless of growth rate.
- **Building Setback Gate (`C11 = 1`):** Prohibited within `10 m` of foundations, storm drains, or paved roads.

---

## 2. Species Matrix: Carbon vs. Suitability, Per-Tree Flux & 5,000-Trial Monte Carlo Rank Stability

*Monte Carlo Protocols (`n = 5,000` trials, `Seed = 20261203`):*
- **Weight-Only Perturbation:** Weights `w_1..w_12` uniformly perturbed `±50%` (`[0.5x, 1.5x]`) and re-normalized to `1.0`.
- **Joint Weight + Score (`±1`) Perturbation:** Simultaneously perturbs `w_1..w_12` (`±50%`) **AND** perturbs every integer criterion score $s_{i,j}$ independently by $\delta \in \{-1, 0, +1\}$ (clamped to `[1, 5]`), testing sensitivity to rubric scoring judgment.

| Species (`Code`) | Origin (`Veg_Type`) | Interim GWDD `ρ` (`g/cm³`) `[UNVERIFIED-PRIMARY]` | `tCO2/tree/yr` | Carbon Score (`C4–C7`) | Suitability Score (`C1–3,8–12`) | Base Total | Weight-Only Mean Rank (`Top-5 %`) | Joint `W±50% & S±1` Mean Rank (`Range`) | Joint Top-5 Stability (`% runs`) | Gate / Site Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Syzygium cumini** (`SP-SYZ-CUM`) | `Native_Uttarakhand` | `0.650` | `DATA REQUIRED` | **4.50** | **4.50** | **4.50** | `1.24` (**100.0%**) | **3.80** (`1–13`) | **75.2%** | **Tier 1 Robust Core** |
| **Dalbergia sissoo** (`SP-DAL-SIS`) | `Native_Uttarakhand` | `0.680` | `DATA REQUIRED` | **4.25** | **4.58** | **4.45** | `2.14` (**100.0%**) | **4.24** (`1–14`) | **69.8%** | **Tier 1 Conditional** *(Well-drained soil + FRI-DS-14 ONLY — dieback §3)* |
| **Azadirachta indica** (`SP-AZA-IND`) | `Native_India` | `0.660` | `DATA REQUIRED` | **4.25** | **4.50** | **4.40** | `3.29` (**96.7%**) | **4.76** (`1–13`) | **62.9%** | **Tier 1 Robust Core** |
| **Cassia fistula** (`SP-CAS-FIS`) | `Native_Uttarakhand` | `0.710` | `DATA REQUIRED` | **3.75** | **4.75** | **4.35** | `4.45` (**76.8%**) | **6.16** (`1–13`) | **45.2%** | **Tier 1 Compact Avenue Core** |
| **Ficus religiosa** (`SP-FIC-REL`) | `Native_Uttarakhand` | `0.443` | `DATA REQUIRED` | **4.25** | **4.33** | **4.30** | `5.94` (`52.0%`) | **6.90** (`1–14`) | **34.8%** | **Tier 2 — Open Ground `>=10 m` Setback** (`C11=1`) |
| **Albizia lebbeck** (`SP-ALB-LEB`) | `Native_Uttarakhand` | `0.600` | `DATA REQUIRED` | **4.00** | **4.42** | **4.25** | `7.64` (`3.6%`) | **6.41** (`1–14`) | **42.2%** | **Tier 1 Shade & N-Fixer** *(Native/Non-Invasive in India)* |
| **Dendrocalamus strictus** (`SP-DEN-STR`) | `Native_Uttarakhand` (`Bamboo`) | `N/A (Bamboo)` | `DATA REQUIRED` | **4.00** | **4.42** | **4.25** | `7.72` (`19.4%`) | **6.84** (`1–13`) | **36.9%** | **Tier 1 Perimeter/Slope Stabilization** |
| **Terminalia arjuna** (`SP-TER-ARJ`) | `Native_India` | `0.680` | `DATA REQUIRED` | **4.50** | **4.08** | **4.25** | `7.67` (`17.8%`) | **6.86** (`1–14`) | **36.2%** | **Tier 1 Wide Buffer / Drainage Edge** |
| **Phyllanthus emblica** (`SP-PHY-EMB`) | `Native_Uttarakhand` | `0.680` | `DATA REQUIRED` | **3.50** | **4.75** | **4.25** | `7.57` (`19.8%`) | **7.10** (`1–14`) | **33.4%** | **Tier 1 Compact Courtyard/Orchard** |
| **Bauhinia variegata** (`SP-BAU-VAR`) | `Native_Uttarakhand` | `0.650` | `DATA REQUIRED` | **3.50** | **4.67** | **4.20** | `9.56` (`0.3%`) | **7.60** (`1–14`) | **28.3%** | **Tier 1 Small-Footprint Utility-Safe Edge** |
| **Shorea robusta** (`SP-SHO-ROB`) | `Native_Uttarakhand` | `0.720` | `DATA REQUIRED` | **4.25** | **4.17** | **4.20** | `8.94` (`13.5%`) | **8.52** (`1–14`) | **18.7%** | **Tier 2 Undisturbed Forest/Slope Patch Only** |
| **Toona ciliata** (`SP-TOO-CIL`) | `Native_Uttarakhand` | `0.380` | `DATA REQUIRED` | **3.50** | **4.42** | **4.05** | `11.85` (`0.0%`) | **8.92** (`1–15`) | **16.5%** | **Tier 2 Mixed Stand** *(Shoot borer risk §3)* |
| **Eucalyptus tereticornis** (`SP-EUC-TER`) | `Exotic` | `0.830` *(Kaul `0.495`)* | `DATA REQUIRED` | **4.25** | **2.67** | **3.30** | `13.38` (`0.0%`) | **13.62** (`5–17`) | **0.0%** | **EXCLUDED FOR NEW PLANTING (Water/Allelopathy/Gall Wasp)** |
| **Leucaena leucocephala** (`SP-LEU-LEU`) | `Exotic` (Invasive) | `0.640` | `DATA REQUIRED` | **3.25** | **3.25** | **3.25** | `13.65` (`0.0%`) | **14.05** (`9–17`) | **0.0%** | **DISQUALIFIED (ENVIS/NBAP Invasive Gate `C9=1`)** |
| **Ficus benjamina** (`SP-FIC-BJM`) | `Exotic` | `0.460` | `DATA REQUIRED` | **3.25** | **2.83** | **3.00** | `14.97` (`0.0%`) | **14.73** (`10–17`) | **0.0%** | **DO NOT EXPAND (Keep Existing; Root Conflict `C11=1`)** |
| **Roystonea regia** (`SP-ROY-REG`) | `Exotic` (`Palm`) | `N/A (Palm)` | `DATA REQUIRED` | **2.50** | **2.92** | **2.75** | `16.04` (`0.0%`) | **15.87** (`12–17`) | **0.0%** | **KEEP EXISTING PALMS; Avoid for New Carbon Planting** |
| **Populus deltoides** (`SP-POP-DEL`) | `Exotic` | `0.370` | `DATA REQUIRED` | **2.75** | **2.33** | **2.50** | `16.96` (`0.0%`) | **16.60** (`13–17`) | **0.0%** | **EXCLUDED FOR NEW PLANTING (9-Yr Rotation & Water)** |

### Key Finding from Separation & Joint Monte Carlo Sensitivity
- **How `±1` Score Perturbation Changes the Top Tier:** Under weight-only uncertainty, Ranks `1–4` (`Syzygium`, `Dalbergia`, `Azadirachta`, `Cassia`) lock `76.8–100%` Top-5. Adding `±1` integer judgment error on every score compresses the middle native cluster — lifting *Albizia lebbeck* (`42.2%`), *Dendrocalamus strictus* (`36.9%`), *Terminalia arjuna* (`36.2%`), and *Phyllanthus emblica* (`33.4%`) into frequent Top-5 rotation — **yet *Syzygium cumini* (`75.2%`), *Dalbergia sissoo* (`69.8%`), and *Azadirachta indica* (`62.9%`) remain the Top-3 core**, while **all 5 exotic/palm options remain locked in Ranks `13–17` (`0.0%` Top-5)**.
- **Why Carbon Score Alone Fails:** *Eucalyptus tereticornis* matches *Dalbergia* and *Azadirachta* on **Carbon Score (`4.25`)**, yet collapses on **Suitability (`2.67`)** due to groundwater draw, understory allelopathy, and gall-wasp susceptibility.

---

## 3. Disease, Pest & Indian Invasive-Species Audit

| Taxon | Indian Invasive Status Check | Major Regional Disease / Pest Risk (North India / Uttarakhand) | Mitigation / Planting Rule |
| :--- | :--- | :--- | :--- |
| ***Dalbergia sissoo*** | Indigenous Uttarakhand/Doon Valley (`Non-invasive`) | **HIGH RISK — North Indian Shisham Dieback & Wilt:** *Fusarium solani* (root rot/wilt) and *Lasiodiplodia theobromae* (*Botryodiplodia*, stem canker/dieback), severely triggered by waterlogging and heavy clay soils (`FRI Dehradun`). | **Mandatory condition:** Plant ONLY on well-drained gravelly/sandy-loam slope blocks (`Z05/Z08`), avoid stagnant lawn depressions, and source **wilt-tolerant clones (e.g., *FRI-DS-14*)**. Note: if dieback risk is unmitigated (`C3` drops `5 -> 3`), campus core shifts to *Syzygium*, *Azadirachta*, *Cassia*, and *Albizia*. |
| ***Albizia lebbeck*** | **Indigenous to the Indian subcontinent (`Non-invasive` in India; mainland India, Himalayan foothills & Andaman Islands).** **Citable Source:** Rojas-Sandoval, J., Datiles, M. J., & Acevedo-Rodríguez, P. (2022), *Albizia lebbeck* (Indian siris), *CABI Compendium*, `DOI: 10.1079/cabicompendium.4008` ([link](https://doi.org/10.1079/cabicompendium.4008)). *(Behaves invasively only outside Asia in Florida, South Africa & Caribbean — NOT an alien invasive in Dehradun.)* | Moderate pod-borer / defoliator & brittle limb drop in severe windstorms; heavy dry-season pod/leaf litter. | Approved as Tier-1 native N-fixing canopy for wide open zones (`Z03/Z05/Z08`); keep away from storm-drain inlets. |
| ***Leucaena leucocephala*** | **INVASIVE ALIEN IN INDIA** (documented aggressive environmental weed in **ENVIS / NBAP** Indian assessments; outcompetes native edge flora). | Psyllid (*Heteropsylla cubana*) defoliation risk. | **DISQUALIFIED (`C9=1`)** from planting; consider phased native replacement on perimeter thickets. |
| ***Eucalyptus tereticornis*** | Exotic (`Watch` — high resource competition/allelopathy). | **HIGH PEST RISK:** Invasive Australian gall wasp (*Leptocybe invasa*, reported across Indian plantations by **IFGTB-ENVIS / FAO**). | **Excluded** from new campus planting. |
| ***Toona ciliata*** | Indigenous Uttarakhand (`Non-invasive`). | **MODERATE–HIGH PEST RISK:** Red cedar shoot borer (*Hypsipyla robusta*) bores tender apical buds in open pure stands, causing bushy multi-forked crowns. | Plant **strictly in mixed-species understory/shade stands**, never pure monoculture blocks. |
| ***Syzygium cumini*, *Azadirachta indica*, *Cassia fistula*, *Phyllanthus emblica*, *Bauhinia variegata*** | Indigenous (`Non-invasive` in India). | Low-to-moderate localized pests (leaf miners, scale, fruit drop on *Syzygium*); no systemic Doon Valley epidemic equivalent to Shisham wilt. | Primary resilient multispecies portfolio (`Z01–Z09`). |
| ***Roystonea regia*, *Phoenix dactylifera*, *Ficus benjamina*** | Exotic ornamentals (not listed aggressive weeds in Doon Valley). | Frond drop hazard (*Roystonea*); pavement root lift (*F. benjamina*). | **Retain all healthy existing individuals** (no removal); do not expand for carbon goals. |

---

## 4. Zone-Specific Campus Planting Matrix (`Z01–Z09`) & Expert Review Gate

| Campus Zone Type (`Phase 3 §2`) | Recommended Species Guild | Spacing / Setback Rule | Prohibited / Restricted Taxa |
| :--- | :--- | :--- | :--- |
| **Narrow Avenues, Walkways & Utility Corridors** (`Z01`, `Z02`, `Z04` edges) | *Cassia fistula*, *Bauhinia variegata*, *Phyllanthus emblica*, *Azadirachta indica* | `5–6 m` spacing; clear overhead wires; avoid overhanging ripe *Syzygium* fruit over tiled walkways | *Ficus religiosa*, *F. benghalensis*, *F. benjamina*, *Roystonea regia* (new), *Spathodea* |
| **Open Grounds, Buffers & Wide Roadsides** (`Z03`, `Z04` wide medians, `Z07` setbacks) | *Syzygium cumini*, *Albizia lebbeck*, *Terminalia arjuna*, *Ficus religiosa* (`>=10 m` setback only) | `8–10 m` spacing; drainage clearance around *T. arjuna* | *Leucaena*, *Eucalyptus*, *Populus* |
| **Perimeter Slopes & Undeveloped Blocks** (`Z05`, `Z08`, `Z09`) | *Dalbergia sissoo* (**well-drained sites / FRI-DS-14 only**), *Shorea robusta* (mixed shade nurse planting), *Dendrocalamus strictus* (steep bank stabilization), *Toona ciliata* (mixed stand) | Multi-tier native mix (`4–5 m` spacing; bamboo on steep banks) | Monoculture exotics; phased management of existing *Leucaena* thickets |

**Pre-Implementation Expert Sign-Off (`Mandatory`):** Submit final zone-by-zone planting prescriptions to **FRI Dehradun / Uttarakhand Forest Department / UPES Horticulture** to verify soil drainage (especially for *Dalbergia sissoo* and *Shorea robusta*), local nursery stock health, and campus master-plan utilities prior to Phase 8 scenario lock.
