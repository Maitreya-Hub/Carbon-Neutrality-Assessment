param(
    [Parameter(Mandatory=$true)]
    [ValidateSet('SYNTHETIC','REAL_VERIFIED')]
    [string]$DataMode,
    [string]$EngineDir = $PSScriptRoot,
    [string]$WdDbPath = (Join-Path (Split-Path $PSScriptRoot -Parent) 'Phase5_Wood_Density_Database.csv'),
    [string]$CensusPath = '',
    [string]$EmissionsPath = ''
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if ([string]::IsNullOrWhiteSpace($CensusPath)) {
    $CensusPath = if ($DataMode -eq 'SYNTHETIC') { Join-Path $EngineDir 'SYNTHETIC_Test_Census.csv' } else { Join-Path $EngineDir 'Import_Tree_Census_TEMPLATE.csv' }
}
if ([string]::IsNullOrWhiteSpace($EmissionsPath)) {
    $EmissionsPath = if ($DataMode -eq 'SYNTHETIC') { Join-Path $EngineDir 'SYNTHETIC_Test_Emissions.csv' } else { Join-Path $EngineDir 'Import_Emissions_Baseline_TEMPLATE.csv' }
}

$paramsRaw = Import-Csv (Join-Path $EngineDir 'Params_Allometry_and_Model.csv')
$P = @{}
foreach ($row in $paramsRaw) { $P[$row.Parameter_Name] = $row }

$wdRows = Import-Csv $WdDbPath
$WD = @{}
foreach ($row in $wdRows) { $WD[$row.Species_Code] = $row }

$census = Import-Csv $CensusPath
$emissions = Import-Csv $EmissionsPath
$scenarios = Import-Csv (Join-Path $EngineDir 'Params_Scenarios.csv')

if ($census.Count -eq 0 -or $emissions.Count -eq 0) {
    throw "Empty Census or Emissions input file. Populate real tables or run with -DataMode SYNTHETIC."
}

# Enforce strict SYNTHETIC vs REAL_VERIFIED contamination guard
$hasSyntheticCensus = ($census | Where-Object { $_.Data_Origin_Flag -match 'SYNTHETIC' -or $_.Tag_ID -match '^SYN-' }).Count
$hasSyntheticEmis   = ($emissions | Where-Object { $_.Data_Origin_Flag -match 'SYNTHETIC' }).Count
if ($DataMode -eq 'REAL_VERIFIED' -and ($hasSyntheticCensus -gt 0 -or $hasSyntheticEmis -gt 0)) {
    throw "ABORT: REAL_VERIFIED mode detected SYNTHETIC rows in inputs! Remove synthetic rows first."
}

$outPrefix = if ($DataMode -eq 'SYNTHETIC') { 'SYNTHETIC_Out_' } else { 'VERIFIED_Out_' }
$modeStamp = if ($DataMode -eq 'SYNTHETIC') { 'SYNTHETIC_TEST_OUTPUT_DO_NOT_CITE' } else { 'VERIFIED_REAL_DATA' }

$cToCo2  = [double]$P['C_to_CO2_Ratio'].Value_Central
$cCoeff  = [double]$P['Chave2014_Eq4_Coeff'].Value_Central
$cExp    = [double]$P['Chave2014_Eq4_Exp'].Value_Central
$siteE   = [double]$P['Bidholi_Bioclimatic_E'].Value_Central
$rsCent  = [double]$P['Root_to_Shoot_Ratio'].Value_Central
$cfCent  = [double]$P['Carbon_Fraction_CF'].Value_Central
$wdT4    = [double]$P['Fallback_WD_TropicalAsia_g_cm3'].Value_Central

function Get-DicotAGB_kg {
    param([double]$D, [double]$H, [double]$Rho, [string]$Stratum)
    if ($Stratum -eq 'Sapling') {
        # Nogueira Junior et al. (2014) Eq. 5
        $lnAgb = -1.305 + 1.055 * [math]::Log($D * $D) + 0.340 * [math]::Log([math]::Max($H, 0.5)) + 1.077 * [math]::Log($Rho)
        return [math]::Exp($lnAgb), 'EQ-03_NogueiraJr2014_Eq5'
    }
    if ($H -gt 0) {
        $agb = $cCoeff * [math]::Pow(($Rho * $D * $D * $H), $cExp)
        return $agb, 'EQ-01_Chave2014_Eq4'
    } else {
        $lnD = [math]::Log($D)
        $lnAgb = -1.803 - 0.976 * $siteE + 0.976 * [math]::Log($Rho) + 2.673 * $lnD - 0.0299 * $lnD * $lnD
        return [math]::Exp($lnAgb), 'EQ-02_Chave2014_Eq7_NoH'
    }
}

# ==========================================================
# MODULE 1: PHASE 6 VEGETATION CALCULATION ENGINE
# ==========================================================
$treeResults = New-Object System.Collections.Generic.List[PSObject]
$sumTreeMainCO2 = 0.0
$sumSaplingCO2  = 0.0
$sumDeadCO2     = 0.0
$sumLiveSeqYr   = 0.0
$heldPalm       = 0
$heldBamboo     = 0
$heldArea       = 0
$multiStemTracker = @{}

foreach ($r in $census) {
    $d1 = [double]$r.DBH_t1_cm
    $h1 = [double]$r.Height_t1_m
    $d2 = [double]$r.DBH_t2_cm
    $h2 = [double]$r.Height_t2_m
    $days = [double]$r.Measurement_Days
    $vt = $r.Veg_Type
    $st = $r.Size_Stratum

    $rho = $wdT4
    $wdTier = 'Tier4_TropicalAsia_0.570'
    if ($WD.ContainsKey($r.Species_Code)) {
        $wEntry = $WD[$r.Species_Code]
        if ([double]$wEntry.GWDD_Interim_g_cm3 -gt 0) {
            $rho = [double]$wEntry.GWDD_Interim_g_cm3
            $wdTier = $wEntry.Verification_Status
        }
    }

    if ($vt -eq 'Palm') {
        $heldPalm++
        $treeResults.Add([PSCustomObject]@{
            Output_Flag=$modeStamp; Tag_ID=$r.Tag_ID; Stem_Number=$r.Stem_Number; Zone_ID=$r.Zone_ID; Size_Stratum=$st; Veg_Type=$vt; Species_Code=$r.Species_Code;
            WD_g_cm3='N/A'; WD_Status='N/A_Palm'; Equation_Used='HELD_Goodman2013_PDF_Needed';
            AGB_t1_kg='UNVERIFIED_PDF_REQUIRED'; BGB_t1_kg='UNVERIFIED_PDF_REQUIRED'; C_stock_tC='UNVERIFIED'; CO2_stock_tCO2='UNVERIFIED';
            Dead_Necromass_tCO2=0; Annual_Seq_tCO2_yr='UNVERIFIED'; Flag='NEVER_USE_DICOT_EQ'
        })
        continue
    }
    if ($vt -eq 'Bamboo') {
        $heldBamboo++
        $treeResults.Add([PSCustomObject]@{
            Output_Flag=$modeStamp; Tag_ID=$r.Tag_ID; Stem_Number=$r.Stem_Number; Zone_ID=$r.Zone_ID; Size_Stratum=$st; Veg_Type=$vt; Species_Code=$r.Species_Code;
            WD_g_cm3='N/A'; WD_Status='N/A_Bamboo'; Equation_Used='HELD_Kaushal2022_PDF_Needed';
            AGB_t1_kg='UNVERIFIED_PDF_REQUIRED'; BGB_t1_kg='UNVERIFIED_PDF_REQUIRED'; C_stock_tC='UNVERIFIED'; CO2_stock_tCO2='UNVERIFIED';
            Dead_Necromass_tCO2=0; Annual_Seq_tCO2_yr='UNVERIFIED'; Flag='NEVER_USE_DICOT_EQ'
        })
        continue
    }
    if ($vt -eq 'Climber_Area') {
        $heldArea++
        $treeResults.Add([PSCustomObject]@{
            Output_Flag=$modeStamp; Tag_ID=$r.Tag_ID; Stem_Number=$r.Stem_Number; Zone_ID=$r.Zone_ID; Size_Stratum=$st; Veg_Type=$vt; Species_Code=$r.Species_Code;
            WD_g_cm3='N/A'; WD_Status='N/A_Area'; Equation_Used='HELD_Area_Density_DATA_REQUIRED';
            AGB_t1_kg='DATA_REQUIRED'; BGB_t1_kg='DATA_REQUIRED'; C_stock_tC='DATA_REQUIRED'; CO2_stock_tCO2='DATA_REQUIRED';
            Dead_Necromass_tCO2=0; Annual_Seq_tCO2_yr='DATA_REQUIRED'; Flag='AREA_PROTOCOL_ONLY'
        })
        continue
    }

    # Woody dicot / conifer / forked / sapling / dead
    $agb1, $eqId = Get-DicotAGB_kg -D $d1 -H $h1 -Rho $rho -Stratum $st
    $bgb1 = $agb1 * $rsCent
    $c1 = (($agb1 + $bgb1) / 1000.0) * $cfCent
    $co2_1 = $c1 * $cToCo2

    if ($vt -eq 'Dead_Standing' -or $st -eq 'Dead_Standing') {
        $sumDeadCO2 += $co2_1
        $treeResults.Add([PSCustomObject]@{
            Output_Flag=$modeStamp; Tag_ID=$r.Tag_ID; Stem_Number=$r.Stem_Number; Zone_ID=$r.Zone_ID; Size_Stratum=$st; Veg_Type=$vt; Species_Code=$r.Species_Code;
            WD_g_cm3=$rho; WD_Status=$wdTier; Equation_Used=$eqId;
            AGB_t1_kg=[math]::Round($agb1,2); BGB_t1_kg=[math]::Round($bgb1,2); C_stock_tC=0; CO2_stock_tCO2=0;
            Dead_Necromass_tCO2=[math]::Round($co2_1,4); Annual_Seq_tCO2_yr=0; Flag='EXCLUDED_FROM_LIVE_SEQUESTRATION'
        })
        continue
    }

    if ($vt -eq 'Forked_Below_1_30') {
        if (-not $multiStemTracker.ContainsKey($r.Tag_ID)) { $multiStemTracker[$r.Tag_ID] = 0.0 }
        $multiStemTracker[$r.Tag_ID] += ($d1 * $d1)
    }

    $seqYr = 0.0
    $seqStatus = 'TIME2_PENDING_FALLBACK'
    if ($d2 -gt 0 -and $days -gt 0) {
        $agb2, $eq2 = Get-DicotAGB_kg -D $d2 -H $h2 -Rho $rho -Stratum $st
        $bgb2 = $agb2 * $rsCent
        $c2 = (($agb2 + $bgb2) / 1000.0) * $cfCent
        $co2_2 = $c2 * $cToCo2
        $seqYr = ($co2_2 - $co2_1) / ($days / 365.25)
        $sumLiveSeqYr += $seqYr
        $seqStatus = [math]::Round($seqYr, 4)
    }

    if ($st -eq 'Sapling') { $sumSaplingCO2 += $co2_1 } else { $sumTreeMainCO2 += $co2_1 }

    $flagNote = 'OK'
    if ($st -eq 'Sapling' -and $d1 -lt 2.0) { $flagNote = 'CAUTION_DBH_LT_2CM_OUTSIDE_NOGUEIRA_CAL' }

    $treeResults.Add([PSCustomObject]@{
        Output_Flag=$modeStamp; Tag_ID=$r.Tag_ID; Stem_Number=$r.Stem_Number; Zone_ID=$r.Zone_ID; Size_Stratum=$st; Veg_Type=$vt; Species_Code=$r.Species_Code;
        WD_g_cm3=$rho; WD_Status=$wdTier; Equation_Used=$eqId;
        AGB_t1_kg=[math]::Round($agb1,2); BGB_t1_kg=[math]::Round($bgb1,2); C_stock_tC=[math]::Round($c1,4); CO2_stock_tCO2=[math]::Round($co2_1,4);
        Dead_Necromass_tCO2=0; Annual_Seq_tCO2_yr=$seqStatus; Flag=$flagNote
    })
}

$totalLiveCO2 = $sumTreeMainCO2 + $sumSaplingCO2
$stratumSummary = @(
    [PSCustomObject]@{Output_Flag=$modeStamp; Stratum='Live_Tree_Main_DBH_ge_5cm'; CO2_Stock_tCO2=[math]::Round($sumTreeMainCO2,4); Annual_Seq_tCO2_yr='Included_in_Live_Total'; Notes='Chave 2014 Eq.4 / Eq.7'},
    [PSCustomObject]@{Output_Flag=$modeStamp; Stratum='Live_Sapling_1_to_4.9cm'; CO2_Stock_tCO2=[math]::Round($sumSaplingCO2,4); Annual_Seq_tCO2_yr='Included_in_Live_Total'; Notes='Nogueira Jr 2014 Eq.5 separate stratum'},
    [PSCustomObject]@{Output_Flag=$modeStamp; Stratum='TOTAL_LIVE_WOODY_CHECK'; CO2_Stock_tCO2=[math]::Round($totalLiveCO2,4); Annual_Seq_tCO2_yr=[math]::Round($sumLiveSeqYr,4); Notes='Exact sum of Live_Tree_Main + Live_Sapling'},
    [PSCustomObject]@{Output_Flag=$modeStamp; Stratum='Dead_Standing_Necromass'; CO2_Stock_tCO2=[math]::Round($sumDeadCO2,4); Annual_Seq_tCO2_yr=0; Notes='Separate pool; never in live S(t)'},
    [PSCustomObject]@{Output_Flag=$modeStamp; Stratum='Held_NonDicots_Pending_PDF_Area'; CO2_Stock_tCO2='HELD'; Annual_Seq_tCO2_yr='HELD'; Notes="Palms=$heldPalm; Bamboo=$heldBamboo; ClimberAreas=$heldArea"}
)

$treeResults | Export-Csv (Join-Path $EngineDir ($outPrefix + 'Phase6_Tree_Results.csv')) -NoTypeInformation
$stratumSummary | Export-Csv (Join-Path $EngineDir ($outPrefix + 'Phase6_Stratum_Summary.csv')) -NoTypeInformation

# ==========================================================
# MODULE 2: T5 PREDICTIVE MODEL ENGINE (2025-2060)
# ==========================================================
$Emap = @{}
foreach ($e in $emissions) { $Emap[$e.Source_ID] = $e }

$gridMWh0  = [double]$Emap['SRC-GRID'].Annual_Activity_Base
$ef0       = [double]$P['Grid_EF_Yr0_Location'].Value_Central
$efDecay   = [double]$P['Grid_EF_Annual_Decay_Rate'].Value_Central
$refBase   = [double]$Emap['SRC-REFRIG'].Baseline_tCO2e_yr
$lpgBase   = [double]$Emap['SRC-LPG'].Baseline_tCO2e_yr
$lpgCoupl  = [double]$Emap['SRC-LPG'].Electrification_Coupled_Load_MWh_per_Unit
$dgBase    = [double]$Emap['SRC-DG'].Baseline_tCO2e_yr
$dgCoupl   = [double]$Emap['SRC-DG'].Electrification_Coupled_Load_MWh_per_Unit
$vehBase   = [double]$Emap['SRC-VEH'].Baseline_tCO2e_yr
$vehCoupl  = [double]$Emap['SRC-VEH'].Electrification_Coupled_Load_MWh_per_Unit
$airBase   = [double]$Emap['SRC-AIR'].Baseline_tCO2e_yr
$unitBase  = [double]$Emap['SRC-UNITEM'].Baseline_tCO2e_yr

$areaHa    = [double]$P['Bidholi_Campus_Total_Area_ha'].Value_Central
$unbuiltSh = [double]$P['Bidholi_Unbuilt_Share'].Value_Central
$plantFrac = [double]$P['Plantable_Fraction_of_Unbuilt'].Value_Central
$plantRate = [double]$P['Plantation_Net_Flux_Fallback'].Value_Central
$plantAreaHa = $areaHa * $unbuiltSh * $plantFrac
$sExistBase = if ($sumLiveSeqYr -gt 0) { $sumLiveSeqYr } else { 25.0 }

$startYr = [int]$P['Start_Year'].Value_Central
$endYr   = [int]$P['End_Year'].Value_Central

function Run-ScenarioYearSeries {
    param($sc, [double]$efDecayRun, [double]$plantRateRun, [double]$sExistRun)
    $rows = New-Object System.Collections.Generic.List[PSObject]
    $rampEnd = [int]$sc.Ramp_End_Year
    $rampSpan = [math]::Max(1, $rampEnd - $startYr)
    $extStart = [int]$sc.External_Offset_Start_Year

    for ($yr = $startYr; $yr -le $endYr; $yr++) {
        $prog = [math]::Min(1.0, [math]::Max(0.0, ($yr - $startYr) / $rampSpan))
        $efGrid_t = $ef0 * [math]::Pow((1.0 - $efDecayRun), ($yr - $startYr))

        # Sequential Electricity Waterfall (A-03 -> A-01 -> Coupled Electrification -> A-02 Residual PPA)
        $fEff = ([double]$sc.Grid_Eff_Max_A03) * $prog
        $l1 = $gridMWh0 * (1.0 - $fEff)
        $pvMWh = [math]::Min($l1, $gridMWh0 * ([double]$sc.Solar_PV_Share_of_BaseKWh_A01) * $prog)
        $l2 = [math]::Max(0.0, $l1 - $pvMWh)

        # Fuel-switching & coupled electric loads
        $fRef = ([double]$sc.Refrig_Abatement_Max_A04) * $prog
        $fLpg = ([double]$sc.LPG_Thermal_Electrif_Max_A05) * $prog
        $fDg  = ([double]$sc.DG_Displacement_Max_A06) * $prog
        $fVeh = ([double]$sc.Vehicle_EV_Max_A07) * $prog
        $fUni = ([double]$sc.Scope3_Abatement_Max) * $prog

        $coupledMWh = ($lpgBase * $fLpg * $lpgCoupl) + ($dgBase * $fDg * $dgCoupl) + ($vehBase * $fVeh * $vehCoupl)
        $lGrossResid = $l2 + $coupledMWh
        $fPpa = ([double]$sc.Green_PPA_Share_of_Resid_A02) * $prog
        $lFossil = $lGrossResid * (1.0 - $fPpa)
        $eGrid = $lFossil * $efGrid_t

        $eRef  = $refBase  * (1.0 - $fRef)
        $eLpg  = $lpgBase  * (1.0 - $fLpg)
        $eDg   = $dgBase   * (1.0 - $fDg)
        $eVeh  = $vehBase  * (1.0 - $fVeh)
        $eAir  = $airBase
        $eUni  = $unitBase * (1.0 - $fUni)
        $eTotal = $eGrid + $eRef + $eLpg + $eDg + $eVeh + $eAir + $eUni

        # Biological sequestration S(t)
        $sPlant = 0.0
        if ($sc.Use_Planting_C01 -eq 'Y' -and $yr -ge 2027) {
            $pProg = [math]::Min(1.0, ($yr - 2026) / 10.0)
            $sPlant = $plantAreaHa * $plantRateRun * $pProg
        }
        $sTotal = $sExistRun + $sPlant

        $netOn = $eTotal - $sTotal
        $rExt = 0.0
        if ($yr -ge $extStart -and ([double]$sc.External_Offset_Share_Max) -gt 0) {
            $extProg = [math]::Min(1.0, ($yr - $extStart + 1) / [math]::Max(1, (2045 - $extStart + 1)))
            $rExt = [math]::Max(0.0, $netOn) * ([double]$sc.External_Offset_Share_Max) * $extProg
        }
        $netWithR = $eTotal - $sTotal - $rExt
        $offPct = if ($eTotal -gt 0) { 100.0 * $sTotal / $eTotal } else { 0.0 }

        $rows.Add([PSCustomObject]@{
            Output_Flag=$modeStamp; Scenario_ID=$sc.Scenario_ID; Year=$yr; EF_Grid_tCO2_MWh=[math]::Round($efGrid_t,4);
            Resid_Fossil_MWh=[math]::Round($lFossil,2); E_t_tCO2e=[math]::Round($eTotal,2);
            S_t_tCO2_yr=[math]::Round($sTotal,2); R_t_tCO2_yr=[math]::Round($rExt,2);
            Net_OnCampus_R0_tCO2e=[math]::Round($netOn,2); Net_WithOffsets_tCO2e=[math]::Round($netWithR,2);
            OnCampus_Offset_Pct=[math]::Round($offPct,2)
        })
    }
    return $rows
}

$allTraj = New-Object System.Collections.Generic.List[PSObject]
$scenSummary = New-Object System.Collections.Generic.List[PSObject]

foreach ($sc in $scenarios) {
    $series = Run-ScenarioYearSeries -sc $sc -efDecayRun $efDecay -plantRateRun $plantRate -sExistRun $sExistBase
    foreach ($pt in $series) { $allTraj.Add($pt) }
    $pt2025 = $series | Where-Object { $_.Year -eq 2025 } | Select-Object -First 1
    $pt2060 = $series | Where-Object { $_.Year -eq 2060 } | Select-Object -First 1
    $neutOn = ($series | Where-Object { $_.Net_OnCampus_R0_tCO2e -le 0 } | Select-Object -First 1)
    $neutExt = ($series | Where-Object { $_.Net_WithOffsets_tCO2e -le 0 } | Select-Object -First 1)
    $scenSummary.Add([PSCustomObject]@{
        Output_Flag=$modeStamp; Scenario_ID=$sc.Scenario_ID; Scenario_Name=$sc.Scenario_Name;
        E_2025_tCO2e=$pt2025.E_t_tCO2e; E_2060_tCO2e=$pt2060.E_t_tCO2e; S_2060_tCO2_yr=$pt2060.S_t_tCO2_yr;
        R_2060_tCO2_yr=$pt2060.R_t_tCO2_yr; Net_OnCampus_2060=$pt2060.Net_OnCampus_R0_tCO2e;
        Net_WithOffsets_2060=$pt2060.Net_WithOffsets_tCO2e; Offset_Pct_2060=$pt2060.OnCampus_Offset_Pct;
        OnCampus_Neutral_Year=if ($neutOn) { $neutOn.Year } else { 'NOT_REACHED_BY_2060' };
        External_Neutral_Year=if ($neutExt) { $neutExt.Year } else { 'NOT_REACHED_BY_2060' }
    })
}

# Lightweight 1,000-trial Monte Carlo check on SCEN-COMB-ON 2060 residual & offset %
$nMC = [int]$P['Monte_Carlo_Iterations'].Value_Central
$rng = [System.Random]::new(20261203)
$scComb = $scenarios | Where-Object { $_.Scenario_ID -eq 'SCEN-COMB-ON' } | Select-Object -First 1
$mcNets = New-Object double[] $nMC
for ($m = 0; $m -lt $nMC; $m++) {
    $dRand = 0.015 + (0.045 - 0.015) * $rng.NextDouble()
    $pRand = 3.67 + (7.33 - 3.67) * $rng.NextDouble()
    $sRand = $sExistBase * (0.75 + 0.50 * $rng.NextDouble())
    $ser = Run-ScenarioYearSeries -sc $scComb -efDecayRun $dRand -plantRateRun $pRand -sExistRun $sRand
    $mcNets[$m] = ($ser | Where-Object { $_.Year -eq 2060 } | Select-Object -First 1).Net_OnCampus_R0_tCO2e
}
[Array]::Sort($mcNets)
$p10 = [math]::Round($mcNets[[int](0.10 * $nMC)], 2)
$p50 = [math]::Round($mcNets[[int](0.50 * $nMC)], 2)
$p90 = [math]::Round($mcNets[[int](0.90 * $nMC)], 2)

$allTraj | Export-Csv (Join-Path $EngineDir ($outPrefix + 'T5_Trajectory_2025_2060.csv')) -NoTypeInformation
$scenSummary | Export-Csv (Join-Path $EngineDir ($outPrefix + 'T5_Scenario_Summary.csv')) -NoTypeInformation

Write-Output "ENGINE_RUN_COMPLETE | MODE=$modeStamp"
Write-Output "PHASE6_SUMMARY:"
$stratumSummary | Format-Table -AutoSize | Out-String | Write-Output
Write-Output "T5_SCENARIO_SUMMARY:"
$scenSummary | Format-Table -AutoSize | Out-String | Write-Output
Write-Output "T5_MC_CHECK ($nMC trials, SCEN-COMB-ON Net_OnCampus_2060): P10=$p10 | P50=$p50 | P90=$p90 tCO2e/yr"

if ($DataMode -eq 'SYNTHETIC') {
    $regPath = Join-Path $EngineDir 'Regression_Expected_SYNTHETIC.csv'
    if (-not (Test-Path $regPath)) {
        Write-Output "REGRESSION_TEST: FAIL (Regression_Expected_SYNTHETIC.csv not found)"
        exit 1
    }
    $regChecks = Import-Csv $regPath
    $regFails = New-Object System.Collections.Generic.List[string]
    foreach ($chk in $regChecks) {
        $tbl = if ($chk.Module -eq 'PHASE6_TREE') { $treeResults } else { $allTraj }
        $k1 = $chk.Key_Field_1; $v1 = $chk.Key_Val_1
        $k2 = $chk.Key_Field_2; $v2 = $chk.Key_Val_2
        $m = $tbl | Where-Object { ([string]$_.$k1) -eq $v1 -and ([string]$_.$k2) -eq $v2 } | Select-Object -First 1
        if (-not $m) {
            $regFails.Add("$($chk.Check_ID) missing row $v1/$v2")
            continue
        }
        $col = $chk.Metric_Column
        $actual = [double]$m.$col
        $expV = [double]$chk.Expected_Value
        $tol = [double]$chk.Tolerance
        if ([math]::Abs($actual - $expV) -gt $tol) {
            $regFails.Add("$($chk.Check_ID) ${col}: got $actual, expected $expV (+/-$tol)")
        }
    }
    if ($regFails.Count -gt 0) {
        Write-Output ("REGRESSION_TEST: FAIL (" + ($regFails -join '; ') + ")")
        exit 1
    }
    Write-Output ("REGRESSION_TEST: PASS (" + $regChecks.Count + "/" + $regChecks.Count + " checks matched within tolerance)")
}
