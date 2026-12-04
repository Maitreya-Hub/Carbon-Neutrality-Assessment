"""
RULE-BASED & SEQUENTIAL OPTIMISATION CAMPUS MITIGATION ADVISOR
- Pure rule-based sequential engine (ZERO ML training, ZERO invented cost/abatement numbers).
- Strict separation of Class A (Emission Reduction), Class B (Monitoring Only = 0 credit),
  Class C (Genuine On-Campus Sequestration Flux, tCO2/yr), and Unquantified Measures.
- Automatically sweeps all 5 Grid EF candidates (0.710, 0.727, 0.823, 0.9185_implied, 0.919)
  so no single EF is silently chosen.
- REAL_VERIFIED mode in main carbon-balance engine remains LOCKED and untouched.
"""

import argparse
import csv
import datetime
import json
import math
import random
import sys
import threading
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ADVISOR_DIR = Path(__file__).resolve().parent
DEFAULT_CATALOGUE = ADVISOR_DIR / "mitigation_catalogue.csv"
DEFAULT_OUT_DIR = ADVISOR_DIR / "outputs"
DEFAULT_GUI_HTML = ADVISOR_DIR / "Mitigation_Advisor.html"
SYNTHETIC_CSV = ADVISOR_DIR.parent / "engine" / "SYNTHETIC_Test_Emissions.csv"

REQUIRED_LINES = {
    "electricity",
    "lpg",
    "diesel",
    "refrigerants",
    "vehicles",
    "commuting",
    "food",
    "waste",
    "business_travel",
    "capital_goods",
}

EF_IMPLIED = 4570.30 / 4975.9  # exact UPES-GHG-Report 2024-25 implied factor (0.918487...)
GRID_EF_CANDIDATES = [
    ("0.710", 0.710),
    ("0.727", 0.727),
    ("0.823", 0.823),
    ("0.9185_implied", EF_IMPLIED),
    ("0.919", 0.919),
]

MC_TRIALS = 1000
MC_SEED = 20261204


def normalize_unit_and_check_tco2e(line: dict, idx: int) -> dict:
    """Validate units (especially kWh vs MWh on electricity) and verify tCO2e consistency."""
    src = str(line.get("source", "")).strip().lower()
    if not src:
        raise ValueError(f"Row {idx}: missing 'source'.")
    try:
        scope = int(line.get("scope"))
    except (TypeError, ValueError):
        raise ValueError(f"Row {idx} ({src}): 'scope' must be integer 1, 2, or 3, got {line.get('scope')!r}.")
    if scope not in (1, 2, 3):
        raise ValueError(f"Row {idx} ({src}): invalid scope {scope}; allowed values are 1, 2, or 3.")

    try:
        act = float(line.get("activity_amount"))
        ef = float(line.get("emission_factor"))
        tco2e = float(line.get("tco2e"))
    except (TypeError, ValueError):
        raise ValueError(f"Row {idx} ({src}): activity_amount, emission_factor, and tco2e must be numeric.")

    if act < 0 or ef < 0 or tco2e < 0:
        raise ValueError(f"Row {idx} ({src}): negative values prohibited (act={act}, ef={ef}, tco2e={tco2e}).")

    unit = str(line.get("unit", "")).strip()
    ef_unit = str(line.get("ef_unit", "")).strip()
    ef_source = str(line.get("ef_source", "")).strip()
    if not unit:
        raise ValueError(f"Row {idx} ({src}): missing 'unit'.")
    if not ef_source:
        raise ValueError(f"Row {idx} ({src}): missing 'ef_source'.")

    # Explicit unit check for electricity (kWh vs MWh)
    mwh = None
    if src == "electricity":
        ul = unit.lower()
        efl = ef_unit.lower()
        if ul == "kwh":
            mwh = act / 1000.0
            if "kwh" in efl:
                calc_tco2e = act * ef
                ef_per_mwh = ef * 1000.0
            elif "mwh" in efl:
                calc_tco2e = mwh * ef
                ef_per_mwh = ef
            else:
                raise ValueError(f"Row {idx} (electricity): ambiguous ef_unit {ef_unit!r}; specify tCO2e/kWh or tCO2e/MWh.")
        elif ul == "mwh":
            mwh = act
            if "mwh" in efl:
                calc_tco2e = mwh * ef
                ef_per_mwh = ef
            elif "kwh" in efl:
                calc_tco2e = (act * 1000.0) * ef
                ef_per_mwh = ef * 1000.0
            else:
                raise ValueError(f"Row {idx} (electricity): ambiguous ef_unit {ef_unit!r}; specify tCO2e/kWh or tCO2e/MWh.")
        else:
            raise ValueError(f"Row {idx} (electricity): unsupported unit {unit!r}; expected 'kWh' or 'MWh'.")

        if calc_tco2e > 0 and abs(calc_tco2e - tco2e) / max(tco2e, 1e-9) > 0.01:
            raise ValueError(
                f"Row {idx} (electricity): unit/factor mismatch — {act} {unit} * {ef} {ef_unit} = {calc_tco2e:.2f} tCO2e, vs stated {tco2e:.2f}."
            )
    else:
        ef_per_mwh = None
        if act > 0 and ef > 0:
            calc_tco2e = act * ef
            if abs(calc_tco2e - tco2e) / max(tco2e, 1e-9) > 0.015:
                raise ValueError(
                    f"Row {idx} ({src}): activity*factor ({calc_tco2e:.2f}) differs from stated tCO2e ({tco2e:.2f}) by >1.5%."
                )

    return {
        "source": src,
        "scope": scope,
        "activity_amount": act,
        "unit": unit,
        "emission_factor": ef,
        "ef_unit": ef_unit,
        "ef_source": ef_source,
        "tco2e": tco2e,
        "mwh": mwh,
        "ef_per_mwh": ef_per_mwh,
    }


