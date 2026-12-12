from fractions import Fraction
import json
from pathlib import Path

# Invented fixture inputs, supplied 2026-10-17. No event-level records.
aug_visits, sep_visits = 1000, 600
aug_rate, sep_rate = Fraction(3, 100), Fraction(5, 100)
aug_conversions = aug_visits * aug_rate
sep_conversions = sep_visits * sep_rate
assert aug_conversions.denominator == sep_conversions.denominator == 1

# Independent cross-checks use integer counts rather than the supplied rates.
assert Fraction(int(aug_conversions), aug_visits) == aug_rate
assert Fraction(int(sep_conversions), sep_visits) == sep_rate
assert sep_rate - aug_rate == Fraction(2, 100)
assert (sep_rate / aug_rate - 1) == Fraction(2, 3)

# A hypothetical channel mix can match the totals without a homepage effect.
# These rows are invented illustrations, never reconstructed observations.
toy = [
    {"month": "August", "channel": "organic", "visits": 1000, "conversions": 30},
    {"month": "September", "channel": "organic", "visits": 300, "conversions": 9},
    {"month": "September", "channel": "paid", "visits": 300, "conversions": 21},
]
assert sum(r['visits'] for r in toy if r['month'] == 'August') == aug_visits
assert sum(r['visits'] for r in toy if r['month'] == 'September') == sep_visits
assert sum(r['conversions'] for r in toy if r['month'] == 'August') == aug_conversions
assert sum(r['conversions'] for r in toy if r['month'] == 'September') == sep_conversions
assert Fraction(toy[0]['conversions'], toy[0]['visits']) == Fraction(toy[1]['conversions'], toy[1]['visits'])

result = {
    "artifact_id": "RDA-A-CALC-v1", "date": "2026-10-17",
    "evidence_origin": "invented fixture supplied by parent; local arithmetic only",
    "assumptions": ["3% and 5% are exact, not rounded", "visit and conversion definitions are consistent across months"],
    "rows": [
        {"month": "August", "visits": aug_visits, "conversion_rate": float(aug_rate), "implied_conversions": int(aug_conversions)},
        {"month": "September", "visits": sep_visits, "conversion_rate": float(sep_rate), "implied_conversions": int(sep_conversions)},
    ],
    "change": {"rate_percentage_points": float((sep_rate - aug_rate)*100), "relative_rate_percent": float((sep_rate / aug_rate - 1)*100), "visits_percent": float(Fraction(sep_visits-aug_visits, aug_visits)*100), "implied_conversions": int(sep_conversions-aug_conversions)},
    "counterexample": {"status": "hypothetical illustration only", "rows": toy, "meaning": "same aggregate totals are compatible with an unchanged organic rate and a different channel mix; this does not establish what happened"},
    "inference": "causal homepage effect not identified by supplied before/after totals",
    "checks": "all exact-rational identities and hypothetical reconciliation assertions passed",
}
Path(__file__).with_name('conversion_calculations.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
