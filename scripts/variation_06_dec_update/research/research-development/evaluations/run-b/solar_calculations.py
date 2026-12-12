"""Fixture calculation, v1, 2026-10-17. No measured component or weather data.

Run: python3 solar_calculations.py
eta means combined electrical-input-to-useful-hydraulic efficiency.
f means actual usable panel output divided by its stated 8 W rating.
Scenario values are sensitivity probes, not measurements or forecasts.
"""
import json
from pathlib import Path

rho_kg_m3 = 1000.0  # freshwater approximation
g_m_s2 = 9.81      # standard engineering approximation
volume_l = 20.0    # fixture requirement, per hour
height_m = 3.0     # fixture vertical lift, treated as free-surface difference
panel_rating_w = 8.0  # fixture rating, unverified
q_m3_s = volume_l / 1000 / 3600
mass_kg = volume_l / 1000 * rho_kg_m3
energy_j = mass_kg * g_m_s2 * height_m
p_hyd_w = rho_kg_m3 * g_m_s2 * q_m3_s * height_m

result = {
    "artifact_id": "RD-FIXTURE-B-SOLAR-CALC-v1",
    "date": "2026-10-17",
    "evidence_setting": "local deterministic calculation using supplied fixture and stated assumptions",
    "inputs": {
        "volume_l_per_hour": volume_l,
        "static_lift_m": height_m,
        "panel_nameplate_w_unverified": panel_rating_w,
        "assumed_water_density_kg_m3": rho_kg_m3,
        "assumed_gravity_m_s2": g_m_s2,
    },
    "ideal_results": {
        "flow_l_min": volume_l / 60,
        "flow_m3_s": q_m3_s,
        "lift_energy_j_per_20l": energy_j,
        "lift_energy_wh_per_20l": energy_j / 3600,
        "average_hydraulic_power_w": p_hyd_w,
        "minimum_eta_at_full_8w_and_no_extra_head": p_hyd_w / panel_rating_w,
    },
    "sensitivity": [],
    "timed_delivery_example": {},
    "limits": [
        "No pump curve, electrical startup test, weather estimate or physical validation.",
        "Additional head and efficiency scenarios are illustrative probes, not justified actual bounds.",
        "Constant-efficiency power screen omits controller idle draw, transients, pump curves and variable sunshine.",
    ],
}
for head_m in (3.0, 4.0, 6.0):
    hydraulic_w = rho_kg_m3 * g_m_s2 * q_m3_s * head_m
    for eta in (0.05, 0.10, 0.20):
        electrical_w = hydraulic_w / eta
        result["sensitivity"].append({
            "total_head_m_illustrative": head_m,
            "eta_illustrative": eta,
            "required_usable_panel_w": electrical_w,
            "fraction_of_8w_rating_required": electrical_w / panel_rating_w,
        })

run_minutes = 10.0
instant_flow_l_min = volume_l / run_minutes
instant_hydraulic_w = energy_j / (run_minutes * 60)
result["timed_delivery_example"] = {
    "assumed_run_minutes_per_hour": run_minutes,
    "required_flow_l_min_while_on": instant_flow_l_min,
    "hydraulic_power_w_while_on_at_3m": instant_hydraulic_w,
    "electrical_power_w_while_on_at_assumed_eta_0_10": instant_hydraulic_w / 0.10,
}

# Independent arithmetic and dimensional consistency checks.
assert abs(mass_kg - 20.0) < 1e-12
assert abs(energy_j - 588.6) < 1e-9
assert abs(p_hyd_w - energy_j / 3600) < 1e-12
assert abs(p_hyd_w - 0.1635) < 1e-12
assert abs(result["timed_delivery_example"]["electrical_power_w_while_on_at_assumed_eta_0_10"] - 9.81) < 1e-12
target = Path(__file__).with_name("solar_calculations.json")
target.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
