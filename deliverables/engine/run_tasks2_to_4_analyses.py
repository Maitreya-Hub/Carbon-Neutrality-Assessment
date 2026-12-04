"""
PROVISIONAL TASKS 2, 3, AND 4 ANALYSES - NOT REAL DATA
Strictly locks REAL mode (--real aborts).
Computes:
- Task 2: Capital Goods 3-option comparison (const 685 after 2025 vs 863.20 flat vs headcount-scaled) across S0-S4.
- Task 3: Global Sensitivity Analysis (OAT Tornado + Saltelli-Sobol 1st & Total order) mapping 7 uncertainties to REQ-01..REQ-07.
- Task 4: Planting-Area Scenarios (0.626 ha vs 42 ac / 17.00 ha bounds) using T4 species & Kaul et al. (2010) rates.
"""

import argparse
import csv
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_provisional_case_a as m

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "outputs"
EFS_NAMED = [
    ("0.710", 0.710),
    ("0.727", 0.727),
    ("0.823", 0.823),
    ("0.9185_implied", m.EF_IMPLIED),
    ("0.919", 0.919),
]


def custom_compute_year(
    yr: int,
    scen: dict,
    treat: dict,
    ef0: float,
    ef_decay: float,
    growth: float,
    s_exist: float,
    plant_area_ha: float,
    plant_rate: float,
    capgoods_mode: str,
    s3_abatement_frac: float,
    delay_years: int = 0,
    ext_cap_2000: bool = False,
):
    """Flexible runner supporting reduction delay and arbitrary Scope 3 abatement fraction."""
    base_ramp_end = int(float(scen["Ramp_End_Year"]))
    if scen["Scenario_ID"] in ("SCEN-BAU", "SCEN-S1"):
        prog = 0.0
    else:
        eff_ramp_end = base_ramp_end + delay_years
        eff_start = m.YEAR_START + delay_years
        if yr <= eff_start:
            prog = 0.0
        elif yr >= eff_ramp_end:
            prog = 1.0
        else:
            prog = (yr - eff_start) / float(max(1, eff_ramp_end - eff_start))

    pop_scale = (1.0 + growth) ** (yr - m.YEAR_START)
    f_eff = float(scen["Grid_Eff_Max_A03"])
    f_pv = float(scen["Solar_PV_Share_of_BaseKWh_A01"])
    f_ppa = float(scen["Green_PPA_Share_of_Resid_A02"])
    f_ref = float(scen["Refrig_Abatement_Max_A04"])
    f_lpg = float(scen["LPG_Thermal_Electrif_Max_A05"])
    f_dg = float(scen["DG_Displacement_Max_A06"])
    f_veh = float(scen["Vehicle_EV_Max_A07"])
    plant_flag = scen["Use_Planting_C01"].strip().upper() == "Y"
    ext_start = int(float(scen["External_Offset_Start_Year"])) + delay_years
    ext_share = float(scen["External_Offset_Share_Max"])

    ef_t = ef0 * ((1.0 - ef_decay) ** (yr - m.YEAR_START))
    l0 = m.GRID_MWH0 * pop_scale
    lpg0 = treat["S1_LPG"] * pop_scale
    dg0 = treat["S1_DG"] * pop_scale
    veh0 = treat["S1_Veh"] * pop_scale
    ref0 = treat["S1_Ref"] * pop_scale
    fire0 = treat["S1_Fire"] * pop_scale

    s3_rec0 = (
        treat["S3_Food"]
        + treat["S3_BizTravel"]
        + treat["S3_EmpComm"]
        + treat["S3_StuComm"]
        + treat["S3_Waste"]
        + treat["S3_Other_Round"]
    ) * pop_scale

    if capgoods_mode == "const_685":
        s3_cap = treat["S3_CapGoods"] if yr == m.YEAR_START else 685.0
    elif capgoods_mode == "flat_863":
        s3_cap = treat["S3_CapGoods"]
    elif capgoods_mode == "scaled_863":
        s3_cap = treat["S3_CapGoods"] * pop_scale
    else:
        raise ValueError(capgoods_mode)

    l1 = l0 * (1.0 - f_eff * prog)
    pv = min(l1, l0 * f_pv * prog)
    l2 = max(0.0, l1 - pv)
    coupled_mwh = (
        lpg0 * (f_lpg * prog) * m.COUPLE_LPG
        + dg0 * (f_dg * prog) * m.COUPLE_DG
        + veh0 * (f_veh * prog) * m.COUPLE_VEH
    )
    l_fossil = (l2 + coupled_mwh) * (1.0 - f_ppa * prog)
    e_grid = l_fossil * ef_t

    e_scope1 = (
        lpg0 * (1.0 - f_lpg * prog)
        + dg0 * (1.0 - f_dg * prog)
        + veh0 * (1.0 - f_veh * prog)
        + ref0 * (1.0 - f_ref * prog)
        + fire0
    )
    # Scope 3 recurring abatement only applies in scenarios where Scope3_Abatement_Max > 0
    s3_active = float(scen["Scope3_Abatement_Max"]) > 0.0
    e_s3_rec = s3_rec0 * (1.0 - (s3_abatement_frac if s3_active else 0.0) * prog)
    e_scope3 = e_s3_rec + s3_cap
    e_total = e_scope1 + e_grid + e_scope3

    s_plant = 0.0
    if plant_flag and yr >= 2027:
        s_plant = plant_area_ha * plant_rate * min(1.0, (yr - 2026) / 10.0)
    s_on = s_exist + s_plant
    net_on = e_total - s_on

    r_ext = 0.0
    if ext_cap_2000 and yr >= 2035 and net_on > 0:
        ramp_ext = min(1.0, (yr - 2035 + 1) / float(2045 - 2035 + 1))
        r_ext = min(net_on, 2000.0 * ramp_ext)
    elif not ext_cap_2000 and ext_share > 0.0 and yr >= ext_start and net_on > 0:
        ramp_ext = min(1.0, (yr - ext_start + 1) / float(max(1, 2045 - ext_start + 1)))
        r_ext = net_on * ext_share * ramp_ext

    return e_total, s_on, net_on, net_on - r_ext


