# UPES Bidholi Campus Carbon Neutrality Analysis

Research application for assessing:

- campus greenhouse-gas emissions
- vegetation carbon stock
- annual carbon sequestration
- carbon balance
- predictive carbon-neutrality scenarios.

> **Research Notice:** All operational baselines (`UPES-GHG-Report 2024-25.pdf` Case A `8,271.00 tCO2e/yr`, `Case B Hybrid` sensitivity) and trajectory forecasts (`2025–2060`) in this repository are **`PROVISIONAL — NOT REAL TIME-1 FIELD DATA`**, reported on a **`provisional, institution-wide basis`** (`Bidholi + Kandoli`) until Time-1 field census (`Z01–Z09`) and campus-split institutional records (`REQ-01`–`REQ-07`) arrive. All mitigation scenarios and advisor outputs represent analytical engineering potential only, not official UPES commitments.

## Researcher

Prabuddha Maitreya

## Research Mentors

Mentor 1: Dr. Sanjay Bhutani  
Mentor 2: Dr. Balendu Shekhar Giri

---

## Repository Structure

```text
project2/
├── app.py                              # Unified Streamlit Cloud entry point
├── requirements.txt                    # Clean cloud Python dependencies
├── README.md
├── .gitignore
├── .streamlit/
│   ├── config.toml                     # Streamlit server & theme settings
│   └── secrets.toml.example            # Template for optional secrets (never commit secrets.toml)
└── deliverables/
    ├── advisor/
    │   ├── mitigation_advisor.py       # Rule-based sequential Class A/B/C engine + Monte Carlo
    │   ├── mitigation_catalogue.csv    # 24-row sourced mitigation catalogue
    │   ├── upes_case_a_2024_25.json    # Case A FY2024-25 GHG baseline
    │   ├── upes_case_a_2024_25.csv
    │   └── Mitigation_Advisor.html     # Standalone/local browser UI
    ├── engine/
    │   ├── run_carbon_balance_engine.py # Phase 6 tree allometry & T5 trajectory engine
    │   ├── run_provisional_case_a.py   # Case A/B 2025-2060 Monte Carlo sweep
    │   ├── run_tasks2_to_4_analyses.py # CapGoods, Sobol sensitivity & planting-area scenarios
    │   ├── Params_Allometry_and_Model.csv
    │   ├── Params_Scenarios.csv
    │   ├── SYNTHETIC_Test_Census.csv
    │   └── SYNTHETIC_Test_Emissions.csv
    ├── outputs/                        # Provisional trajectory matrices, thesis report & slides
    ├── Phase4_Species_Reference_Table.csv
    └── Phase5_Wood_Density_Database.csv
```

---

## Installation

```bash
git clone <repository-url>
cd <repository>
python -m venv .venv
```

Windows activation:

```bash
.venv\Scripts\activate
```

Linux / macOS activation:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run:

```bash
streamlit run app.py
```

---

## Deploying to Streamlit Community Cloud

1. Push this repository to **GitHub** on branch `main`.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) with your GitHub account.
3. Click **New app**, select your GitHub repository and branch `main`.
4. Set **Main file path** to `app.py`.
5. Configure any optional secrets under **Advanced settings → Secrets** (keep `.streamlit/secrets.toml` uncommitted locally).
6. Click **Deploy!** and verify the live public URL.
