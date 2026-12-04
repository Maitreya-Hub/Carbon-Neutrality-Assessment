# Phase 3 (Revised): Field Protocol & Tree-Census Standard Operating Procedure (SOP) — UPES Bidholi Campus

**Inputs used:**
- `d:\project2\deliverables\Phase1_Framing_and_Logs.md` (System boundary, `1.30 m` breast height, `DBH >= 5.0 cm` main threshold + Sapling size stratum).
- `d:\project2\Chave-et-al_2014_GlobChangeBio-new_biomass_equations.pdf` (Chave et al., 2014, p. 3179: `D >= 5 cm` measured at `130 cm` aboveground; above-buttress requirement).
- Condit (1998), *Tropical Forest Census Plots* (Springer) & RAINFOR protocol (`50 cm` above top of buttress / basal enlargement rule).
- `d:\project2\47863.pdf` (Nogueira Junior et al., 2014, p. 2: equivalent DBH for multi-stem trees).
- `d:\project2\UPES Climate Action Plan _ RISE Center.pdf` (Upadhyay et al., 2025: painted breast-height band & 1-yr tape noise lesson).
- User Phase 3 revisions 3(a)–(i) and submission-deadline feasibility check (item 4).

---

## 1. Pre-Census 1-Day Pilot Reconnaissance Walk (3g)

Before full deployment, the researcher and field team conduct a **1-day structured pilot walk** across the campus:
1. **Boundary & Zone Verification:** Walk campus perimeter with Estate map/GPS to confirm `Z01–Z09` polygon boundaries and identify excluded adjacent forest/village land.
2. **Workload & Sample Estimation:** Conduct rapid tally counts in each zone (2–3 representative blocks) to estimate total tree count $N_{\text{est}}$, palm/bamboo count, and crew-days (`~40–60` trees per 2-person crew-day).
3. **Hazard & Access Mapping:** Flag locked utility yards (`Z06` substation/DG), steep terrain (`Z08`), thorny thickets, and traffic bottlenecks (`Z04`).
4. **Expected Species Pre-List:** Photograph unfamiliar ornamentals and cross-check against the earlier class survey (once received) to pre-load Phase 4 Species Reference Table before KoboToolbox deployment.

---

## 2. Zone Partitioning, Size Strata & Non-Invasive Tagging (3b, 3f)

### 2.1 Campus Enumeration Zones (`UPES-BID-Z01` to `Z09`)
*(Saplings are tracked as a **size-class stratum** across all zones, NOT as a separate zone `Z10`.)*

| Zone Code | Zone Description | Expected Vegetation Types |
| :--- | :--- | :--- |
| `UPES-BID-Z01` | Academic Blocks & Central Quadrangles | Avenue trees, palms, landscaped shrubs/climbers |
| `UPES-BID-Z02` | Administration, Library & Auditorium Precinct | Ornamental avenues, palms, manicured lawns/hedges |
| `UPES-BID-Z03` | Hostels & Dining Precinct | Shade trees, fruit/avenue trees, boundary plantings |
| `UPES-BID-Z04` | Main Gate, Internal Roads & Parking Lots | Avenue plantings, roadside trees |
| `UPES-BID-Z05` | Sports Grounds & Recreational Buffers | Perimeter shade trees, turfgrass |
| `UPES-BID-Z06` | Utility Yards (Substation, DG, STP, Solar Areas) | Sparse buffer trees, hedges |
| `UPES-BID-Z07` | Herbal / Botanical / Nursery Gardens | Medicinal trees, shrubs, saplings |
| `UPES-BID-Z08` | Undeveloped / Sloped Peripheral Green Belts | Semi-natural / native tree stands, undergrowth |
| `UPES-BID-Z09` | Dedicated Bamboo & Palm Groves | Bamboo clumps (`Bnnn`), palm clusters |

### 2.2 Size-Class Strata (`Size_Stratum`)
- `Sapling` (`1.0–4.9 cm` DBH at `1.30 m`): tallied by species & zone for recruitment/survival; **excluded** from Chave et al. (2014) AGB model (`D >= 5 cm`).
- `Tree_Main` (`>= 5.0 cm` DBH at `1.30 m`): primary census population (with `>= 10.0 cm` DBH subset flagged automatically for comparability with campus literature).