def run_task2_capital_goods(scenarios, pmap, pbounds):
    """Compare CapGoods = const_685 vs flat_863 vs scaled_863 across S0-S4, 5 EFs, 3 growths."""
    rng = random.Random(20261205)
    n_mc = 1000
    decay_lo, decay_hi = pbounds["P-10"]
    area_lo, area_hi = pbounds["P-12"]
    pshare_lo, pshare_hi = pbounds["P-14"]
    prate_lo, prate_hi = pbounds["P-15"]
    unbuilt_c = pmap["P-13"]
    plant_area_c = pmap["P-12"] * unbuilt_c * pmap["P-14"]

    draws = []
    for _ in range(n_mc):
        draws.append((
            rng.uniform(decay_lo, decay_hi),
            rng.uniform(prate_lo, prate_hi),
            rng.uniform(area_lo, area_hi) * unbuilt_c * rng.uniform(pshare_lo, pshare_hi),
            m.S_EXIST_BASE * rng.uniform(0.75, 1.25),
            rng.uniform(0.92, 1.08),
        ))

    t1 = m.TREATMENTS["Treat_1_CaseA"]
    rows = []
    cg_modes = [
        ("Opt1_Const_685", "const_685"),
        ("Opt2_Flat_863.20", "flat_863"),
        ("Opt3_Scaled_863.20", "scaled_863"),
    ]
    for cg_label, cg_mode in cg_modes:
        for ef_label, ef0 in EFS_NAMED:
            for g in m.GROWTH_RATES:
                for sc in scenarios:
                    sid = sc["Scenario_ID"]
                    e2040, s40, net40, _ = custom_compute_year(
                        2040, sc, t1, ef0, pmap["P-10"], g, m.S_EXIST_BASE,
                        plant_area_c, pmap["P-15"], cg_mode, float(sc["Scope3_Abatement_Max"]), 0, False
                    )
                    e2060, s60, net60, net_tot60 = custom_compute_year(
                        2060, sc, t1, ef0, pmap["P-10"], g, m.S_EXIST_BASE,
                        plant_area_c, pmap["P-15"], cg_mode, float(sc["Scope3_Abatement_Max"]), 0, False
                    )
                    # MC neutrality check for On-Campus R=0 and Cap 2000 External
                    on_reach = 0
                    cap2k_reach = 0
                    scenext_reach = 0
                    for d_r, pr_r, pa_r, se_r, eu_r in draws:
                        r_on = False
                        r_2k = False
                        r_se = False
                        for yr in range(2025, 2061):
                            et, son, _, _ = custom_compute_year(
                                yr, sc, t1, ef0, d_r, g, se_r, pa_r, pr_r,
                                cg_mode, float(sc["Scope3_Abatement_Max"]), 0, False
                            )
                            net_on_adj = et * eu_r - son
                            if net_on_adj <= 0.0:
                                r_on = True
                            if yr >= 2035:
                                ramp_2k = min(1.0, (yr - 2035 + 1) / 11.0)
                                if net_on_adj - 2000.0 * ramp_2k <= 0.0:
                                    r_2k = True
                            if float(sc["External_Offset_Share_Max"]) > 0 and yr >= int(float(sc["External_Offset_Start_Year"])):
                                ramp_se = min(1.0, (yr - int(float(sc["External_Offset_Start_Year"])) + 1) / float(max(1, 2045 - int(float(sc["External_Offset_Start_Year"])) + 1)))
                                if net_on_adj * (1.0 - float(sc["External_Offset_Share_Max"]) * ramp_se) <= 1e-6:
                                    r_se = True
                        if r_on:
                            on_reach += 1
                        if r_2k:
                            cap2k_reach += 1
                        if r_se:
                            scenext_reach += 1

                    rows.append({
                        "Data_Status": "NOT REAL DATA - PROVISIONAL",
                        "CapGoods_Option": cg_label,
                        "Grid_EF0": ef_label,
                        "Growth": f"{g:.3f}",
                        "Scenario_ID": sid,
                        "Gross_2040_tCO2e": round(e2040, 2),
                        "Net_OnCampus_2040_tCO2e": round(net40, 2),
                        "Gross_2060_tCO2e": round(e2060, 2),
                        "Net_OnCampus_2060_tCO2e": round(net60, 2),
                        "Prob_Neutral_OnCampus_R0_Pct": round(on_reach / n_mc * 100.0, 1),
                        "Prob_Neutral_Cap2kExt_Pct": round(cap2k_reach / n_mc * 100.0, 1),
                        "Prob_Neutral_ScenExt_Pct": round(scenext_reach / n_mc * 100.0, 1),
                    })
    out_csv = OUTPUT_DIR / "PROVISIONAL_CapGoods_Comparison.csv"
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    return rows


