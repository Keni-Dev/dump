# Benchmarks, with what each one counts

Numbers that vendors published about subscription apps. All sources were checked on **2026-12-07**. Recheck after **2027-03-31**: the yearly reports are usually replaced around March.

## Rules for using any number here

1. **A benchmark never becomes a default.** Do not pick a trial length, a paywall type or a price because of a row here.
2. Use each row in three steps: **ask** the owner for their own number, **compare** it with the row, **say** what the row does and does not show.
3. Always give the source, the sample and what the percentage is a share of (installs, paywall views, trial starts, cancellations, tests, or revenue). A percentage with no "of what" is not usable.
4. Every row is a comparison across different apps that made different choices. None is a controlled test. None shows that a choice **causes** a result.
5. "Verified" here means only that the vendor published this number with this sample.
6. Do not combine numbers from different rows, reports or vendors.
7. Each vendor sells a product in this area. Say so when it matters (Superwall sells paywall builders, FunnelFox sells web funnels).

## Paywall type, store and timing

| # | Number | Share of what | Source and sample | It does not show | Ask the owner |
|---|---|---|---|---|---|
| B1 | Apps with a hard paywall: 10.7% of installs pay within 35 days. Freemium apps: 2.1%. (Median app.) | Installs that started a paid subscription within 35 days, out of all installs | [RevenueCat, State of Subscription Apps 2026](https://www.revenuecat.com/state-of-subscription-apps/); 115,000+ apps, 2025 data | That a hard paywall causes the gap. Apps that choose hard paywalls differ in category, traffic and price. | Your own installs and paid subscribers for the same 35-day window. |
| B2 | Revenue per install after 60 days: $3.09 (hard paywall) and $0.38 (freemium). | Total revenue divided by **all** installs, not by payers | Same | Same as B1. The page calls it both "median" and "average". | Your revenue per install at day 60. |
| B3 | 35-day install-to-paid: 2.6% on the App Store, 0.9% on Google Play. (Median, all categories.) | Not stated on that chart; elsewhere in the report it is payers out of installs | Same | A pure store effect. The mix of app categories differs by store. | Your numbers split by store. |
| B4 | 89.4% of trial starts happen on the day of install. | All trial starts | [Adapty, State of In-App Subscriptions 2026](https://adapty.io/blog/mobile-app-monetization-2026/); 16,000+ apps, 2025 data, mostly App Store | Anything about conversion. **This is Adapty's number, not RevenueCat's.** | The share of your trials that start on day 0. |
| B5 | Of all cancellations of 3-day trials, 55.4% happen on day 0. | Cancellations of 3-day trials, **not** all 3-day trials | [RevenueCat blog, 2026-03-19](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026) | How many trials cancel. Only when the cancels happen. | When your trial cancels happen. |

## Trial length and trial versus direct purchase

| # | Number | Share of what | Source and sample | It does not show | Ask the owner |
|---|---|---|---|---|---|
| B6 | Trial-to-paid, median app: 25.5% for trials of 4 days or less; 37.4% for 5 to 9 days; 42.5% for 17 to 32 days. | Trial starts that became paid | [RevenueCat, State of Subscription Apps 2026](https://www.revenuecat.com/state-of-subscription-apps/) and [trial length blog, 2026-09-28](https://www.revenuecat.com/blog/growth/free-trial-length/) | That a longer trial raises conversion. Different kinds of apps choose different lengths. RevenueCat itself calls this a correlation. | Your category, and your own trial-to-paid if you have one. |
| B7 | Value after about a year (day 380) of people who came in through a trial, compared with people who bought directly, by category: Utilities +85.1%, Health & Fitness +63.6%, Education +50.4%, Productivity −13.7%, Lifestyle −21.2%. | Value per subscriber, trial path against direct path, inside each category | [Adapty, State of In-App Subscriptions 2026](https://adapty.io/blog/mobile-app-monetization-2026/); 16,000+ apps, 2025 data | What a trial causes. Trial users and direct buyers choose their own path. | Your category. If you have both paths, your own value per subscriber for each. |
| B8 | Weekly plan with a trial reaches the highest 12-month value in Adapty's data, about $49 to $55 per subscriber. Only 5.5% of those subscribers are still active at day 380. | Value per subscriber in one group, over time | Same | A trial effect. See "Do not use" below. | — |

How B6 and B7 change the trial question: they are a reason to **ask** and to **test**, not to choose. For a Lifestyle or Productivity app, say that trial users were worth less than direct buyers in Adapty's data and suggest testing a direct purchase against a short trial, if traffic allows. Do not say "remove the trial".

## Where the paywall is shown

| # | Number | Share of what | Source and sample | It does not show | Ask the owner |
|---|---|---|---|---|---|
| B9 | Paywall views during onboarding: 0.85% become paid. Later paywall views: 0.23%. (Typical app.) | Paywall **views** that became paid | [Adapty, State of Paywalls 2026](https://adapty.io/state-of-paywalls/report/); 78,000+ paywalls, 30,000+ App Store apps, Oct 2025 to Sep 2026 | That placement causes the gap. Later paywalls are seen by people who already said no once. App Store only. | Your paywall views and paid starts, split by placement. |
| B10 | 53% of subscription revenue starts in the first session. 7 in 10 paywall views happen after the first session and bring 38% of revenue. | Share of subscription revenue; share of paywall views | Same | Conversion. A share of revenue is not a rate. | Where your subscriptions start. |
| B11 | Onboarding paywalls with more than one screen: 12.41% of views convert. One screen: 9.07%. | People who started a trial or bought, out of people who saw the paywall | [Superwall blog, 2026-05-26](https://superwall.com/blog/new-postmulti-page-onboarding-paywalls-convert-37-better-than-single-page-heres-why); about 40M paywall opens, Feb to May 2026 | That more screens cause more sales. Not a controlled test. Paywalls with no sales were removed. Superwall sells multi-screen templates. | Treat as "worth testing next", if traffic allows. |

## Testing

| # | Number | Share of what | Source and sample | It does not show | Use |
|---|---|---|---|---|---|
| B12 | Only 16.2% of onboarding tests find a clear winner on paid conversion. The median test variant collects 43 paid conversions. | Onboarding A/B tests run with Adapty | [Adapty, State of Onboarding 2026](https://adapty.io/state-of-onboarding/report/); App Store, Nov 2025 to Oct 2026 | That changes have no effect. Most tests are just too small to tell. | Before any test, ask for weekly paywall views and work out the sample needed ([decision-inputs.md](decision-inputs.md)). |
| B13 | Share of tests of each kind that showed **any** rise in value per user: locales 62.3%, trial period 59.6%, plan length 58.7%, number of plans 57.1%, price 45.5%, visuals or text only 34.6%. | Tests of that kind in Adapty's A/B data (105,000 paywalls) | [Adapty, State of In-App Subscriptions 2026](https://adapty.io/state-of-in-app-subscriptions/) | **The size of any lift.** 62.3% is how often such a test went up, not how much. "Win" is not defined, and the tests were chosen by the apps. | Use only to order tests: offer and plan structure before copy and visuals. |
| B14 | At a 3.5% starting conversion, finding a 15% relative lift needs about 20,600 paywall views in each variant. | Arithmetic, not a survey | `research/onboarding-paywalls/results/Arithmetic_checks.json` | — | Rework it with the owner's own rate and traffic. |

## Selling on the web

| # | Number | Share of what | Source and sample | It does not show | Use |
|---|---|---|---|---|---|
| B15 | 82% of top-grossing apps used a web funnel in 2025, up from about 46% in 2024. | "Top-grossing apps", not defined | [FunnelFox, State of Web2App 2026](https://funnelfox.com/state-of-web2app-2026) | That web funnels pay off for a small app. FunnelFox sells web funnels. | Context only. |
| B16 | Of web revenue in FunnelFox's data: 56.8% from offers with no trial, 28.9% from paid trials, 14.3% from free trials. | Share of web revenue by offer type | Same | That no-trial offers convert better. It reflects what apps chose to sell. | Context for the trial question on the web. |
| B17 | Two real tests of sending app users to web checkout. Superwall (May 2025): first conversions fell about 11.9%. RevenueCat with the Dipsea app (May 2025, about 3,100 users per variant, US): trial starts fell about 33%, paid conversion about 16% (6.3% to 5.3%). | Each test's own users | [Superwall blog, 2025-05-07](https://superwall.com/blog/initial-data-is-in-app-to-web-conversion-rates-after-the-app-store-ruling); [RevenueCat blog, 2025-05-14](https://www.revenuecat.com/blog/growth/iap-vs-web-purchases-conversion-test) | A general range. Two tests, one app type each, US only, from 2025. | Never put a fixed "expected drop" into fee math. Show the break-even, then say the only way to know the real drop is the owner's own test. |

## Do not use

These appear in older prompts and in the source report. Each is wrong, unclear or untraceable.

| Claim | Why not |
|---|---|
| "Weekly + 3-day trial = $54.50 against $7.40 without a trial, a 636% lift" | Adapty uses the same figures two ways (growth of one group over time, and trial against no trial), and its own table says $7.79 to $49.27 (+532%). Never quote it as the effect of a trial. |
| "The onboarding paywall converts 1.35%" as a placement benchmark | 1.35% is a different Adapty figure ("onboarding paywalls with trials"), from a different report, and what it is a share of is not stated. For placement use B9. Never state 1.35% and 0.85% as one number. |
| "Hard paywalls give 21% higher lifetime value; soft paywalls convert about 50% better" | Adapty's chart caption contradicts itself, and the 50% has no number behind it. |
| "Blinkist's trial timeline: +23% trials, −55% complaints, push opt-in from 6% to 74%" | The original article could not be opened. One company, about 2022. A trial timeline is still a clear way to meet rule A4; just do not promise a lift from it. |
| "Web funnels convert 3% against 1.5% for the store path" | FunnelFox's own illustration. What it is a share of is not stated. |
| "Web checkout loses 5% to 12%" or "20% to 40%" | No source found for either range. Use B17. |
| "5 to 9 day trials convert 45% (Adapty)" | Not found. RevenueCat's 37.4% is in B6. |
| "Apple rejects 100% of toggle paywalls" or "~30% of apps were rejected" | No source. See rule A5 in [store-rules-and-fees.md](store-rules-and-fees.md). |
| "Top apps run 14.7 paywall tests a year and earn 40× more" | Not checked in this research. Do not use it to set a testing pace. |
