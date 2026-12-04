"""
PROVISIONAL CASE A ENGINE (2025-2060) - NOT REAL DATA
Strictly locked to PROVISIONAL mode; refuses --real execution.
Does NOT alter REAL_VERIFIED engine scripts, Params CSVs, or SYNTHETIC regression fixtures.

Sources:
- Primary baseline (Case A): UPES-GHG-Report 2024-25.pdf [PUBLISHED], N0 = 18,638 headcount, Total = 8,271.00 tCO2e.
- Audit hybrid supplement (Treat_2_CaseB_Hybrid): Energy Audit [PUBLISHED] Apr-Mar slices (labelled "hybrid sensitivity, not a reported figure").
- Scenario parameters & allometry constants: read-only from Params_Scenarios.csv and Params_Allometry_and_Model.csv.
"""

import argparse
import csv
import math
import os
import random
import sys
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = ENGINE_DIR.parent / "outputs"

# Scenario parameter & allometry constants files (read-only)
SCENARIOS_CSV = ENGINE_DIR / "Params_Scenarios.csv"
PARAMS_CSV = ENGINE_DIR / "Params_Allometry_and_Model.csv"

# Base constants
YEAR_START = 2025
YEAR_END = 2060
MC_TRIALS = 1000
MC_SEED = 20261204

# Headcount N0 FY2024-25 [PUBLISHED: UPES-GHG-Report 2024-25.pdf]
N0_HEADCOUNT = 18638

# Electricity baseline MWh [PUBLISHED: UPES-GHG-Report 2024-25.pdf: 4,975.9 MWh imported]
GRID_MWH0 = 4975.9
SOLAR_MWH0 = 15.8  # Already generated & deducted from imported grid in FY24-25 [PUBLISHED]

# Grid EF sensitivities [UNVERIFIED in primary CEA PDFs]
# Note: Reported FY24-25 Scope 2 = 4,570.30 tCO2e / 4,975.9 MWh = 0.9184871... (displayed "0.9185").
# Using exact implied float eliminates the +0.06 rounding residual (9,981.35 vs 9,981.29, and 8,271.06 vs 8,271.00).
EF_IMPLIED = 4570.30 / GRID_MWH0
GRID_EFS = [0.710, 0.727, 0.823, EF_IMPLIED, 0.919]

# Headcount growth sensitivities [ASSUMPTION]
GROWTH_RATES = [0.0, 0.015, 0.030]

# Existing tree sequestration placeholder [PLACEHOLDER]
S_EXIST_BASE = 25.0  # tCO2/yr (user instruction)

# Coupling coefficients from SYNTHETIC/T5 structure (MWh electricity per tCO2e abated)
COUPLE_LPG = 1.45
COUPLE_DG = 1.10
COUPLE_VEH = 1.25

# Case A baseline emission components (FY2024-25, institution-wide, tCO2e) [PUBLISHED]
# Note: S3_Food + Biz + Emp + Stu + Waste + CapGoods = 3,367.1 vs reported 3,367.2 (+0.1 rounding residue tracked in S3_Other_Round).
TREATMENTS = {
    "Treat_1_CaseA": {
        "label": "Case A as reported (UPES-GHG-Report 2024-25)",
        "S1_LPG": 298.50,
        "S1_Veh": 23.50,
        "S1_Ref": 8.80,
        "S1_Fire": 2.70,
        "S1_DG": 0.00,
        "S3_Food": 604.60,
        "S3_BizTravel": 35.70,
        "S3_EmpComm": 809.60,
        "S3_StuComm": 1020.20,
        "S3_Waste": 33.80,
        "S3_Other_Round": 0.10,
        "S3_CapGoods": 863.20,
    },
    "Treat_2_CaseB_Hybrid": {
        "label": "Case B hybrid sensitivity, not a reported figure (Audit S1 + Report S2/S3)",
        "S1_LPG": 490.96,
        "S1_Veh": 19.79,
        "S1_Ref": 1202.74,
        "S1_Fire": 0.00,
        "S1_DG": 330.30,  # Apr-Mar 124,100 L slice [PUBLISHED/CALCULATED from Audit]
        "S3_Food": 604.60,
        "S3_BizTravel": 35.70,
        "S3_EmpComm": 809.60,
        "S3_StuComm": 1020.20,
        "S3_Waste": 33.80,
        "S3_Other_Round": 0.10,
        "S3_CapGoods": 863.20,
    },
}

