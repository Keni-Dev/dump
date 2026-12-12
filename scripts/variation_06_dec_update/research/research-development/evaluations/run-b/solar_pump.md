# 8 W solar panel and water-pump feasibility

Artifact RD-FIXTURE-B-SOLAR, version 1, 2026-10-17. This is an invented classroom prototype fixture. The student and supervising teacher own the hardware and demonstration decisions; neither has accepted a design here.

An 8 W panel could plausibly meet the energy requirement, but we cannot confirm a working system without a pump model and sunlight conditions. The ideal lifting load is only about 0.164 W averaged over an hour. A pump can still fail to start, fail to lift water 3 m, or stop under cloud even when that energy calculation looks favorable.

I completed a first-principles calculation and checked public DOE and pump-manufacturer guidance. No hardware was selected, purchased, assembled, or tested. The calculations use the supplied 20 litres/hour, 3 m lift, and stated 8 W rating; the panel rating has not been verified.

The calculation assumes fresh water, an open lower and upper container, a 3 m difference between their water surfaces, and delivery spread across the whole hour. If “3 m” means hose length rather than vertical rise, the lifting calculation must change.

For 20 litres of water, use an approximate mass of 20 kg and gravity of 9.81 m/s²:

```text
Required flow = 20 L/hour = 0.333 L/min = 5.556 × 10⁻⁶ m³/s
Useful lifting energy = mass × gravity × vertical height
                      = 20 × 9.81 × 3
                      = 588.6 joules = 0.1635 watt-hours
Average useful hydraulic power = 588.6 / 3600 = 0.1635 watts
```

“Hydraulic power” means power delivered to the water. It excludes motor, pump, controller, wiring, and hose losses. One hour at a delivered electrical power of 8 W would provide 8 Wh, but an 8 W nameplate does not promise that output throughout daylight. DOE explains that panel ratings use standard test conditions, while sunlight and temperature change actual production. [DOE photovoltaic performance guidance](https://www.energy.gov/cmei/femp/optimizing-solar-photovoltaic-performance-longevity)

For a quick power screen:

```text
Required panel electrical power = (water density × gravity × flow × total head) / efficiency
                               = 0.0545 × total head in metres / efficiency
```

Total head is the vertical lift plus the equivalent height needed to overcome hose and fitting resistance, and any extra pressure requirement. Efficiency here includes electrical conversion and motor/pump losses between usable panel output and the water. A fixed controller standby load would need to be added separately.

| Assumed total head | At 5% efficiency | At 10% efficiency | At 20% efficiency |
| --- | ---: | ---: | ---: |
| 3 m | 3.27 W | 1.64 W | 0.82 W |
| 4 m | 4.36 W | 2.18 W | 1.09 W |
| 6 m | 6.54 W | 3.27 W | 1.64 W |

These heads and efficiencies are illustrative sensitivity probes, not measured values, predictions, or a known range for your pump. The 3 m row is the ideal static-lift case. The other rows show how added resistance can reverse a choice. At 3 m and a delivered 8 W, the simple model needs an overall efficiency above about 2.04%; startup and the pump curve can still prevent operation. At an assumed 10% efficiency and 4 m total head, the panel would need to deliver at least 2.18 W while pumping, before any separate standby load.

Timing also matters. If you want all 20 litres delivered in ten minutes each hour, the pump must produce 2 L/min while running. At 3 m and an assumed 10% efficiency, that needs about 9.81 W during those ten minutes. That exceeds the stated 8 W rating under that scenario, despite the modest hourly energy requirement. Continuous slow pumping or stored energy changes this comparison.

The component screen is therefore:

| Dimension | What is supported | What remains to check |
| --- | --- | --- |
| Physical principle | The ideal lifting energy is small relative to one hour at 8 W. | Actual solar electrical output and losses. |
| Pump performance | Required steady flow is 0.333 L/min at more than 3 m once losses are included. | A flow-versus-head curve at the proposed supply voltage, operating power, and startup current. |
| Electrical integration | No match has been established. | Panel operating voltage/current, pump limits, controller compatibility, and starting behavior. |
| Daytime operation | A sunny demonstration is a reasonable conditional aim. | No location, shading, season, or weather data supports delivery every daylight hour. |
| Budget and class readiness | No cost or assembly-time estimate is justified. | Available parts, budget, demonstration duration, teacher review, and handling of 20 kg of water at height. |

Choose a candidate by the required flow and head together. A maximum-flow number and a maximum-head number do not establish flow at 3 m. The pump and system curves determine the operating point. [Grundfos guide to reading pump curves](https://www.grundfos.com/solutions/learn/ecademy/all-courses/the-basic-pump-curve-course/how-to-read-a-pump-curve-)

For an initial classroom demonstration, a compatible low-voltage pump connected through a suitable solar pump controller is a candidate to assess. Direct connection has fewer parts but makes performance depend on sunlight and startup behavior. A battery adds storage, charging, cost, and handling requirements; it has not been sized here. An upper water reservoir can buffer when water is delivered, but it cannot prove that the pump lifted 20 litres in each hour. A smaller volume or lower lift is an alternative if suitable parts are unavailable.

Before choosing parts, three questions would resolve the largest gaps:

1. Must the pump lift 20 litres in every daylight hour, including cloudy hours, or only demonstrate that rate during a stated sunny interval?
2. What are the panel's voltage/current ratings and the candidate pump's curve, rated voltage, running power, and startup requirement?
3. Is 3 m the free-surface elevation difference, and what hose length, inner diameter, fittings, location, and demonstration time will you use?

The next physical check, proposed and not run, is a teacher-supervised collection test with the actual panel, controller, pump, hose, and measured 3 m water-surface difference. Secure the water containers, keep electrical connections dry, and stop for leaks, unstable supports, overheating, stalled operation, or dry running. Follow the selected pump's instructions. Avoid an overhead 20-litre container unless its support has been checked for that load.

Record the hardware models, hose dimensions, actual lift, panel voltage/current while loaded, time, shading/sky conditions, and collected volume. To support a sunny one-hour demonstration, collect at least 20 litres during a recorded hour at that lift without manual assistance outside the agreed procedure. This supports only those tested conditions. A failure to start points toward electrical/startup compatibility; starting with inadequate flow points toward the pump curve, total head, available power, or several of these together. Fluctuating sunshine without electrical measurements may leave the cause unresolved. More cloudy-hour evidence or storage analysis would be needed for the stronger every-hour claim.

The calculation was verified locally using both mass × gravity × height and density × gravity × flow × height, with unit conversions checked. It has not been validated against a real assembly. The reproducible [Python script](solar_calculations.py) and [calculation output](solar_calculations.json) contain the assumptions, sensitivity cases, and executed arithmetic. The student and teacher should review the candidate datasheets before committing to the prototype; revisit this assessment when the curve, actual panel output, hose layout, or timing requirement changes. The DOE and Grundfos pages above were inspected on 2026-10-17.
