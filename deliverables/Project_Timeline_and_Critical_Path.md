# One-Page Project Timeline, Census Workload Matrix (`40–60` Trees/Crew-Day) & Dual-Track Plan
**Dissertation:** Carbon Neutrality Analysis of the UPES Bidholi Campus (Dehradun, India)  
**Researcher:** Prabuddha Maitreya | **Mentors:** Dr. Sanjay Bhutani, Dr. Balendu Shekhar Giri  
**Anchor Date:** 3 December 2026 | **Submission Deadline:** **`UNKNOWN`** *(Planning BOTH Track A and Track B until deadline is confirmed)*

> [!IMPORTANT]
> 1. **Dual-Track Plan (`Deadline: UNKNOWN`):** Both tracks share the exact same immediate `W1–W7` critical path. Once you confirm your institutional submission date:
>    - **If `< Feb 2028` $\implies$ Execute Track A:** Time-1 census + ~100 dendrometers + `Kaul et al. (2010)` CO2FIX growth fallback `[LITERATURE FALLBACK]`.
>    - **If `>= Feb 2028` $\implies$ Execute Track B:** Time-1 census + 12-month Time-2 remeasurement (`EQ-11`) + dendrometer increments.
> 2. **Pilot-Contingent Census Dates:** Exact calendar dates for the Time-1 census are **NOT fixed here**; they lock only after the 1-day pilot walk measures actual stem count ($N$) and crew pace ($r$).
> 3. **Mentor Reviews:** All mentor review windows are **`PROPOSALS`** subject to Dr. Bhutani and Dr. Giri's availability.

---

## 1. Census Workload Function (`40, 50, 60` Trees/Crew-Day `[ASSUMED]` × `1,000–4,000` Stems × `1–4` Crews)

Let $N \in \{1000, 2000, 3000, 4000\}$ stems, assumed pace $r \in \{40, 50, 60\}\text{ trees/crew-day}$ (`[ASSUMED]` for a 2-person team logging DBH at `1.30 m`, height, crown, GPS, and nail-free tag; calibrate in pilot walk), and crew count $c \in \{1, 2, 3, 4\}$.  
Scheduled days add **`+30%` contingency** (rounded up) for **UPES semester exams, Dehradun Dec–Jan dense morning fog, campus holidays, `Z08` slopes, and 5–10% QA/QC**:

$$\text{Net Days} = \left\lceil \frac{N}{r \times c} \right\rceil, \qquad \text{Scheduled Days (with 30\% buffer)} = \left\lceil 1.30 \times \frac{N}{r \times c} \right\rceil$$

