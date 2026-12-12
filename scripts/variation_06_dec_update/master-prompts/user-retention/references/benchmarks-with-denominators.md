# Retention benchmarks, with what each one counts

Numbers that companies published about how many users or subscribers stay. All sources were checked on **2026-12-08**. Recheck after **2027-03-31**: the yearly reports are usually replaced around March.

For paywall and trial benchmarks (install-to-paid, trial-to-paid), use `master-prompts/onboarding-paywalls/references/benchmarks-with-denominators.md`. Do not copy those rows here.

## Rules for using any number here

1. **This skill gives no target retention number.** When the owner asks "what should I aim for?", do not answer with a row from this file. Answer: "Your own number, improved, measured the same way each time." Then ask for their figures. A row may appear in that answer only as a comparison, after the request for the owner's figures, with everything rule 3 lists and the words "this is not a goal". If the owner has given no figures yet, it is safer to leave the row out and offer the comparison for when they have.
2. Use each row in three steps: **ask** the owner for their own number, **compare** it with the row, **say** what the row does and does not show.
3. Always give the source, the sample, the year and what the percentage is a share of (new users of a product, installs, subscriptions due to renew, cancellations). A percentage with no "of what" is not usable.
4. **Never combine numbers from different rows, reports or vendors.** Do not put two sources in one table. Do not subtract a renewal rate from 100 and call it "churn". Do not join an iPhone figure to an Android figure.
5. Every row compares different products that made different choices. None is a controlled test. None shows that a choice **causes** a result. Label: **vendor-reported**.
6. "Checked" here means only that the company published this number with this sample.
7. The two main kinds of number measure different things and cannot be compared:
   - **Return to the product** (does a new user open it again?). Rows RB1 to RB3.
   - **Subscription renewal** (does a payer pay again?). Rows RB4 to RB9.

## What to ask the owner for

- **Day 1, day 7 and day 30 return**: of the new users who started in one week or month, the share who came back on (or by) that day. Ask which of the two they measure, and whether they count users, accounts or devices.
- **First-renewal rate**, split by plan (monthly, annual) and by store: of the subscriptions that reached their first renewal date, the share that renewed.
- **Why subscriptions ended**: cancelled on purpose, or a payment failed. Split by store.
- How old the newest group is. A group that started two weeks ago has no day-30 figure yet.

If they have these, the reading of them belongs to `master-prompts/research-development/06_data_analysis.md`.

## Return to the product

