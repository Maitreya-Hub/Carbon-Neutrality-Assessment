# Task F: Master Unverified Items Verification & Fetch List
**Purpose:** Single actionable checklist of every unverified grid factor, database, peer-reviewed PDF, and UPES institutional claim currently flagged `UNVERIFIED` / `UNVERIFIED-PRIMARY` / `DATA REQUIRED`, with exact filename, DOI, or URL to fetch.  
**Rule:** Do NOT cite unverified page numbers, tables, or equations as verified until the primary file below is uploaded and audited.

---

## 1. Electricity Grid Emission Factors (CEA Primary PDFs — `UNVERIFIED`)

| Candidate Value (`tCO2/MWh`) | Where It Appears Currently | Exact Primary Document / Version / Table to Fetch & Verify | Fetch Source / URL | Why Verification Matters |
| :---: | :--- | :--- | :--- | :--- |
| **`0.919`** (`0.9185` implied) | `UPES-GHG-Report 2024-25.pdf` pp. 14, 32 (`CEA v19.0`, *"adjusted for cross-country electricity transfers"*) | **CEA `CO2 Baseline Database for the Indian Power Sector`, User Guide `Version 19.0` (Dec 2023)** — verify exact Table ID, column header (Combined Margin vs Operating Margin vs Weighted Average incl./excl. RES & cross-border transfer), and page number. | Central Electricity Authority India ([https://cea.nic.in](https://cea.nic.in) -> Thermal -> `CO2 Baseline Database` archive) | Resolves `Table S-1` contradiction where secondary docs attribute both `0.823` and `0.919` to `v19.0`. |
| **`0.823`** | `Energy Audit_0.pdf` pp. 10, 12–13 (`CEA V19-2024`) | Same **CEA User Guide `Version 19.0` (Dec 2023)** — verify exact table/column producing `0.823` (average incl./excl. RES vs cross-border) vs `0.919`. | [https://cea.nic.in](https://cea.nic.in) (`CEA v19.0` PDF) | Explains the `475.13 tCO2e` Scope 2 gap between `UPES-GHG-Report` and `Energy Audit_0.pdf`. |
| **`0.727`** | `Params_Allometry_and_Model.csv` (`P-09`, `CEA v20.0 Dec 2024` weighted avg incl. RES) | **CEA `CO2 Baseline Database for the Indian Power Sector`, User Guide `Version 20.0` (Dec 2024)** — verify exact FY (`FY 2022–23` or `FY 2023–24`), Table ID, and `Weighted Average Emission Factor (incl. RES)` column (`0.727` vs `0.710`? Check `0.716`/`0.727`/`0.710`). | [https://cea.nic.in](https://cea.nic.in) (`CEA v20.0` PDF) | Shifts baseline Scope 2 by `−952.88 tCO2e` vs `0.9185` (`−11.5%` total institutional footprint). |
| **`0.710`** *(+ check `v21.0`)* | Provisional lower grid EF sensitivity bound | Check whether **CEA `Version 21.0` (2025/2026)** has been released covering `FY 2024–25` directly, and verify exact `FY 2023–24 / 2024–25` grid average factor (`0.710` / `0.727` / other). | [https://cea.nic.in](https://cea.nic.in) (`CO2 Baseline Database` latest release) | Supplies the exact `FY 2024–25`-applicable CEA factor if `v21.0` exists. |

---

## 2. Wood Density Primary Database (`UNVERIFIED-PRIMARY` for All 31 Dicots)

| Item | Current Status in Workspace | Exact File / Repository to Fetch | Exact DOI / URL | What It Unlocks |
| :--- | :--- | :--- | :--- | :--- |
| **Global Wood Density Database (GWDD)** | All 31 dicot `g/cm³` values in [Phase5_Wood_Density_Database.csv](file:///d:/project2/deliverables/Phase5_Wood_Density_Database.csv) are interim web/lit values marked `UNVERIFIED-PRIMARY`. | `GlobalWoodDensityDatabase.xls` (`Chave et al., 2009 / Zanne et al., 2009`) | Dryad Digital Repository: `https://doi.org/10.5061/dryad.234` (open access ZIP download) | Direct species/genus/family + `Tropical Asia` / `India` verification & SD bounds for all census dicots; resolves 8 flagged high-spread taxa (*V. nilotica, E. tereticornis, S. robusta, T. arjuna, T. grandis, F. benjamina, N. cadamba, L. leucocephala*). |

---

## 3. Missing Peer-Reviewed Allometry, Root:Shoot, Carbon Fraction & Protocol PDFs

*(Listed from `Phase2_Literature_Evidence_Matrix.csv` rows `#13–21` plus `Phase 3 / DG-09` & `Phase 5` methodology gaps.)*

| # | Citation | Priority | Exact DOI / Publication Details to Fetch | Specific Equations / Tables Currently `UNVERIFIED` |
| :---: | :--- | :---: | :--- | :--- |
| **1** | **Goodman et al. (2013)** | **Critical** | *Forest Ecology and Management* 310: 994–1004; `DOI: 10.1016/j.foreco.2013.09.045` *(check White Rose ePrints OA copy)* | **`EQ-06` Palm Allometry** (stem height `H_stem` / `DBH` / dry mass fraction for *Roystonea regia*, *Phoenix dactylifera*; currently `HELD` in engine). |
| **2** | **Kaushal et al. (2022)** | **Critical** | *Scientific Reports* 12 (Open Access); `DOI: 10.1038/s41598-022-11394-3` | **`EQ-07` Himalayan Bamboo Culm Allometry** across 7 Indian bamboo species (*D. strictus*, *B. vulgaris*; currently `HELD` in engine). |
| **3** | **Kaushal et al. (2016)** | **High** | *Acta Ecologica Sinica*; `DOI: 10.1016/j.chnaes.2016.07.003` | Exact Doon Valley *Dendrocalamus strictus* biomass equation & annual `C-02` clump sequestration rate page/table. |
| **4** | **Mokany, Raison & Prokushkin (2006)** | **High** | *Global Change Biology* 12(1): 84–96; `DOI: 10.1111/j.1365-2486.2005.001043.x` | Exact pp. `87–91` sub-tables & `BGB = f(AGB)` power-law parameters for woodland/subtropical forest `R:S` (`0.20–0.28`). |
| **5** | **Cairns et al. (1997)** | **Medium** | *Oecologia* 111: 1–11; `DOI: 10.1007/s004420050201` | Exact Table 3 (p. 8) continuous root-biomass-density (`RBD`) regression vs `AGB` and latitude. |
| **6** | **Chave et al. (2005)** | **Medium** | *Oecologia* 145: 87–99; `DOI: 10.1007/s00442-005-0100-x` | Verifies exact dry-forest $(\ln D)^3$ coefficient (`-0.0281` vs Salunkhe 2023 `-0.281` typo) & wet/moist `EQ-03` sensitivity terms. |
| **7** | **Negi, Manhas & Chauhan (2003)** | **Medium** | *Current Science* 85(11): 1528–1531 *(ISSN 0011-3891; check `currentscience.ac.in` OA PDF archive)* | Exact Indian species tissue-wise carbon fraction table (`~45–49%`) backing `CF = 0.47 [0.45–0.50]`. |
| **8** | **Sheikh, Kumar & Bhat (2011)** | **Medium** | *Forestry Studies in China* 13(3): 225–230; `DOI: 10.1007/s11632-011-0310-8` | Garhwal/Uttarakhand species-level empirical specific gravity (`g/cm³`) table. |
| **9** | **Yuen, Fung & Ziegler (2017)** | **Medium** | *Forest Ecology and Management* *(verify vol/pp in PDF)*; `DOI: 10.1016/j.foreco.2017.01.017` | Pan-tropical bamboo culm/rhizome allometry review & bamboo C-fraction consensus. |
| **10** | **Vempally et al. (2023)** | **Medium** | *Environment and Ecology* 41(3D): 2168–2174; `DOI: 10.60151/envec/HXCD7334` | HNB Garhwal University (Srinagar, Uttarakhand) campus tree allometry, stock & soil metrics. |
| **11** | **Nowak & Crane (2002)** | **Medium** | *Environmental Pollution* 116(3): 381–389; `DOI: 10.1016/S0269-7491(01)00214-7` | Open-grown urban biomass adjustment (`0.8` open-grown factor — verify exact rule/assumptions) & Track A annual DBH-growth sequestration fallback. |
| **12** | **Condit (1998)** & **IPCC (2006/2019)** | **Low–Med** | Condit R. (1998) *Tropical Forest Census Plots*, Springer (Ch. 2); IPCC (2006/2019) Vol. 4 Ch. 2 & 4 (`ipcc-nggip.iges.or.jp`, OA) | Exact page verification for `50 cm` above-buttress POM clearance (Condit 1998) and `CF = 0.47` / biome `R:S` tables (IPCC). |

---

## 4. UPES Institutional Claims, Links & Reports Still Missing / Unverified

| Claim / Document | Current Location / Evidence | Exact Source / Action Needed | Status |
| :--- | :--- | :--- | :---: |
| **`"1,150+ trees across two campuses"`** (`50% green cover in non-roof areas`) | `UPES-GHG-Report 2024-25.pdf` PDF p. 27 (`22`) | Request via `REQ-07` (`Horticulture / Estate` archived survey) + verify via our **1-day Pilot Walk & Time-1 Census (`Bidholi` only)**. Taxon mix, palms/bamboo/saplings inclusion, DBH cutoff, and Bidholi share are all `NOT STATED IN DOCUMENT`. | **`UNVERIFIED`** |
| **Aspire `Impact Assessment Report 2024-25`** *(and Gold certification details)* | Referenced inside `SDG 7` p. 15 screenshot of GUS article: `https://www.globaluniversitysystems.com/news/institutions/upes-becomes-first-indian-university-to-earn-gold-sustainability-impact-certification` | Request PDF via **`REQ-01(d)`** (UPES RISE Center) and check `https://www.upes.ac.in/rise` (listed in `SDG 7`/`SDG 13` PDFs) for downloadable PDF links; neither `SDG 7` nor `SDG 13` links directly to `UPES-GHG-Report 2024-25.pdf` or the Impact Assessment Report. | **`MISSING [DATA REQUIRED]`** |
| **Climber / Shrub / Turf Biomass Factors (`EQ-08`)** | Required if non-negligible hedges/ground cover or *Ficus pumila* cover is tallied during Pilot Walk. | Extract literature factors (`kg DM/m²` or clipping quadrat protocol) once Pilot Walk (`Z01–Z09`) quantifies total shrub/climber/turf `m²`. | **`DATA REQUIRED`** |
