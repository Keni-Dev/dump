# Decision inputs

The questions to ask before deciding a trial, a paywall type, a price path or a test. This file gives questions and ways to work things out. It does not give answers. The same app idea gets a different plan depending on these inputs, so a plan made without them is a guess.

Numbers named here (B1, A5, U2 and so on) are rows in [benchmarks-with-denominators.md](benchmarks-with-denominators.md), [store-rules-and-fees.md](store-rules-and-fees.md) and [subscription-law.md](subscription-law.md). Copy the source and date from there. Formulas were checked on 2026-12-07 (`research/onboarding-paywalls/results/Arithmetic_checks.json`).

## The inputs

Ask only for what the owner has not already said. Ask in plain words, one short batch. If the owner cannot answer, write the answer as "not known", say which decision that leaves open, and carry on.

| Input | Plain question | What it changes | Compare with |
|---|---|---|---|
| Platform | "Is this an iPhone app in SwiftUI, a React Native or Expo app, a website, or more than one?" | Which store rules apply. A React Native app is two stores. A website alone has no store rules at all: go to [web-only-selling.md](web-only-selling.md). | A, G rows |
| Where it is sold | "Which countries will you sell in first?" | Which fees and which laws apply. US and EU differ a lot. | U, E, G rows; L rows |
| Fee tier | "Are you in Apple's Small Business Program (you pay 15%), or do you pay the standard rate?" | How much web checkout could save. Most small developers pay 15%, which leaves much less room. | Fee math table |
| Category | "What kind of app is it (for example health, education, productivity, lifestyle, utility)?" | Whether trial users tended to be worth more or less than direct buyers in vendor data. | B7 |
| Where users come from | "Where will most users come from: paid ads (which network), search in the store, or word of mouth?" | How ready to pay people are when they arrive, and whether a web funnel before install is even possible (it needs traffic you control, such as ads). | B15, B17 |
| Free part | "Can people use any of the app without paying?" | Hard paywall or freemium. A product choice. | B1, B2 (not as proof) |
| Running cost per user | "Does each paying user cost you money to serve, for example AI calls? Roughly how much per month?" | Whether a free trial or a low price can lose money. | AI cost formula below |
| Real numbers | "Do you already have sales data (installs, paywall views, trials, paid)?" | With real data, pricing and trial questions go to the pricing prompt. Without it, this skill plans what to measure. | — |
| Paywall views per week | "About how many people see your paywall each week?" | Whether an A/B test can find anything at all. | Sample size formula below |
| Paywall tool | "Which tool handles purchases and the paywall: RevenueCat, Superwall, Adapty, or none yet?" | Which handoff is used. Ask every time. See `SKILL.md`. | — |
| Age of users | "Could children or teenagers use it?" | Age gate work in Stage 06, Batch 5. | — |

## The trial question

Do not answer "which trial?" with a fixed plan. Show the choice like this:

1. **What is known.** Category, where users come from, running cost per user, and whether the owner has their own numbers.
2. **What the vendor data says, with its limits.** B6 (shorter trials went with lower trial-to-paid, across different kinds of apps) and B7 (in some categories trial users were worth more than direct buyers, in others less). Both are correlations.
3. **The options.** Direct purchase with no trial; a short trial; a longer trial. For each: what it costs if each user has a running cost, and what must be shown on the screen (rule A4).
4. **A recommendation only as a starting point to test**, with the reason and what result would change it. If the owner has no traffic for a test (see below), say the choice is a judgment call and name what to watch in the first weeks.
5. **Never** write "annual + 3-day trial" (or any other plan) as a default without this.

## Fee break-even: "should I sell on the web?"

Ask for: the store's fee for this app (tier and region), the payment path being considered, and the payment processor's fee.

```
store keeps   = store fee (for example 15%)
web path cost = any store commission on that path + payment processor fee
room to lose  = 1 − (1 − store keeps) / (1 − web path cost)
```

"Room to lose" is the share of buyers you can lose on the way to web checkout before the web earns less than the store.

Worked example: US, Small Business Program, link to web at Apple's current 0% (U2), processor 5%. Room to lose = 1 − 0.85 / 0.95 = **10.5%**. If more than about one buyer in ten gives up at the extra step, the web path earns less.

Rules:

- Take every fee from [store-rules-and-fees.md](store-rules-and-fees.md) with its date. Say the result holds only while those fees hold. For the US, show the result twice: at 0% and at Apple's proposed rate (U3).
- Keep three paths apart: Apple or Google in-app purchase; a link out from inside the app; a web funnel before install. They have different fees.
- Do not plug in an "expected drop". There is no sourced range (B17). Show the room to lose, then say the real drop is only known from the owner's own test.
- Say what the math leaves out: tax handling, refunds, chargebacks, failed renewals, support.
- In the EU, flag the 12-month lock on the payment choice (E5) before anything is built.

## Test size: "can I A/B test this?"

Ask for: paywall views per week, and the current share of views that become paid.

```
p1 = current conversion (for example 0.035)
p2 = conversion you hope for (for example 0.035 × 1.15 = 0.04025)
views needed in each variant ≈ 7.85 × [ p1(1 − p1) + p2(1 − p2) ] / (p2 − p1)²
```

(7.85 is for the usual settings: 5% false alarm rate, 80% chance of finding a real effect.)

Worked example: 3.5% now, hoping for a 15% relative lift → about 20,600 views in each variant, about 41,200 in total. At 300 views a day that is about 138 days.

Rules:

- If the test would need more than about 8 weeks of traffic, do not run it as an A/B test. Suggest a bolder change (a different offer or plan structure, not a new headline), or a before-and-after comparison that is honestly labelled as weaker evidence, or talking to users.
- Write down the smallest lift the test could detect. Decide the length before starting and do not stop early because one side is ahead; checking daily and stopping on a good day finds "winners" that are not real.
- Order of tests: offer and plan structure first (trial or none, plan lengths, number of plans, price), then localized prices, then copy and visuals (B13).
- Judge a paywall test on paid revenue per paywall view after 30 days, not on trial starts. A change that adds trials can still lose money.
- Most small tests find nothing (B12). Tell the owner this before they spend a month on one.

## Running cost per paying user (AI apps)

Ask for the real cost per paying user per month, from usage logs. If the app is not built yet, ask for a rough estimate and label it as one.

```
net per month     = price × (1 − fee on that payment path)
cost share of net = running cost per paying user ÷ net per month
```

Worked example: $9.99 a month, 15% store fee → $8.49 net. At $2.00 of AI cost per user, the cost takes 24% of net.

Rules:

- Show the share for each payment path being considered.
- A free trial has running cost and no income. Work out the cost of a trial that does not convert.
- There is no sourced "danger" threshold. Do not invent one. Show the number and let the owner decide.

## When the owner has real numbers

Route price, trial and plan questions to the pricing prompt, `master-prompts/research-development/05_paywall_and_pricing.md`. It already handles funnels, cohorts, what a number can prove, and whether a test has enough traffic (its sections `<evidence_boundaries>`, `<metrics_and_maturity>`, `<economics>` and `<low_traffic_and_experiments>`). Use this file only to gather the inputs first.