def load_and_validate_input(path: Path, allow_partial_legacy: bool = False) -> tuple[dict, list[dict], list[str]]:
    """Parse JSON or CSV campus dataset, validate schema, and check total within 0.5%."""
    if not path.exists():
        raise FileNotFoundError(f"Input dataset not found: {path}")

    ext = path.suffix.lower()
    warnings = []

    if ext == ".json":
        with open(path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        if "metadata" not in raw or "emission_lines" not in raw:
            raise ValueError("JSON input must contain 'metadata' and 'emission_lines'.")
        meta = dict(raw["metadata"])
        raw_lines = list(raw["emission_lines"])
    elif ext == ".csv":
        with open(path, "r", newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        if not rows:
            raise ValueError("CSV input is empty.")
        # Detect legacy SYNTHETIC_Test_Emissions.csv schema vs standard advisor CSV
        if "Source_ID" in rows[0] and "Baseline_tCO2e_yr" in rows[0]:
            if not allow_partial_legacy:
                raise ValueError("Legacy SYNTHETIC_Test_Emissions.csv detected; pass synthetic adapter flag to evaluate.")
            return _adapt_legacy_synthetic(rows, path)
        r0 = rows[0]
        meta = {
            "dataset_name": path.stem,
            "year": r0.get("year", ""),
            "campus_name": r0.get("campus_name", ""),
            "headcount": r0.get("headcount"),
            "floor_area_m2": r0.get("floor_area_m2") or None,
            "stated_total_tco2e": r0.get("stated_total_tco2e"),
            "grid_ef_choice": r0.get("grid_ef_choice") or None,
            "target_year": r0.get("target_year") or None,
            "budget_limit_inr": r0.get("budget_limit_inr") or None,
            "available_land_ha": r0.get("available_land_ha") or 0.0,
            "data_status": "USER_CSV_INPUT",
        }
        raw_lines = rows
    else:
        raise ValueError(f"Unsupported input format {ext!r}; use .json or .csv.")

    # Validate metadata fields
    for req_meta in ("year", "campus_name"):
        if not str(meta.get(req_meta, "")).strip():
            raise ValueError(f"Metadata missing required field '{req_meta}'.")
    try:
        meta["headcount"] = float(meta["headcount"])
        meta["stated_total_tco2e"] = float(meta["stated_total_tco2e"])
    except (TypeError, ValueError):
        raise ValueError("Metadata 'headcount' and 'stated_total_tco2e' must be numeric.")
    if meta["headcount"] <= 0 or meta["stated_total_tco2e"] <= 0:
        raise ValueError("Metadata 'headcount' and 'stated_total_tco2e' must be > 0.")

    meta["available_land_ha"] = float(meta["available_land_ha"]) if meta.get("available_land_ha") not in (None, "") else 0.0
    if meta["available_land_ha"] < 0:
        raise ValueError("Metadata 'available_land_ha' cannot be negative.")
    meta["grid_ef_choice"] = float(meta["grid_ef_choice"]) if meta.get("grid_ef_choice") not in (None, "") else None
    if not meta.get("dataset_name"):
        meta["dataset_name"] = path.stem

    lines = [normalize_unit_and_check_tco2e(ln, i + 1) for i, ln in enumerate(raw_lines)]
    present_sources = {ln["source"] for ln in lines}
    if not allow_partial_legacy:
        missing = sorted(REQUIRED_LINES - present_sources)
        if missing:
            raise ValueError(f"Input missing required emission source lines: {', '.join(missing)}")

    rebuilt_total = sum(ln["tco2e"] for ln in lines)
    diff_pct = abs(rebuilt_total - meta["stated_total_tco2e"]) / meta["stated_total_tco2e"] * 100.0
    if diff_pct > 0.5:
        warnings.append(
            f"TOTAL_MISMATCH_WARNING (>0.5%): Rebuilt line sum ({rebuilt_total:.2f} tCO2e) differs from stated_total_tco2e ({meta['stated_total_tco2e']:.2f}) by {diff_pct:.2f}%."
        )
    meta["rebuilt_total_tco2e"] = rebuilt_total
    meta["total_diff_pct"] = diff_pct
    return meta, lines, warnings


def _adapt_legacy_synthetic(rows: list[dict], path: Path) -> tuple[dict, list[dict], list[str]]:
    """Read-only adapter for SYNTHETIC_Test_Emissions.csv without modifying it or reusing retired labels."""
    mapping = {
        "SRC-GRID": ("electricity", 2),
        "SRC-REFRIG": ("refrigerants", 1),
        "SRC-LPG": ("lpg", 1),
        "SRC-DG": ("diesel", 1),
        "SRC-VEH": ("vehicles", 1),
        "SRC-AIR": ("business_travel", 3),
        "SRC-UNITEM": ("legacy_scope3_residual", 3),
    }
    lines = []
    for i, r in enumerate(rows, 1):
        sid = r["Source_ID"].strip()
        src, scope = mapping.get(sid, (sid.lower(), 3))
        unit = r["Activity_Unit"].strip()
        act = float(r["Annual_Activity_Base"])
        ef = float(r["Unit_EF_tCO2e_per_Unit"])
        tco2e = float(r["Baseline_tCO2e_yr"])
        ef_unit = f"tCO2e/{unit}"
        if src == "electricity":
            # In SYNTHETIC_Test_Emissions.csv, Activity_Unit='MWh' and Unit_EF=0.727
            ef_unit = "tCO2e/MWh"
        lines.append(
            normalize_unit_and_check_tco2e(
                {
                    "source": src,
                    "scope": scope,
                    "activity_amount": act,
                    "unit": unit,
                    "emission_factor": ef,
                    "ef_unit": ef_unit,
                    "ef_source": f"SYNTHETIC_Test_Emissions.csv ({sid}, {r.get('IPCC_AR_Basis','')})",
                    "tco2e": tco2e,
                },
                i,
            )
        )
    total = sum(x["tco2e"] for x in lines)
    meta = {
        "dataset_name": "SYNTHETIC_Test_Fixture",
        "year": "SYNTHETIC_FY24_25",
        "campus_name": "SYNTHETIC Test Campus (65% proxy fixture — DO NOT CITE)",
        "headcount": 12115.0,
        "floor_area_m2": None,
        "stated_total_tco2e": round(total, 2),
        "rebuilt_total_tco2e": total,
        "total_diff_pct": 0.0,
        "grid_ef_choice": 0.727,
        "grid_ef_label": "0.727 (SYNTHETIC fixture base)",
        "target_year": 2045,
        "budget_limit_inr": None,
        "available_land_ha": 0.62645,
        "data_status": "SYNTHETIC_TEST_OUTPUT_DO_NOT_CITE",
    }
    warnings = [
        "LEGACY_SYNTHETIC_ADAPTER: Missing separate commuting/food/waste/capital_goods lines in SYNTHETIC_Test_Emissions.csv; mapped SRC-AIR -> business_travel and residual Scope 3 row -> legacy_scope3_residual (zero abatement assumed on residual without breakdown)."
    ]
    return meta, lines, warnings


def load_catalogue(path: Path) -> list[dict]:
    with open(path, "r", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        cost_raw = r.get("sourced_cost_inr_per_tco2e", "NONE").strip()
        out.append({
            "measure_id": r["measure_id"].strip(),
            "measure_name": r["measure_name"].strip(),
            "class": r["class"].strip().upper(),
            "affected_source_line": r["affected_source_line"].strip().lower(),
            "seq_priority": int(float(r["seq_priority"])),
            "low": float(r["abatement_pct_low"]),
            "central": float(r["abatement_pct_central"]),
            "high": float(r["abatement_pct_high"]),
            "app_limit": float(r["applicability_limit"]),
            "lead_time_yr": float(r["lead_time_yr"]),
            "package_tier": r["package_tier"].strip(),
            "sourced_cost": None if cost_raw in ("", "NONE", "NA") else float(cost_raw),
            "interaction_notes": r["interaction_notes"].strip(),
            "source_citation": r["source_citation"].strip(),
            "status_flag": r["status_flag"].strip(),
            "how_action": r["how_action"].strip(),
            "data_needed_to_firm": r["data_needed_to_firm"].strip(),
        })
    return out


def apply_grid_ef_override(lines: list[dict], ef_per_mwh: float | None) -> tuple[list[dict], float]:
    """Return deep copy of lines with electricity recomputed at ef_per_mwh (if electricity MWh is present)."""
    new_lines = [dict(x) for x in lines]
    if ef_per_mwh is not None:
        for ln in new_lines:
            if ln["source"] == "electricity" and ln["mwh"] is not None:
                ln["tco2e"] = ln["mwh"] * ef_per_mwh
                ln["ef_per_mwh"] = ef_per_mwh
                if ln["unit"].lower() == "kwh":
                    ln["emission_factor"] = ef_per_mwh / 1000.0
                    ln["ef_unit"] = "tCO2e/kWh"
                else:
                    ln["emission_factor"] = ef_per_mwh
                    ln["ef_unit"] = "tCO2e/MWh"
    return new_lines, sum(x["tco2e"] for x in new_lines)


def run_advisor_once(
    meta: dict,
    base_lines: list[dict],
    catalogue: list[dict],
    ef_override: float | None = None,
    zero_abatement: bool = False,
) -> dict:
    lines, total_baseline = apply_grid_ef_override(base_lines, ef_override)
    line_map = {ln["source"]: ln["tco2e"] for ln in lines}

    # Segregate measures strictly by class and quantified status
    quant_class_a = [
        m for m in catalogue
        if m["class"] == "A" and m["status_flag"] != "UNQUANTIFIED" and m["affected_source_line"] in line_map
    ]
    class_b_measures = [m for m in catalogue if m["class"] == "B"]
    quant_class_c = [m for m in catalogue if m["class"] == "C" and m["status_flag"] != "UNQUANTIFIED"]
    unquantified = [m for m in catalogue if m["status_flag"] == "UNQUANTIFIED"]

    # Track remaining emissions per line for sequential calculation
    rem_low = dict(line_map)
    rem_cen = dict(line_map)
    rem_hi = dict(line_map)

    # Sort Class A measures strictly by (affected_source_line, seq_priority, measure_id)
    quant_class_a_sorted = sorted(quant_class_a, key=lambda x: (x["affected_source_line"], x["seq_priority"], x["measure_id"]))

    measure_results = []
    for m in quant_class_a_sorted:
        src = m["affected_source_line"]
        if zero_abatement:
            f_lo = f_c = f_hi = 0.0
        else:
            f_lo = min(m["low"], m["app_limit"])
            f_c = min(m["central"], m["app_limit"])
            f_hi = min(m["high"], m["app_limit"])

        # Note: larger fraction cuts MORE -> high_avoided uses f_hi applied sequentially on remaining high-cut state
        # Keep remaining state per bound independent so no bound ever goes below 0
        av_lo = rem_low[src] * f_lo
        rem_low[src] = max(0.0, rem_low[src] - av_lo)

        av_c = rem_cen[src] * f_c
        rem_cen[src] = max(0.0, rem_cen[src] - av_c)

        av_hi = rem_hi[src] * f_hi
        rem_hi[src] = max(0.0, rem_hi[src] - av_hi)

        cost_per_t = (m["sourced_cost"]) if m["sourced_cost"] is not None else None
        measure_results.append({
            **m,
            "baseline_line_tco2e": line_map[src],
            "avoided_low": av_lo,
            "avoided_central": av_c,
            "avoided_high": av_hi,
            "residual_after_central": rem_cen[src],
            "cost_per_t": cost_per_t,
        })

    # Rank quantified Class A descending by central tCO2e avoided
    ranked_a = sorted(measure_results, key=lambda r: (-r["avoided_central"], r["lead_time_yr"], r["measure_id"]))
    has_sourced_costs = all(r["cost_per_t"] is not None for r in ranked_a) if ranked_a else False

    # Line-level summary table
    line_summary = []
    for ln in lines:
        src = ln["source"]
        ms = [r for r in measure_results if r["affected_source_line"] == src]
        best = max(ms, key=lambda x: x["avoided_central"]) if ms else None
        tot_lo = sum(x["avoided_low"] for x in ms)
        tot_c = sum(x["avoided_central"] for x in ms)
        tot_hi = sum(x["avoided_high"] for x in ms)
        line_summary.append({
            "source": src,
            "scope": ln["scope"],
            "baseline_tco2e": ln["tco2e"],
            "best_measure_id": best["measure_id"] if best else "NONE (unquantified)",
            "best_measure_name": best["measure_name"] if best else "No quantified measure available",
            "avoided_low": tot_lo,
            "avoided_central": tot_c,
            "avoided_high": tot_hi,
            "residual_central": rem_cen[src],
            "residual_low_cut": rem_low[src],
            "residual_high_cut": rem_hi[src],
        })

    total_avoided_a_low = sum(x["avoided_low"] for x in measure_results)
    total_avoided_a_cen = sum(x["avoided_central"] for x in measure_results)
    total_avoided_a_hi = sum(x["avoided_high"] for x in measure_results)
    post_a_res_cen = sum(rem_cen.values())
    post_a_res_low_cut = sum(rem_low.values())   # conservative (least cut -> highest residual)
    post_a_res_high_cut = sum(rem_hi.values())   # optimistic (most cut -> lowest residual)

    # Three sequential time packages: Quick_Win (<1 yr), Medium (1-5 yr), Long_Term (>5 yr)
    tiers = [("Quick_Win", "< 1 year"), ("Medium", "1-5 years"), ("Long_Term", "> 5 years")]
    pkg_rows = []
    cum_cut = 0.0
    for tier_key, tier_label in tiers:
        tier_ms = [r for r in measure_results if r["package_tier"] == tier_key]
        tier_cut_lo = sum(x["avoided_low"] for x in tier_ms)
        tier_cut_c = sum(x["avoided_central"] for x in tier_ms)
        tier_cut_hi = sum(x["avoided_high"] for x in tier_ms)
        cum_cut += tier_cut_c
        pkg_rows.append({
            "package": tier_key,
            "lead_time_window": tier_label,
            "measures": ", ".join(x["measure_id"] for x in sorted(tier_ms, key=lambda z: -z["avoided_central"])) or "None quantified",
            "package_cut_low": tier_cut_lo,
            "package_cut_central": tier_cut_c,
            "package_cut_high": tier_cut_hi,
            "cumulative_cut_central": cum_cut,
            "residual_after_package_central": total_baseline - cum_cut,
        })

    # Class B measures explicitly forced to 0 credit
    class_b_results = [{**b, "avoided_central": 0.0, "avoided_low": 0.0, "avoided_high": 0.0} for b in class_b_measures]

    # Class C genuine on-campus sequestration flux (tCO2/yr)
    land_ha = meta["available_land_ha"]
    class_c_results = []
    c_flux_low = c_flux_cen = c_flux_hi = 0.0
    for c in quant_class_c:
        if zero_abatement:
            fl_lo = fl_c = fl_hi = 0.0
        else:
            fl_lo = land_ha * c["low"]
            fl_c = land_ha * c["central"]
            fl_hi = land_ha * c["high"]
        c_flux_low += fl_lo
        c_flux_cen += fl_c
        c_flux_hi += fl_hi
        class_c_results.append({
            **c,
            "land_ha": land_ha,
            "flux_low_tco2_yr": fl_lo,
            "flux_central_tco2_yr": fl_c,
            "flux_high_tco2_yr": fl_hi,
        })

    ext_needed_cen = max(0.0, post_a_res_cen - c_flux_cen)
    ext_needed_opt = max(0.0, post_a_res_high_cut - c_flux_hi)
    ext_needed_cons = max(0.0, post_a_res_low_cut - c_flux_low)

    return {
        "total_baseline": total_baseline,
        "lines": lines,
        "line_summary": line_summary,
        "ranked_a": ranked_a,
        "has_sourced_costs": has_sourced_costs,
        "packages": pkg_rows,
        "class_b": class_b_results,
        "class_c": class_c_results,
        "unquantified": unquantified,
        "total_avoided_a": (total_avoided_a_low, total_avoided_a_cen, total_avoided_a_hi),
        "post_a_residual": (post_a_res_high_cut, post_a_res_cen, post_a_res_low_cut),
        "class_c_flux": (c_flux_low, c_flux_cen, c_flux_hi),
        "external_removal_needed": (ext_needed_opt, ext_needed_cen, ext_needed_cons),
    }


def quantile(sorted_vals: list[float], q: float) -> float:
    if not sorted_vals:
        return 0.0
    idx = q * (len(sorted_vals) - 1)
    lo = int(math.floor(idx))
    hi = int(math.ceil(idx))
    if lo == hi:
        return sorted_vals[lo]
    frac = idx - lo
    return sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac


def run_monte_carlo(meta: dict, base_lines: list[dict], catalogue: list[dict], fixed_ef: float | None = None) -> dict:
    """
    1,000-trial deterministic-seed Monte Carlo:
    - Fixed-EF MC (samples abatement % & Class C flux) AND
    - Multi-EF Joint MC (additionally samples uniformly across the 5 unverified CEA grid EFs).
    """
    rng = random.Random(MC_SEED)
    quant_a = sorted(
        [m for m in catalogue if m["class"] == "A" and m["status_flag"] != "UNQUANTIFIED"],
        key=lambda x: (x["affected_source_line"], x["seq_priority"], x["measure_id"]),
    )
    quant_c = [m for m in catalogue if m["class"] == "C" and m["status_flag"] != "UNQUANTIFIED"]
    land_ha = meta["available_land_ha"]

    # Check if electricity MWh exists for multi-EF sampling
    has_elec_mwh = any(ln["source"] == "electricity" and ln["mwh"] is not None for ln in base_lines)

    red_fixed, gap_fixed = [], []
    red_joint, gap_joint = [], []

    for _ in range(MC_TRIALS):
        # Sample abatement multipliers once per draw
        pct_map = {}
        for m in quant_a:
            pct_map[m["measure_id"]] = min(m["app_limit"], rng.triangular(m["low"], m["high"], m["central"]))
        c_flux = sum(land_ha * rng.triangular(c["low"], c["high"], c["central"]) for c in quant_c)

        # 1) Fixed EF evaluation
        lines_f, tot_f = apply_grid_ef_override(base_lines, fixed_ef)
        rem_f = {ln["source"]: ln["tco2e"] for ln in lines_f}
        av_f = 0.0
        for m in quant_a:
            src = m["affected_source_line"]
            if src in rem_f:
                cut = rem_f[src] * pct_map[m["measure_id"]]
                rem_f[src] = max(0.0, rem_f[src] - cut)
                av_f += cut
        red_fixed.append(av_f)
        gap_fixed.append(max(0.0, sum(rem_f.values()) - c_flux))

        # 2) Joint EF evaluation across the 5 CEA grid factors
        ef_draw = rng.choice(GRID_EF_CANDIDATES)[1] if has_elec_mwh else fixed_ef
        lines_j, tot_j = apply_grid_ef_override(base_lines, ef_draw)
        rem_j = {ln["source"]: ln["tco2e"] for ln in lines_j}
        av_j = 0.0
        for m in quant_a:
            src = m["affected_source_line"]
            if src in rem_j:
                cut = rem_j[src] * pct_map[m["measure_id"]]
                rem_j[src] = max(0.0, rem_j[src] - cut)
                av_j += cut
        red_joint.append(av_j)
        gap_joint.append(max(0.0, sum(rem_j.values()) - c_flux))

    red_fixed.sort(); gap_fixed.sort()
    red_joint.sort(); gap_joint.sort()
    return {
        "fixed_red_p10_p50_p90": (quantile(red_fixed, 0.10), quantile(red_fixed, 0.50), quantile(red_fixed, 0.90)),
        "fixed_gap_p10_p50_p90": (quantile(gap_fixed, 0.10), quantile(gap_fixed, 0.50), quantile(gap_fixed, 0.90)),
        "joint_red_p10_p50_p90": (quantile(red_joint, 0.10), quantile(red_joint, 0.50), quantile(red_joint, 0.90)),
        "joint_gap_p10_p50_p90": (quantile(gap_joint, 0.10), quantile(gap_joint, 0.50), quantile(gap_joint, 0.90)),
    }


def write_waterfall_svg(svg_path: Path, meta: dict, res: dict, today_str: str) -> None:
    """Write a pure-stdlib crisp vector SVG waterfall chart (Baseline -> Class A -> Class C -> Residual Gap)."""
    baseline = res["total_baseline"]
    bars = [("Baseline", 0.0, baseline, "#334155", f"{baseline:,.0f}")]

    running = baseline
    for r in res["ranked_a"]:
        if r["avoided_central"] <= 0.5:
            continue
        new_val = running - r["avoided_central"]
        color = "#0ea5e9" if r["package_tier"] == "Quick_Win" else "#2563eb"
        bars.append((r["measure_id"], new_val, running, color, f"-{r['avoided_central']:,.0f}"))
        running = new_val

    bars.append(("Post-Class A", 0.0, running, "#f59e0b", f"{running:,.0f}"))

    c_flux = res["class_c_flux"][1]
    if c_flux > 0.0:
        new_val = max(0.0, running - c_flux)
        bars.append(("C-01 Trees", new_val, running, "#16a34a", f"-{c_flux:,.1f}"))
        running = new_val

    bars.append(("Ext. Gap", 0.0, running, "#dc2626", f"{running:,.0f}"))

    W, H = 1040, 520
    pad_l, pad_r, pad_t, pad_b = 85, 35, 75, 105
    plot_w = W - pad_l - pad_r
    plot_h = H - pad_t - pad_b
    ymax = max(baseline * 1.12, 100.0)

    def y_px(val):
        return pad_t + plot_h * (1.0 - val / ymax)

    n = len(bars)
    step_w = plot_w / max(n, 1)
    bar_w = min(56.0, step_w * 0.62)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="background:#ffffff;font-family:Segoe UI,Arial,sans-serif;">',
        f'<text x="{W/2}" y="28" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f172a">Mitigation Waterfall (Central Sequential Path) — {meta["dataset_name"]}</text>',
        f'<text x="{W/2}" y="48" text-anchor="middle" font-size="11.5" fill="#475569">Stamped {today_str} | {meta["data_status"]} | Potential Pathways Only (NOT UPES Commitments)</text>',
    ]

    # Gridlines
    for k in range(6):
        v = ymax * k / 5.0
        yp = y_px(v)
        svg.append(f'<line x1="{pad_l}" y1="{yp:.1f}" x2="{W - pad_r}" y2="{yp:.1f}" stroke="#e2e8f0" stroke-width="1"/>')
        svg.append(f'<text x="{pad_l - 8}" y="{yp + 4:.1f}" text-anchor="end" font-size="10.5" fill="#475569">{v:,.0f}</text>')

    svg.append(f'<line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{H - pad_b}" stroke="#64748b" stroke-width="1.2"/>')
    svg.append(f'<line x1="{pad_l}" y1="{H - pad_b}" x2="{W - pad_r}" y2="{H - pad_b}" stroke="#64748b" stroke-width="1.2"/>')
    svg.append(f'<text x="22" y="{pad_t + plot_h/2}" text-anchor="middle" font-size="11.5" fill="#334155" transform="rotate(-90 22 {pad_t + plot_h/2})">Emissions / Residual (tCO2e/yr)</text>')

    for idx, (lbl, lo, hi, color, val_txt) in enumerate(bars):
        cx = pad_l + (idx + 0.5) * step_w
        x = cx - bar_w / 2.0
        y1 = y_px(hi)
        y2 = y_px(lo)
        bh = max(2.0, y2 - y1)
        svg.append(f'<rect x="{x:.1f}" y="{y1:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" fill="{color}" rx="2"/>')
        svg.append(f'<text x="{cx:.1f}" y="{y1 - 6:.1f}" text-anchor="middle" font-size="10.5" font-weight="bold" fill="#0f172a">{val_txt}</text>')
        svg.append(f'<text x="{cx:.1f}" y="{H - pad_b + 18}" text-anchor="middle" font-size="10.5" fill="#1e293b">{lbl}</text>')

    # Legend
    legend_items = [
        ("#334155", "Baseline"),
        ("#0ea5e9", "Class A: Quick Win (<1 yr)"),
        ("#2563eb", "Class A: Medium (1-5 yr)"),
        ("#f59e0b", "Post-Class A Gap"),
        ("#16a34a", "Class C: Planting Flux"),
        ("#dc2626", "Remaining Ext. Removal Gap"),
    ]
    lx = pad_l
    ly = H - 32
    for col, txt in legend_items:
        svg.append(f'<rect x="{lx}" y="{ly - 9}" width="11" height="11" fill="{col}" rx="2"/>')
        svg.append(f'<text x="{lx + 15}" y="{ly}" font-size="10.5" fill="#334155">{txt}</text>')
        lx += len(txt) * 6.0 + 34

    svg.append("</svg>")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))