| # | Number | Share of what | Source and sample | It does not show |
|---|---|---|---|---|
| RB1 | Share of new users who come back, by product: day 1: 4.33% (middle product), 11.09% (top quarter), 20.79% (top tenth). Day 7: 1.95%, 5.59%, 12.38%. Month 1: 5.57%, 13.02%, 25.08%. Month 3: 3.11%, 8.19%, 17.58%. | **New users of a digital product** who return on that day or in that month. One figure per product, then ranked across products. | [Amplitude, product benchmarks](https://amplitude.com/benchmarks/product-performance), 2025 report; "over 2,500 companies", all Amplitude customers | Anything about mobile installs. The sample mixes websites and apps, business and consumer products, all company sizes. It cannot be compared with install-based app figures. |
| RB2 | Amplitude's "7% rule": a product where 7% of new users return on day 7 is in its top quarter for early return; 69% of the top day-7 products were also top at month 3. | Same as RB1 | [Amplitude blog, 2025-09-30](https://amplitude.com/blog/7-percent-retention-rule); "over 2,600 companies" | That reaching 7% causes later retention. It is a **correlation** across products. "Rule" is Amplitude's own label. The post does not say the curve must flatten above 7%. Amplitude's own table (RB1) puts 7% between its top-quarter and top-tenth lines. |
| RB3 | Mobile games, middle game, 2025: about 22% return on day 1, about 4% on day 7, about 0.7% on day 30. | Players of each game, one figure per game | [GameAnalytics benchmark, PDF hosted by InvestGame](https://investgame.net/wp-content/uploads/2026/01/2026-01-20-Mobile_retention_benchmarks_2026.pdf), 2026-01; 2025 data | Anything about non-game apps. The sample leans toward small studios. The PDF was read on a third-party site, not GameAnalytics' own. |

## Subscription renewal and cancellation

All from RevenueCat's State of Subscription Apps 2026 ([report](https://www.revenuecat.com/state-of-subscription-apps-2026/)): over 115,000 apps that use RevenueCat, mostly 2025 data. Figures are the middle app's value, not a share of all subscribers.

| # | Number | Share of what | Source | It does not show |
|---|---|---|---|---|
| RB4 | First-renewal rate, monthly plans, middle app, by category: Business 61%, Media 58%, Shopping 58%, Health 57%, Education 56%, Productivity 54%, Gaming 53%, Travel 53%, Social 42%. | Subscriptions that renewed the first time. The page does not define exactly what they are a share of. | [RevenueCat, renewal rates by category](https://www.revenuecat.com/blog/growth/average-subscription-renewal-rates-by-app-category) | Whether people use the app. Why they left. It is not "100 minus churn"; that sum is not RevenueCat's. |
| RB5 | First-renewal rate, annual plans, middle app: Travel 40%, Business 40%, Media 37%, Gaming 26%, Social 25%, Health 25%, Education 24%, Productivity 23%. | Same as RB4 | Same | Same as RB4. |
| RB6 | Still subscribed after 12 months, middle app: annual plans 28% (31% in the year before); monthly plans 8% (10% before). Month 1 holds 35% of all annual-plan cancellations. | Subscribers still subscribed after 12 months, per app | The 2026 report | A large jump in cancellations. The widely repeated "56% rose to 72%" is **not in the report**; it comes from a blog that mixed two editions. |
| RB7 | When trial cancellations happen: 55.4% of **3-day trial** cancellations happen on day 0. For 7-day trials: 39.8%. | **Cancellations of trials of that length**, not all cancellations and not all trials | The 2026 report | How many trials cancel. Only when. |
| RB8 | Why subscriptions end, by store: billing errors are 32.2% of cancellations on Google Play and 15.2% on the App Store. (The year before: 28.2% and 15.1%.) | All cancellations recorded on each store, split by reason | The 2026 report, chart "Cancellation reasons" | That the stores differ for one cause. The report's headline card rounds these to 31% and 14%; use the chart figures. |
| RB9 | AI apps against other apps, still subscribed after 12 months: monthly plans 6.1% against 9.5%; annual plans 21.1% against 30.7%. Money earned per payer in year 1: $30.16 against $21.37. | Retained subscribers; and realized revenue per **payer** | The 2026 report | That "AI apps retain 36% worse" in general. That gap is for monthly plans only. "AI app" is RevenueCat's own grouping. |

## Company stories (not benchmarks)

| # | Statement | Source | Label and limits |
|---|---|---|---|
| RB10 | Duolingo: over four years, one retention measure (the chance an active user returns) rose 21% and daily active users grew 4.5 times. | Former product chief, [Lenny's Newsletter, 2023-02-28](https://www.lennysnewsletter.com/p/how-duolingo-reignited-user-growth) | **Vendor-reported.** Many changes together (leagues, push, streaks, marketing). No test design given. Not an effect of any one feature. |

## Do not use

These appeared in the source report. Each was checked and failed. Do not state them, even with a caveat that makes them sound real.

- "Year-1 annual cancellations rose from 56% to 72%." Not in RevenueCat's reports. See RB6.
- "55.4% of all cancellations happen on day 0." It is 3-day trial cancellations. See RB7.
- "Duolingo's monthly churn fell from 47% to 28%." Two different Sensor Tower estimates, with different regions and definitions, joined by blogs.
- "The retention curve must flatten above 7%." Not in Amplitude's post.
- Category tables that put an iPhone figure and an Android figure in one row (for example "Business: 24.8% day 1, 4.9% day 30").
- "Generative AI apps keep 0.9% at day 30", "iPhone beats Android in 24 of 25 categories", and iPhone against Android day-1 and day-30 splits credited to Adjust or AppsFlyer. Seen only on aggregator sites; the original tools and pages could not be read. **Not verified.**
- "B2B SaaS monthly churn is 3.5%" (Recurly). Recurly's page gives annual figures with no sample, and contradicts itself.
- SaaS churn bands by company size (0.5 to 1%, 1 to 3%, 3 to 7% a month). No original source found.
- A blended category table from UXCam (day 1, 7 and 30 by category). The page exists, but it mixes several sources and does not define its base. Do not use it for comparison.