### 2.3 Unique ID & Nail-Free Physical Tagging (3f)
- **ID Scheme:** `UPES-BID-Zxx-nnn` (trees & palms), `-S1/-S2` (stems forked below `1.30 m`), `UPES-BID-Zxx-Bnnn` (bamboo clumps, culms `-C01`..`-C10+`), `UPES-BID-Zxx-Qnnn` (shrub/climber/turf quadrats).
- **Zero-Nail Tagging Protocol (strictly no nails/screws driven into bark):**
  - *Stems `< 25 cm` DBH:* Weatherproof anodized aluminum / QR tag attached via **loose, expandable UV-stabilized cable tie or coated spring-wire collar** at `1.50 m` (with $\ge 5\text{ cm}$ radial growth slack; inspected at 6/12 months).
  - *Stems `>= 25 cm` DBH:* **Bark-safe non-toxic acrylic/oil stencil ID** painted at `1.50 m` (north/path side) **or** loose UV-resistant tree-band collar; no bark piercing.
  - *Palms & Bamboo Clumps:* **Ground-level weatherproof PVC/metal stake** or **adjacent-post QR plaque** at clump/palm base + subtle paint dot on measured bamboo culms.
  - *POM Band:* Paint a **2-cm horizontal yellow/white oil-paint band** at the exact **Point of Measurement (`1.30 m` or adjusted `POM_m`)** for exact Time-2 relocation.

---

## 3. Standard Field Measurements & Consistent `1.30 m` Breast Height (3c, 3e)

- **Standard Breast Height Justification (3e):** Locked strictly to **`1.30 m` (`130 cm`)** above ground on the uphill side across **all** woody trees, palms, and bamboo culms. Justified directly by **Chave et al. (2014, p. 3179)** (*"measure trunk diameter at 130 cm aboveground"*) and FAO/IPCC conventions, eliminating height-taper mismatch against Indian papers that use `1.37 m` (4.5 ft).
- **GPS:** WGS84 decimal degrees (`>= 5` decimals), elevation (`m`), `GPS_Accuracy_m` (`<= 5.0 m` target).
- **GBH / DBH:** Measure `GBH_cm` (to `0.1 cm`) with calibrated forestry tape **or** `DBH_cm` with $\pi$-tape/caliper; record raw quantity in its dedicated column (sheet computes $DBH = GBH / \pi$ via `PI()`). Clear loose vines/bark flakes gently.
- **Total Height ($H$, m):** Laser rangefinder/hypsometer (or Ravi/clinometer) from $\ge 1\times H$ distance; 2 readings (3rd if difference $> 0.5\text{ m}$ or $> 5\%$). Graduated pole for $< 5\text{ m}$.
- **Crown & Condition:** Perpendicular crown spreads (`Crown_NS_m`, `Crown_EW_m`); `Condition_Code` (`1` Healthy, `2` Minor stress/pruned, `3` Moderate damage/heavy pruning, `4` Severe decline/hollow, `5` Standing dead + `Decay_Class 1–3`); `Pruned_YN` (`Y/N`).
- **Taxonomy & Origin Classes (3c):** Verify accepted binomial against **Plants of the World Online (POWO)**. Classify `Origin` strictly as:
  - **`Native_Uttarakhand`** (indigenous to Uttarakhand / Doon Valley–Himalayan foothills)
  - **`Native_India`** (native elsewhere in India, introduced/planted in Dehradun, e.g., *Tectona grandis* or peninsular species)
  - **`Exotic`** (non-native to India, e.g., *Roystonea regia*, *Delonix regia*, *Eucalyptus* spp., *Ficus benjamina*)
  *(plus `Invasive_YN` flag).*
- **Photos:** Minimum 2 geotagged photos per tree (`_whole.jpg`, `_detail.jpg`) + `_anomaly.jpg` where applicable.

---

## 4. Special Measurement Rules by Vegetation Type & Form (3d)

