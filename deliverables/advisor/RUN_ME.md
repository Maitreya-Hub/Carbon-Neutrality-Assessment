# How to Run the Campus Mitigation Advisor (`RUN_ME.md`)

Open **Windows PowerShell** (press `Win + X`, click **Terminal** or **Windows PowerShell**) and copy-paste the exact commands below. All files live in `d:\project2\deliverables\advisor\`.

---

## 1. What You Need Installed & Which Python to Use
- **Nothing extra needs to be installed.**
- **Plain `python` does NOT work on this machine** (Windows blocks it with an App Execution Alias error):
  ```text
  Program 'python.exe' failed to run: The file cannot be accessed by the system
  ```
- **Two verified Python executables already work on this PC** (use either one):
  1. **User Python (`Python 3.15.2`, also VS Code's active interpreter):**
     ```powershell
     & "C:\Users\OMEN\AppData\Local\Python\pythoncore-3.15-64\python.exe" --version
     ```
     ```text
     Python 3.15.2
     ```
  2. **QGIS Python (`Python 3.12.13`):**
     ```powershell
     & "C:\Program Files\QGIS 4.0.0\apps\Python312\python.exe" --version
     ```
     ```text
     Python 3.12.13
     ```
- *(Tip — **Interactive Browser GUI + Python Model Backend:** Opening [mitigation_advisor.py](file:///d:/project2/deliverables/advisor/mitigation_advisor.py) in VS Code and clicking **Run ▶**, or running it with no extra arguments, starts the Python backend server on `127.0.0.1` and opens `Mitigation_Advisor.html` in your browser with the green **`Backend: Python Connected (mitigation_advisor.py)`** badge so every edit, slider, CSV load, and Monte Carlo draw runs inside Python! You can also double-click [Mitigation_Advisor.html](file:///d:/project2/deliverables/advisor/Mitigation_Advisor.html) directly offline as a standalone browser fallback.)*

---

## 2. How to Launch GUI Mode vs Headless CLI / Self-Checks
- **Interactive GUI backed by Python (default when run with no flags or `--gui`):**
  ```powershell
  & "C:\Users\OMEN\AppData\Local\Python\pythoncore-3.15-64\python.exe" "d:\project2\deliverables\advisor\mitigation_advisor.py"
  ```
  Prints:
  ```text
  MITIGATION ADVISOR BACKEND RUNNING | URL: http://127.0.0.1:<port>/Mitigation_Advisor.html
  Keep this window open while using the GUI in your browser. Press Ctrl+C to stop the Python backend.
  ```
- **Run Self-Checks first** to make sure all calculation rules, unit checks, and live API round-trips pass:
  ```powershell
  & "C:\Users\OMEN\AppData\Local\Python\pythoncore-3.15-64\python.exe" "d:\project2\deliverables\advisor\mitigation_advisor.py" --run-checks
  ```
  **What a PASS looks like (exact output):**
  ```text
  [PASS] Check 1a: Case A JSON & CSV rebuilt totals match 8,271.00 tCO2e (< 0.5% diff).
  [PASS] Check 1b: Validation rejects unit mismatches (kWh vs MWh) and missing source lines cleanly.
  [PASS] Check 2: Sequential conservation holds (Avoided=5658.70 <= Baseline=8271.00; all residuals >= 0).
  [PASS] Check 3: Identical central and Monte Carlo outputs across repeat runs.
  [PASS] Check 4: Zero-abatement run yields strictly 0.00 tCO2e reduction.
  [PASS] Check 5: All 5 Class B measures carry strictly 0.00 tCO2e credit.
  [PASS] Check 6: kWh vs MWh normalization invariant verified.
  [PASS] Check 7: Full Case A (Base=8271.00, Cut=5658.70) & SYNTHETIC (Base=5376.29, Cut=3461.52) pipelines passed cleanly without retired labels.
  [PASS] Check 8: Live HTTP backend (/api/health & /api/analyze) matches Python CLI & rejects invalid rows cleanly.
  ```
- **Non-interactive CLI file output on UPES Case A (`--cli`):**
  ```powershell
  & "C:\Users\OMEN\AppData\Local\Python\pythoncore-3.15-64\python.exe" "d:\project2\deliverables\advisor\mitigation_advisor.py" --cli
  ```
  Prints:
  ```text
  ADVISOR COMPLETE | Dataset=UPES_CaseA_FY2024_25_Institution_Wide | TargetYear=2045 | Baseline=8271.00 | ClassA_Cut=5658.70 | ClassC_Flux=3.45 | ExtGap=2608.85
  Outputs saved in: D:\project2\deliverables\advisor\outputs
  ```

---

## 3. How to Run It on the UPES Case A File (`upes_case_a_2024_25.csv`)
```powershell
& "C:\Program Files\QGIS 4.0.0\apps\Python312\python.exe" "d:\project2\deliverables\advisor\mitigation_advisor.py" --input "d:\project2\deliverables\advisor\upes_case_a_2024_25.csv"
```
**Exact output:**
```text
ADVISOR COMPLETE | Dataset=upes_case_a_2024_25 | TargetYear=2045 | Baseline=8271.00 | ClassA_Cut=5658.70 | ClassC_Flux=3.45 | ExtGap=2608.85
Outputs saved in: D:\project2\deliverables\advisor\outputs
```
**Where files appear:** Inside **`d:\project2\deliverables\advisor\outputs\`**, stamped with `upes_case_a_2024_25` and today's date (`YYYY-MM-DD`).

---

## 4. How to Run It on Your Own Emission Data
1. Make a copy of the blank template [my_campus_template.csv](file:///d:/project2/deliverables/advisor/my_campus_template.csv) in Excel (save as `.csv`), or compare against the filled sample [my_campus_example.csv](file:///d:/project2/deliverables/advisor/my_campus_example.csv).
2. **Blank Template Columns (`17` columns, `10` required `source` rows):**
   ```csv
   year,campus_name,headcount,floor_area_m2,stated_total_tco2e,grid_ef_choice,target_year,budget_limit_inr,available_land_ha,source,scope,activity_amount,unit,emission_factor,ef_unit,ef_source,tco2e
   ,,,,,,,,,electricity,2,,kWh,,tCO2e/kWh,,
   ,,,,,,,,,lpg,1,,kg,,tCO2e/kg,,
   ,,,,,,,,,diesel,1,,L,,tCO2e/L,,
   ,,,,,,,,,refrigerants,1,,kg,,tCO2e/kg,,
   ,,,,,,,,,vehicles,1,,L,,tCO2e/L,,
   ,,,,,,,,,commuting,3,,tCO2e,1.0,tCO2e/tCO2e,,
   ,,,,,,,,,food,3,,tCO2e,1.0,tCO2e/tCO2e,,
   ,,,,,,,,,waste,3,,MT,,tCO2e/MT,,
   ,,,,,,,,,business_travel,3,,tCO2e,1.0,tCO2e/tCO2e,,
   ,,,,,,,,,capital_goods,3,,tCO2e,1.0,tCO2e/tCO2e,,
   ```
3. **Filled-In Example (`my_campus_example.csv`, one row per required emission line):**
   ```csv
   year,campus_name,headcount,floor_area_m2,stated_total_tco2e,grid_ef_choice,target_year,budget_limit_inr,available_land_ha,source,scope,activity_amount,unit,emission_factor,ef_unit,ef_source,tco2e
   FY2025-26,"Sample Campus",5000,25000,2500.00,0.727,2045,,1.00,electricity,2,2000000,kWh,0.000727,tCO2e/kWh,"CEA v20.0",1454.00
   FY2025-26,"Sample Campus",5000,25000,2500.00,0.727,2045,,1.00,lpg,1,30000,kg,0.00298,tCO2e/kg,"GHG Platform India 2019",89.40
   FY2025-26,"Sample Campus",5000,25000,2500.00,0.727,2045,,1.00,diesel,1,20000,L,0.00266,tCO2e/L,"Default Diesel Factor",53.20
   FY2025-26,"Sample Campus",5000,25000,2500.00,0.727,2045,,1.00,refrigerants,1,40,kg,2.256,tCO2e/kg,"IPCC AR6 R-410A",90.24
   FY2025-26,"Sample Campus",5000,25000,2500.00,0.727,2045,,1.00,vehicles,1,5000,L,0.00266,tCO2e/L,"Fleet Diesel Log",13.30
   FY2025-26,"Sample Campus",5000,25000,2500.00,0.727,2045,,1.00,commuting,3,400.00,tCO2e,1.0,tCO2e/tCO2e,"Campus Commute Survey",400.00
   FY2025-26,"Sample Campus",5000,25000,2500.00,0.727,2045,,1.00,food,3,150.00,tCO2e,1.0,tCO2e/tCO2e,"Canteen Meal Log",150.00
   FY2025-26,"Sample Campus",5000,25000,2500.00,0.727,2045,,1.00,waste,3,40,MT,0.580,tCO2e/MT,"US EPA Landfill Average",23.20
   FY2025-26,"Sample Campus",5000,25000,2500.00,0.727,2045,,1.00,business_travel,3,26.66,tCO2e,1.0,tCO2e/tCO2e,"Admin Travel Log",26.66
   FY2025-26,"Sample Campus",5000,25000,2500.00,0.727,2045,,1.00,capital_goods,3,200.00,tCO2e,1.0,tCO2e/tCO2e,"Procurement CapEx Log",200.00
   ```
4. **Command to run it** (replace `my_campus_example.csv` with your own saved file path):
   ```powershell
   & "C:\Program Files\QGIS 4.0.0\apps\Python312\python.exe" "d:\project2\deliverables\advisor\mitigation_advisor.py" --input "d:\project2\deliverables\advisor\my_campus_example.csv"
   ```
   **Exact output:**
   ```text
   ADVISOR COMPLETE | Dataset=my_campus_example | TargetYear=2045 | Baseline=2500.00 | ClassA_Cut=1799.63 | ClassC_Flux=5.50 | ExtGap=694.87
   Outputs saved in: D:\project2\deliverables\advisor\outputs
   ```

---

## 5. How to Change the Grid Emission Factor & Target Year
- **Option A (Quick command-line override):** Add `--grid-ef` (`0.710`, `0.727`, `0.823`, `0.9185`, or `0.919`) and `--target-year`:
  ```powershell
  & "C:\Program Files\QGIS 4.0.0\apps\Python312\python.exe" "d:\project2\deliverables\advisor\mitigation_advisor.py" --input "d:\project2\deliverables\advisor\upes_case_a_2024_25.csv" --grid-ef 0.727 --target-year 2040
  ```
  **Exact output:**
  ```text
  ADVISOR COMPLETE | Dataset=upes_case_a_2024_25 | TargetYear=2040 | Baseline=7318.18 | ClassA_Cut=4763.05 | ClassC_Flux=3.45 | ExtGap=2551.68
  Outputs saved in: D:\project2\deliverables\advisor\outputs
  ```
- **Option B (Inside your CSV):** Edit the `grid_ef_choice` and `target_year` columns on row 1 of your CSV, save, and run without `--grid-ef` / `--target-year`. Note that every run still prints all 5 Grid EF sensitivities (`0.710` to `0.919`) inside Section 5 of the report.

---

## 6. Five Most Likely Errors & Exact Fixes

| Error | What Went Wrong | Exact Fix |
| :--- | :--- | :--- |
| **`Program 'python.exe' failed to run`** | You typed `python` instead of a full Python path. | Always start commands with `& "C:\Users\OMEN\AppData\Local\Python\pythoncore-3.15-64\python.exe"` or `& "C:\Program Files\QGIS 4.0.0\apps\Python312\python.exe"`. |
| **`unit/factor mismatch` (`kWh` vs `MWh`)** | Electricity `unit` says `kWh` while `emission_factor` is `tCO2e/MWh` (1,000× off). | Either use `unit = kWh` with `ef_unit = tCO2e/kWh` (e.g. `0.000727`), **or** `unit = MWh` with `ef_unit = tCO2e/MWh` (e.g. `0.727`). |
| **`Input missing required emission source lines`** | One of the 10 mandatory `source` names is missing or misspelled. | Include all 10 rows (`0` is allowed for `activity_amount`/`tco2e` if unused, e.g., `diesel = 0.0`): `electricity`, `lpg`, `diesel`, `refrigerants`, `vehicles`, `commuting`, `food`, `waste`, `business_travel`, `capital_goods`. |
| **Wrong column name / `KeyError` / metadata missing** | Column headers in row 1 were renamed, uppercased, or had trailing spaces. | Keep exact lowercase column headers from [my_campus_template.csv](file:///d:/project2/deliverables/advisor/my_campus_template.csv) and fill `year`, `campus_name`, `headcount`, and `stated_total_tco2e` on row 1. |
| **`No such file or directory` / path broken at space** | A folder or filename has a space (e.g. `My Data.csv`) and wasn't wrapped in quotes. | Wrap the full file path in double quotes `"..."` (e.g. `--input "d:\my folder\campus data.csv"`). |

---

## 7. How to Open the Results (`d:\project2\deliverables\advisor\outputs\`)
For any run named `<dataset>` on date `<YYYY-MM-DD>`:
- **Full Written Report (`.md`):** `<dataset>_Mitigation_Report_<YYYY-MM-DD>.md` — open in **VS Code**, Notepad, or any Markdown viewer for the summary paragraph, tables, Monte Carlo bounds, and dropped items.
- **Waterfall Chart (`.svg`):** `<dataset>_Waterfall_<YYYY-MM-DD>.svg` — **double-click to open in Edge / Chrome** for the crisp step-by-step chart from baseline to remaining external gap.
- **Ordered Action Plan & Line Summary (`.csv`):** `<dataset>_Ordered_Action_Plan_<YYYY-MM-DD>.csv` (ranked measures, `HOW` instructions, Class B `0` credit, Class C flux, and unquantified items) and `<dataset>_Mitigation_Summary_<YYYY-MM-DD>.csv` — **double-click to open directly in Excel**.