def eval_sensitivity_point(x_vec, comb_scen, pmap, plant_area_c):
    """
    x_vec in [0,1]^7:
    0: Grid EF0 in [0.710, 0.919] -> REQ-01(b), REQ-02(a), CEA PDFs
    1: Headcount growth g in [0.00, 0.03] -> REQ-06
    2: CapGoods option (discrete 0..1: <1/3 const_685, <2/3 flat_863, >=2/3 scaled_863) -> REQ-02(b)
    3: Scope 1 treatment (<0.5 Case A, >=0.5 Case B hybrid) -> REQ-01(a), REQ-03, REQ-04
    4: Scope 3 abatement in [0.00, 0.50] -> REQ-02(b), REQ-01(d)
    5: Reduction delay in {0, 5, 10} yrs (<1/3:0, <2/3:5, >=2/3:10) -> REQ-01(d) / CAP timeline
    6: Existing tree flux placeholder in [10.0, 100.0] tCO2/yr -> REQ-07 & Time-1/2 census
    """
    ef0 = 0.710 + x_vec[0] * (0.919 - 0.710)
    g = 0.00 + x_vec[1] * 0.030
    cg_mode = "const_685" if x_vec[2] < 1/3 else ("flat_863" if x_vec[2] < 2/3 else "scaled_863")
    treat = m.TREATMENTS["Treat_1_CaseA"] if x_vec[3] < 0.5 else m.TREATMENTS["Treat_2_CaseB_Hybrid"]
    s3_ab = 0.00 + x_vec[4] * 0.50
    delay = 0 if x_vec[5] < 1/3 else (5 if x_vec[5] < 2/3 else 10)
    s_exist = 10.0 + x_vec[6] * (100.0 - 10.0)

    _, _, net40, _ = custom_compute_year(
        2040, comb_scen, treat, ef0, pmap["P-10"], g, s_exist,
        plant_area_c, pmap["P-15"], cg_mode, s3_ab, delay, False
    )
    # Neutrality year under 2,000 tCO2/yr external cap (horizon capped at 2065 if not reached by 2060)
    ny_cap2k = 2065
    for yr in range(2025, 2061):
        _, _, _, net_tot = custom_compute_year(
            yr, comb_scen, treat, ef0, pmap["P-10"], g, s_exist,
            plant_area_c, pmap["P-15"], cg_mode, s3_ab, delay, True
        )
        if net_tot <= 0.0:
            ny_cap2k = yr
            break
    return net40, ny_cap2k


