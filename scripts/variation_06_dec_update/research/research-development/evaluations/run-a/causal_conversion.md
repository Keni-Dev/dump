The redesign’s effect is unresolved. The supplied totals show a higher conversion rate after the homepage changed, but paid ads started at the same time. These two months cannot tell us how much of the change the redesign caused.

Assuming the percentages are exact and the definitions stayed the same, the arithmetic is:

| Month | Visits | Conversion rate | Implied conversions |
|---|---:|---:|---:|
| August | 1,000 | 3% | 30 |
| September | 600 | 5% | 30 |

The rate rose by 2 percentage points, which is a 66.7% relative increase. Visits fell by 40%, and the implied number of conversions stayed at 30. If 3% and 5% were rounded, obtain the actual conversion counts before treating those counts as exact. [Calculation and inputs](conversion_calculations.json)

Here is one hypothetical explanation that fits those totals: August had 1,000 organic visits and 30 conversions. September had 300 organic visits and nine conversions, plus 300 paid visits and 21 conversions. Organic conversion would remain 3%, and the combined September rate would be 5%. These channel counts are invented solely to demonstrate the ambiguity. They do not describe your traffic. [Runnable calculation](calculate_conversion.py)

The actual redesign may have helped, hurt, or had little effect. The traffic mix, seasonality, visitor behavior, and measurement could also differ between months. A significance test on these aggregate totals would not remove the paid-ad explanation.

You can report this now:

> The reported conversion rate increased from 3% in August to 5% in September after the homepage redesign. Paid ads also began in September, so we cannot attribute the increase to the redesign. With the supplied exact rates and visit counts, both months imply 30 conversions.

Three missing inputs would make the next review more useful:

1. What counts as a conversion, and are visits sessions or unique people? What time window links a visit to a conversion, and did tracking change?
2. What are the actual conversion counts and visits by acquisition channel for both months, with dates and homepage version exposure if recorded?
3. What decision must this support: keeping the redesign, spending more on ads, or investing in another version? What improvement would justify that decision?

First, the analytics owner should reconcile the raw counts, definitions, and tracking. Then compare channels over time using the same definition and conversion window. That may reveal an obvious traffic-mix explanation; it would still leave a before/after comparison with other possible causes.

If a future experiment is warranted, prepare a concurrent A/B test: randomly assign eligible visitors to the old or new homepage, keep their assignment consistent, and define the conversion event and follow-up window before starting. Define the improvement worth detecting, traffic assumptions, sample requirement, stopping rule, and checks for harmful changes before running it. Randomized designs assign the factor being tested to experimental units; applying that principle here means assigning the homepage version to visitors. [NIST, Completely randomized designs](https://www.itl.nist.gov/div898/handbook/pri/section3/pri331.htm)

This is a proposed design, not a live test. You, as the website owner, still choose whether to run it and what result would justify keeping the redesign. No sample-size estimate is defensible yet without the target improvement and other design inputs.

I checked the supplied claim against the evidence as follows. These were local calculations and inspection of an invented fixture.

| Check | Expected basis | Actual result and limit |
|---|---|---|
| Conversion arithmetic | Exact rates multiplied by supplied visits; cross-check by dividing integer counts by visits. | Executed; pass under the stated assumptions: 30 conversions each, +2 percentage points, +66.7% relative rate change. |
| Alternative explanation | A hypothetical channel mix must reconcile to both supplied monthly totals. | Executed; pass. The example shows the totals allow a traffic-mix explanation; it does not establish the actual mix. |
| Redesign caused the increase | A comparison that can separate homepage version from other causes, with consistent measurement. | Inspected; inconclusive. Homepage version, month, and the start of paid ads change together; raw measurement and assignment records are unavailable. |

The script ran twice with the same fixture inputs, using Python 3.9.6 and its standard library. The second run produced the same results and passed the same assertions. This is a same-data computational check, not new evidence from visitors. [Saved run output](calculation_run.log)

Record: `RDA-A-CONVERSION-v2`, 2026-10-17. Route: `06_data_analysis.md` → `09_testing_and_validation.md`. Source F2: the supplied invented fixture request; no analytics export or event records were available. NIST was inspected on 2026-10-17. The initial missing-module attempt and earlier response are preserved in `run.json` and `causal_conversion.initial.md`; the module was subsequently read and applied. The website owner's acceptance and experiment decision remain pending. No live check or experiment ran. The owner receives this checked summary and the data request; reopen the causal conclusion when suitable source records or a suitable comparison design are available.
