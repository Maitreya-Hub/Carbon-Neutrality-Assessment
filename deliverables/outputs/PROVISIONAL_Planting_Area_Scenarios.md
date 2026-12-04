# Task 4: Planting-Area Ambiguity Scenarios (`0.626 ha` vs `42 ac / 17.00 ha`) & Gap-Closure Feasibility

> [!CAUTION]
> **NOT REAL DATA — PROVISIONAL LITERATURE SCENARIOS ONLY**  
> Uses **ONLY** `T4` Tier-1 native core species (*Syzygium cumini*, *Dalbergia sissoo* [wilt-tolerant *FRI-DS-14* ONLY], *Azadirachta indica*, *Cassia fistula*, *Albizia lebbeck*, *Dendrocalamus strictus*, *Terminalia arjuna*, *Phyllanthus emblica*) and published **`[LITERATURE]`** growth fluxes. Full matrix: [PROVISIONAL_Planting_Area_Scenarios.csv](file:///d:/project2/deliverables/outputs/PROVISIONAL_Planting_Area_Scenarios.csv).

---

## 1. Literature Sequestration Rates Used (No Unverified Rates)

| Regime | Net Annual Flux (`tCO2/ha/yr`) | Carbon Equivalent (`Mg C/ha/yr`) | Exact Cited Source & Provenance Tag |
| :--- | :---: | :---: | :--- |
| **Low (`Sal` / Slow Native)** | **`3.67`** | `1.0` | **Kaul, Mohren & Dadhwal (2010)** (`CO2FIX v3.1`, East/West Dehradun *Shorea robusta*, Abstract p. 489, Sec. 4.1 p. 500) **`[LITERATURE]`** |
| **Central (`T4` Mixed Native Portfolio)** | **`5.50`** | `1.5` | **Kaul, Mohren & Dadhwal (2010)** midpoint (`1.0–2.0 Mg C/ha/yr`) applied to mixed `T4` Tier-1 Doon Valley guild **`[LITERATURE / ASSUMPTION]`** |
| **High (`Teak` / Fast Stand)** | **`7.33`** | `2.0` | **Kaul, Mohren & Dadhwal (2010)** (*Tectona grandis* Terai/Central Himalaya, Abstract p. 489, Fig. 6 p. 503) **`[LITERATURE]`** |
| **Bamboo Belt (`D. strictus` AGB)** | **`2.57`** *(range `1.47–3.67`)* | `0.7` *(0.4–1.0)* | **Kaushal et al. (2016)** Doon Valley slope stabilization (`T3 C-02`) **`[LITERATURE — CITE NEEDED: primary PDF missing]`** |

*(Caveat: All Kaul et al. 2010 figures represent **closed-canopy Dehradun forest/plantation stands**; open-grown campus avenue rows face edge/compaction limits [`Nowak & Crane, 2002` — `[CITE NEEDED]`].)*

---

## 2. Separate Labelled Planting-Area Scenarios (`0.626 ha` vs `42 ac / 17.00 ha`)

| Area Scenario ID | Area (`ha`) | Boundary Basis (Kept Strictly Distinct) | Flux Rate (`tCO2/ha/yr`, `Low / Central / High`) | Annual Sink (`tCO2/yr`, `Low / Central / High`) | Offset `%` vs Case A `8,271 tCO2e` | Offset `%` vs Case A `@0.727` (`7,318`) | Offset `%` vs `2040 COMB-ON` (`2,707` `@0.727, 1.5%`) |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`PA-01` Bidholi Low (`5%` unbuilt)** | `0.313` | `11.39 ha [28.15 ac] × 55% × 5%` `[ASSUMPTION]` | `3.67 / 5.50 / 7.33` | **`1.15 / 1.72 / 2.30`** | `0.014–0.028%` | `0.016–0.031%` | `0.042–0.085%` |
| **`PA-02` Bidholi Engine Default** | **`0.626`** | `11.39 ha × 55% × 10%` (`Params P-12..P-14`) | `3.67 / 5.50 / 7.33` | **`2.30 / 3.45 / 4.59`** | `0.028–0.056%` | `0.031–0.063%` | `0.085–0.170%` |
| **`PA-03` Bidholi High (`15%` unbuilt)** | `0.940` | `11.39 ha × 55% × 15%` `[ASSUMPTION]` | `3.67 / 5.50 / 7.33` | **`3.45 / 5.17 / 6.89`** | `0.042–0.083%` | `0.047–0.071%` | `0.127–0.254%` |
| **`PA-04` Bidholi `40 ac` (`10%` unbuilt)** | `0.890` | `16.19 ha [40 ac] × 55% × 10%` `[UNVERIFIED boundary]` | `3.67 / 5.50 / 7.33` | **`3.27 / 4.90 / 6.53`** | `0.040–0.079%` | `0.045–0.089%` | `0.121–0.241%` |
| **`PA-05` Inst. `42 ac` (`10%` unbuilt)** | `0.935` | `17.00 ha [42 ac GHG Report p. 10] × 55% × 10%` | `3.67 / 5.50 / 7.33` | **`3.43 / 5.14 / 6.85`** | `0.041–0.083%` | `0.047–0.094%` | `0.127–0.253%` |
| **`PA-06` Inst. `42 ac` (`50%` non-roof green)** | `8.500` | `17.00 ha × 50%` (`UPES-GHG-Report p. 27` target) | `3.67 / 5.50 / 7.33` | **`31.20 / 46.75 / 62.30`** | `0.377–0.753%` | `0.426–0.851%` | `1.152–2.302%` |
| **`PA-07` Inst. `42 ac` (Full `17.00 ha` Forest)** | **`17.000`** | Theoretical ceiling: 100% of both campuses forested | `3.67 / 5.50 / 7.33` | **`62.39 / 93.50 / 124.61`** | **`0.754–1.507%`** | **`0.853–1.703%`** | **`2.305–4.604%`** |

*(Under *D. strictus* bamboo `2.57 tCO2/ha/yr` `[CITE NEEDED]`, `PA-02` [`0.626 ha`] yields `1.61 tCO2/yr`, and `PA-07` [`17.00 ha`] yields `43.69 tCO2/yr`.)*

---

## 3. Physical Land Area Required to Close the Carbon Gap (`NOT REAL DATA`)

| Target Emissions Level to Offset `100%` | Rate (`Low 3.67`) `ha` Needed | Rate (`Central 5.50`) `ha` Needed | Rate (`High 7.33`) `ha` Needed | Multiple of Entire `42 ac` (`17.00 ha`) Institutional Footprint |
| :--- | :---: | :---: | :---: | :---: |
| **`Case A 2025` (`8,271.00 tCO2e`)** | **`2,253.7 ha`** (`5,569 ac`) | **`1,503.8 ha`** (`3,716 ac`) | **`1,128.4 ha`** (`2,788 ac`) | **`66.4×` to `132.6×` UPES's entire two-campus footprint** |
| **`Case A @ 0.727` (`7,318.18 tCO2e`)** | **`1,994.1 ha`** | **`1,330.6 ha`** | **`998.4 ha`** | **`58.7×` to `117.3×` entire institutional area** |
| **Residual `SCEN-COMB-ON 2040` (`2,706.73 tCO2e` `@0.727, 1.5%`)** | **`737.5 ha`** | **`492.1 ha`** | **`369.3 ha`** | **`21.7×` to `43.4×` entire institutional area** |

**Unambiguous Conclusion:** Even converting **100% of all buildings, roads, and hostels across UPES's entire `42 acres` (`17.00 ha`)** into dense closed-canopy plantation forestry (`PA-07`, max `124.61 tCO2/yr` at `7.33 tCO2/ha/yr`) offsets **only `1.51%`** of `Case A` (`8,271 tCO2e`) and **`4.60%`** of deeply decarbonized `2040` residual emissions (`2,707 tCO2e`). Campus biological planting (`T4` core guild) delivers high co-benefits (urban heat-island cooling, stormwater/slope stability on `Z08`, native biodiversity) and validates the **`~3.45–46.75 tCO2/yr`** on-campus ceiling, but **cannot physically close the institutional carbon gap**.