def run_task3_data_priority(scenarios, pmap):
    comb_scen = [s for s in scenarios if s["Scenario_ID"] == "SCEN-COMB-ON"][0]
    plant_area_c = pmap["P-12"] * pmap["P-13"] * pmap["P-14"]

    meta = [
        ("Grid_EF0", "0.710 to 0.919 tCO2/MWh", "REQ-01(b), REQ-02(a), CEA PDFs"),
        ("Headcount_Growth", "0.0% to 3.0% /yr", "REQ-06 (Campus headcount & growth)"),
        ("CapGoods_Treatment", "685 const / 863.2 flat / 863.2 scaled", "REQ-02(b) (CapGoods policy & spend)"),
        ("Scope1_Treatment", "Case A (333.50) vs Case B Hybrid (2,043.79)", "REQ-01(a), REQ-03, REQ-04 (DG/LPG/Refrig)"),
        ("Scope3_Abatement", "0% vs 50% recurring S3 cut", "REQ-02(b), REQ-01(d) (Commute/Food levers)"),
        ("Reduction_Delay", "0 yr (2040) vs +5 yr vs +10 yr ramp", "REQ-01(d) (CAP schedule / financing)"),
        ("Tree_Placeholder", "10 to 100 tCO2/yr existing sink", "REQ-07 & Time-1/Time-2 field census"),
    ]

    # OAT around central baseline: EF=0.823 (~0.54 in [0.710,0.919]), g=1.5% (0.5), flat_863 (0.5), Case A (0.2), s3_ab=25% (0.5), delay=5yr (0.5), s_exist=25 (15/90=0.167)
    base_x = [(0.823 - 0.710) / (0.919 - 0.710), 0.5, 0.5, 0.2, 0.5, 0.5, (25.0 - 10.0) / 90.0]
    base_net40, base_ny = eval_sensitivity_point(base_x, comb_scen, pmap, plant_area_c)

    oat_rows = []
    for i, (name, rng_desc, reqs) in enumerate(meta):
        x_lo = list(base_x); x_lo[i] = 0.0
        x_hi = list(base_x); x_hi[i] = 1.0
        if i == 2:
            # test all 3 discrete modes for max swing
            vals = []
            nys = []
            for v in (0.1, 0.5, 0.9):
                xt = list(base_x); xt[i] = v
                n40, ny = eval_sensitivity_point(xt, comb_scen, pmap, plant_area_c)
                vals.append(n40); nys.append(ny)
            n40_lo, n40_hi = min(vals), max(vals)
            ny_lo, ny_hi = min(nys), max(nys)
        else:
            n40_lo, ny_lo = eval_sensitivity_point(x_lo, comb_scen, pmap, plant_area_c)
            n40_hi, ny_hi = eval_sensitivity_point(x_hi, comb_scen, pmap, plant_area_c)
        swing = abs(n40_hi - n40_lo)
        ny_swing = abs(ny_hi - ny_lo)
        oat_rows.append({
            "name": name,
            "range": rng_desc,
            "reqs": reqs,
            "base_net40": round(base_net40, 2),
            "low_net40": round(min(n40_lo, n40_hi), 2),
            "high_net40": round(max(n40_lo, n40_hi), 2),
            "oat_swing_net40": round(swing, 2),
            "ny_low": ">2060" if min(ny_lo, ny_hi) > 2060 else str(min(ny_lo, ny_hi)),
            "ny_high": ">2060" if max(ny_lo, ny_hi) > 2060 else str(max(ny_lo, ny_hi)),
            "oat_swing_ny_yrs": ny_swing,
        })

    # Saltelli-Sobol variance-based indices (N = 4000)
    rng = random.Random(20261206)
    N = 4000
    k = 7
    A = [[rng.random() for _ in range(k)] for _ in range(N)]
    B = [[rng.random() for _ in range(k)] for _ in range(N)]

    fA_40, fA_ny = [], []
    fB_40, fB_ny = [], []
    for j in range(N):
        n40, ny = eval_sensitivity_point(A[j], comb_scen, pmap, plant_area_c)
        fA_40.append(n40); fA_ny.append(ny)
        n40b, nyb = eval_sensitivity_point(B[j], comb_scen, pmap, plant_area_c)
        fB_40.append(n40b); fB_ny.append(nyb)

    all_40 = fA_40 + fB_40
    mean_40 = sum(all_40) / len(all_40)
    var_40 = sum((y - mean_40) ** 2 for y in all_40) / len(all_40)

    all_ny = fA_ny + fB_ny
    mean_ny = sum(all_ny) / len(all_ny)
    var_ny = sum((y - mean_ny) ** 2 for y in all_ny) / len(all_ny)

    sobol_rows = []
    for i in range(k):
        num_s1_40 = 0.0
        num_st_40 = 0.0
        num_s1_ny = 0.0
        num_st_ny = 0.0
        for j in range(N):
            ab = list(A[j]); ab[i] = B[j][i]
            n40_ab, ny_ab = eval_sensitivity_point(ab, comb_scen, pmap, plant_area_c)
            num_s1_40 += fB_40[j] * (n40_ab - fA_40[j])
            num_st_40 += (fA_40[j] - n40_ab) ** 2
            num_s1_ny += fB_ny[j] * (ny_ab - fA_ny[j])
            num_st_ny += (fA_ny[j] - ny_ab) ** 2
        s1_40 = (num_s1_40 / N) / var_40 if var_40 > 0 else 0.0
        st_40 = (num_st_40 / (2.0 * N)) / var_40 if var_40 > 0 else 0.0
        s1_ny = (num_s1_ny / N) / var_ny if var_ny > 0 else 0.0
        st_ny = (num_st_ny / (2.0 * N)) / var_ny if var_ny > 0 else 0.0
        row = dict(oat_rows[i])
        row.update({
            "Data_Status": "NOT REAL DATA - PROVISIONAL",
            "Global_Mean_Net40": round(mean_40, 2),
            "Global_SD_Net40": round(math.sqrt(var_40), 2),
            "Sobol_S1_Net40_Pct": round(max(0.0, s1_40) * 100.0, 2),
            "Sobol_ST_Net40_Pct": round(max(0.0, st_40) * 100.0, 2),
            "Sobol_S1_NY_Pct": round(max(0.0, s1_ny) * 100.0, 2),
            "Sobol_ST_NY_Pct": round(max(0.0, st_ny) * 100.0, 2),
            "Pct_Draws_Neutral_Cap2k": round(sum(1 for y in all_ny if y <= 2060) / len(all_ny) * 100.0, 2),
        })
        sobol_rows.append(row)

    sobol_rows.sort(key=lambda r: r["Sobol_ST_Net40_Pct"], reverse=True)
    for rank, r in enumerate(sobol_rows, start=1):
        r["Priority_Rank_By_ST_Net40"] = rank

    out_csv = OUTPUT_DIR / "PROVISIONAL_Data_Priority_Sensitivity.csv"
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(sobol_rows[0].keys()))
        w.writeheader()
        w.writerows(sobol_rows)
    return sobol_rows