| Form / Vegetation Type | Mandatory Protocol & Cited Source | Prohibited Error Prevented |
| :--- | :--- | :--- |
| **Buttressed / Fluted Trees** | Measure **`50 cm` above the top of the buttress** or basal enlargement (per **Condit, 1998**, *Tropical Forest Census Plots*, Ch. 2, `exact page UNVERIFIED — PDF not uploaded`; **RAINFOR** standard). **Chave et al. (2014, p. 3179, col. 2)** explicitly requires *"Buttressed or irregular-shaped trees are measured above buttresses or trunk deformities"*, while the `50 cm` clearance distance is unconfirmed in Chave et al. (2014) and adopted from Condit (1998) / RAINFOR. Paint band at that height & record `POM_m > 1.30`. | Inflating DBH on buttress flares (*Ficus*, *Bombax*, *Terminalia*). |
| **Leaning Trees** | Measure `1.30 m` **along trunk axis** on the **underside (acute-angle side)**; log `Lean_Deg`. | Vertical plumb-line distortion. |
| **Forked ABOVE `1.30 m`** | Single tree; measure at `1.30 m` (or just below fork swell if swollen at `1.30 m`, log `POM_m < 1.30`). | Double-counting crown. |
| **Forked BELOW `1.30 m` / Multi-stem** | Measure **each stem $\ge 5.0\text{ cm}$ DBH** at `1.30 m` (`-S1`, `-S2`); record tallest $H$. Workbook computes $D_{\text{eq}} = \sqrt{\sum D_i^2}$ (Nogueira Junior et al., 2014, p. 2) and stem-sum sensitivity. | Linear addition of girths. |
| **Palms** | Collar/stake tag. Record `DBH_cm` (`1.30 m`), **stem height $H_{\text{stem}}$ (m)** (ground to lowest green frond/crownshaft), **`H_tot_m`**, **`Frond_Count`** for palm-specific allometry (Goodman et al., 2013). | Running palms through dicot equations. |
| **Bamboo Clumps** | Clump ID `Bnnn`; **count all live culms** (`1-yr` vs `>1-yr` + dead); measure culm `DBH` (`1.30 m`) and `H_m` on all culms (if $\le 20$) or stratified subsample of $\ge 10$ culms (Kaushal et al., 2022). | Measuring clump perimeter as a single trunk. |
| **Climbers (*F. pumila*) / Shrubs / Turf** | **Area-based:** polygon/wall area ($\text{m}^2$), mat/bed thickness ($\text{cm}$), $3\text{–}5$ quadrats ($0.25\times 0.25\text{ m}$ or $1\times 1\text{ m}$) or verified literature biomass density ($\text{kg DM/m}^2$). Free-hanging woody lianas $\ge 1\text{ cm}$ measured separately along stem. | Treating *F. pumila* or hedges as cylindrical trunks. |
| **Dead Trees / Snags** | `Condition_Code = 5` + `Decay_Class` (`1–3`). **Excluded from live sequestration ($S$).** | Crediting deadwood as live carbon sink. |

---

## 5. Dendrometer Band Subsample & Tape-Tolerance Analysis (3a)