def generate_plain_explanation(meta: dict, res: dict, mc: dict, ef_sweep: list[dict]) -> str:
    """Deterministic plain-language paragraph summarizing ONLY computed engine outputs."""
    base = res["total_baseline"]
    av_lo, av_c, av_hi = res["total_avoided_a"]
    pct_c = (av_c / base * 100.0) if base > 0 else 0.0
    res_hi_cut, res_c, res_lo_cut = res["post_a_residual"]
    c_lo, c_c, c_hi = res["class_c_flux"]
    ext_opt, ext_c, ext_cons = res["external_removal_needed"]
    top1 = res["ranked_a"][0] if res["ranked_a"] else None
    top2 = res["ranked_a"][1] if len(res["ranked_a"]) > 1 else None
    p10_r, p50_r, p90_r = mc["joint_red_p10_p50_p90"]
    p10_g, p50_g, p90_g = mc["joint_gap_p10_p50_p90"]
    min_b = min(x["baseline_tco2e"] for x in ef_sweep)
    max_b = max(x["baseline_tco2e"] for x in ef_sweep)
    drop_names = ", ".join(u["measure_id"] for u in res["unquantified"])

    top_phrase = ""
    if top1 and top2:
        top_phrase = (
            f"The largest single reduction comes from {top1['measure_id']} ({top1['measure_name']}), cutting "
            f"{top1['avoided_central']:,.2f} tCO2e/yr centrally, followed by {top2['measure_id']} ({top2['measure_name']}) "
            f"at {top2['avoided_central']:,.2f} tCO2e/yr."
        )
    elif top1:
        top_phrase = f"The largest single reduction comes from {top1['measure_id']} ({top1['avoided_central']:,.2f} tCO2e/yr)."

    return (
        f"For dataset '{meta['dataset_name']}' ({meta['year']}, {meta['campus_name']}), rebuilt baseline emissions equal "
        f"{base:,.2f} tCO2e/yr (spanning {min_b:,.2f} to {max_b:,.2f} tCO2e/yr across the five candidate grid emission factors). "
        f"Applying all quantified Class A emission-reduction measures sequentially without double-counting avoids "
        f"{av_c:,.2f} tCO2e/yr ({pct_c:.1f}% of baseline; low-to-high sensitivity range {av_lo:,.2f} to {av_hi:,.2f} tCO2e/yr), "
        f"leaving a residual emissions gap of {res_c:,.2f} tCO2e/yr. {top_phrase} "
        f"All five Class B monitoring measures contribute strictly 0.00 tCO2e/yr credit, while quantified Class C on-campus native tree planting "
        f"on {meta['available_land_ha']:.3f} ha provides {c_c:,.2f} tCO2/yr of genuine sequestration flux (range {c_lo:,.2f} to {c_hi:,.2f} tCO2/yr), "
        f"leaving {ext_c:,.2f} tCO2e/yr requiring external mitigation or removals to reach net neutrality. "
        f"Across 1,000 Monte Carlo draws spanning parameter and grid-factor uncertainty, total Class A reduction spans P10 = {p10_r:,.2f} to P90 = {p90_r:,.2f} tCO2e/yr "
        f"(median P50 = {p50_r:,.2f}) and the remaining net gap spans P10 = {p10_g:,.2f} to P90 = {p90_g:,.2f} tCO2e/yr (median P50 = {p50_g:,.2f}); "
        f"{len(res['unquantified'])} measures ({drop_names}) were excluded from totals as unquantified pending primary activity/factor data. "
        f"All figures represent technical modeling potential only, not official institutional commitments."
    )