def run_task4_planting_scenarios():
    """Planting-area scenarios separating 0.626 ha Bidholi vs 42 ac (17.00 ha) institutional bounds."""
    # Rates [LITERATURE: Kaul et al. 2010 CO2FIX Dehradun Sal 1.0 Mg C/ha/yr, mixed central 1.5, Teak 2.0]
    rates = [
        ("Low_Sal_Slow", 3.67, "Kaul et al. (2010) 1.0 Mg C/ha/yr Sal (Abstract p. 489, Sec. 4.1 p. 500) [LITERATURE]"),
        ("Central_Mixed_T4_Core", 5.50, "Kaul et al. (2010) 1.5 Mg C/ha/yr midpoint applied to T4 Tier-1 native mix [LITERATURE/ASSUMPTION]"),
        ("High_Teak_Fast", 7.33, "Kaul et al. (2010) 2.0 Mg C/ha/yr Teak (Abstract p. 489, Fig. 6 p. 503) [LITERATURE]"),
        ("Bamboo_AGB_Only", 2.57, "Kaushal et al. (2016) 0.4-1.0 Mg C/ha/yr midpoint (1.47-3.67 tCO2/ha/yr) [LITERATURE - CITE NEEDED]"),
    ]
    areas = [
        ("PA-01_Bidholi_11.39ha_5pctUnbuilt", 11.39 * 0.55 * 0.05, "Low Bidholi (28.15 ac x 55% unbuilt x 5% plantable)"),
        ("PA-02_Bidholi_11.39ha_10pctUnbuilt", 11.39 * 0.55 * 0.10, "Engine default 0.626 ha (28.15 ac x 55% unbuilt x 10%)"),
        ("PA-03_Bidholi_11.39ha_15pctUnbuilt", 11.39 * 0.55 * 0.15, "High Bidholi (28.15 ac x 55% unbuilt x 15%)"),
        ("PA-04_Bidholi_16.19ha_10pctUnbuilt", 16.19 * 0.55 * 0.10, "40 ac Bidholi bound (16.19 ha x 55% unbuilt x 10%)"),
        ("PA-05_Inst42ac_10pctUnbuilt", 17.00 * 0.55 * 0.10, "42 ac (17.00 ha) GHG Report campus x 55% unbuilt x 10%"),
        ("PA-06_Inst42ac_50pctNonRoofGreen", 17.00 * 0.50, "42 ac (17.00 ha) x 50% green non-roof target (GHG Report p. 27)"),
        ("PA-07_Inst42ac_Full_17ha_Ceiling", 17.00, "Theoretical upper bound: entire 42 ac (17.00 ha) converted to forest"),
    ]
    rows = []
    # Targets to offset: Case A 2025 (8271.00), Case A @ 0.727 (7318.18), COMB-ON 2040 @ 0.727 g=1.5% (~2706.73)
    for a_id, ha, a_desc in areas:
        for r_id, rate, r_src in rates:
            seq = ha * rate
            rows.append({
                "Data_Status": "NOT REAL DATA - PROVISIONAL",
                "Area_Scenario": a_id,
                "Area_ha": round(ha, 3),
                "Area_Basis": a_desc,
                "Growth_Rate_Scenario": r_id,
                "Flux_tCO2_ha_yr": rate,
                "Rate_Source": r_src,
                "Annual_Seq_tCO2_yr": round(seq, 2),
                "Offset_Pct_CaseA_8271": round(seq / 8271.00 * 100.0, 3),
                "Offset_Pct_CaseA_0727_7318": round(seq / 7318.18 * 100.0, 3),
                "Offset_Pct_COMB_2040_2707": round(seq / 2706.73 * 100.0, 3),
                "Area_Needed_Close_8271_ha": round(8271.00 / rate, 1),
                "Area_Needed_Close_2707_ha": round(2706.73 / rate, 1),
                "Ratio_To_42ac_Full_17ha_for_8271": round((8271.00 / rate) / 17.00, 1),
            })
    out_csv = OUTPUT_DIR / "PROVISIONAL_Planting_Area_Scenarios.csv"
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    return rows


