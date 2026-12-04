# T5: Predictive Carbon-Balance Model Engine Design (FY2024–25 to FY2059–60)
**Status:** **ENGINE BUILT & VERIFIED ON `SYNTHETIC` FIXTURE ONLY (`SYNTHETIC_TEST_OUTPUT_DO_NOT_CITE`).**  
**Strict Rule:** Scenario outputs generated under `-DataMode SYNTHETIC` verify equation wiring, dynamic grid decay, coupled electrification accounting, and waterfall conservation only — **zero scenario values or neutrality years are campus findings until real RISE/Estate/Census inputs are loaded.**

---

## 1. Engine Structure & Governance Rules ([engine/](file:///d:/project2/deliverables/engine/))

- **Scenario Controls Table:** [Params_Scenarios.csv](file:///d:/project2/deliverables/engine/Params_Scenarios.csv) defines 6 scenario templates (`SCEN-BAU`, `SCEN-E1`, `SCEN-E2`, `SCEN-S1`, `SCEN-COMB-ON`, `SCEN-COMB-EXT`) controlled by ramp end year, intervention fractions, biological planting toggle (`Use_Planting_C01`), and external removal toggles (`External_Offset_Start_Year`, `External_Offset_Share_Max`).
- **Inputs Table:** [Import_Emissions_Baseline_TEMPLATE.csv](file:///d:/project2/deliverables/engine/Import_Emissions_Baseline_TEMPLATE.csv) (tested via [SYNTHETIC_Test_Emissions.csv](file:///d:/project2/deliverables/engine/SYNTHETIC_Test_Emissions.csv)).

### Core Equations Implemented in `Module 2` of [Run_Carbon_Balance_Engine.ps1](file:///d:/project2/deliverables/engine/Run_Carbon_Balance_Engine.ps1)

1. **Dynamic Declining Grid Factor (`T3 Revision #1`):**
   $$EF_{\text{grid}}(t) = EF_{\text{grid},0} \times (1 - d_{\text{grid}})^{t - 2025}, \qquad EF_{\text{grid},0} = 0.727\text{ tCO}_2\text{/MWh}$$
2. **Sequential Residual Electricity Waterfall + Coupled Electrification (`T3 Revision #2`):**
   - Step 1 (Efficiency `A-03`): $L_1(t) = L_0 \cdot (1 - f_{\text{eff}}(t))$
   - Step 2a (Behind-the-meter Solar PV `A-01`, capped at $L_1$): $L_2(t) = \max\big(0,\, L_1(t) - G_{\text{PV}}(t)\big)$
   - Step 3 (Added electric demand from fuel switching `A-05` LPG, `A-06` DG, `A-07` EV): $L_{\text{resid}}(t) = L_2(t) + \Delta L_{\text{coupled}}(t)$
   - Step 2b (Green PPA `A-02` applied **strictly to residual metered import**):
     $$E_{\text{grid}}(t) = L_{\text{resid}}(t) \cdot \big(1 - f_{\text{PPA}}(t)\big) \cdot EF_{\text{grid}}(t)$$
3. **Dual Neutrality Accounting (`Brief §3`):**
   - **On-Campus Neutrality (`R = 0` strictly enforced):** $\text{Net}_{\text{on}}(t) = E(t) - S(t)$
   - **Net Including External Verified Removals (`R > 0`):** $\text{Net}_{\text{ext}}(t) = E(t) - S(t) - R(t)$
   - Both metrics plus $\text{Offset \%}(t) = 100 \times S(t) / E(t)$ and first neutrality year (`<= 0`, else `"NOT_REACHED_BY_2060"`) are exported across all 36 annual steps (`2025–2060`).
4. **Stochastic Monte Carlo Wrapper (`P-18`):** Perturbs key uncertainty drivers (`Grid_EF_Annual_Decay_Rate`, `Plantation_Net_Flux_Fallback`, and `S_exist`) across `1,000` (test) / `10,000` (final real run) trials to output `P10 / P50 / P90` uncertainty envelopes.

---

## 2. Structural Verification Executed on `SYNTHETIC` Data Only
Running `Run_Carbon_Balance_Engine.ps1 -DataMode SYNTHETIC` verified:
- All 6 scenario definitions (`SCEN-BAU` through `SCEN-COMB-EXT`) ran cleanly from `2025` to `2060` (`216` trajectory rows exported to `SYNTHETIC_Out_T5_Trajectory_2025_2060.csv`).
- Sequential electricity conservation held (`PV <= L1`, PPA scaled only on residual import, coupled LPG/DG/EV kWh added back prior to residual grid factor).
- `R(t) = 0` held strictly across all 5 non-offset scenarios (`BAU`, `E1`, `E2`, `S1`, `COMB-ON`), and `1,000`-trial Monte Carlo wrapper completed without errors (`P10 < P50 < P90` ordering confirmed).
- **Pending real-data unlocks (`Phase 7 & Final Run`):** Replace `SYNTHETIC` fixtures with verified Bidholi utility logs (`DG-01/02/08`), Estate CAD area (`DG-03`), locked IPCC AR5/AR6 basis (`P-11`), Time-1/Time-2 census (`DG-05`), and Dryad GWDD + missing PDFs (`DG-09`).

---

## 3. Hand-Calculated Verification Case (b): Emissions Waterfall (`SCEN-E2`, Year `2030`)
**Acceptance Rule:** Engine trajectory row MUST match hand calculation to printed decimal precision.

- **Inputs (`SYNTHETIC` test parameters):** $t_0 = 2025$, $t = 2030$, $\text{RampEnd} = 2040 \implies \text{prog} = (2030 - 2025)/(2040 - 2025) = 5/15 = 1/3$. Grid $L_0 = 3,752.7\text{ MWh}$, $EF_0 = 0.727\text{ tCO}_2\text{/MWh}$, $d = 0.032/\text{yr}$. Scenario max levers (`SCEN-E2`): $f_{\text{eff,max}} = 0.25$, $f_{\text{PV,max}} = 0.25$, $f_{\text{PPA,max}} = 0.90$, $f_{\text{Ref}} = 0.75$, $f_{\text{LPG}} = 0.70$, $f_{\text{DG}} = 0.75$, $f_{\text{Veh}} = 0.90$, $f_{\text{Uni}} = 0.50$.

| Step | Formula | Hand-Calculated Result | Engine Output (`SYNTHETIC_Out_T5_Trajectory_2025_2060.csv`) | Verification Status |
| :---: | :--- | :---: | :---: | :---: |
| **1** | $EF_{\text{grid}}(2030) = 0.727 \times (1 - 0.032)^5$ | **`0.617890 tCO}_2\text{/MWh}`** | **`0.6179`** | **EXACT MATCH** |
| **2** | $L_1 = 3752.7 \times (1 - 0.25/3)$; $G_{\text{PV}} = 3752.7 \times (0.25/3)$; $L_2 = L_1 - G_{\text{PV}}$ | `3439.975 - 312.725 = 3127.250 MWh` | *(intermediate)* | — |
| **3** | $\Delta L_{\text{coupled}} = (319.15 \cdot \frac{0.70}{3} \cdot 1.45) + (241.15 \cdot \frac{0.75}{3} \cdot 1.10) + (13.00 \cdot \frac{0.90}{3} \cdot 1.25)$ | `107.979 + 66.316 + 4.875 = 179.1703 MWh` | *(intermediate)* | — |
| **4** | $L_{\text{resid}} = 3127.25 + 179.1703 = 3306.4203\text{ MWh}$; $L_{\text{fossil}} = 3306.4203 \times (1 - 0.30)$ | **`2,314.4942 MWh`** | **`2314.49`** | **EXACT MATCH** |
| **5** | $E_{\text{grid}} = 2314.4942 \times 0.617890$ | `1,430.1029 tCO2e/yr` | *(summed below)* | — |
| **6** | Non-grid sources: `Ref(586.4475) + LPG(244.6817) + DG(180.8625) + Veh(9.1000) + Air(59.8000) + Uni(1027.5417)` | `2,108.4334 tCO2e/yr` | *(summed below)* | — |
| **7** | **Total $E(2030) = 1430.1029 + 2108.4334$** | **`3,538.5363 tCO}_2\text{e/yr}`** | **`3538.54`** | **EXACT MATCH** |