# Fallback Bidholi allocation keys [PLACEHOLDER - institutional proxy only]
BIDHOLI_KEYS = [0.50, 0.65, 0.80]


def load_csv(path: Path):
    with open(path, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def safe_float(val):
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def load_params():
    scenarios = load_csv(SCENARIOS_CSV)
    param_rows = load_csv(PARAMS_CSV)
    pmap = {}
    pbounds = {}
    for r in param_rows:
        pname = r.get("Parameter_Name")
        pid = r.get("Parameter_ID")
        val = safe_float(r.get("Value_Central"))
        if val is None:
            continue
        lo = safe_float(r.get("Value_Low"))
        hi = safe_float(r.get("Value_High"))
        lo = val if lo is None else lo
        hi = val if hi is None else hi
        if pname:
            pmap[pname] = val
            pbounds[pname] = (lo, hi)
        if pid:
            pmap[pid] = val
            pbounds[pid] = (lo, hi)
    return scenarios, pmap, pbounds


def scenario_ramp(yr: int, ramp_end: int) -> float:
    if ramp_end <= YEAR_START:
        return 1.0
    if yr <= YEAR_START:
        return 0.0
    if yr >= ramp_end:
        return 1.0
    return (yr - YEAR_START) / float(ramp_end - YEAR_START)


def compute_year(
    yr: int,
    scen: dict,
    treat: dict,
    ef0: float,
    ef_decay: float,
    growth: float,
    s_exist: float,
    plant_area_ha: float,
    plant_rate: float,
    capgoods_mode: str = "flat",
    s3_abatement_mode: str = "s3_on_s3",
    ext_cap_2000: bool = False,
):
    """
    Calculate annual emissions and removals for one year.
    capgoods_mode: 'flat' (863.20), 'const_685' (863.20 in 2025, 685 thereafter), 'scaled' (scales with N), or 'excluded' (0).
    s3_abatement_mode: 's3_on_s3' (apply Scope3_Abatement_Max to recurring Scope 3) or 'none' (no S3 abatement).
    """
    ramp_end = int(float(scen["Ramp_End_Year"]))
    prog = scenario_ramp(yr, ramp_end)

    pop_scale = (1.0 + growth) ** (yr - YEAR_START)

    # Levers from Params_Scenarios.csv
    f_eff = float(scen["Grid_Eff_Max_A03"])
    f_pv = float(scen["Solar_PV_Share_of_BaseKWh_A01"])
    f_ppa = float(scen["Green_PPA_Share_of_Resid_A02"])
    f_ref = float(scen["Refrig_Abatement_Max_A04"])
    f_lpg = float(scen["LPG_Thermal_Electrif_Max_A05"])
    f_dg = float(scen["DG_Displacement_Max_A06"])
    f_veh = float(scen["Vehicle_EV_Max_A07"])
    f_s3 = float(scen["Scope3_Abatement_Max"])
    plant_flag = scen["Use_Planting_C01"].strip().upper() == "Y"
    ext_start = int(float(scen["External_Offset_Start_Year"]))
    ext_share = float(scen["External_Offset_Share_Max"])

    # Grid EF decay
    ef_t = ef0 * ((1.0 - ef_decay) ** (yr - YEAR_START))

    # Scaled baseline operational drivers (per-capita intensity x headcount)
    l0 = GRID_MWH0 * pop_scale
    lpg0 = treat["S1_LPG"] * pop_scale
    dg0 = treat["S1_DG"] * pop_scale
    veh0 = treat["S1_Veh"] * pop_scale
    ref0 = treat["S1_Ref"] * pop_scale
    fire0 = treat["S1_Fire"] * pop_scale

    # Scope 3 recurring
    s3_rec0 = (
        treat["S3_Food"]
        + treat["S3_BizTravel"]
        + treat["S3_EmpComm"]
        + treat["S3_StuComm"]
        + treat["S3_Waste"]
        + treat["S3_Other_Round"]
    ) * pop_scale

    if capgoods_mode == "flat":
        s3_cap = treat["S3_CapGoods"]
    elif capgoods_mode == "const_685":
        s3_cap = treat["S3_CapGoods"] if yr == YEAR_START else 685.0
    elif capgoods_mode == "scaled":
        s3_cap = treat["S3_CapGoods"] * pop_scale
    elif capgoods_mode == "excluded":
        s3_cap = 0.0
    else:
        raise ValueError(f"Unknown capgoods_mode: {capgoods_mode}")

    # T5 Electricity waterfall
    l1 = l0 * (1.0 - f_eff * prog)
    pv = min(l1, l0 * f_pv * prog)
    l2 = max(0.0, l1 - pv)

    coupled_mwh = (
        lpg0 * (f_lpg * prog) * COUPLE_LPG
        + dg0 * (f_dg * prog) * COUPLE_DG
        + veh0 * (f_veh * prog) * COUPLE_VEH
    )
    l_resid = l2 + coupled_mwh
    l_fossil = l_resid * (1.0 - f_ppa * prog)
    e_grid = l_fossil * ef_t

    # Scope 1 remaining
    e_lpg = lpg0 * (1.0 - f_lpg * prog)
    e_dg = dg0 * (1.0 - f_dg * prog)
    e_veh = veh0 * (1.0 - f_veh * prog)
    e_ref = ref0 * (1.0 - f_ref * prog)
    e_fire = fire0
    e_scope1 = e_lpg + e_dg + e_veh + e_ref + e_fire

    # Scope 3 remaining
    if s3_abatement_mode in ("s3_on_s3", "uni_on_s3"):
        # Scope3_Abatement_Max lever applied to Scope 3 recurring (commuting/food/waste); CapGoods tracked separately
        e_s3_rec = s3_rec0 * (1.0 - f_s3 * prog)
    else:
        e_s3_rec = s3_rec0
    e_scope3 = e_s3_rec + s3_cap

    e_total = e_scope1 + e_grid + e_scope3

    # On-campus biological sinks
    s_plant = 0.0
    if plant_flag and yr >= 2027:
        s_plant = plant_area_ha * plant_rate * min(1.0, (yr - 2026) / 10.0)
    s_on = s_exist + s_plant
    net_on = e_total - s_on

    # External removals
    r_ext = 0.0
    if ext_cap_2000:
        # Sensitivity matching external 2,000 tCO2/yr cap (ramping 2035-2045)
        if yr >= 2035 and net_on > 0:
            ramp_ext = min(1.0, (yr - 2035 + 1) / float(2045 - 2035 + 1))
            r_ext = min(net_on, 2000.0 * ramp_ext)
    else:
        if ext_share > 0.0 and yr >= ext_start and net_on > 0:
            ramp_ext = min(1.0, (yr - ext_start + 1) / float(max(1, 2045 - ext_start + 1)))
            r_ext = net_on * ext_share * ramp_ext

    net_total = net_on - r_ext
    veg_offset_pct = (s_on / e_total * 100.0) if e_total > 0 else 0.0

    return {
        "year": yr,
        "pop_scale": pop_scale,
        "ef_t": ef_t,
        "l_fossil": l_fossil,
        "e_scope1": e_scope1,
        "e_scope2": e_grid,
        "e_scope3": e_scope3,
        "e_total": e_total,
        "s_exist": s_exist,
        "s_plant": s_plant,
        "s_on": s_on,
        "net_on": net_on,
        "r_ext": r_ext,
        "net_total": net_total,
        "veg_offset_pct": veg_offset_pct,
    }


def quantile(sorted_vals, q):
    if not sorted_vals:
        return None
    idx = q * (len(sorted_vals) - 1)
    lo = int(math.floor(idx))
    hi = int(math.ceil(idx))
    if lo == hi:
        return sorted_vals[lo]
    frac = idx - lo
    return sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac


def fmt_ny(val):
    if val is None:
        return ">2060"
    return str(int(round(val)))


def run_provisional():
    scenarios, pmap, pbounds = load_params()

    # Central deterministic values
    ef_decay_c = pmap["P-10"]
    area_c = pmap["P-12"]
    unbuilt_c = pmap["P-13"]
    plant_share_c = pmap["P-14"]
    plant_rate_c = pmap["P-15"]
    plant_area_c = area_c * unbuilt_c * plant_share_c  # 0.62645 ha

    # MC parameter bounds
    decay_lo, decay_hi = pbounds["P-10"]
    area_lo, area_hi = pbounds["P-12"]
    plant_share_lo, plant_share_hi = pbounds["P-14"]
    prate_lo, prate_hi = pbounds["P-15"]

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    summary_rows = []
    traj_rows = []

    rng = random.Random(MC_SEED)

    # Pre-draw common MC draws so scenario comparisons share random numbers (variance reduction)
    mc_draws = []
    for _ in range(MC_TRIALS):
        d_rand = rng.uniform(decay_lo, decay_hi)
        p_rate_rand = rng.uniform(prate_lo, prate_hi)
        area_rand = rng.uniform(area_lo, area_hi)
        pshare_rand = rng.uniform(plant_share_lo, plant_share_hi)
        parea_rand = area_rand * unbuilt_c * pshare_rand
        # Existing tree placeholder uncertainty +/-25% (matching Run_Carbon_Balance_Engine.ps1: U(0.75, 1.25))
        sexist_rand = S_EXIST_BASE * rng.uniform(0.75, 1.25)
        # Activity/factor uncertainty for Baseline MC spread (Low/High ~ +/-10% normal-ish via uniform(0.92, 1.08) for emissions?
        # Keep emission uncertainty explicit only if growth or ef varies, plus growth perturbation +/-0.5 pp or exact?
        # Keep growth fixed at the sweep value so growth sensitivity is clean, and vary sink + decay + planting area + +-8% emission measurement uncertainty.)
        emis_unc_rand = rng.uniform(0.92, 1.08)
        mc_draws.append((d_rand, p_rate_rand, parea_rand, sexist_rand, emis_unc_rand))

    # Full sweep for Task A
    for treat_id, treat in TREATMENTS.items():
        for ef0 in GRID_EFS:
            for g in GROWTH_RATES:
                for scen in scenarios:
                    sid = scen["Scenario_ID"]
                    # Deterministic run
                    det_series = []
                    for yr in range(YEAR_START, YEAR_END + 1):
                        res = compute_year(
                            yr=yr,
                            scen=scen,
                            treat=treat,
                            ef0=ef0,
                            ef_decay=ef_decay_c,
                            growth=g,
                            s_exist=S_EXIST_BASE,
                            plant_area_ha=plant_area_c,
                            plant_rate=plant_rate_c,
                            capgoods_mode="flat",
                            s3_abatement_mode="s3_on_s3",
                            ext_cap_2000=False,
                        )
                        det_series.append(res)
                        # Write trajectory only for central-ish/key grid EFs? No, write all — 2*5*3*6*36 = 6,480 rows (~700 KB, fast!)
                        traj_rows.append(
                            {
                                "Data_Status": "NOT REAL DATA - PROVISIONAL",
                                "Scope_Boundary_Note": "provisional, institution-wide basis",
                                "Treatment": treat_id,
                                "Grid_EF0": f"{ef0:.4f}",
                                "Headcount_Growth": f"{g:.3f}",
                                "Scenario_ID": sid,
                                "Year": yr,
                                "Scope1_tCO2e": round(res["e_scope1"], 2),
                                "Scope2_tCO2e": round(res["e_scope2"], 2),
                                "Scope3_tCO2e": round(res["e_scope3"], 2),
                                "Gross_Total_tCO2e": round(res["e_total"], 2),
                                "S_Exist_tCO2_yr": round(res["s_exist"], 2),
                                "S_Plant_tCO2_yr": round(res["s_plant"], 2),
                                "S_OnCampus_tCO2_yr": round(res["s_on"], 2),
                                "Veg_Offset_Pct": round(res["veg_offset_pct"], 3),
                                "Net_OnCampus_tCO2e": round(res["net_on"], 2),
                                "R_Ext_tCO2_yr": round(res["r_ext"], 2),
                                "Net_Total_tCO2e": round(res["net_total"], 2),
                            }
                        )

                    # MC trials for neutrality year (on-campus R=0 and with external R>0)
                    ny_on_reached = []
                    ny_ext_reached = []
                    ny_ext2k_reached = []
                    e2040_list = []
                    e2060_list = []

                    # Also compute Cap=2000 external cap neutrality deterministically & MC
                    for d_r, pr_r, pa_r, se_r, eu_r in mc_draws:
                        first_on = None
                        first_ext = None
                        first_ext2k = None
                        for yr in range(YEAR_START, YEAR_END + 1):
                            # Check deterministic with emission uncertainty multiplier
                            r0 = compute_year(
                                yr=yr,
                                scen=scen,
                                treat=treat,
                                ef0=ef0,
                                ef_decay=d_r,
                                growth=g,
                                s_exist=se_r,
                                plant_area_ha=pa_r,
                                plant_rate=pr_r,
                                capgoods_mode="flat",
                                s3_abatement_mode="s3_on_s3",
                                ext_cap_2000=False,
                            )
                            e_adj = r0["e_total"] * eu_r
                            net_on_adj = e_adj - r0["s_on"]
                            # External share ramp applied to adjusted net_on
                            ext_start = int(float(scen["External_Offset_Start_Year"]))
                            ext_share = float(scen["External_Offset_Share_Max"])
                            r_ext_adj = 0.0
                            if ext_share > 0.0 and yr >= ext_start and net_on_adj > 0:
                                ramp_ext = min(1.0, (yr - ext_start + 1) / float(max(1, 2045 - ext_start + 1)))
                                r_ext_adj = net_on_adj * ext_share * ramp_ext
                            net_tot_adj = net_on_adj - r_ext_adj

                            # Also test universal 2,000 tCO2/yr external cap after 2035
                            r_2k = 0.0
                            if yr >= 2035 and net_on_adj > 0:
                                ramp_2k = min(1.0, (yr - 2035 + 1) / float(2045 - 2035 + 1))
                                r_2k = min(net_on_adj, 2000.0 * ramp_2k)
                            net_2k_adj = net_on_adj - r_2k

                            if first_on is None and net_on_adj <= 0.0:
                                first_on = yr
                            if first_ext is None and net_tot_adj <= 1e-6:
                                first_ext = yr
                            if first_ext2k is None and net_2k_adj <= 0.0:
                                first_ext2k = yr
                            if yr == 2040:
                                e2040_list.append(e_adj)
                            if yr == 2060:
                                e2060_list.append(e_adj)

                        if first_on is not None:
                            ny_on_reached.append(first_on)
                        if first_ext is not None:
                            ny_ext_reached.append(first_ext)
                        if first_ext2k is not None:
                            ny_ext2k_reached.append(first_ext2k)

                    ny_on_reached.sort()
                    ny_ext_reached.sort()
                    ny_ext2k_reached.sort()

                    # Percentiles across ALL 1000 trials (using 9999 sentinel for >2060 so P10/P50/P90 are unconditionally accurate!)
                    ny_on_all = sorted(ny_on_reached + [9999] * (MC_TRIALS - len(ny_on_reached)))
                    ny_ext_all = sorted(ny_ext_reached + [9999] * (MC_TRIALS - len(ny_ext_reached)))
                    ny_ext2k_all = sorted(ny_ext2k_reached + [9999] * (MC_TRIALS - len(ny_ext2k_reached)))

                    def p_str(arr, q):
                        v = quantile(arr, q)
                        return ">2060" if v is None or v > 2060 else str(int(round(v)))

                    r2025 = det_series[0]
                    r2040 = [x for x in det_series if x["year"] == 2040][0]
                    r2060 = det_series[-1]

                    summary_rows.append(
                        {
                            "Data_Status": "NOT REAL DATA - PROVISIONAL",
                            "Scope_Boundary_Note": "provisional, institution-wide basis",
                            "Treatment": treat_id,
                            "Grid_EF0": f"{ef0:.4f}",
                            "Headcount_Growth": f"{g:.3f}",
                            "Scenario_ID": sid,
                            "Base_2025_tCO2e": round(r2025["e_total"], 2),
                            "Veg_Offset_2025_Pct": round(r2025["veg_offset_pct"], 3),
                            "Gross_2040_tCO2e": round(r2040["e_total"], 2),
                            "Net_OnCampus_2040_tCO2e": round(r2040["net_on"], 2),
                            "Veg_Offset_2040_Pct": round(r2040["veg_offset_pct"], 3),
                            "Gross_2060_tCO2e": round(r2060["e_total"], 2),
                            "Net_OnCampus_2060_tCO2e": round(r2060["net_on"], 2),
                            "Veg_Offset_2060_Pct": round(r2060["veg_offset_pct"], 3),
                            "Net_Total_2060_tCO2e": round(r2060["net_total"], 2),
                            "Pct_Trials_Neutral_OnCampus_2060": round(len(ny_on_reached) / MC_TRIALS * 100.0, 1),
                            "NY_OnCampus_P10": p_str(ny_on_all, 0.10),
                            "NY_OnCampus_P50": p_str(ny_on_all, 0.50),
                            "NY_OnCampus_P90": p_str(ny_on_all, 0.90),
                            "Pct_Trials_Neutral_ScenExt_2060": round(len(ny_ext_reached) / MC_TRIALS * 100.0, 1),
                            "NY_ScenExt_P10": p_str(ny_ext_all, 0.10),
                            "NY_ScenExt_P50": p_str(ny_ext_all, 0.50),
                            "NY_ScenExt_P90": p_str(ny_ext_all, 0.90),
                            "Pct_Trials_Neutral_Cap2kExt_2060": round(len(ny_ext2k_reached) / MC_TRIALS * 100.0, 1),
                            "NY_Cap2kExt_P10": p_str(ny_ext2k_all, 0.10),
                            "NY_Cap2kExt_P50": p_str(ny_ext2k_all, 0.50),
                            "NY_Cap2kExt_P90": p_str(ny_ext2k_all, 0.90),
                        }
                    )

    sum_path = OUTPUT_DIR / "PROVISIONAL_T5_Summary_Matrix.csv"
    traj_path = OUTPUT_DIR / "PROVISIONAL_T5_Trajectories_2025_2060.csv"

    with open(sum_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
        w.writeheader()
        w.writerows(summary_rows)

    with open(traj_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(traj_rows[0].keys()))
        w.writeheader()
        w.writerows(traj_rows)

    # Also produce Fallback Bidholi Proxy table (0.50 / 0.65 / 0.80) for baseline & sinks [PLACEHOLDER]
    bidholi_rows = []
    for key in BIDHOLI_KEYS:
        for ef0 in GRID_EFS:
            s2 = GRID_MWH0 * ef0
            base_t1 = 333.50 + s2 + 3367.20
            base_t2 = 2043.79 + s2 + 3367.20
            bidholi_rows.append(
                {
                    "Data_Status": "NOT REAL DATA - PROVISIONAL",
                    "Label": "provisional, institution-wide basis",
                    "Fallback_Bidholi_Share": key,
                    "Grid_EF0": f"{ef0:.4f}",
                    "CaseA_Inst_Total_tCO2e": round(base_t1, 2),
                    "CaseA_Bidholi_Proxy_tCO2e": round(base_t1 * key, 2),
                    "CaseB_Hybrid_Inst_tCO2e": round(base_t2, 2),
                    "CaseB_Hybrid_Bidholi_Proxy_tCO2e": round(base_t2 * key, 2),
                    "Ex_CapGoods_Bidholi_Proxy_tCO2e": round((base_t1 - 863.20) * key, 2),
                }
            )
    bid_path = OUTPUT_DIR / "PROVISIONAL_Bidholi_Fallback_Sensitivity.csv"
    with open(bid_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(bidholi_rows[0].keys()))
        w.writeheader()
        w.writerows(bidholi_rows)

    # Task B diagnostic matrix (EF=0.9185, growth=3%, CapGoods modes & S3 abatement modes)
    diag_rows = []
    t1 = TREATMENTS["Treat_1_CaseA"]
    for cg_mode in ("flat", "const_685", "scaled", "excluded"):
        for s3_mode in ("s3_on_s3", "none"):
            for scen in scenarios:
                if scen["Scenario_ID"] not in ("SCEN-BAU", "SCEN-E2", "SCEN-COMB-ON", "SCEN-COMB-EXT"):
                    continue
                res2040 = compute_year(
                    yr=2040,
                    scen=scen,
                    treat=t1,
                    ef0=EF_IMPLIED,
                    ef_decay=ef_decay_c,
                    growth=0.030,
                    s_exist=S_EXIST_BASE,
                    plant_area_ha=plant_area_c,
                    plant_rate=plant_rate_c,
                    capgoods_mode=cg_mode,
                    s3_abatement_mode=s3_mode,
                    ext_cap_2000=True if scen["Scenario_ID"] == "SCEN-COMB-EXT" else False,
                )
                diag_rows.append(
                    {
                        "Data_Status": "NOT REAL DATA - PROVISIONAL",
                        "CapGoods_Mode": cg_mode,
                        "S3_Abatement_Mode": s3_mode,
                        "Scenario_ID": scen["Scenario_ID"],
                        "Gross_2040": round(res2040["e_total"], 2),
                        "S1_2040": round(res2040["e_scope1"], 2),
                        "S2_2040": round(res2040["e_scope2"], 2),
                        "S3_2040": round(res2040["e_scope3"], 2),
                        "S_On_2040": round(res2040["s_on"], 2),
                        "Net_On_2040": round(res2040["net_on"], 2),
                        "R_Ext_Cap2k_2040": round(res2040["r_ext"], 2),
                        "Net_Tot_2040": round(res2040["net_total"], 2),
                    }
                )
    diag_path = OUTPUT_DIR / "PROVISIONAL_TaskB_Diagnostics.csv"
    with open(diag_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(diag_rows[0].keys()))
        w.writeheader()
        w.writerows(diag_rows)

    print(f"PROVISIONAL RUN COMPLETE (REAL mode locked). Summary rows: {len(summary_rows)}, Traj rows: {len(traj_rows)}")
    print(f"Files written to: {OUTPUT_DIR}")


def main():
    parser = argparse.ArgumentParser(description="PROVISIONAL Case A Runner (NOT REAL DATA)")
    parser.add_argument("--real", action="store_true", help="Blocked in this script; REAL mode stays LOCKED.")
    args = parser.parse_args()
    if args.real:
        print("ABORTED: REAL_VERIFIED mode is strictly LOCKED until Bidholi field and UPES data arrive.", file=sys.stderr)
        sys.exit(2)
    run_provisional()


if __name__ == "__main__":
    main()