def main():
    parser = argparse.ArgumentParser(description="PROVISIONAL Tasks 2-4 Runner (NOT REAL DATA)")
    parser.add_argument("--real", action="store_true", help="Blocked; REAL mode stays LOCKED.")
    args = parser.parse_args()
    if args.real:
        print("ABORTED: REAL_VERIFIED mode is strictly LOCKED.", file=sys.stderr)
        sys.exit(2)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    scenarios, pmap, pbounds = m.load_params()

    t2 = run_task2_capital_goods(scenarios, pmap, pbounds)
    t3 = run_task3_data_priority(scenarios, pmap)
    t4 = run_task4_planting_scenarios()

    print(f"TASKS 2-4 COMPLETE | CapGoods rows={len(t2)} | Sensitivity rows={len(t3)} | Planting rows={len(t4)}")
    print("\n--- TASK 3 DATA PRIORITY RANKING (Sobol ST on 2040 Net Emissions) ---")
    for r in t3:
        print(f"Rank {r['Priority_Rank_By_ST_Net40']}: {r['name']:20s} | ST_40={r['Sobol_ST_Net40_Pct']:5.2f}% | S1_40={r['Sobol_S1_Net40_Pct']:5.2f}% | OAT_Swing={r['oat_swing_net40']:7.2f} tCO2e | {r['reqs']}")


if __name__ == "__main__":
    main()