def run_pipeline(input_path: Path, catalogue_path: Path, out_dir: Path, ef_override: float | None = None, allow_legacy: bool = False, target_year_override: int | None = None) -> dict:
    meta, lines, warnings = load_and_validate_input(input_path, allow_partial_legacy=allow_legacy)
    if target_year_override is not None:
        meta["target_year"] = target_year_override
    catalogue = load_catalogue(catalogue_path)
    out_dir.mkdir(parents=True, exist_ok=True)
    today_str = datetime.date.today().isoformat()
    ds = meta["dataset_name"]

    eff_ef = ef_override if ef_override is not None else meta.get("grid_ef_choice")
    primary = run_advisor_once(meta, lines, catalogue, ef_override=eff_ef, zero_abatement=False)
    mc = run_monte_carlo(meta, lines, catalogue, fixed_ef=eff_ef)

    # Full 5-Grid EF sensitivity table (never pick one silently!)
    ef_sweep = []
    has_mwh = any(ln["source"] == "electricity" and ln["mwh"] is not None for ln in lines)
    if has_mwh:
        for lbl, ef_val in GRID_EF_CANDIDATES:
            r_ef = run_advisor_once(meta, lines, catalogue, ef_override=ef_val, zero_abatement=False)
            ef_sweep.append({
                "ef_label": lbl,
                "ef_val": ef_val,
                "baseline_tco2e": r_ef["total_baseline"],
                "class_a_avoided_central": r_ef["total_avoided_a"][1],
                "post_a_residual": r_ef["post_a_residual"][1],
                "class_c_flux": r_ef["class_c_flux"][1],
                "ext_removal_needed": r_ef["external_removal_needed"][1],
            })
    else:
        ef_sweep.append({
            "ef_label": "input_fixed",
            "ef_val": eff_ef or 0.0,
            "baseline_tco2e": primary["total_baseline"],
            "class_a_avoided_central": primary["total_avoided_a"][1],
            "post_a_residual": primary["post_a_residual"][1],
            "class_c_flux": primary["class_c_flux"][1],
            "ext_removal_needed": primary["external_removal_needed"][1],
        })

    # Write CSV outputs
    sum_csv = out_dir / f"{ds}_Mitigation_Summary_{today_str}.csv"
    with open(sum_csv, "w", newline="", encoding="utf-8") as f:
        fields = ["source", "scope", "baseline_tco2e", "best_measure_id", "best_measure_name", "avoided_low", "avoided_central", "avoided_high", "residual_central"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for row in primary["line_summary"]:
            w.writerow({k: (round(row[k], 2) if isinstance(row[k], float) else row[k]) for k in fields})

    plan_csv = out_dir / f"{ds}_Ordered_Action_Plan_{today_str}.csv"
    with open(plan_csv, "w", newline="", encoding="utf-8") as f:
        fields = ["rank", "measure_id", "measure_name", "class", "affected_source_line", "package_tier", "lead_time_yr", "avoided_low", "avoided_central", "avoided_high", "status_flag", "source_citation", "how_action", "data_needed_to_firm"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for idx, r in enumerate(primary["ranked_a"], 1):
            w.writerow({k: (idx if k == "rank" else (round(r[k], 2) if isinstance(r[k], float) else r[k])) for k in fields})
        for b in primary["class_b"]:
            w.writerow({k: ("MRV_0" if k == "rank" else (0.0 if k.startswith("avoided") else b[k])) for k in fields})
        for c in primary["class_c"]:
            w.writerow({
                "rank": "CLASS_C_FLUX",
                "measure_id": c["measure_id"],
                "measure_name": c["measure_name"],
                "class": c["class"],
                "affected_source_line": c["affected_source_line"],
                "package_tier": c["package_tier"],
                "lead_time_yr": c["lead_time_yr"],
                "avoided_low": round(c["flux_low_tco2_yr"], 2),
                "avoided_central": round(c["flux_central_tco2_yr"], 2),
                "avoided_high": round(c["flux_high_tco2_yr"], 2),
                "status_flag": c["status_flag"],
                "source_citation": c["source_citation"],
                "how_action": c["how_action"],
                "data_needed_to_firm": c["data_needed_to_firm"],
            })
        for u in primary["unquantified"]:
            w.writerow({
                "rank": "DROPPED_UNQUANTIFIED",
                "measure_id": u["measure_id"],
                "measure_name": u["measure_name"],
                "class": u["class"],
                "affected_source_line": u["affected_source_line"],
                "package_tier": u["package_tier"],
                "lead_time_yr": u["lead_time_yr"],
                "avoided_low": "UNQUANTIFIED",
                "avoided_central": "UNQUANTIFIED",
                "avoided_high": "UNQUANTIFIED",
                "status_flag": u["status_flag"],
                "source_citation": u["source_citation"],
                "how_action": u["how_action"],
                "data_needed_to_firm": u["data_needed_to_firm"],
            })

    svg_path = out_dir / f"{ds}_Waterfall_{today_str}.svg"
    write_waterfall_svg(svg_path, meta, primary, today_str)

    # Write Markdown Report
    md_path = out_dir / f"{ds}_Mitigation_Report_{today_str}.md"
    expl = generate_plain_explanation(meta, primary, mc, ef_sweep)
    av_lo, av_c, av_hi = primary["total_avoided_a"]
    res_hi_cut, res_c, res_lo_cut = primary["post_a_residual"]
    c_lo, c_c, c_hi = primary["class_c_flux"]
    ext_opt, ext_c, ext_cons = primary["external_removal_needed"]

    lines_md = [
        f"# Mitigation Advisor Report — {ds}",
        f"**Stamp:** Dataset `{ds}` (`{meta['year']}`) | Target Year: `{meta.get('target_year') or 'Not specified'}` | Generated `{today_str}` | Status: **`{meta['data_status']}`**",
        "",
        "> [!IMPORTANT]",
        "> **Potential Pathways Only — NOT Institutional Commitments:** Rule-based sequential engineering analysis. All unverified/assumed parameters are explicitly tagged. `REAL_VERIFIED` engine mode remains locked.",
        "",
    ]
    if warnings:
        for w_msg in warnings:
            lines_md.append(f"> [!WARNING]\n> {w_msg}\n")

    lines_md.extend([
        "## 1. Plain-Language Executive Summary",
        expl,
        "",
        f"![Waterfall Chart](file:///{str(svg_path).replace(chr(92), '/')})",
        "",
        "## 2. Source-Line Mitigation Summary (`Class A` Sequential Only, `tCO2e/yr`)",
        f"*(Total Rebuilt Baseline = `{primary['total_baseline']:,.2f} tCO2e/yr`; Stated = `{meta['stated_total_tco2e']:,.2f} tCO2e/yr`; Diff = `{meta['total_diff_pct']:.3f}%`; `Ranking Basis: tCO2e avoided ONLY — zero sourced capex costs exist in catalogue`.)*",
        "",
        "| Source Line | Scope | Baseline (`tCO2e/yr`) | Best Measure | Avoided Low | Avoided Central | Avoided High | Residual (Central) |",
        "| :--- | :---: | ---: | :--- | ---: | ---: | ---: | ---: |",
    ])
    for row in primary["line_summary"]:
        lines_md.append(
            f"| `{row['source']}` | S{row['scope']} | {row['baseline_tco2e']:,.2f} | `{row['best_measure_id']}` | {row['avoided_low']:,.2f} | **{row['avoided_central']:,.2f}** | {row['avoided_high']:,.2f} | {row['residual_central']:,.2f} |"
        )
    lines_md.append(
        f"| **TOTAL (`Class A`)** | **1+2+3** | **{primary['total_baseline']:,.2f}** | *Sequential Waterfall* | **{av_lo:,.2f}** | **{av_c:,.2f}** | **{av_hi:,.2f}** | **{res_c:,.2f}** |"
    )

    lines_md.extend([
        "",
        "## 3. Implementation Packages by Lead Time (`Cumulative Sequential Rollout`)",
        "| Package | Lead Time | Measures Included | Package Cut (Low / Central / High `tCO2e/yr`) | Cumulative Cut (Central) | Residual After Package (`tCO2e/yr`) |",
        "| :--- | :---: | :--- | :---: | ---: | ---: |",
    ])
    for p in primary["packages"]:
        lines_md.append(
            f"| **{p['package']}** | {p['lead_time_window']} | `{p['measures']}` | {p['package_cut_low']:,.2f} / **{p['package_cut_central']:,.2f}** / {p['package_cut_high']:,.2f} | {p['cumulative_cut_central']:,.2f} | {p['residual_after_package_central']:,.2f} |"
        )

    lines_md.extend([
        "",
        "## 4. Segregated Classes: Monitoring (`Class B`), On-Campus Sequestration (`Class C`) & Neutrality Gap",
        f"- **Post-Class-A Residual Gap (`tCO2e/yr`):** Central **`{res_c:,.2f}`** *(optimistic high-cut `{res_hi_cut:,.2f}` to conservative low-cut `{res_lo_cut:,.2f}`)*.",
        f"- **Class B Monitoring Measures (`0` Direct Credit Enforced):** All `{len(primary['class_b'])}` Class B MRV measures (`{', '.join(b['measure_id'] for b in primary['class_b'])}`) return strictly **`0.00 tCO2e/yr`** abatement and **`0.00 tCO2/yr`** sequestration.",
        f"- **Class C Genuine On-Campus Planting (`{meta['available_land_ha']:.3f} ha`, annual flux ONLY — never mixed with standing stock):** `C-01` yields **`{c_c:,.2f} tCO2/yr`** *(range `{c_lo:,.2f}–{c_hi:,.2f} tCO2/yr` via Kaul et al., 2010)*.",
        f"- **Remaining External Removal Need (`tCO2e/yr` to reach net zero):** Central **`{ext_c:,.2f} tCO2e/yr`** *(range `{ext_opt:,.2f}–{ext_cons:,.2f} tCO2e/yr`)*.",
        "",
        "## 5. Multi-Grid-EF Sensitivity & 1,000-Trial Monte Carlo Uncertainty (`NOT SILENTLY PICKED`)",
        "",
        "| Grid EF Candidate (`UNVERIFIED`) | Baseline (`tCO2e/yr`) | Class A Avoided Central | Post-Class-A Residual | Class C Planting (`tCO2/yr`) | External Removal Needed |",
        "| :--- | ---: | ---: | ---: | ---: | ---: |",
    ])
    for e in ef_sweep:
        lines_md.append(
            f"| `{e['ef_label']}` (`{e['ef_val']:.4f}`) | {e['baseline_tco2e']:,.2f} | {e['class_a_avoided_central']:,.2f} | {e['post_a_residual']:,.2f} | {e['class_c_flux']:,.2f} | {e['ext_removal_needed']:,.2f} |"
        )
    lines_md.extend([
        "",
        f"- **Monte Carlo at Selected/Input EF (`N = {MC_TRIALS}`, seed `{MC_SEED}`):** Total Reduction `P10 / P50 / P90` = **`{mc['fixed_red_p10_p50_p90'][0]:,.2f}` / `{mc['fixed_red_p10_p50_p90'][1]:,.2f}` / `{mc['fixed_red_p10_p50_p90'][2]:,.2f} tCO2e/yr`**; Net External Gap `P10 / P50 / P90` = **`{mc['fixed_gap_p10_p50_p90'][0]:,.2f}` / `{mc['fixed_gap_p10_p50_p90'][1]:,.2f}` / `{mc['fixed_gap_p10_p50_p90'][2]:,.2f} tCO2e/yr`**.",
        f"- **Monte Carlo Across ALL Five Grid EFs (`N = {MC_TRIALS}` joint draws):** Total Reduction `P10 / P50 / P90` = **`{mc['joint_red_p10_p50_p90'][0]:,.2f}` / `{mc['joint_red_p10_p50_p90'][1]:,.2f}` / `{mc['joint_red_p10_p50_p90'][2]:,.2f} tCO2e/yr`**; Net External Gap `P10 / P50 / P90` = **`{mc['joint_gap_p10_p50_p90'][0]:,.2f}` / `{mc['joint_gap_p10_p50_p90'][1]:,.2f}` / `{mc['joint_gap_p10_p50_p90'][2]:,.2f} tCO2e/yr`**.",
        "",
        "## 6. Ordered Action Plan (`HOW`, Interactions, Sources & Data Needed)",
        "| Rank | ID & Measure | Class | Line Hit | Central Cut (`tCO2e/yr`) | Lead Time | HOW (Execution Step) | Assumptions / Source | Data Needed to Firm It Up |",
        "| :---: | :--- | :---: | :--- | ---: | :---: | :--- | :--- | :--- |",
    ])
    for idx, r in enumerate(primary["ranked_a"], 1):
        lines_md.append(
            f"| **{idx}** | `{r['measure_id']}` {r['measure_name']} | A | `{r['affected_source_line']}` | **{r['avoided_central']:,.2f}** | {r['lead_time_yr']} yr | {r['how_action']} | `{r['low']*100:.0f}-{r['central']*100:.0f}-{r['high']*100:.0f}%` ({r['source_citation']}) | {r['data_needed_to_firm']} |"
        )
    for b in primary["class_b"]:
        lines_md.append(
            f"| *MRV* | `{b['measure_id']}` {b['measure_name']} | **B** | `{b['affected_source_line']}` | **0.00** | {b['lead_time_yr']} yr | {b['how_action']} | {b['source_citation']} (ZERO credit) | {b['data_needed_to_firm']} |"
        )
    for c in primary["class_c"]:
        lines_md.append(
            f"| *Sink* | `{c['measure_id']}` {c['measure_name']} | **C** | `{c['affected_source_line']}` | **{c['flux_central_tco2_yr']:,.2f} tCO2/yr** | {c['lead_time_yr']} yr | {c['how_action']} | {c['source_citation']} | {c['data_needed_to_firm']} |"
        )

    lines_md.extend([
        "",
        "## 7. Unquantified Measures (Dropped From Totals — Missing Sourced Factors)",
        "| ID & Measure | Class | Target Line | Reason Dropped / Status | Exact Data Required to Quantify |",
        "| :--- | :---: | :--- | :--- | :--- |",
    ])
    for u in primary["unquantified"]:
        lines_md.append(
            f"| `{u['measure_id']}` {u['measure_name']} | {u['class']} | `{u['affected_source_line']}` | `{u['status_flag']}` — {u['interaction_notes']} | {u['data_needed_to_firm']} |"
        )

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines_md))

    return {
        "meta": meta,
        "primary": primary,
        "mc": mc,
        "ef_sweep": ef_sweep,
        "files": [sum_csv, plan_csv, svg_path, md_path],
    }


