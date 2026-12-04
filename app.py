"""
Streamlit Community Cloud Entry Point:
UPES Bidholi Campus Carbon Neutrality Analysis Dashboard.

Directly imports and runs existing rule-based scientific engines:
- deliverables/advisor/mitigation_advisor.py
- deliverables/engine/run_carbon_balance_engine.py
Uses deployment-safe pathlib relative paths (zero Windows-only paths).
"""

import json
import math
import os
import sys
import tempfile
from pathlib import Path

# Ensure matplotlib uses a writable temp cache dir on restricted/cloud hosts
os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "mpl_cache_upes"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="UPES Carbon Neutrality Dashboard",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Deployment-safe cross-platform relative paths (Linux / Streamlit Cloud safe)
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
DELIVERABLES_DIR = BASE_DIR / "deliverables"
ADVISOR_DIR = DELIVERABLES_DIR / "advisor"
ENGINE_DIR = DELIVERABLES_DIR / "engine"
OUTPUTS_DIR = DELIVERABLES_DIR / "outputs"

for _p in (str(ADVISOR_DIR), str(ENGINE_DIR), str(BASE_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

try:
    import mitigation_advisor as adv  # noqa: E402
    import run_carbon_balance_engine as cb_eng  # noqa: E402
except ModuleNotFoundError as exc:
    st.error(
        f"**Deployment Missing Subfolders (`{exc.name}` not found)**\n\n"
        f"`app.py` expects the `deliverables/` folder (`deliverables/advisor/mitigation_advisor.py` and "
        f"`deliverables/engine/run_carbon_balance_engine.py`) in the same GitHub repository.\n\n"
        f"**Files currently present in `{BASE_DIR}`:** `{sorted(p.name for p in BASE_DIR.iterdir())}`\n\n"
        "Please upload/push the entire `deliverables/` folder to GitHub alongside `app.py` and click **Reboot app**."
    )
    st.stop()

CASE_A_JSON = ADVISOR_DIR / "upes_case_a_2024_25.json"
CATALOGUE_CSV = ADVISOR_DIR / "mitigation_catalogue.csv"
PARAMS_CSV = ENGINE_DIR / "Params_Allometry_and_Model.csv"
WD_DB_CSV = DELIVERABLES_DIR / "Phase5_Wood_Density_Database.csv"
SPECIES_REF_CSV = DELIVERABLES_DIR / "Phase4_Species_Reference_Table.csv"
SYNTHETIC_CENSUS_CSV = ENGINE_DIR / "SYNTHETIC_Test_Census.csv"
T5_SUMMARY_CSV = OUTPUTS_DIR / "PROVISIONAL_T5_Summary_Matrix.csv"
T5_TRAJ_CSV = OUTPUTS_DIR / "PROVISIONAL_T5_Trajectories_2025_2060.csv"
PLANT_SCEN_CSV = OUTPUTS_DIR / "PROVISIONAL_Planting_Area_Scenarios.csv"
DATA_PRIO_CSV = OUTPUTS_DIR / "PROVISIONAL_Data_Priority_Sensitivity.csv"
BIDHOLI_SENS_CSV = OUTPUTS_DIR / "PROVISIONAL_Bidholi_Fallback_Sensitivity.csv"


# ---------------------------------------------------------------------------
# Cached read-only loaders with graceful missing-file handling
# ---------------------------------------------------------------------------
def _safe_float(val, default: float | None = None) -> float | None:
    try:
        if val is None or (isinstance(val, float) and math.isnan(val)):
            return default
        s = str(val).strip()
        if not s:
            return default
        return float(s)
    except (TypeError, ValueError):
        return default


@st.cache_data(show_spinner=False)
def load_json_cached(path_str: str) -> dict | None:
    p = Path(path_str)
    if not p.exists():
        return None
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)


def _safe_float(val, default: float | None = None) -> float | None:
    try:
        if val is None or (isinstance(val, float) and math.isnan(val)):
            return default
        s = str(val).strip()
        if not s:
            return default
        return float(s)
    except (TypeError, ValueError):
        return default


@st.cache_data(show_spinner=False)
def load_csv_cached(path_str: str) -> pd.DataFrame | None:
    p = Path(path_str)
    if not p.exists():
        return None
    return pd.read_csv(p, encoding="utf-8-sig")


def _safe_float(val, default: float | None = None) -> float | None:
    try:
        if val is None or (isinstance(val, float) and math.isnan(val)):
            return default
        s = str(val).strip()
        if not s:
            return default
        return float(s)
    except (TypeError, ValueError):
        return default


@st.cache_data(show_spinner=False)
def load_catalogue_cached(path_str: str) -> list[dict] | None:
    p = Path(path_str)
    if not p.exists():
        return None
    return adv.load_catalogue(p)


def _safe_float(val, default: float | None = None) -> float | None:
    try:
        if val is None or (isinstance(val, float) and math.isnan(val)):
            return default
        s = str(val).strip()
        if not s:
            return default
        return float(s)
    except (TypeError, ValueError):
        return default


@st.cache_data(show_spinner=False)
def run_advisor_cached(payload_json: str, catalogue_path_str: str) -> tuple[int, dict]:
    cat = adv.load_catalogue(Path(catalogue_path_str))
    payload = json.loads(payload_json)
    return adv.run_gui_analysis(payload, cat)


def read_uploaded_table(uploaded_file) -> pd.DataFrame:
    name = uploaded_file.name.lower()
    if name.endswith(".xlsx") or name.endswith(".xls"):
        return pd.read_excel(uploaded_file)
    return pd.read_csv(uploaded_file, encoding="utf-8-sig")


def build_waterfall_figure(primary: dict, title: str):
    bars = [("Baseline", 0.0, primary["totalBaseline"], "#334155", f"{primary['totalBaseline']:,.0f}")]
    running = primary["totalBaseline"]
    for r in primary["rankedA"]:
        if r["avoidedCentral"] <= 0.5:
            continue
        nxt = max(0.0, running - r["avoidedCentral"])
        col = "#0284c7" if r["tier"] == "Quick_Win" else "#2563eb"
        bars.append((r["id"], nxt, running, col, f"-{r['avoidedCentral']:,.0f}"))
        running = nxt
    bars.append(("Post-A Gap", 0.0, running, "#f59e0b", f"{running:,.0f}"))
    c_flux = primary["classCFlux"]["central"]
    if c_flux > 0:
        nxt = max(0.0, running - c_flux)
        bars.append(("C-01 Trees", nxt, running, "#16a34a", f"-{c_flux:,.1f}"))
        running = nxt
    bars.append(("Ext. Gap", 0.0, running, "#dc2626", f"{running:,.0f}"))

    fig, ax = plt.subplots(figsize=(10.5, 4.3), dpi=130)
    xs = range(len(bars))
    for i, (_lbl, lo, hi, col, txt) in enumerate(bars):
        height = max(2.0, hi - lo)
        ax.bar(i, height, bottom=lo, color=col, width=0.62, edgecolor="none")
        ax.text(i, hi + max(primary["totalBaseline"] * 0.015, 40), txt, ha="center", va="bottom", fontsize=8, fontweight="bold")
    ax.set_xticks(list(xs))
    ax.set_xticklabels([b[0] for b in bars], rotation=28, ha="right", fontsize=8.5)
    ax.set_ylabel("Emissions / Residual (tCO2e/yr)", fontsize=9)
    ax.set_title(title, fontsize=10.5, fontweight="bold", pad=10)
    ax.set_ylim(0, max(primary["totalBaseline"] * 1.16, 100.0))
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    return fig


def main():
    st.title("UPES Bidholi Campus Carbon Neutrality Analysis")
    st.caption(
        "Rule-Based Sequential Mitigation Advisor, Phase 6 Biomass Allometry & 2025–2060 Predictive Engine | "
        "Researcher: Prabuddha Maitreya | Mentors: Dr. Sanjay Bhutani & Dr. Balendu Shekhar Giri"
    )
    st.warning(
        "**PROVISIONAL BOUNDARY NOTICE (`NOT REAL TIME-1 FIELD DATA`):** All GHG baselines (`UPES-GHG-Report 2024-25.pdf` "
        "Case A = `8,271.00 tCO2e/yr`) represent **provisional, institution-wide (`Bidholi + Kandoli`)** benchmarks until Time-1 "
        "field census (`Z01–Z09`) and campus-split records (`REQ-01`–`REQ-07`) arrive. Mitigation figures represent analytical potential only, NOT institutional commitments."
    )

    case_a_raw = load_json_cached(str(CASE_A_JSON))
    catalogue = load_catalogue_cached(str(CATALOGUE_CSV))
    if case_a_raw is None or catalogue is None:
        st.error(
            f"Required advisor datasets could not be found (`{CASE_A_JSON.name}` / `{CATALOGUE_CSV.name}`). "
            "Verify that `deliverables/advisor/` data files are present in the repository."
        )
        return

    # -----------------------------------------------------------------------
    # Sidebar: Shared Scenario & Mitigation Advisor Controls
    # -----------------------------------------------------------------------
    st.sidebar.header("Scenario Controls")

    ef_options = {lbl: (key, val) for key, lbl, val in adv.GUI_GRID_EF_META}
    default_ef_lbl = [lbl for k, lbl, _v in adv.GUI_GRID_EF_META if k == "0.9185"][0]
    selected_ef_lbl = st.sidebar.selectbox(
        "Grid Emission Factor (CEA, UNVERIFIED)",
        list(ef_options.keys()),
        index=list(ef_options.keys()).index(default_ef_lbl),
    )
    grid_ef_key, grid_ef_val = ef_options[selected_ef_lbl]

    basis_choice = st.sidebar.radio(
        "Electricity Accounting Basis",
        ["market", "location"],
        format_func=lambda x: "Market-Based (Green PPA A-02 active)" if x == "market" else "Location-Based (Green PPA A-02 = 0 credit)",
    )
    target_year = st.sidebar.slider("Target Year", 2025, 2060, 2045, 1)
    bidholi_pct = st.sidebar.slider("Share Attributed to Bidholi (%)", 40, 100, 100, 5)
    growth_pct = st.sidebar.slider("Annual Headcount Growth Rate (%/yr)", 0.0, 3.0, 0.0, 0.5)
    land_ha = st.sidebar.number_input("Land Available for Planting (ha)", min_value=0.0, max_value=50.0, value=0.62645, step=0.05, format="%.5f")

    st.sidebar.markdown("---")
    preset_choice = st.sidebar.selectbox(
        "Mitigation Preset",
        ["All quantified", "Quick wins only (< 1 yr)", "Quick + medium (<= 5 yr)", "Without green PPA (No A-02)", "Custom"],
        index=0,
    )

    if "measure_state" not in st.session_state:
        st.session_state.measure_state = {
            m["measure_id"]: {
                "enabled": (m["class"] != "B" and m["status_flag"] != "UNQUANTIFIED"),
                "val": m["central"],
            }
            for m in catalogue
        }

    # Apply preset when changed from previous preset
    if st.session_state.get("_last_preset") != preset_choice and preset_choice != "Custom":
        for m in catalogue:
            mid = m["measure_id"]
            if m["class"] == "B" or m["status_flag"] == "UNQUANTIFIED":
                continue
            st.session_state.measure_state[mid]["val"] = m["central"]
            if preset_choice.startswith("Quick wins"):
                st.session_state.measure_state[mid]["enabled"] = m["package_tier"] == "Quick_Win"
            elif preset_choice.startswith("Quick + medium"):
                st.session_state.measure_state[mid]["enabled"] = m["package_tier"] in ("Quick_Win", "Medium")
            elif preset_choice.startswith("Without green"):
                st.session_state.measure_state[mid]["enabled"] = mid != "A-02"
            else:
                st.session_state.measure_state[mid]["enabled"] = True
        st.session_state["_last_preset"] = preset_choice
    else:
        st.session_state["_last_preset"] = preset_choice

    # Default lines from Case A JSON
    default_lines = [
        {
            "source": ln["source"],
            "scope": ln["scope"],
            "amount": ln["activity_amount"],
            "unit": ln["unit"],
            "ef": ln["emission_factor"],
            "ef_unit": ln["ef_unit"],
            "ef_source": ln["ef_source"],
            "tco2e": ln["tco2e"],
        }
        for ln in case_a_raw["emission_lines"]
    ]
    if "active_lines" not in st.session_state:
        st.session_state.active_lines = default_lines
        st.session_state.active_dataset = case_a_raw["metadata"]["dataset_name"]
        st.session_state.active_year = case_a_raw["metadata"]["year"]
        st.session_state.active_stated_total = float(case_a_raw["metadata"]["stated_total_tco2e"])
        st.session_state.active_headcount = float(case_a_raw["metadata"]["headcount"])

    payload = {
        "metadata": {
            "dataset": st.session_state.active_dataset,
            "year": st.session_state.active_year,
            "statedTotal": st.session_state.active_stated_total,
            "headcount": st.session_state.active_headcount,
            "gridEf": grid_ef_val,
            "gridEfKey": grid_ef_key,
            "basis": basis_choice,
            "targetYear": target_year,
            "bidholiPct": bidholi_pct,
            "growthPct": growth_pct,
            "landHa": land_ha,
        },
        "lines": st.session_state.active_lines,
        "measureState": st.session_state.measure_state,
        "withMC": True,
    }
    status_code, res = run_advisor_cached(json.dumps(payload, sort_keys=True), str(CATALOGUE_CSV))

    # -----------------------------------------------------------------------
    # Main Navigation Tabs
    # -----------------------------------------------------------------------
    tab_ov, tab_sim, tab_ghg, tab_tree, tab_fut = st.tabs([
        "Overview & Neutrality",
        "Mitigation Simulator",
        "GHG Inventory & Sensitivity",
        "Tree Inventory & Calculator",
        "2025–2060 Pathways & Planting",
    ])

    # === TAB 1: OVERVIEW & NEUTRALITY BALANCE ===
    with tab_ov:
        if status_code != 200 or not res.get("valid"):
            st.error("Validation halted calculation:\n" + "\n".join(f"- {e}" for e in res.get("errors", [])))
        else:
            p = res["primary"]
            m_res = res["marketRes"]
            l_res = res["locRes"]
            mc = res["mc"]
            pct_cut = (p["totAvoided"]["central"] / p["totalBaseline"] * 100.0) if p["totalBaseline"] > 0 else 0.0
            bio_offset_base = (25.0 / p["totalBaseline"] * 100.0) if p["totalBaseline"] > 0 else 0.0

            c1, c2, c3, c4, c5 = st.columns(5)
            c1.metric("Baseline Emissions", f"{p['totalBaseline']:,.2f} tCO2e/yr", f"Grid EF {grid_ef_key} UNVERIFIED")
            c2.metric("Class A Avoided", f"{p['totAvoided']['central']:,.2f} tCO2e/yr", f"{pct_cut:.1f}% sequential cut")
            c3.metric("Post-Class-A Residual", f"{p['postAResidual']['central']:,.2f} tCO2e/yr")
            c4.metric("Class C Planting Flux", f"{p['classCFlux']['central']:,.2f} tCO2/yr", f"{land_ha:.3f} ha (Base sink ~{bio_offset_base:.2f}%)")
            c5.metric("External Removal Gap", f"{p['extGap']['central']:,.2f} tCO2e/yr", f"Target {target_year}")

            st.subheader("Accounting Basis Comparison & Segregated Intervention Classes")
            b1, b2, b3 = st.columns(3)
            a02_mkt = next((x["avoidedCentral"] for x in m_res["rankedA"] if x["id"] == "A-02"), 0.0)
            b1.info(
                f"**Market-Based Basis {'(ACTIVE)' if basis_choice == 'market' else ''}**\n\n"
                f"- Green PPA (A-02): **{a02_mkt:,.2f} tCO2e/yr**\n"
                f"- Class A Cut: **{m_res['totAvoided']['central']:,.2f} tCO2e/yr**\n"
                f"- External Gap: **{m_res['extGap']['central']:,.2f} tCO2e/yr**"
            )
            b2.info(
                f"**Location-Based Basis {'(ACTIVE)' if basis_choice == 'location' else ''}**\n\n"
                f"- Green PPA (A-02): **0.00 tCO2e/yr** (contractual excluded)\n"
                f"- Class A Cut: **{l_res['totAvoided']['central']:,.2f} tCO2e/yr**\n"
                f"- External Gap: **{l_res['extGap']['central']:,.2f} tCO2e/yr**"
            )
            b3.success(
                "**Strict Class Separation**\n\n"
                f"- **Class A (Reductions):** `{p['totAvoided']['low']:,.2f} – {p['totAvoided']['high']:,.2f}` tCO2e/yr\n"
                f"- **Class B (MRV Only):** **0.00 tCO2e/yr** ({len(p['classB'])} locked measures)\n"
                f"- **Class C (Tree Flux):** `{p['classCFlux']['low']:,.2f} – {p['classCFlux']['high']:,.2f}` tCO2/yr (stock kept separate)"
            )

            st.subheader("Sequential Mitigation Waterfall")
            fig = build_waterfall_figure(p, f"Sequential Mitigation Waterfall — {res['settings']['dataset']} ({basis_choice.title()}-Based)")
            st.pyplot(fig)
            plt.close(fig)

            st.subheader("1,000-Trial Monte Carlo Uncertainty & 5-Grid-EF Sweep")
            mc_col, ef_col = st.columns(2)
            with mc_col:
                mc_df = pd.DataFrame([
                    {
                        "Monte Carlo Scope": f"Fixed Grid EF ({grid_ef_key})",
                        "P10 Cut": round(mc["fixedRed"][0], 2),
                        "P50 Cut": round(mc["fixedRed"][1], 2),
                        "P90 Cut": round(mc["fixedRed"][2], 2),
                        "P10 Ext. Gap": round(mc["fixedGap"][0], 2),
                        "P50 Ext. Gap": round(mc["fixedGap"][1], 2),
                        "P90 Ext. Gap": round(mc["fixedGap"][2], 2),
                    },
                    {
                        "Monte Carlo Scope": "Joint Across All 5 Grid EFs",
                        "P10 Cut": round(mc["jointRed"][0], 2),
                        "P50 Cut": round(mc["jointRed"][1], 2),
                        "P90 Cut": round(mc["jointRed"][2], 2),
                        "P10 Ext. Gap": round(mc["jointGap"][0], 2),
                        "P50 Ext. Gap": round(mc["jointGap"][1], 2),
                        "P90 Ext. Gap": round(mc["jointGap"][2], 2),
                    },
                ])
                st.dataframe(mc_df, width="stretch", hide_index=True)

            with ef_col:
                ef_df = pd.DataFrame([
                    {
                        "Grid EF Candidate (UNVERIFIED)": e["key"],
                        "Baseline": round(e["res"]["totalBaseline"], 2),
                        "Class A Cut": round(e["res"]["totAvoided"]["central"], 2),
                        "Post-A Gap": round(e["res"]["postAResidual"]["central"], 2),
                        "Class C Flux": round(e["res"]["classCFlux"]["central"], 2),
                        "Ext. Gap": round(e["res"]["extGap"]["central"], 2),
                    }
                    for e in res["efSweep"]
                ])
                st.dataframe(ef_df, width="stretch", hide_index=True)

            drop_ids = ", ".join(u["id"] for u in p["unquantified"])
            top1 = p["rankedA"][0] if p["rankedA"] else None
            st.info(
                f"**Plain-Language Summary:** For `{res['settings']['dataset']}` ({bidholi_pct}% Bidholi share, target `{target_year}`, "
                f"`{growth_pct:.1f}%/yr` growth, `{basis_choice}`-based basis), rebuilt baseline emissions equal **{p['totalBaseline']:,.2f} tCO2e/yr**. "
                f"Sequential Class A cuts avoid **{p['totAvoided']['central']:,.2f} tCO2e/yr** ({pct_cut:.1f}%), led by "
                f"`{top1['id'] if top1 else 'N/A'}` ({top1['avoidedCentral']:,.2f} tCO2e/yr if enabled). Class B monitoring measures contribute **0.00 tCO2e/yr**; "
                f"Class C planting on `{land_ha:.3f} ha` adds **{p['classCFlux']['central']:,.2f} tCO2/yr**, leaving **{p['extGap']['central']:,.2f} tCO2e/yr** "
                f"for external removals (Joint-EF Monte Carlo median P50 gap = **{mc['jointGap'][1]:,.2f} tCO2e/yr**). Unquantified excluded: `{drop_ids}`."
            )

    # === TAB 2: MITIGATION SIMULATOR & CUSTOM CSV/XLSX ===
    with tab_sim:
        st.subheader("1. Custom Emissions Dataset Upload & Editor")
        up_col1, up_col2 = st.columns([2, 1])
        with up_col1:
            uploaded_emis = st.file_uploader("Upload campus emissions (.csv or .xlsx)", type=["csv", "xlsx"], key="emis_up")
            if uploaded_emis is not None:
                try:
                    df_up = read_uploaded_table(uploaded_emis)
                    req_cols = {"source", "scope", "activity_amount", "unit", "emission_factor", "ef_unit", "tco2e"}
                    df_up.columns = [str(c).strip().lower() for c in df_up.columns]
                    if not req_cols.issubset(set(df_up.columns)):
                        st.error(f"Uploaded file missing required columns: {sorted(req_cols - set(df_up.columns))}")
                    else:
                        new_lines = []
                        for _, r in df_up.iterrows():
                            new_lines.append({
                                "source": str(r["source"]).strip(),
                                "scope": int(r["scope"]),
                                "amount": float(r["activity_amount"]),
                                "unit": str(r["unit"]).strip(),
                                "ef": float(r["emission_factor"]),
                                "ef_unit": str(r["ef_unit"]).strip(),
                                "ef_source": str(r.get("ef_source", "User Upload") or "User Upload"),
                                "tco2e": float(r["tco2e"]),
                            })
                        st.session_state.active_lines = new_lines
                        st.session_state.active_dataset = Path(uploaded_emis.name).stem
                        if "stated_total_tco2e" in df_up.columns and pd.notna(df_up.loc[0, "stated_total_tco2e"]):
                            st.session_state.active_stated_total = float(df_up.loc[0, "stated_total_tco2e"])
                        else:
                            st.session_state.active_stated_total = sum(x["tco2e"] for x in new_lines)
                        st.success(f"Loaded {len(new_lines)} emission rows from `{uploaded_emis.name}`.")
                        st.rerun()
                except Exception as exc:
                    st.error(f"Could not parse uploaded emissions file: {exc}")
        with up_col2:
            if st.button("Reset to UPES Case A", width="stretch"):
                st.session_state.active_lines = default_lines
                st.session_state.active_dataset = case_a_raw["metadata"]["dataset_name"]
                st.session_state.active_stated_total = float(case_a_raw["metadata"]["stated_total_tco2e"])
                st.rerun()

        lines_df = pd.DataFrame(st.session_state.active_lines)
        edited_df = st.data_editor(
            lines_df,
            num_rows="fixed",
            width="stretch",
            disabled=["source", "scope", "unit", "ef_unit", "ef_source"],
            key="lines_editor",
        )
        if not edited_df.equals(lines_df):
            updated_rows = edited_df.to_dict(orient="records")
            # Keep activity amount synced when tCO2e edited directly on unit factors
            for orig, upd in zip(st.session_state.active_lines, updated_rows):
                if float(upd["tco2e"]) != float(orig["tco2e"]) and float(upd["ef"]) > 0 and float(upd["amount"]) == float(orig["amount"]):
                    upd["amount"] = round(float(upd["tco2e"]) / float(upd["ef"]), 4)
                elif (float(upd["amount"]) != float(orig["amount"]) or float(upd["ef"]) != float(orig["ef"])) and float(upd["tco2e"]) == float(orig["tco2e"]):
                    u_l = str(upd["unit"]).lower()
                    eu_l = str(upd["ef_unit"]).lower()
                    if not (upd["source"] == "electricity" and u_l == "kwh" and "mwh" in eu_l):
                        upd["tco2e"] = round(float(upd["amount"]) * float(upd["ef"]), 2)
            st.session_state.active_lines = updated_rows
            st.rerun()

        st.subheader("2. Interactive 24-Measure Mitigation Catalogue Controls")
        cat_a = [m for m in catalogue if m["class"] == "A" and m["status_flag"] != "UNQUANTIFIED"]
        cat_b = [m for m in catalogue if m["class"] == "B"]
        cat_c = [m for m in catalogue if m["class"] == "C" and m["status_flag"] != "UNQUANTIFIED"]
        cat_u = [m for m in catalogue if m["status_flag"] == "UNQUANTIFIED"]

        with st.expander(f"Class A Quantified Reduction Measures ({len(cat_a)})", expanded=True):
            cols_a = st.columns(2)
            for idx, m in enumerate(cat_a):
                mid = m["measure_id"]
                st_m = st.session_state.measure_state[mid]
                with cols_a[idx % 2]:
                    en = st.checkbox(f"{mid}: {m['measure_name']} (`{m['affected_source_line']}`)", value=st_m["enabled"], key=f"chk_{mid}")
                    val_pct = st.slider(
                        f"{mid} Abatement % ({m['lead_time_yr']} yr)",
                        min_value=int(round(m["low"] * 100)),
                        max_value=int(round(m["high"] * 100)),
                        value=int(round(st_m["val"] * 100)),
                        disabled=not en,
                        help=m["source_citation"],
                        key=f"sld_{mid}",
                    )
                    st.session_state.measure_state[mid]["enabled"] = en
                    st.session_state.measure_state[mid]["val"] = val_pct / 100.0

        with st.expander(f"Class B Monitoring Measures — LOCKED 0 Credit ({len(cat_b)})"):
            st.dataframe(
                pd.DataFrame([{"ID": b["measure_id"], "Measure": b["measure_name"], "Direct Credit": "0.00 (LOCKED)", "Source": b["source_citation"]} for b in cat_b]),
                width="stretch",
                hide_index=True,
            )

        with st.expander(f"Class C On-Campus Sequestration ({len(cat_c)}) & Unquantified ({len(cat_u)})"):
            for c in cat_c:
                cid = c["measure_id"]
                en_c = st.checkbox(f"{cid}: {c['measure_name']}", value=st.session_state.measure_state[cid]["enabled"], key=f"chk_{cid}")
                val_c = st.slider(
                    f"{cid} Rate (tCO2/ha/yr)",
                    min_value=float(c["low"]),
                    max_value=float(c["high"]),
                    value=float(st.session_state.measure_state[cid]["val"]),
                    step=0.05,
                    disabled=not en_c,
                    key=f"sld_{cid}",
                )
                st.session_state.measure_state[cid]["enabled"] = en_c
                st.session_state.measure_state[cid]["val"] = val_c
            st.dataframe(
                pd.DataFrame([{"ID": u["measure_id"], "Class": u["class"], "Measure": u["measure_name"], "Status": "UNQUANTIFIED", "Data Needed": u["data_needed_to_firm"]} for u in cat_u]),
                width="stretch",
                hide_index=True,
            )

        if status_code == 200 and res.get("valid"):
            p = res["primary"]
            st.subheader("3. Source-Line Summary & Ordered Action Plan")
            sl_df = pd.DataFrame([
                {
                    "Source": x["source"],
                    "Scope": f"S{x['scope']}",
                    "Baseline (tCO2e/yr)": round(x["baseline"], 2),
                    "Best Measure": x["bestId"],
                    "Avoided Low": round(x["avoidedLow"], 2),
                    "Avoided Central": round(x["avoidedCentral"], 2),
                    "Avoided High": round(x["avoidedHigh"], 2),
                    "Residual (Central)": round(x["residualCentral"], 2),
                }
                for x in p["lineSummary"]
            ])
            st.dataframe(sl_df, width="stretch", hide_index=True)

            ap_df = pd.DataFrame([
                {
                    "Rank": i + 1,
                    "ID": r["id"],
                    "Measure": r["name"],
                    "Line Hit": r["line"],
                    "Cut (tCO2e/yr)": round(r["avoidedCentral"], 2),
                    "Lead (yr)": r["lead"],
                    "HOW": r["how"],
                    "Source": r["source"],
                    "Data Needed": r["data"],
                }
                for i, r in enumerate(p["rankedA"])
            ])
            st.dataframe(ap_df, width="stretch", hide_index=True)

            dl1, dl2 = st.columns(2)
            dl1.download_button(
                "Download Source-Line Summary (.csv)",
                data=sl_df.to_csv(index=False).encode("utf-8"),
                file_name=f"{res['settings']['dataset']}_Mitigation_Summary.csv",
                mime="text/csv",
            )
            dl2.download_button(
                "Download Full Results (.json)",
                data=json.dumps(res, indent=2).encode("utf-8"),
                file_name=f"{res['settings']['dataset']}_Results.json",
                mime="application/json",
            )

    # === TAB 3: GHG INVENTORY & SENSITIVITY ===
    with tab_ghg:
        st.subheader("Institutional GHG Baseline Reconciliation & Global Sensitivity")
        emis_df = pd.DataFrame(case_a_raw["emission_lines"])
        scope_agg = emis_df.groupby("scope", as_index=False)["tco2e"].sum()
        g1, g2 = st.columns(2)
        with g1:
            fig_s, ax_s = plt.subplots(figsize=(5.5, 3.8), dpi=120)
            ax_s.bar([f"Scope {s}" for s in scope_agg["scope"]], scope_agg["tco2e"], color=["#0ea5e9", "#0f766e", "#6366f1"])
            for i, v in enumerate(scope_agg["tco2e"]):
                ax_s.text(i, v + 80, f"{v:,.1f}", ha="center", fontsize=9, fontweight="bold")
            ax_s.set_ylabel("tCO2e/yr")
            ax_s.set_title("Case A Baseline by Scope (FY2024-25)", fontweight="bold")
            ax_s.set_ylim(0, max(scope_agg["tco2e"]) * 1.18)
            ax_s.spines["top"].set_visible(False)
            ax_s.spines["right"].set_visible(False)
            fig_s.tight_layout()
            st.pyplot(fig_s)
            plt.close(fig_s)
        with g2:
            st.dataframe(emis_df[["source", "scope", "activity_amount", "unit", "tco2e", "ef_source"]], width="stretch", hide_index=True)

        bid_df = load_csv_cached(str(BIDHOLI_SENS_CSV))
        if bid_df is not None:
            st.subheader("Provisional Bidholi Fallback Allocation Sensitivity (f = 0.50 / 0.65 / 0.80)")
            st.dataframe(bid_df, width="stretch", hide_index=True)

        prio_df = load_csv_cached(str(DATA_PRIO_CSV))
        if prio_df is not None:
            st.subheader("Saltelli-Sobol Global Sensitivity Ranking (2040 Net Emissions)")
            st.dataframe(prio_df, width="stretch", hide_index=True)

    # === TAB 4: TREE INVENTORY & CARBON CALCULATOR ===
    with tab_tree:
        st.subheader("Phase 6 Biometric Carbon Stock & Allometry Calculator")
        params_df = load_csv_cached(str(PARAMS_CSV))
        wd_df = load_csv_cached(str(WD_DB_CSV))
        sp_df = load_csv_cached(str(SPECIES_REF_CSV))
        syn_df = load_csv_cached(str(SYNTHETIC_CENSUS_CSV))

        if params_df is None or wd_df is None:
            st.error("Missing `Params_Allometry_and_Model.csv` or `Phase5_Wood_Density_Database.csv` in `deliverables/`.")
        else:
            pmap = {}
            for _, r in params_df.iterrows():
                fv = _safe_float(r.get("Value_Central"))
                if fv is not None:
                    pmap[str(r["Parameter_Name"])] = fv
            c_coeff = pmap["Chave2014_Eq4_Coeff"]
            c_exp = pmap["Chave2014_Eq4_Exp"]
            site_e = pmap["Bidholi_Bioclimatic_E"]
            rs_def = pmap["Root_to_Shoot_Ratio"]
            cf_def = pmap["Carbon_Fraction_CF"]
            c_to_co2 = pmap["C_to_CO2_Ratio"]

            st.markdown("**Single-Stem Allometric Calculator** (`Chave et al., 2014` Eq. 4 / Eq. 7 & `Nogueira Junior et al., 2014` Eq. 5)")
            t1, t2, t3, t4 = st.columns(4)
            in_mode = t1.radio("Measurement Input", ["DBH (cm)", "GBH (cm -> DBH = GBH / pi)"])
            raw_dim = t2.number_input("Stem Diameter or Girth (cm)", min_value=1.0, max_value=300.0, value=28.5, step=0.5)
            dbh_cm = raw_dim / math.pi if in_mode.startswith("GBH") else raw_dim
            height_m = t3.number_input("Total Height H (m; 0 triggers Eq. 7)", min_value=0.0, max_value=60.0, value=11.2, step=0.2)
            stratum = t4.selectbox("Size / Taxon Stratum", ["Tree_Main", "Sapling", "Palm", "Bamboo", "Dead_Standing"])

            sp_opts = {}
            for _, r in wd_df.iterrows():
                wv = _safe_float(r.get("GWDD_Interim_g_cm3"), 0.0) or 0.0
                sp_opts[f"{r['Species_Code']} — {r['Accepted_Scientific_Name']}"] = wv if wv > 0 else 0.570
            sp_choice = st.selectbox("Species Wood Density (GWDD Interim / UNVERIFIED-PRIMARY)", list(sp_opts.keys()))
            rho_val = st.number_input("Wood Density rho (g/cm³)", min_value=0.15, max_value=1.20, value=float(sp_opts[sp_choice]), step=0.01)

            if stratum in ("Palm", "Bamboo"):
                st.warning(f"`{stratum}` is **HELD** cleanly from dicot equations pending dedicated allometry (`Goodman et al., 2013` / `Kaushal et al., 2022`).")
            else:
                agb_kg, eq_used = cb_eng.dicot_agb_kg(dbh_cm, height_m, rho_val, stratum, c_coeff, c_exp, site_e)
                bgb_kg = agb_kg * rs_def
                tot_kg = agb_kg + bgb_kg
                c_t = (tot_kg / 1000.0) * cf_def
                co2_t = c_t * c_to_co2
                m1, m2, m3, m4, m5 = st.columns(5)
                m1.metric("DBH (cm)", f"{dbh_cm:.2f}")
                m2.metric("AGB (kg)", f"{agb_kg:,.2f}", eq_used)
                m3.metric("BGB (kg)", f"{bgb_kg:,.2f}", f"R:S = {rs_def}")
                m4.metric("Carbon Stock (t C)" if stratum != "Dead_Standing" else "Dead Necromass (t C)", f"{c_t:.4f}")
                m5.metric("CO2 Equivalent (tCO2)" if stratum != "Dead_Standing" else "Dead Necromass (tCO2)", f"{co2_t:.4f}")

            st.markdown("---")
            st.markdown("**Batch Tree Census Evaluator (SYNTHETIC Fixture or Uploaded `.csv`/`.xlsx`)**")
            census_up = st.file_uploader("Optional: Upload tree census (.csv or .xlsx)", type=["csv", "xlsx"], key="tree_up")
            if census_up is not None:
                c_df = read_uploaded_table(census_up)
                st.info(f"Evaluating uploaded census `{census_up.name}` ({len(c_df)} rows).")
            elif syn_df is not None:
                c_df = syn_df
                st.info("Showing built-in `SYNTHETIC_Test_Census.csv` (`SYNTHETIC_TEST_OUTPUT_DO_NOT_CITE`).")
            else:
                c_df = None

            if c_df is not None:
                wd_lookup = {}
                for _, r in wd_df.iterrows():
                    wv = _safe_float(r.get("GWDD_Interim_g_cm3"), 0.0) or 0.0
                    wd_lookup[str(r["Species_Code"])] = wv if wv > 0 else 0.570
                calc_rows = []
                for _, r in c_df.iterrows():
                    vt = str(r.get("Veg_Type", "Tree_Dicot"))
                    st_s = str(r.get("Size_Stratum", "Tree_Main"))
                    d1 = _safe_float(r.get("DBH_t1_cm"), 0.0) or 0.0
                    h1 = _safe_float(r.get("Height_t1_m"), 0.0) or 0.0
                    sp_c = str(r.get("Species_Code", ""))
                    rho_i = wd_lookup.get(sp_c, 0.570)
                    if vt in ("Palm", "Bamboo", "Climber_Area"):
                        calc_rows.append({"Tag_ID": r.get("Tag_ID"), "Zone": r.get("Zone_ID"), "Veg_Type": vt, "Equation": "HELD", "AGB_kg": None, "CO2_Stock_tCO2": None})
                    else:
                        agb_i, eq_i = cb_eng.dicot_agb_kg(d1, h1, rho_i, st_s, c_coeff, c_exp, site_e)
                        co2_i = ((agb_i * (1.0 + rs_def)) / 1000.0) * cf_def * c_to_co2
                        calc_rows.append({"Tag_ID": r.get("Tag_ID"), "Zone": r.get("Zone_ID"), "Veg_Type": vt, "Equation": eq_i, "AGB_kg": round(agb_i, 2), "CO2_Stock_tCO2": round(co2_i, 4)})
                st.dataframe(pd.DataFrame(calc_rows), width="stretch", hide_index=True)

        if sp_df is not None:
            with st.expander("Species Reference Table (`Phase4_Species_Reference_Table.csv`)"):
                st.dataframe(sp_df, width="stretch", hide_index=True)

    # === TAB 5: 2025-2060 PREDICTIVE PATHWAYS & PLANTING ===
    with tab_fut:
        st.subheader("2025–2060 Carbon-Neutrality Trajectories & Planting Area Bounds")
        traj_df = load_csv_cached(str(T5_TRAJ_CSV))
        sum_df = load_csv_cached(str(T5_SUMMARY_CSV))
        plant_df = load_csv_cached(str(PLANT_SCEN_CSV))

        if traj_df is None or sum_df is None:
            st.error("Provisional trajectory matrices were not found in `deliverables/outputs/`.")
        else:
            f1, f2, f3 = st.columns(3)
            treat_sel = f1.selectbox("Baseline Treatment", sorted(traj_df["Treatment"].unique()))
            ef_sel = f2.selectbox("Grid EF0 (tCO2e/MWh)", sorted(traj_df["Grid_EF0"].unique()), index=min(3, len(traj_df["Grid_EF0"].unique()) - 1))
            g_sel = f3.selectbox("Headcount Growth", sorted(traj_df["Headcount_Growth"].unique()))

            sub_t = traj_df[
                (traj_df["Treatment"] == treat_sel)
                & (traj_df["Grid_EF0"] == ef_sel)
                & (traj_df["Headcount_Growth"] == g_sel)
            ]
            fig_t, ax_t = plt.subplots(figsize=(10.5, 4.4), dpi=125)
            for scen_id, grp in sub_t.groupby("Scenario_ID"):
                ax_t.plot(grp["Year"], grp["Net_Total_tCO2e"], linewidth=2.0, label=scen_id)
            ax_t.axhline(0, color="#16a34a", linestyle="--", linewidth=1.2, label="Net Neutrality (0)")
            ax_t.set_title(f"2025–2060 Net Emissions ({treat_sel} | EF0={ef_sel} | growth={g_sel})", fontweight="bold")
            ax_t.set_xlabel("Year")
            ax_t.set_ylabel("Net Emissions (tCO2e/yr)")
            ax_t.legend(ncol=3, fontsize=8)
            ax_t.grid(alpha=0.3)
            ax_t.spines["top"].set_visible(False)
            ax_t.spines["right"].set_visible(False)
            fig_t.tight_layout()
            st.pyplot(fig_t)
            plt.close(fig_t)

            sub_s = sum_df[(sum_df["Treatment"] == treat_sel) & (sum_df["Grid_EF0"] == ef_sel) & (sum_df["Headcount_Growth"] == g_sel)]
            st.dataframe(sub_s, width="stretch", hide_index=True)

        if plant_df is not None:
            st.subheader("Campus Tree Planting Area Scenarios (0.626 ha Default vs 17.00 ha Footprint Ceiling)")
            st.dataframe(plant_df, width="stretch", hide_index=True)


if __name__ == "__main__":
    main()
