# Store rules and fees

Dated facts about Apple and Google rules, fees and billing settings. Every row was checked on the date shown, against the source named. "Limits" says what the check could not confirm.

How to use this file:

- Copy the source and the "checked" date next to any rule or fee you state.
- If today is later than a row's "recheck after" date, open the source again before you rely on the row. If you cannot open it, write "not confirmed today, check before relying on it".
- A row in a **Not confirmed** list must never be stated as a rule.
- Fees change the answer to "should I sell on the web?". Never state a fee without its date and source.
- The row codes (A1, U1, E1, G1, R1) are used by the Stage 06 draft and by [decision-inputs.md](decision-inputs.md).

Full quotes and limits for every row are in `research/onboarding-paywalls/results/`.

## A. Apple: what the paywall screen must show

Recheck after: 2027-06-07, or sooner if Apple updates the App Review Guidelines page.

| # | Rule | Source | Checked | Limits |
|---|---|---|---|---|
| A1 | **The amount that will be billed must be the most prominent price on the screen.** A per-week or per-month breakdown of a longer plan should be smaller and placed below it. | [Apple, Auto-renewable subscriptions](https://developer.apple.com/app-store/subscriptions/) | 2026-12-07 | This rule is on Apple's subscriptions page. It is not in Guideline 3.1.2 and not in Schedule 2 §3.8(b); do not cite those for it. Apple says "must" for the billed amount and "should" for the breakdown. How strictly review enforces it was not tested. |
| A2 | The sign-up screen must show: the subscription name and length, what the user gets, the full renewal price shown clearly and in the user's currency, and a way for current subscribers to sign in or restore purchases. | [Apple, Auto-renewable subscriptions](https://developer.apple.com/app-store/subscriptions/) | 2026-12-07 | Guideline 3.1.1 only says an app "should" have a restore mechanism. The stronger wording is on the subscriptions page. |
| A3 | Links to the Terms of Use and the Privacy Policy must be in the app **and** in the App Store listing text. | [Apple, Auto-renewable subscriptions](https://developer.apple.com/app-store/subscriptions/); Developer Program License Agreement, Schedule 2 §3.8(b) | 2026-12-07 | Apple's instructions for the listing's licence field were not opened. |
| A4 | For a free trial, the purchase screen must say how long the trial lasts and the price billed when it ends. | [Apple, Auto-renewable subscriptions](https://developer.apple.com/app-store/subscriptions/); [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) 3.1.2 | 2026-12-07 | The "at least seven days" in 3.1.2(a) is the shortest subscription period, not the shortest trial. One introductory offer per customer per subscription group. |
| A5 | **Trial on/off switch ("toggle paywall"): a real review risk, not a written rule.** Developers have reported rejections that cite 3.1.2 since about mid-January 2026. Apple has published no rule text and no announcement. Safer design: separate plan cards, with the trial stated on the card it belongs to. | [RevenueCat blog](https://www.revenuecat.com/blog/growth/r-i-p-toggle-paywall-we-hardly-knew-ye/), [Adapty blog](https://adapty.io/blog/your-toggle-paywall-is-about-to-get-rejected/), both 2026-02-09 | 2026-12-07 | Vendor blogs reporting what developers received. No rejection notice was seen first hand. Do not write "Apple banned toggles" or "100% rejection". Write "reviewers have rejected toggle paywalls; no written Apple rule found". |
| A6 | If the app sends personal data to a third-party AI service, it must clearly say so and get explicit permission first. | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) 5.1.2(i) | 2026-12-07 | The text does not require naming each provider. Naming it is sensible, not required. |
| A7 | Family Sharing for a subscription cannot be turned off once it is turned on. Decide before enabling. | [App Store Connect help](https://developer.apple.com/help/app-store-connect/configure-in-app-purchase-settings/turn-on-family-sharing-for-in-app-purchases) | 2026-12-07 | Apple's own pages disagree on the family size (five or six people). |

**Not confirmed for Apple. Do not state these as rules:**

- "Reviewers test iPhone apps on iPad." Guideline 2.4.1 only says iPhone apps should run on iPad when possible. Testing on iPad is a sensible precaution, nothing more.
- "A paywall must have a close button", or "must not have one". No Apple text was found either way. It is a product choice (see the Stage 06 draft, Batch 3b).

## U. Apple, United States: a button that links to web checkout

Recheck after: **2027-01-11** (Supreme Court argument date), and in any case before you use these numbers in fee math. The court record was last checked up to 2026-10-09.

| # | Fact | Source | Checked | Limits |
|---|---|---|---|---|
| U1 | An app on the US storefront may include buttons and links to buy on the web. No special permission from Apple is needed. | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) 3.1.1(a), 3.1.3 | 2026-12-07 | US storefront only. In every other storefront the old limits still apply. |
| U2 | Apple currently takes **0%** on US purchases made through such a link. You still pay your own payment processor. | Apple's own court filing, N.D. Cal. 4:20-cv-05640, Dkt. 1708, 2026-08-13 ("the current zero-commission regime") | 2026-12-07 | The guidelines do not state the 0%. It comes from the court record. Filings after 2026-10-09 were not checked. |
| U3 | **This can change.** Apple has asked the court to approve 15% (standard apps), 10% (subscription renewals and some partner programs) and 5% (Small Business Program apps). No approval was found. | Same filing, Dkt. 1708; status report Dkt. 1720, 2026-10-09 | 2026-12-07 | Pending. Model both cases: 0% and Apple's proposed rate. |
| U4 | If the app offers both Apple's in-app purchase and a web link, Apple may require that the web button is not more prominent than the in-app button (font, size, number, placement). It must be allowed to be equally prominent. | [9th Circuit opinion, No. 25-2935](https://cdn.ca9.uscourts.gov/datastore/opinions/2025/12/11/25-2935.pdf), 2025-12-11 | 2026-12-07 | The court set no fee. That is for the district court. |
| U5 | The Supreme Court will hear Apple v. Epic on 2027-01-11. The question is narrow: whether contempt can rest on the "spirit" of a court order. It is **not** a case about the fee level. | [Supreme Court docket 25-1311](https://www.supremecourt.gov/docket/docketfiles/html/public/25-1311.html) | 2026-12-07 | A ruling for Apple could remove the contempt finding. It would not by itself set a fee. |

**Not confirmed. Do not state these as rules:**

- Whether a US app may remove Apple's in-app purchase completely and keep only the web link.
- Whether the link must open the outside browser and not a web view inside the app.

## E. Apple, European Union (terms in effect since 2026-10-01)

Recheck after: 2027-06-07.

| # | Fact | Source | Checked | Limits |
|---|---|---|---|---|
| E1 | Apple in-app purchase: **26%** standard. **15%** for Small Business Program members and for subscriptions after a subscriber's first year. | [Apple, Apps in the EU](https://developer.apple.com/support/apps-in-the-eu/); Apple Newsroom, 2026-08-18 | 2026-12-07 | EU storefronts. Who qualifies for the programs is not stated on the page. The binding contract text (Attachment 14) was not read. |
| E2 | Another payment processor inside the app: Apple takes **20%** standard, **10%** reduced. Your processor's fee is on top. | Same | 2026-12-07 | A monthly report to Apple is required. |
| E3 | Link out to the web from the app: Apple takes **15%** standard, **10%** reduced. Your processor's fee is on top. | Same | 2026-12-07 | |
| E4 | The link-out commission applies only to sales made within **7 days** of the tap on the link. | Same | 2026-12-07 | How Apple measures the window was not read. |
| E5 | The payment choice (in-app purchase, another processor, links, or a mix) must be kept for **12 months**. | Same | 2026-12-07 | When the 12 months start is not stated. Raise this before launch. |
| E6 | Apps distributed outside the App Store in the EU pay a 5% Core Technology Commission on digital sales. The small-revenue waiver (EUR 10M / EUR 1M) covers a marketplace's own fees. It is **not** a waiver of the 5% for small app developers. | Same | 2026-12-07 | |

## G. Google Play

Recheck after: **2026-12-31** (next regional rollout) for fees; 2027-01-27 for the subscriptions policy.

| # | Fact | Source | Checked | Limits |
|---|---|---|---|---|
| G1 | Since 2026-06-30 in the US, UK and EEA, the Play fee has two parts: a **10% service fee** and a **5% billing fee** when Play Billing is used. For subscriptions and for the first $1M of yearly earnings that is 15% in total with Play Billing. | [Play Console Help 16954621](https://support.google.com/googleplay/android-developer/answer/16954621?hl=en) | 2026-12-07 | The fee tables were read through a summary tool and were unclear in places. **Open the live page before coding exact numbers.** Above $1M, one-time purchases pay more (20% on new installs). Later rollouts: Australia and Japan 2026-09-30; Korea, Turkey, South Africa 2026-12-31; rest of the world 2027-09-30. |
| G2 | The service fee applies whichever way the user pays: Play Billing, another billing system, or a web link. The billing fee applies to Play Billing only. So another billing system is cheaper than Play Billing only when its processor costs less than 5%. | Same page; arithmetic in `Arithmetic_checks.json` | 2026-12-07 | Details of the web-link program were "to be shared". |
| G3 | New apps and updates need **Play Billing Library 8 or newer**. Version 7 stopped being accepted on 2026-08-31 (extension ended 2026-11-01). | [Android billing deprecation FAQ](https://developer.android.com/google/play/billing/deprecation-faq) | 2026-12-07 | The table gives dates per version; "8 or newer" is read from it. |
| G4 | New apps and updates must target **API level 36** (Android 16) since 2026-08-31 (extension ended 2026-11-01). | [Play target API page](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en) | 2026-12-07 | Existing apps need API 35 or higher to stay visible to users on newer Android. |
| G5 | The Play subscriptions policy requires the offer to show: the terms, the cost, how often the user is billed, that it renews, prices in the local currency, and for a trial its length, the price after it, and how to cancel before it converts. An annual plan must not be shown mainly as a monthly price. Cancelling must be easy from inside the app (for example a link to the Play subscription centre). | [Play subscriptions policy 9900533](https://support.google.com/googleplay/android-developer/answer/9900533?hl=en) | 2026-12-07 | A new rule for discounts that depend on eligibility (such as student plans) takes effect 2027-01-27. |

**Not confirmed for Google Play. Do not state these as rules:**

- "Google Play has no family sharing for subscriptions."
- A Play policy change dated 2026-10-29 about discount eligibility. Not found.

## R. Billing recovery settings (set at build time)

When a renewal payment fails, the store keeps trying for a while. These settings decide whether the user keeps access during that time. Messages, save offers and win-back belong to the planned retention skill, not here.

Recheck after: 2027-06-07.

| # | Fact | Source | Checked | Limits |
|---|---|---|---|---|
| R1 | Apple billing grace period: choose 3, 16 or 28 days, once for the whole app. Weekly plans get at most 6 days whatever is chosen. | [App Store Connect help](https://developer.apple.com/help/app-store-connect/manage-subscriptions/enable-billing-grace-period-for-auto-renewable-subscriptions) | 2026-12-07 | |
| R2 | Apple asks which renewals get the grace period: "All Renewals" (includes a free trial turning into a paid plan) or "Only Paid to Paid Renewals". Choose on purpose. | Same | 2026-12-07 | Changes can take up to 24 hours. |
| R3 | Apple keeps trying to collect for up to 60 days. Give access during the grace period only. If payment succeeds later, restore access without a new purchase. | [StoreKit: Reducing involuntary subscriber churn](https://developer.apple.com/documentation/storekit/reducing-involuntary-subscriber-churn) | 2026-12-07 | |
| R4 | Google Play: grace period and account hold are on by default. Account hold length is 60 days minus the grace period. Grace plus hold must total at least 30 days. | [Android subscription lifecycle](https://developer.android.com/google/play/billing/lifecycle/subscriptions); [Play Console help 12154973](https://support.google.com/googleplay/android-developer/answer/12154973) | 2026-12-07 | |
| R5 | Google Play: even with grace set to 0 days, Play waits at least one day. During that day the subscription still reads as active and no grace notice is sent. | [Android subscription lifecycle](https://developer.android.com/google/play/billing/lifecycle/subscriptions) | 2026-12-07 | |
| R6 | Google Play can show the user a payment-problem message inside the app: call `showInAppMessages()` when the app opens. Shown once a day during grace and hold. | [Android billing: subscriptions](https://developer.android.com/google/play/billing/subscriptions) | 2026-12-07 | |
| R7 | Google Play pause: allowed on annual plans too (1 to 3 months). Not available for subscriptions with add-ons. | [Android subscription lifecycle](https://developer.android.com/google/play/billing/lifecycle/subscriptions) | 2026-12-07 | Google says the table may change. |

**Not confirmed. Do not state these as rules:**

- The list of Play grace period lengths ("3, 7, 14 or 30 days"). Read the options in the Play Console itself.
- Google's "dynamic grace period" (announced 2026-09-29, early access only, no range published). Do not build anything that depends on it.
- Apple's retention messaging API is real but available by request only (Apple news, 2026-11-04). It belongs to the retention skill.

## Fee math: worked numbers

The formula is in [decision-inputs.md](decision-inputs.md). These rows are examples, not answers. Each one assumes a 5% payment processor, which is an assumption and not a checked fact. Ask the owner for the real processor fee and work it out again.

"Room to lose" means: the share of buyers you can lose by sending them to the web before web checkout earns less than the store.

| Case | Store keeps | Web path costs | Room to lose | Based on |
|---|---|---|---|---|
| US, standard (30%), link to web at Apple's current 0% | 30% | 5% | 26.3% | U2; `Arithmetic_checks.json` |
| **US, Small Business Program (15%), link to web at 0%** | 15% | 5% | **10.5%** | U2; `Arithmetic_checks.json` |
| US, standard, if Apple's proposed 15% is approved | 30% | 20% | 12.5% | U3; worked out 2026-12-08 |
| US, Small Business, if Apple's proposed 5% is approved | 15% | 10% | 5.6% | U3; worked out 2026-12-08 |
| EU, standard (26%), link out from the app (15% + 5%) | 26% | 20% | 7.5% | E1, E3; worked out 2026-12-08 |
| **EU, Small Business (15%), link out from the app (10% + 5%)** | 15% | 15% | **0%** | E1, E3; `Arithmetic_checks.json` |
| EU, standard, web funnel before install (no Apple fee) | 26% | 5% | 22.1% | E1; worked out 2026-12-08 |
| EU, Small Business, web funnel before install | 15% | 5% | 10.5% | E1; worked out 2026-12-08 |
| Google Play subscription, another billing system | 15% | 10% + processor | none unless the processor costs under 5% | G1, G2 |

What this math leaves out: sales tax and VAT (the store handles tax for store purchases; with your own checkout you handle it or pay a service that does), refunds, chargebacks, failed card renewals and support time. A service that handles tax for you usually costs more than 5%; that rate was not checked.

A **web funnel before install** (ad → web page → pay → then download the app) and a **link out from inside the app** are different paths with different fees. Keep them apart in every answer. In the EU, a sale within 7 days of a link tap in the app still owes Apple's link-out commission (E4).