def run_verification_checks(catalogue_path: Path, case_a_json: Path, case_a_csv: Path, out_dir: Path) -> bool:
    """Run all mandatory invariant, validation, determinism, and zero-credit checks."""
    cat = load_catalogue(catalogue_path)
    meta_j, lines_j, w_j = load_and_validate_input(case_a_json)
    meta_c, lines_c, w_c = load_and_validate_input(case_a_csv)

    # Check 1: JSON vs CSV baseline parity & 0.5% rebuild match
    assert abs(meta_j["rebuilt_total_tco2e"] - 8271.00) < 1e-4, f"Expected 8271.00, got {meta_j['rebuilt_total_tco2e']}"
    assert abs(meta_c["rebuilt_total_tco2e"] - 8271.00) < 1e-4, f"CSV parity failed: {meta_c['rebuilt_total_tco2e']}"
    assert meta_j["total_diff_pct"] <= 0.5, f"Case A total diff > 0.5%: {meta_j['total_diff_pct']}"
    print("[PASS] Check 1a: Case A JSON & CSV rebuilt totals match 8,271.00 tCO2e (< 0.5% diff).")

    # Check 1b: Bad row rejection
    bad_ok = False
    try:
        normalize_unit_and_check_tco2e(
            {"source": "electricity", "scope": 2, "activity_amount": 1000, "unit": "kWh", "emission_factor": 0.727, "ef_unit": "tCO2e/MWh", "ef_source": "CEA", "tco2e": 727.0},
            1,
        )
    except ValueError as e:
        if "mismatch" in str(e).lower():
            bad_ok = True
    assert bad_ok, "Unit mismatch kWh*tCO2e/MWh should have been rejected!"

    missing_ok = False
    tmp_bad = out_dir / "_tmp_bad_test.json"
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(tmp_bad, "w", encoding="utf-8") as f:
        json.dump({"metadata": {"year": "2025", "campus_name": "Bad", "headcount": 100, "stated_total_tco2e": 100}, "emission_lines": []}, f)
    try:
        load_and_validate_input(tmp_bad)
    except ValueError as e:
        if "missing required emission source lines" in str(e).lower():
            missing_ok = True
    finally:
        tmp_bad.unlink(missing_ok=True)
    assert missing_ok, "Missing required source lines should have raised ValueError!"
    print("[PASS] Check 1b: Validation rejects unit mismatches (kWh vs MWh) and missing source lines cleanly.")

    # Check 2: Conservation bounds (avoided <= baseline and residual >= 0)
    r1 = run_advisor_once(meta_j, lines_j, cat, ef_override=EF_IMPLIED, zero_abatement=False)
    av_lo, av_c, av_hi = r1["total_avoided_a"]
    assert 0.0 <= av_lo <= av_c <= av_hi <= r1["total_baseline"] + 1e-9
    for ls in r1["line_summary"]:
        assert ls["residual_central"] >= -1e-9 and ls["residual_low_cut"] >= -1e-9 and ls["residual_high_cut"] >= -1e-9
    print(f"[PASS] Check 2: Sequential conservation holds (Avoided={av_c:.2f} <= Baseline={r1['total_baseline']:.2f}; all residuals >= 0).")

    # Check 3: Determinism
    r2 = run_advisor_once(meta_j, lines_j, cat, ef_override=EF_IMPLIED, zero_abatement=False)
    mc1 = run_monte_carlo(meta_j, lines_j, cat, fixed_ef=EF_IMPLIED)
    mc2 = run_monte_carlo(meta_j, lines_j, cat, fixed_ef=EF_IMPLIED)
    assert r1["total_avoided_a"] == r2["total_avoided_a"] and mc1 == mc2
    print("[PASS] Check 3: Identical central and Monte Carlo outputs across repeat runs.")

    # Check 4: Zero abatement -> 0 reduction
    rz = run_advisor_once(meta_j, lines_j, cat, ef_override=EF_IMPLIED, zero_abatement=True)
    assert rz["total_avoided_a"] == (0.0, 0.0, 0.0) and rz["class_c_flux"] == (0.0, 0.0, 0.0)
    print("[PASS] Check 4: Zero-abatement run yields strictly 0.00 tCO2e reduction.")

    # Check 5: Class B == 0 credit always
    assert all(b["avoided_central"] == 0.0 and b["avoided_low"] == 0.0 and b["avoided_high"] == 0.0 for b in r1["class_b"])
    print(f"[PASS] Check 5: All {len(r1['class_b'])} Class B measures carry strictly 0.00 tCO2e credit.")

    # Check 6: Unit conversion invariance (4,975,900 kWh @ 0.000727 == 4,975.9 MWh @ 0.727)
    l_kwh = normalize_unit_and_check_tco2e({"source": "electricity", "scope": 2, "activity_amount": 4975900.0, "unit": "kWh", "emission_factor": 0.000727, "ef_unit": "tCO2e/kWh", "ef_source": "CEA", "tco2e": 3617.4793}, 1)
    l_mwh = normalize_unit_and_check_tco2e({"source": "electricity", "scope": 2, "activity_amount": 4975.9, "unit": "MWh", "emission_factor": 0.727, "ef_unit": "tCO2e/MWh", "ef_source": "CEA", "tco2e": 3617.4793}, 1)
    assert abs(l_kwh["mwh"] - l_mwh["mwh"]) < 1e-6 and abs(l_kwh["ef_per_mwh"] - l_mwh["ef_per_mwh"]) < 1e-6
    print("[PASS] Check 6: kWh vs MWh normalization invariant verified.")

    # Check 7: Run full pipelines on Case A and SYNTHETIC_Test_Emissions.csv + confirm zero retired word in output files
    res_case_a = run_pipeline(case_a_json, catalogue_path, out_dir, ef_override=EF_IMPLIED, allow_legacy=False)
    res_syn = run_pipeline(SYNTHETIC_CSV, catalogue_path, out_dir, ef_override=0.727, allow_legacy=True)
    for fp in res_case_a["files"] + res_syn["files"]:
        if fp.suffix in (".md", ".csv", ".svg"):
            txt = fp.read_text(encoding="utf-8").lower()
            assert "unitemised" not in txt, f"Retired word 'unitemised' leaked into {fp.name}!"
    print(f"[PASS] Check 7: Full Case A (Base={res_case_a['primary']['total_baseline']:.2f}, Cut={res_case_a['primary']['total_avoided_a'][1]:.2f}) & SYNTHETIC (Base={res_syn['primary']['total_baseline']:.2f}, Cut={res_syn['primary']['total_avoided_a'][1]:.2f}) pipelines passed cleanly without retired labels.")

    # Check 8: Live HTTP Backend API round-trip (/api/health + /api/analyze Market/Location/Bad-Row)
    srv = start_gui_server(catalogue_path=catalogue_path, port=0)
    srv_port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{srv_port}/api/health", timeout=5) as resp:
            hdata = json.loads(resp.read().decode("utf-8"))
            assert hdata.get("ok") is True and hdata.get("catalogue_rows") == len(cat), f"Bad health payload: {hdata}"

        with open(case_a_json, "r", encoding="utf-8") as f:
            ca_raw = json.load(f)
        req_payload = {
            "metadata": {
                "dataset": ca_raw["metadata"]["dataset_name"],
                "year": ca_raw["metadata"]["year"],
                "statedTotal": ca_raw["metadata"]["stated_total_tco2e"],
                "headcount": ca_raw["metadata"]["headcount"],
                "gridEf": EF_IMPLIED,
                "gridEfKey": "0.9185",
                "basis": "market",
                "targetYear": 2045,
                "bidholiPct": 100,
                "growthPct": 0.0,
                "landHa": ca_raw["metadata"]["available_land_ha"],
            },
            "lines": [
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
                for ln in ca_raw["emission_lines"]
            ],
            "measureState": {},
            "withMC": True,
        }
        req = urllib.request.Request(
            f"http://127.0.0.1:{srv_port}/api/analyze",
            data=json.dumps(req_payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            adata = json.loads(resp.read().decode("utf-8"))
            assert adata["valid"] is True
            assert abs(adata["primary"]["totalBaseline"] - 8271.00) < 0.01
            assert abs(adata["primary"]["totAvoided"]["central"] - res_case_a["primary"]["total_avoided_a"][1]) < 0.01
            assert abs(adata["locRes"]["totAvoided"]["central"] - 3190.74) < 0.05, f"Unexpected loc cut: {adata['locRes']['totAvoided']['central']}"
            assert abs(adata["mc"]["jointRed"][1] - mc1["joint_red_p10_p50_p90"][1]) < 0.01, "API MC mismatch vs CLI!"

        # Confirm HTTP 400 validation failure on unit mismatch
        bad_payload = json.loads(json.dumps(req_payload))
        bad_payload["lines"][0]["tco2e"] = 99999.0
        bad_req = urllib.request.Request(
            f"http://127.0.0.1:{srv_port}/api/analyze",
            data=json.dumps(bad_payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        got_400 = False
        try:
            urllib.request.urlopen(bad_req, timeout=5)
        except urllib.error.HTTPError as he:
            if he.code == 400:
                err_body = json.loads(he.read().decode("utf-8"))
                got_400 = (err_body.get("valid") is False) and bool(err_body.get("rowErrors"))
        assert got_400, "API failed to reject mismatched tCO2e with HTTP 400!"
        print("[PASS] Check 8: Live HTTP backend (/api/health & /api/analyze) matches Python CLI & rejects invalid rows cleanly.")
    finally:
        srv.shutdown()
        srv.server_close()
    return True


GUI_GRID_EF_META = [
    ("0.710", "0.710 tCO2e/MWh — UNVERIFIED (v21 lower)", 0.710),
    ("0.727", "0.727 tCO2e/MWh — UNVERIFIED (CEA v20.0 avg)", 0.727),
    ("0.823", "0.823 tCO2e/MWh — UNVERIFIED (CEA v19 Audit)", 0.823),
    ("0.9185", "0.9185 tCO2e/MWh — UNVERIFIED (UPES implied 4570.3/4975.9)", EF_IMPLIED),
    ("0.919", "0.919 tCO2e/MWh — UNVERIFIED (UPES nominal v19)", 0.919),
]


def _resolve_gui_grid_ef(key_or_val) -> tuple[str, float]:
    s = str(key_or_val or "0.9185").strip()
    for k, _lbl, val in GUI_GRID_EF_META:
        if s == k:
            return k, val
    try:
        fv = float(s)
        for k, _lbl, val in GUI_GRID_EF_META:
            if abs(fv - val) < 1e-4:
                return k, val
        return s, fv
    except (TypeError, ValueError):
        return "0.9185", EF_IMPLIED


def _eval_gui_scenario(
    parsed_lines: list[dict],
    catalogue: list[dict],
    measure_state: dict,
    ef_val: float,
    basis: str,
    bidholi_pct: float,
    target_year: int,
    growth_pct: float,
    land_ha: float,
    custom_weights: dict | None = None,
) -> dict:
    """Single-evaluation sequential solver parameterized cleanly for both single-point and MC draws."""
    share_frac = bidholi_pct / 100.0
    years_delta = max(0, int(target_year) - 2025)
    pop_scale = (1.0 + growth_pct / 100.0) ** years_delta

    lines = []
    line_map = {}
    for ln in parsed_lines:
        base_t = ln["mwh"] * ef_val if (ln["source"] == "electricity" and ln["mwh"] is not None) else ln["tco2e"]
        eff_t = base_t * share_frac * pop_scale
        lines.append({**ln, "effectiveTco2e": eff_t})
        line_map[ln["source"]] = eff_t

    total_baseline = sum(x["effectiveTco2e"] for x in lines)
    rem_low = dict(line_map)
    rem_cen = dict(line_map)
    rem_hi = dict(line_map)

    quant_a = sorted(
        [m for m in catalogue if m["class"] == "A" and m["status_flag"] != "UNQUANTIFIED" and m["affected_source_line"] in line_map],
        key=lambda x: (x["affected_source_line"], x["seq_priority"], x["measure_id"]),
    )

    measure_results = []
    for m in quant_a:
        mid = m["measure_id"]
        st = measure_state.get(mid, {"enabled": True, "val": m["central"]})
        is_enabled = bool(st.get("enabled", True))
        try:
            slider_val = float(st.get("val", m["central"]))
        except (TypeError, ValueError):
            slider_val = m["central"]
        slider_val = max(0.0, min(m["high"], slider_val))

        is_loc_blocked = (basis == "location" and mid == "A-02")
        f_lo = f_cen = f_hi = 0.0
        if is_enabled and not is_loc_blocked:
            if custom_weights is not None and mid in custom_weights:
                f_cen = min(m["app_limit"], max(0.0, float(custom_weights[mid])))
                f_lo = f_hi = f_cen
            else:
                f_lo = min(m["low"], m["app_limit"])
                f_cen = min(slider_val, m["app_limit"])
                f_hi = min(m["high"], m["app_limit"])

        src = m["affected_source_line"]
        av_lo = rem_low[src] * f_lo
        rem_low[src] = max(0.0, rem_low[src] - av_lo)

        av_c = rem_cen[src] * f_cen
        rem_cen[src] = max(0.0, rem_cen[src] - av_c)

        av_hi = rem_hi[src] * f_hi
        rem_hi[src] = max(0.0, rem_hi[src] - av_hi)

        measure_results.append({
            "id": mid,
            "name": m["measure_name"],
            "cls": m["class"],
            "line": src,
            "seq": m["seq_priority"],
            "lead": m["lead_time_yr"],
            "tier": m["package_tier"],
            "low": m["low"],
            "central": m["central"],
            "high": m["high"],
            "limit": m["app_limit"],
            "source": m["source_citation"],
            "how": m["how_action"],
            "data": m["data_needed_to_firm"],
            "enabled": bool(is_enabled and not is_loc_blocked),
            "locationBlocked": is_loc_blocked,
            "sliderVal": slider_val,
            "baselineLine": line_map[src],
            "avoidedLow": av_lo,
            "avoidedCentral": av_c,
            "avoidedHigh": av_hi,
            "residualAfterCentral": rem_cen[src],
        })

    ranked_a = sorted(measure_results, key=lambda r: (-r["avoidedCentral"], r["lead"], r["id"]))

    line_summary = []
    for ln in lines:
        src = ln["source"]
        ms = [r for r in measure_results if r["line"] == src]
        active_ms = [r for r in ms if r["avoidedCentral"] > 0]
        if active_ms:
            best = max(active_ms, key=lambda x: x["avoidedCentral"])
            best_id = best["id"]
        elif ms:
            best = ms[0]
            best_id = "NONE (Loc-based)" if best["locationBlocked"] else best["id"]
        else:
            best_id = "NONE (unquantified)"
        line_summary.append({
            "source": src,
            "scope": ln["scope"],
            "baseline": ln["effectiveTco2e"],
            "bestId": best_id,
            "avoidedLow": sum(x["avoidedLow"] for x in ms),
            "avoidedCentral": sum(x["avoidedCentral"] for x in ms),
            "avoidedHigh": sum(x["avoidedHigh"] for x in ms),
            "residualCentral": rem_cen[src],
            "residualLowCut": rem_low[src],
            "residualHighCut": rem_hi[src],
        })

    tot_av_lo = sum(x["avoidedLow"] for x in measure_results)
    tot_av_c = sum(x["avoidedCentral"] for x in measure_results)
    tot_av_hi = sum(x["avoidedHigh"] for x in measure_results)
    post_a_c = sum(rem_cen.values())
    post_a_low_cut = sum(rem_low.values())
    post_a_hi_cut = sum(rem_hi.values())

    tiers = [("Quick_Win", "< 1 year"), ("Medium", "1-5 years"), ("Long_Term", "> 5 years")]
    pkg_rows = []
    cum_cut = 0.0
    for tier_key, tier_label in tiers:
        tms = [r for r in ranked_a if r["tier"] == tier_key and r["enabled"]]
        cut_lo = sum(x["avoidedLow"] for x in tms)
        cut_c = sum(x["avoidedCentral"] for x in tms)
        cut_hi = sum(x["avoidedHigh"] for x in tms)
        cum_cut += cut_c
        pkg_rows.append({
            "tier": tier_key,
            "window": tier_label,
            "measures": ", ".join(x["id"] for x in tms) or "None quantified/enabled",
            "cutLow": cut_lo,
            "cutCentral": cut_c,
            "cutHigh": cut_hi,
            "cumCutCentral": cum_cut,
            "residualAfter": max(0.0, total_baseline - cum_cut),
        })

    class_b = [
        {
            "id": b["measure_id"],
            "name": b["measure_name"],
            "cls": "B",
            "line": b["affected_source_line"],
            "lead": b["lead_time_yr"],
            "source": b["source_citation"],
            "how": b["how_action"],
            "data": b["data_needed_to_firm"],
            "avoidedLow": 0.0,
            "avoidedCentral": 0.0,
            "avoidedHigh": 0.0,
        }
        for b in catalogue if b["class"] == "B"
    ]

    class_c = []
    for c in catalogue:
        if c["class"] == "C" and c["status_flag"] != "UNQUANTIFIED":
            cid = c["measure_id"]
            st = measure_state.get(cid, {"enabled": True, "val": c["central"]})
            on = bool(st.get("enabled", True))
            try:
                sv = float(st.get("val", c["central"]))
            except (TypeError, ValueError):
                sv = c["central"]
            rate_cen = (float(custom_weights[cid]) if (custom_weights and cid in custom_weights) else sv) if on else 0.0
            rate_lo = c["low"] if on else 0.0
            rate_hi = c["high"] if on else 0.0
            class_c.append({
                "id": cid,
                "name": c["measure_name"],
                "cls": "C",
                "line": c["affected_source_line"],
                "lead": c["lead_time_yr"],
                "source": c["source_citation"],
                "how": c["how_action"],
                "data": c["data_needed_to_firm"],
                "enabled": on,
                "fluxLow": land_ha * rate_lo,
                "fluxCentral": land_ha * rate_cen,
                "fluxHigh": land_ha * rate_hi,
            })

    c_flux_lo = sum(x["fluxLow"] for x in class_c)
    c_flux_c = sum(x["fluxCentral"] for x in class_c)
    c_flux_hi = sum(x["fluxHigh"] for x in class_c)

    unquantified = [
        {
            "id": u["measure_id"],
            "name": u["measure_name"],
            "cls": u["class"],
            "line": u["affected_source_line"],
            "lead": u["lead_time_yr"],
            "source": u["source_citation"],
            "how": u["how_action"],
            "data": u["data_needed_to_firm"],
        }
        for u in catalogue if u["status_flag"] == "UNQUANTIFIED"
    ]

    return {
        "efVal": ef_val,
        "basis": basis,
        "totalBaseline": total_baseline,
        "lineSummary": line_summary,
        "rankedA": ranked_a,
        "packages": pkg_rows,
        "classB": class_b,
        "classC": class_c,
        "unquantified": unquantified,
        "totAvoided": {"low": tot_av_lo, "central": tot_av_c, "high": tot_av_hi},
        "postAResidual": {"opt": post_a_hi_cut, "central": post_a_c, "cons": post_a_low_cut},
        "classCFlux": {"low": c_flux_lo, "central": c_flux_c, "high": c_flux_hi},
        "extGap": {
            "opt": max(0.0, post_a_hi_cut - c_flux_hi),
            "central": max(0.0, post_a_c - c_flux_c),
            "cons": max(0.0, post_a_low_cut - c_flux_lo),
        },
    }


def _run_gui_monte_carlo(
    parsed_lines: list[dict],
    catalogue: list[dict],
    measure_state: dict,
    ef_val: float,
    basis: str,
    bidholi_pct: float,
    target_year: int,
    growth_pct: float,
    land_ha: float,
) -> dict:
    """1,000-draw deterministic-seed Monte Carlo in Python (matching CLI RNG draw order)."""
    rng = random.Random(MC_SEED)
    quant_a = sorted(
        [m for m in catalogue if m["class"] == "A" and m["status_flag"] != "UNQUANTIFIED"],
        key=lambda x: (x["affected_source_line"], x["seq_priority"], x["measure_id"]),
    )
    quant_c = [m for m in catalogue if m["class"] == "C" and m["status_flag"] != "UNQUANTIFIED"]
    has_mwh = any(ln["source"] == "electricity" and ln["mwh"] is not None for ln in parsed_lines)

    red_fixed, gap_fixed = [], []
    red_joint, gap_joint = [], []

    for _ in range(MC_TRIALS):
        w = {}
        for m in quant_a:
            st = measure_state.get(m["measure_id"], {"enabled": True, "val": m["central"]})
            if st.get("enabled", True):
                mode = max(m["low"], min(m["high"], float(st.get("val", m["central"]))))
                w[m["measure_id"]] = rng.triangular(m["low"], m["high"], mode)
            else:
                w[m["measure_id"]] = 0.0
        for c in quant_c:
            st = measure_state.get(c["measure_id"], {"enabled": True, "val": c["central"]})
            if st.get("enabled", True):
                mode = max(c["low"], min(c["high"], float(st.get("val", c["central"]))))
                w[c["measure_id"]] = rng.triangular(c["low"], c["high"], mode)
            else:
                w[c["measure_id"]] = 0.0

        rf = _eval_gui_scenario(
            parsed_lines, catalogue, measure_state, ef_val, basis, bidholi_pct, target_year, growth_pct, land_ha, custom_weights=w
        )
        red_fixed.append(rf["totAvoided"]["central"])
        gap_fixed.append(rf["extGap"]["central"])

        ef_draw = rng.choice(GRID_EF_CANDIDATES)[1] if has_mwh else ef_val
        rj = _eval_gui_scenario(
            parsed_lines, catalogue, measure_state, ef_draw, basis, bidholi_pct, target_year, growth_pct, land_ha, custom_weights=w
        )
        red_joint.append(rj["totAvoided"]["central"])
        gap_joint.append(rj["extGap"]["central"])

    red_fixed.sort(); gap_fixed.sort()
    red_joint.sort(); gap_joint.sort()
    return {
        "fixedRed": [quantile(red_fixed, 0.10), quantile(red_fixed, 0.50), quantile(red_fixed, 0.90)],
        "fixedGap": [quantile(gap_fixed, 0.10), quantile(gap_fixed, 0.50), quantile(gap_fixed, 0.90)],
        "jointRed": [quantile(red_joint, 0.10), quantile(red_joint, 0.50), quantile(red_joint, 0.90)],
        "jointGap": [quantile(gap_joint, 0.10), quantile(gap_joint, 0.50), quantile(gap_joint, 0.90)],
        "engine": "Python (random.Random seed=20261204, 1,000 draws)",
    }


def run_gui_analysis(payload: dict, catalogue: list[dict]) -> tuple[int, dict]:
    """Validate GUI request payload and execute sequential analysis + 5-EF sweep + MC in Python."""
    meta = payload.get("metadata") or {}
    raw_lines = payload.get("lines") or []
    measure_state = payload.get("measureState") or {}
    with_mc = bool(payload.get("withMC", True))

    def _safe_float(v, default: float) -> float:
        if v is None or str(v).strip() == "":
            return default
        try:
            return float(v)
        except (TypeError, ValueError):
            return default

    dataset = str(meta.get("dataset") or "Custom_Campus").strip()
    year = str(meta.get("year") or "FY2024-25").strip()
    stated_total = _safe_float(meta.get("statedTotal"), 0.0)
    headcount = _safe_float(meta.get("headcount"), 0.0)
    ef_key, ef_val = _resolve_gui_grid_ef(meta.get("gridEfKey") or meta.get("gridEf"))
    basis = "location" if str(meta.get("basis") or "market").lower() == "location" else "market"
    target_year = int(_safe_float(meta.get("targetYear"), 2045.0))
    bidholi_pct = _safe_float(meta.get("bidholiPct"), 100.0)
    growth_pct = _safe_float(meta.get("growthPct"), 0.0)
    land_ha = max(0.0, _safe_float(meta.get("landHa"), 0.62645))

    errors = []
    row_errors = {}
    parsed_lines = []
    seen = set()

    for idx, ln in enumerate(raw_lines):
        row_dict = {
            "source": ln.get("source", ""),
            "scope": ln.get("scope", ""),
            "activity_amount": ln.get("amount", ln.get("activity_amount", "")),
            "unit": ln.get("unit", ""),
            "emission_factor": ln.get("ef", ln.get("emission_factor", "")),
            "ef_unit": ln.get("ef_unit", ""),
            "ef_source": ln.get("ef_source") or "GUI user entry",
            "tco2e": ln.get("tco2e", ""),
        }
        src_clean = str(row_dict["source"]).strip().lower()
        if src_clean:
            seen.add(src_clean)
        try:
            norm = normalize_unit_and_check_tco2e(row_dict, idx + 1)
            parsed_lines.append(norm)
        except ValueError as e:
            msg = str(e)
            row_errors[str(idx)] = msg
            errors.append(msg)

    missing = sorted(REQUIRED_LINES - seen)
    if missing:
        errors.append(f"Missing required emission source lines: {', '.join(missing)}")

    rebuilt_sum = sum(x["tco2e"] for x in parsed_lines)
    diff_pct = (abs(rebuilt_sum - stated_total) / stated_total * 100.0) if stated_total > 0 else 100.0

    if errors:
        return 400, {
            "valid": False,
            "errors": errors,
            "rowErrors": row_errors,
            "rebuiltSum": rebuilt_sum,
            "diffPct": diff_pct,
        }

    settings_out = {
        "dataset": dataset,
        "year": year,
        "statedTotal": stated_total,
        "headcount": headcount,
        "gridEf": ef_val,
        "gridEfKey": ef_key,
        "basis": basis,
        "targetYear": target_year,
        "bidholiPct": bidholi_pct,
        "growthPct": growth_pct,
        "landHa": land_ha,
    }

    market_res = _eval_gui_scenario(
        parsed_lines, catalogue, measure_state, ef_val, "market", bidholi_pct, target_year, growth_pct, land_ha
    )
    loc_res = _eval_gui_scenario(
        parsed_lines, catalogue, measure_state, ef_val, "location", bidholi_pct, target_year, growth_pct, land_ha
    )
    primary = loc_res if basis == "location" else market_res

    ef_sweep = []
    for k, lbl, val in GUI_GRID_EF_META:
        ef_sweep.append({
            "key": k,
            "label": lbl,
            "val": val,
            "res": _eval_gui_scenario(
                parsed_lines, catalogue, measure_state, val, basis, bidholi_pct, target_year, growth_pct, land_ha
            ),
        })

    mc = None
    if with_mc:
        mc = _run_gui_monte_carlo(
            parsed_lines, catalogue, measure_state, ef_val, basis, bidholi_pct, target_year, growth_pct, land_ha
        )

    return 200, {
        "valid": True,
        "errors": [],
        "rowErrors": {},
        "rebuiltSum": rebuilt_sum,
        "diffPct": diff_pct,
        "settings": settings_out,
        "primary": primary,
        "marketRes": market_res,
        "locRes": loc_res,
        "efSweep": ef_sweep,
        "mc": mc,
        "engine": "mitigation_advisor.py",
    }


def _make_handler(catalogue_path: Path, html_path: Path):
    catalogue_cache = load_catalogue(catalogue_path)

    class AdvisorRequestHandler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            # Suppress noisy stdout access logs during interactive use unless error
            return

        def _send_json(self, status_code: int, obj: dict):
            raw = json.dumps(obj).encode("utf-8")
            self.send_response(status_code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            clean_path = self.path.split("?", 1)[0]
            if clean_path == "/api/health":
                self._send_json(200, {
                    "ok": True,
                    "engine": "mitigation_advisor.py",
                    "catalogue_rows": len(catalogue_cache),
                    "mode": "PYTHON_BACKEND",
                })
                return
            if clean_path in ("/", "/Mitigation_Advisor.html"):
                if not html_path.exists():
                    self._send_json(404, {"error": f"Missing GUI file: {html_path}"})
                    return
                raw = html_path.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(raw)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(raw)
                return
            self._send_json(404, {"error": f"Unknown endpoint: {clean_path}"})

        def do_POST(self):
            clean_path = self.path.split("?", 1)[0]
            if clean_path != "/api/analyze":
                self._send_json(404, {"error": f"Unknown POST endpoint: {clean_path}"})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                body = self.rfile.read(length).decode("utf-8")
                payload = json.loads(body) if body else {}
            except Exception as exc:
                self._send_json(400, {"valid": False, "errors": [f"Malformed JSON request: {exc}"], "rowErrors": {}})
                return

            try:
                status, result = run_gui_analysis(payload, catalogue_cache)
                self._send_json(status, result)
            except Exception as exc:
                self._send_json(500, {"valid": False, "errors": [f"Backend engine error: {exc}"], "rowErrors": {}})

    return AdvisorRequestHandler


def start_gui_server(catalogue_path: Path = DEFAULT_CATALOGUE, html_path: Path = DEFAULT_GUI_HTML, port: int = 0) -> ThreadingHTTPServer:
    handler_cls = _make_handler(catalogue_path, html_path)
    return ThreadingHTTPServer(("127.0.0.1", port), handler_cls)


def serve_gui(catalogue_path: Path = DEFAULT_CATALOGUE, html_path: Path = DEFAULT_GUI_HTML, port: int = 0, open_browser: bool = True) -> None:
    server = start_gui_server(catalogue_path=catalogue_path, html_path=html_path, port=port)
    actual_port = server.server_address[1]
    url = f"http://127.0.0.1:{actual_port}/Mitigation_Advisor.html"
    print(f"MITIGATION ADVISOR BACKEND RUNNING | URL: {url}")
    print("Keep this window open while using the GUI in your browser. Press Ctrl+C to stop the Python backend.")
    if open_browser:
        threading.Timer(0.25, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Mitigation Advisor Python backend...")
    finally:
        server.shutdown()
        server.server_close()


def main():
    parser = argparse.ArgumentParser(description="Rule-Based Sequential Campus Mitigation Advisor")
    parser.add_argument("--input", type=Path, default=None, help="Input CSV or JSON emissions file (implies headless CLI mode)")
    parser.add_argument("--catalogue", type=Path, default=DEFAULT_CATALOGUE, help="Mitigation catalogue CSV")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="Output folder")
    parser.add_argument("--grid-ef", type=float, default=None, help="Optional Grid EF override (tCO2e/MWh)")
    parser.add_argument("--target-year", type=int, default=None, help="Optional target year override (e.g., 2040 or 2045)")
    parser.add_argument("--synthetic-fixture", action="store_true", help="Read-only adapter for SYNTHETIC_Test_Emissions.csv")
    parser.add_argument("--run-checks", action="store_true", help="Run full verification suite + generate Case A and SYNTHETIC reports")
    parser.add_argument("--gui", action="store_true", help="Start local Python HTTP backend and open browser GUI (default when launched with no arguments)")
    parser.add_argument("--cli", action="store_true", help="Run non-interactive CLI pipeline directly without launching browser GUI")
    parser.add_argument("--port", type=int, default=0, help="Port for --gui local HTTP server (0 picks an open port automatically)")
    parser.add_argument("--no-browser", action="store_true", help="Start --gui server without auto-opening a browser tab")
    args = parser.parse_args()

    if args.run_checks:
        ok = run_verification_checks(args.catalogue, ADVISOR_DIR / "upes_case_a_2024_25.json", ADVISOR_DIR / "upes_case_a_2024_25.csv", args.out_dir)
        sys.exit(0 if ok else 1)

    explicit_cli = args.cli or (args.input is not None) or (args.grid_ef is not None) or (args.target_year is not None) or args.synthetic_fixture
    if args.gui or (not explicit_cli):
        serve_gui(catalogue_path=args.catalogue, html_path=DEFAULT_GUI_HTML, port=args.port, open_browser=(not args.no_browser))
        return

    input_path = args.input if args.input is not None else (ADVISOR_DIR / "upes_case_a_2024_25.json")
    res = run_pipeline(input_path, args.catalogue, args.out_dir, ef_override=args.grid_ef, allow_legacy=args.synthetic_fixture, target_year_override=args.target_year)
    p = res["primary"]
    print(f"ADVISOR COMPLETE | Dataset={res['meta']['dataset_name']} | TargetYear={res['meta'].get('target_year') or 'Not set'} | Baseline={p['total_baseline']:.2f} | ClassA_Cut={p['total_avoided_a'][1]:.2f} | ClassC_Flux={p['class_c_flux'][1]:.2f} | ExtGap={p['external_removal_needed'][1]:.2f}")
    print(f"Outputs saved in: {args.out_dir}")


if __name__ == "__main__":
    main()