| Tree Count ($N$) | Pace ($r$ trees/crew-day) | Total Crew-Days (`Net` / `+30%`) | `c = 1` Crew (`Days`) | `c = 2` Crews (`Days`) | `c = 3` Crews (`Days`) | `c = 4` Crews (`Days`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1,000** | **40** | `25` / `33` | `33 d` *(~6.5 wks)* | `17 d` | `11 d` | `9 d` |
| **1,000** | **50** | `20` / `26` | `26 d` *(~5 wks)* | `13 d` | `9 d` | `7 d` |
| **1,000** | **60** | `17` / `22` | `22 d` *(~4.5 wks)* | `11 d` | `8 d` | `6 d` |
| **2,000** | **40** | `50` / `65` | `65 d` *(~13 wks)* | `33 d` | `22 d` | `17 d` |
| **2,000** | **50** | `40` / `52` | `52 d` *(~10.5 wks)* | `26 d` | `18 d` | `13 d` |
| **2,000** | **60** | `34` / `44` | `44 d` *(~9 wks)* | `22 d` | `15 d` | `11 d` |
| **3,000** | **40** | `75` / `98` | `98 d` *(~19.5 wks)* | `49 d` | `33 d` | `25 d` |
| **3,000** | **50** | `60` / `78` | `78 d` *(~15.5 wks)* | `39 d` | `26 d` | `20 d` |
| **3,000** | **60** | `50` / `65` | `65 d` *(~13 wks)* | `33 d` | `22 d` | `17 d` |
| **4,000** | **40** | `100` / `130` | `130 d` *(~26 wks)* | `65 d` | `44 d` | `33 d` |
| **4,000** | **50** | `80` / `104` | `104 d` *(~21 wks)* | `52 d` | `35 d` | `26 d` |
| **4,000** | **60** | `67` / `87` | `87 d` *(~17.5 wks)* | `44 d` | `29 d` | `22 d` |

---

## 2. Critical Path & Dual-Track Schedule (`PROPOSED` Until Pilot & Deadline Known)

| Stage | Proposed Window *(Pilot/Mentor-Contingent)* | Dependency / Gate | Critical Path? | Key Action & Contingency Note |
| :--- | :--- | :--- | :---: | :--- |
| **W1: Data & PDF Requests** | `This Week (Dec 2026)` | Unblocked | **YES (CP-1)** | Send mentor-signed letter ([UPES_Data_Request_Letter_and_Table.md](file:///d:/project2/deliverables/field_package/UPES_Data_Request_Letter_and_Table.md)); upload Dryad GWDD + gap PDFs ([One_Page_Upload_Checklist.md](file:///d:/project2/deliverables/field_package/One_Page_Upload_Checklist.md)). |
| **W2: 1-Day Pilot Walk** | `This Week (PROPOSED)` | Estate escort | **YES (CP-2)** | Run [Pilot_Walk_Checklist_and_Sheet.md](file:///d:/project2/deliverables/field_package/Pilot_Walk_Checklist_and_Sheet.md); measure actual $r$ (`trees/crew-day`) & $N$; select crew size $c$. |
| **W3: Time-1 Full Census & ~100 Dendrometers** | `Pilot + 3 d` *(DO NOT FIX CALENDAR DATES UNTIL PILOT $N, r$ KNOWN)* | Pilot $N, r$ & `c` locked; skip peak exam days | **YES (CP-3)** | Deploy [Kobo_Census_XLSForm.xlsx](file:///d:/project2/deliverables/field_package/Kobo_Census_XLSForm.xlsx); `+30%` buffer covers exams, Dec–Jan fog, holidays & QA/QC. Tag winter leaf-off stems as `Provisional_Winter_Leafoff` (`R-10`). |
| **W4: Institutional Data Freeze** | `Late Jan – Mid Feb 2027 (PROPOSED)` | `DG-01`–`DG-04` received | **YES (CP-4)** | Close `R-07` Scope 1/2 gaps, lock IPCC `AR5/AR6` (`DG-10`), & finalize Dryad GWDD lookups. |
| **W5: Spring Leaf-Flush ID Lock** | `15 Mar – 10 Apr 2027` *(Phenology)* | Follows `W3` | **YES (CP-5)** | Confirm all `Provisional_Winter_Leafoff` tags during March–April flush/flowering before locking Phase 6. |
| **W6: Phase 6–10 Real-Data Run** | `Apr 2027 (PROPOSED)` | Verified Census + RISE + Dryad | **YES (CP-6)** | Populate `Import_*_TEMPLATE.csv`; run `-DataMode REAL_VERIFIED` (`10,000` MC trials). |
| **W7: Mentor Review 1** | **`PROPOSAL:`** `Late Apr – Early May 2027` | Completion of W6 | **YES (CP-7)** | Review baseline, `R-07` reconciliation & T5 forecasts with Dr. Bhutani & Dr. Giri. |
| **W8-A (Track A Plan)** | `May 2027` $\to$ `Submission (if < Feb 2028)` | Active fallback | **YES (Track A)** | Run `Kaul et al. (2010)` flux fallback `[LITERATURE FALLBACK]`, Phase 11–12 writing, **`PROPOSED`** Mentor Review 2. |
| **W8-B (Track B Plan)** | `Time-1 + 12 mo` (`Dec 2027–Jan 2028`) $\to$ `Submission (if >= Feb 2028)` | Conditional on deadline | **YES (Track B)** | Full Time-2 remeasurement (`EQ-11`) + dendrometer increments, re-run Phases 6–10, **`PROPOSED`** Mentor Review 2. |