- **Why Standard Tape Alone Is Inadequate Over 1 Year:** Standard forestry tape QA/QC tolerance is **`±0.3 cm` DBH** (`±1.0 cm` GBH). Expected annual DBH growth in subtropical/campus trees typically spans **`~0.3–1.2 cm/yr`** (`[PHYSIOLOGICAL / REGIONAL RANGE; verify locally]`) — meaning on slow-growing or mature trees (`0.2–0.5 cm/yr`), **1-year tape measurement error (`±0.3 cm`) equals 60–150% of the annual signal** (as seen in Upadhyay et al., 2025's high 1-yr oak/pine increments).
- **Dendrometer Band Protocol:** Install **stainless-steel spring-tension dendrometer bands** (vernier scale `0.1–0.2 mm` circumference resolution = `~0.03–0.06 mm` DBH precision, >10× finer than tape tolerance) on a **~100-tree stratified subsample** (`10%–15%` or `100` trees, whichever provides $\ge 8$ trees per dominant species group across DBH strata `5–15`, `15–30`, `30–60`, `>60 cm` and zones `Z01–Z09`).
- **Reading Schedule:** Allow a **2–4 week settling period** after band installation, record baseline vernier zero (`Band_T0_mm`), then read quarterly (`3, 6, 9, 12 months`) to separate seasonal bark-swelling (monsoon vs. dry winter) from true annual woody increment.
- **Blind Audit (QA/QC):** Independent re-measurement of **5–10% of all census trees** (min `30` trees). Tolerances: DBH `±0.3 cm` or `±1.5%` (`±2.5%` rough bark); $H$ `±1.0 m` or `±7%`; Species ID `100%`; GPS `<= 5 m`. Zone failure `>5%` triggers crew retraining & re-survey.

---

## 6. Submission-Deadline Feasibility & Fallback Plan (Item 4)

- **Current Date:** `2026-12-03` (`3 Dec 2026`).
- **Submission Deadline:** **`[INSERT DATE — DATA REQUIRED]`**.
- **Time-2 Remeasurement Requirement:** Requires $t_2 \ge t_1 + 12\text{ months}$ plus ~3–4 weeks for QA/QC, workbook computation, and drafting:

| If Your Submission Deadline Is: | Time-2 (12-mo) Remeasurement Feasibility | Mandatory Execution Plan |
| :--- | :--- | :--- |
| **Before Feb 2028** (e.g., May/June 2027 or Dec 2027) | **NOT FEASIBLE** before submission (if $t_1$ finishes Dec 2026–Jan 2027, $t_2 \ge$ Dec 2027–Jan 2028) | **Primary:** Report Time-1 `[MEASURED]` standing stocks (`t C`, `tCO2`) cleanly + **Fallback:** compute annual sequestration via `[LITERATURE GROWTH MODEL: Kaul et al. 2010 CO2FIX / bounded regional DBH increment]`. Still install tags, paint bands & ~100 dendrometers at Time 1 to capture 3–6 mo seasonal baseline (explicitly NOT annualized) and enable follow-up cohort $t_2$. |
| **Feb 2028 or Later** (with $t_1$ complete by Jan 2027) | **FEASIBLE** | Execute full 12-month Time-2 remeasurement (full tape re-census + ~100-tree dendrometer subsample) and compute measured $\Delta\text{AGB}$ via Eq. P3-1, cross-checked against literature growth bounds. |

---

## 7. KoboToolbox / ODK XLSForm Specification (3h)

| Question `name` | XLSForm `type` | Required / Relevant Logic | `constraint` / Validation Rule |
| :--- | :--- | :--- | :--- |
| `survey_date` | `date` | Required | `. <= today()` |
| `zone_id` | `select_one zone_list` | Required (`Z01`–`Z09`) | — |
| `veg_type` | `select_one veg_list` | Required (`Tree_Dicot`, `Tree_Conifer`, `Palm`, `Bamboo`, `Climber_Area`, `Shrub_Area`, `Turf`) | — |
| `tree_id` | `text` | Required | `regex(., '^UPES-BID-Z0[1-9]-(\d{3}\|B\d{3}\|Q\d{3})(-S\d+)?$')` |
| `size_stratum` | `select_one stratum_list` | Relevant if `veg_type` in Tree/Palm (`Sapling`, `Tree_Main`) | Auto-checked against DBH in post-audit |
| `gps_point` | `geopoint` | Required | `selected-at(., 3) <= 5` *(accuracy $\le 5\text{ m}$ warning)* |
| `species_code` | `select_one species_list` | Required (links to Phase 4 Species Ref) | If `UNKNOWN`, `photo_detail` mandatory |
| `origin_class` | `calculate` / `select_one` | Auto-pulled from species or manual (`Native_Uttarakhand`, `Native_India`, `Exotic`) | — |
| `form_flag` | `select_one form_list` | Relevant if Tree (`Normal`, `Buttressed`, `Leaning`, `Forked_Above`, `Forked_Below`, `Dead`) | — |
| `pom_m` | `decimal` | Required if Tree/Palm | `. >= 0.5 and . <= 4.0`; if `form_flag='Normal'` then `. = 1.30` |
| `meas_type` | `select_one` (`GBH_cm`, `DBH_cm`) | Relevant if Tree/Palm | — |
| `gbh_cm` | `decimal` | Relevant if `meas_type='GBH_cm'` | If `Tree_Main`: `. >= 15.7 and . <= 800`; if `Sapling`: `. >= 3.14 and . < 15.7` |
| `dbh_cm` | `decimal` | Relevant if `meas_type='DBH_cm'` | If `Tree_Main`: `. >= 5.0 and . <= 250`; if `Sapling`: `. >= 1.0 and . < 5.0` |
| `calc_dbh_cm` | `calculate` | Always for Tree/Palm | `if(${meas_type}='GBH_cm', ${gbh_cm} div 3.14159265, ${dbh_cm})` |
| `h1_m`, `h2_m` | `decimal` | Required if Tree/Palm | `. >= 1.3 and . <= 60` |
| `h3_m` | `decimal` | Relevant if `abs(${h1_m}-${h2_m}) > 0.5 and abs(${h1_m}-${h2_m}) > 0.05*((${h1_m}+${h2_m}) div 2)` | `. >= 1.3 and . <= 60` |
| `slenderness_flag` | `note` | Relevant if `((${h1_m}+${h2_m}) div 2) div (${calc_dbh_cm} div 100) < 20 or > 200` | Visual warning to verify H & DBH before leaving tree |
| `palm_h_stem_m`, `frond_count` | `decimal` / `integer` | Relevant & Required if `veg_type='Palm'` | `palm_h_stem_m >= 0.3 and <= 40` |
| `clump_culms_total`, `subsample_n` | `integer` | Relevant & Required if `veg_type='Bamboo'` | `clump_culms_total >= 1`; `subsample_n >= min(10, clump_culms_total)` |
| `area_m2`, `thickness_cm` | `decimal` | Relevant & Required if `Climber_Area` / `Shrub_Area` / `Turf` | `area_m2 > 0`; `thickness_cm > 0` |
| `dendro_band_yn`, `band_t0_mm` | `select_one` / `decimal` | `band_t0_mm` required if `dendro_band_yn='Y'` | `. >= 0 and . <= 300` |
| `condition_code`, `pruned_yn` | `select_one` | Required for all live/dead units | If `condition_code=5` (`Dead`), `decay_class` mandatory |
| `photo_whole`, `photo_detail` | `image` | `photo_whole` required always; `photo_detail` required if `UNKNOWN` or `anomaly` | — |

---

## 8. Equipment, Permissions & Safety Checklist (3i)

- **Equipment:** 2× calibrated fiberglass/steel `GBH` tapes (mm graduations); 1× $\pi$-tape or tree caliper; 1× laser rangefinder/hypsometer (+ spare batteries) & 1× backup clinometer; 1× `5.0 m` calibration pole & `30 m` crown tape; 1× handheld GNSS/smartphone with offline KoboCollect & campus boundary MBTiles; ~100 stainless-steel spring-tension dendrometer bands + awl/ruler (`0.1 mm` vernier); non-nail anodized/QR tags + expandable UV cable ties; yellow/white oil paint + brushes/stencils; permanent markers; clipboard waterproof backup sheets; botanical press/zip-bags for unknown leaf specimens.
- **Permissions:** Written approval from (1) **Dean / Head of Department & Dissertation Mentors**, (2) **UPES Estate Office & Campus Security** (access to `Z06` utility yards, hostel perimeters `Z03`, roof/terrace vantage points for `H` checks, and permission for non-invasive paint bands/tags), and (3) **UPES RISE Center / Horticulture Team** (alignment with campus maintenance so tagged trees/bands are not painted over or pruned unlogged).
- **Safety:** High-visibility vests near roads/parking (`Z04`); buddy system (minimum 2-person crew at all times); closed-toe ankle-support boots & tick/snake awareness in tall grass/slopes (`Z08`); hard hats & electrical-clearance compliance around `Z06` substation/DG sets; sun protection, 2 L water/person, and first-aid kit; zero tree climbing or ladder use (all height measurements from ground).
