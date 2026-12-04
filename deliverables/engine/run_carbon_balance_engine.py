#!/usr/bin/env python3
"""
UPES Bidholi Carbon-Balance Calculation (Phase 6) & Predictive (T5) Engine.
Pure Python 3 standard-library implementation mirroring Run_Carbon_Balance_Engine.ps1.
Reads identical Params_Allometry_and_Model.csv, Params_Scenarios.csv, and Phase5_Wood_Density_Database.csv.
"""

import argparse
import csv
import math
import random
from pathlib import Path


def load_csv(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow(r)


def dicot_agb_kg(d_cm: float, h_m: float, rho: float, stratum: str, c_coeff: float, c_exp: float, site_e: float) -> tuple[float, str]:
    if stratum == "Sapling":
        ln_agb = -1.305 + 1.055 * math.log(d_cm * d_cm) + 0.340 * math.log(max(h_m, 0.5)) + 1.077 * math.log(rho)
        return math.exp(ln_agb), "EQ-03_NogueiraJr2014_Eq5"
    if h_m > 0.0:
        return c_coeff * ((rho * d_cm * d_cm * h_m) ** c_exp), "EQ-01_Chave2014_Eq4"
    ln_d = math.log(d_cm)
    ln_agb = -1.803 - 0.976 * site_e + 0.976 * math.log(rho) + 2.673 * ln_d - 0.0299 * (ln_d ** 2)
    return math.exp(ln_agb), "EQ-02_Chave2014_Eq7_NoH"


def run_engine(data_mode: str, engine_dir: Path, wd_path: Path, census_path: Path, emissions_path: Path) -> None:
    params = {r["Parameter_Name"]: r for r in load_csv(engine_dir / "Params_Allometry_and_Model.csv")}
    wd_db = {r["Species_Code"]: r for r in load_csv(wd_path)}
    census = load_csv(census_path)
    emissions = load_csv(emissions_path)
    scenarios = load_csv(engine_dir / "Params_Scenarios.csv")

    if not census or not emissions:
        raise RuntimeError("Empty Census or Emissions input table. Populate real data or use --data-mode SYNTHETIC.")

    if data_mode == "REAL_VERIFIED":
        syn_c = sum(1 for r in census if "SYNTHETIC" in r["Data_Origin_Flag"] or r["Tag_ID"].startswith("SYN-"))
        syn_e = sum(1 for r in emissions if "SYNTHETIC" in r["Data_Origin_Flag"])
        if syn_c > 0 or syn_e > 0:
            raise RuntimeError("ABORT: REAL_VERIFIED mode detected SYNTHETIC rows in inputs.")

    out_prefix = "SYNTHETIC_PyOut_" if data_mode == "SYNTHETIC" else "VERIFIED_PyOut_"
    mode_stamp = "SYNTHETIC_TEST_OUTPUT_DO_NOT_CITE" if data_mode == "SYNTHETIC" else "VERIFIED_REAL_DATA"

    c_to_co2 = float(params["C_to_CO2_Ratio"]["Value_Central"])
    c_coeff = float(params["Chave2014_Eq4_Coeff"]["Value_Central"])
    c_exp = float(params["Chave2014_Eq4_Exp"]["Value_Central"])
    site_e = float(params["Bidholi_Bioclimatic_E"]["Value_Central"])
    rs_cent = float(params["Root_to_Shoot_Ratio"]["Value_Central"])
    cf_cent = float(params["Carbon_Fraction_CF"]["Value_Central"])
    wd_t4 = float(params["Fallback_WD_TropicalAsia_g_cm3"]["Value_Central"])

    # --- MODULE 1: PHASE 6 VEGETATION ---
    tree_rows = []
    sum_main_co2 = 0.0
    sum_sap_co2 = 0.0
    sum_dead_co2 = 0.0
    sum_live_seq = 0.0
    held_palm = held_bamboo = held_area = 0

    for r in census:
        d1 = float(r["DBH_t1_cm"] or 0.0)
        h1 = float(r["Height_t1_m"] or 0.0)
        d2 = float(r["DBH_t2_cm"] or 0.0)
        h2 = float(r["Height_t2_m"] or 0.0)
        days = float(r["Measurement_Days"] or 0.0)
        vt, st = r["Veg_Type"], r["Size_Stratum"]

        rho = wd_t4
        wd_status = "Tier4_TropicalAsia_0.570"
        if r["Species_Code"] in wd_db and float(wd_db[r["Species_Code"]]["GWDD_Interim_g_cm3"] or 0.0) > 0:
            rho = float(wd_db[r["Species_Code"]]["GWDD_Interim_g_cm3"])
            wd_status = wd_db[r["Species_Code"]]["Verification_Status"]

        if vt == "Palm":
            held_palm += 1
            tree_rows.append({"Output_Flag": mode_stamp, "Tag_ID": r["Tag_ID"], "Stem_Number": r["Stem_Number"], "Veg_Type": vt, "Equation_Used": "HELD_Goodman2013_PDF_Needed", "AGB_t1_kg": "UNVERIFIED", "BGB_t1_kg": "UNVERIFIED", "C_stock_tC": "UNVERIFIED", "CO2_stock_tCO2": "UNVERIFIED", "Dead_Necromass_tCO2": 0, "Annual_Seq_tCO2_yr": "UNVERIFIED"})
            continue
        if vt == "Bamboo":
            held_bamboo += 1
            tree_rows.append({"Output_Flag": mode_stamp, "Tag_ID": r["Tag_ID"], "Stem_Number": r["Stem_Number"], "Veg_Type": vt, "Equation_Used": "HELD_Kaushal2022_PDF_Needed", "AGB_t1_kg": "UNVERIFIED", "BGB_t1_kg": "UNVERIFIED", "C_stock_tC": "UNVERIFIED", "CO2_stock_tCO2": "UNVERIFIED", "Dead_Necromass_tCO2": 0, "Annual_Seq_tCO2_yr": "UNVERIFIED"})
            continue
        if vt == "Climber_Area":
            held_area += 1
            tree_rows.append({"Output_Flag": mode_stamp, "Tag_ID": r["Tag_ID"], "Stem_Number": r["Stem_Number"], "Veg_Type": vt, "Equation_Used": "HELD_Area_Protocol_DATA_REQUIRED", "AGB_t1_kg": "DATA_REQUIRED", "BGB_t1_kg": "DATA_REQUIRED", "C_stock_tC": "DATA_REQUIRED", "CO2_stock_tCO2": "DATA_REQUIRED", "Dead_Necromass_tCO2": 0, "Annual_Seq_tCO2_yr": "DATA_REQUIRED"})
            continue

        agb1, eq_id = dicot_agb_kg(d1, h1, rho, st, c_coeff, c_exp, site_e)
        bgb1 = agb1 * rs_cent
        c1 = ((agb1 + bgb1) / 1000.0) * cf_cent
        co2_1 = c1 * c_to_co2

        if vt == "Dead_Standing" or st == "Dead_Standing":
            sum_dead_co2 += co2_1
            tree_rows.append({"Output_Flag": mode_stamp, "Tag_ID": r["Tag_ID"], "Stem_Number": r["Stem_Number"], "Veg_Type": vt, "Equation_Used": eq_id, "AGB_t1_kg": round(agb1, 2), "BGB_t1_kg": round(bgb1, 2), "C_stock_tC": 0, "CO2_stock_tCO2": 0, "Dead_Necromass_tCO2": round(co2_1, 4), "Annual_Seq_tCO2_yr": 0})
            continue

        seq_str = "TIME2_PENDING_FALLBACK"
        if d2 > 0.0 and days > 0.0:
            agb2, _ = dicot_agb_kg(d2, h2, rho, st, c_coeff, c_exp, site_e)
            co2_2 = ((agb2 * (1.0 + rs_cent)) / 1000.0) * cf_cent * c_to_co2
            seq_yr = (co2_2 - co2_1) / (days / 365.25)
            sum_live_seq += seq_yr
            seq_str = round(seq_yr, 4)

        if st == "Sapling":
            sum_sap_co2 += co2_1
        else:
            sum_main_co2 += co2_1

        tree_rows.append({"Output_Flag": mode_stamp, "Tag_ID": r["Tag_ID"], "Stem_Number": r["Stem_Number"], "Veg_Type": vt, "Equation_Used": eq_id, "AGB_t1_kg": round(agb1, 2), "BGB_t1_kg": round(bgb1, 2), "C_stock_tC": round(c1, 4), "CO2_stock_tCO2": round(co2_1, 4), "Dead_Necromass_tCO2": 0, "Annual_Seq_tCO2_yr": seq_str})

    write_csv(engine_dir / f"{out_prefix}Phase6_Tree_Results.csv", tree_rows, ["Output_Flag", "Tag_ID", "Stem_Number", "Veg_Type", "Equation_Used", "AGB_t1_kg", "BGB_t1_kg", "C_stock_tC", "CO2_stock_tCO2", "Dead_Necromass_tCO2", "Annual_Seq_tCO2_yr"])

    # --- MODULE 2: T5 FORECAST (2025-2060) ---
    emap = {e["Source_ID"]: e for e in emissions}
    grid_mwh0 = float(emap["SRC-GRID"]["Annual_Activity_Base"])
    ef0 = float(params["Grid_EF_Yr0_Location"]["Value_Central"])
    ef_decay = float(params["Grid_EF_Annual_Decay_Rate"]["Value_Central"])
    ref0 = float(emap["SRC-REFRIG"]["Baseline_tCO2e_yr"])
    lpg0 = float(emap["SRC-LPG"]["Baseline_tCO2e_yr"])
    lpg_c = float(emap["SRC-LPG"]["Electrification_Coupled_Load_MWh_per_Unit"])
    dg0 = float(emap["SRC-DG"]["Baseline_tCO2e_yr"])
    dg_c = float(emap["SRC-DG"]["Electrification_Coupled_Load_MWh_per_Unit"])
    veh0 = float(emap["SRC-VEH"]["Baseline_tCO2e_yr"])
    veh_c = float(emap["SRC-VEH"]["Electrification_Coupled_Load_MWh_per_Unit"])
    air0 = float(emap["SRC-AIR"]["Baseline_tCO2e_yr"])
    uni0 = float(emap["SRC-UNITEM"]["Baseline_tCO2e_yr"])

    plant_area_ha = (
        float(params["Bidholi_Campus_Total_Area_ha"]["Value_Central"])
        * float(params["Bidholi_Unbuilt_Share"]["Value_Central"])
        * float(params["Plantable_Fraction_of_Unbuilt"]["Value_Central"])
    )
    plant_rate = float(params["Plantation_Net_Flux_Fallback"]["Value_Central"])
    s_exist = sum_live_seq if sum_live_seq > 0.0 else 25.0
    yr_start = int(params["Start_Year"]["Value_Central"])
    yr_end = int(params["End_Year"]["Value_Central"])

    traj_rows = []
    for sc in scenarios:
        ramp_end = int(sc["Ramp_End_Year"])
        ramp_span = max(1, ramp_end - yr_start)
        ext_start = int(sc["External_Offset_Start_Year"])
        for yr in range(yr_start, yr_end + 1):
            prog = min(1.0, max(0.0, (yr - yr_start) / ramp_span))
            ef_t = ef0 * ((1.0 - ef_decay) ** (yr - yr_start))
            l1 = grid_mwh0 * (1.0 - float(sc["Grid_Eff_Max_A03"]) * prog)
            pv = min(l1, grid_mwh0 * float(sc["Solar_PV_Share_of_BaseKWh_A01"]) * prog)
            l2 = max(0.0, l1 - pv)

            f_ref = float(sc["Refrig_Abatement_Max_A04"]) * prog
            f_lpg = float(sc["LPG_Thermal_Electrif_Max_A05"]) * prog
            f_dg = float(sc["DG_Displacement_Max_A06"]) * prog
            f_veh = float(sc["Vehicle_EV_Max_A07"]) * prog
            f_uni = float(sc["Scope3_Abatement_Max"]) * prog

            coupled_mwh = (lpg0 * f_lpg * lpg_c) + (dg0 * f_dg * dg_c) + (veh0 * f_veh * veh_c)
            l_resid = l2 + coupled_mwh
            l_fossil = l_resid * (1.0 - float(sc["Green_PPA_Share_of_Resid_A02"]) * prog)
            e_grid = l_fossil * ef_t

            e_total = (
                e_grid
                + ref0 * (1.0 - f_ref)
                + lpg0 * (1.0 - f_lpg)
                + dg0 * (1.0 - f_dg)
                + veh0 * (1.0 - f_veh)
                + air0
                + uni0 * (1.0 - f_uni)
            )
            s_plant = plant_area_ha * plant_rate * min(1.0, (yr - 2026) / 10.0) if (sc["Use_Planting_C01"] == "Y" and yr >= 2027) else 0.0
            s_tot = s_exist + s_plant
            net_on = e_total - s_tot
            r_ext = 0.0
            if yr >= ext_start and float(sc["External_Offset_Share_Max"]) > 0.0:
                ext_prog = min(1.0, (yr - ext_start + 1) / max(1, 2045 - ext_start + 1))
                r_ext = max(0.0, net_on) * float(sc["External_Offset_Share_Max"]) * ext_prog

            traj_rows.append({
                "Output_Flag": mode_stamp,
                "Scenario_ID": sc["Scenario_ID"],
                "Year": yr,
                "EF_Grid_tCO2_MWh": round(ef_t, 4),
                "Resid_Fossil_MWh": round(l_fossil, 2),
                "E_t_tCO2e": round(e_total, 2),
                "S_t_tCO2_yr": round(s_tot, 2),
                "R_t_tCO2_yr": round(r_ext, 2),
                "Net_OnCampus_R0_tCO2e": round(net_on, 2),
                "Net_WithOffsets_tCO2e": round(e_total - s_tot - r_ext, 2),
                "OnCampus_Offset_Pct": round(100.0 * s_tot / e_total, 2) if e_total > 0 else 0.0,
            })

    write_csv(
        engine_dir / f"{out_prefix}T5_Trajectory_2025_2060.csv",
        traj_rows,
        ["Output_Flag", "Scenario_ID", "Year", "EF_Grid_tCO2_MWh", "Resid_Fossil_MWh", "E_t_tCO2e", "S_t_tCO2_yr", "R_t_tCO2_yr", "Net_OnCampus_R0_tCO2e", "Net_WithOffsets_tCO2e", "OnCampus_Offset_Pct"],
    )
    print(f"PYTHON ENGINE COMPLETE | MODE={mode_stamp} | Live_CO2={sum_main_co2 + sum_sap_co2:.4f} tCO2 | Dead_CO2={sum_dead_co2:.4f} tCO2 | Held(Palm={held_palm},Bamboo={held_bamboo},Area={held_area})")

    if data_mode == "SYNTHETIC":
        reg_path = engine_dir / "Regression_Expected_SYNTHETIC.csv"
        if not reg_path.exists():
            print("REGRESSION_TEST: FAIL (Regression_Expected_SYNTHETIC.csv not found)")
            raise SystemExit(1)
        fails = []
        expected_checks = load_csv(reg_path)
        for chk in expected_checks:
            tbl = tree_rows if chk["Module"] == "PHASE6_TREE" else traj_rows
            match = [
                row for row in tbl
                if str(row.get(chk["Key_Field_1"], "")) == chk["Key_Val_1"]
                and str(row.get(chk["Key_Field_2"], "")) == chk["Key_Val_2"]
            ]
            if not match:
                fails.append(f"{chk['Check_ID']} missing row {chk['Key_Val_1']}/{chk['Key_Val_2']}")
                continue
            actual = float(match[0][chk["Metric_Column"]])
            exp_v = float(chk["Expected_Value"])
            tol = float(chk["Tolerance"])
            if abs(actual - exp_v) > tol:
                fails.append(f"{chk['Check_ID']} {chk['Metric_Column']}: got {actual}, expected {exp_v} (+/-{tol})")
        if fails:
            print(f"REGRESSION_TEST: FAIL ({'; '.join(fails)})")
            raise SystemExit(1)
        print(f"REGRESSION_TEST: PASS ({len(expected_checks)}/{len(expected_checks)} checks matched within tolerance)")


if __name__ == "__main__":
    default_engine_dir = Path(__file__).resolve().parent
    default_wd_db = default_engine_dir.parent / "Phase5_Wood_Density_Database.csv"
    ap = argparse.ArgumentParser(description="UPES Bidholi Carbon-Balance & T5 Engine")
    ap.add_argument("--data-mode", required=True, choices=["SYNTHETIC", "REAL_VERIFIED"])
    ap.add_argument("--engine-dir", default=str(default_engine_dir))
    ap.add_argument("--wd-db", default=str(default_wd_db))
    ap.add_argument("--census", default="")
    ap.add_argument("--emissions", default="")
    args = ap.parse_args()
    edir = Path(args.engine_dir)
    c_path = Path(args.census) if args.census else edir / ("SYNTHETIC_Test_Census.csv" if args.data_mode == "SYNTHETIC" else "Import_Tree_Census_TEMPLATE.csv")
    e_path = Path(args.emissions) if args.emissions else edir / ("SYNTHETIC_Test_Emissions.csv" if args.data_mode == "SYNTHETIC" else "Import_Emissions_Baseline_TEMPLATE.csv")
    run_engine(args.data_mode, edir, Path(args.wd_db), c_path, e_path)
