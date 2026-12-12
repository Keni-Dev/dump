# Proposal: onboarding and paywalls skill

Date: 2026-12-07. Status: proposal only. Nothing is drafted and no existing file was changed.

Working copy: the source collection at `/Users/keni/Downloads/MAIN PROMPTSSSS` (top-level `master-prompts/`, `research/`, `skills/`).

## What I read

- The whole of `research/gemini-reports-2026-12/03-onboarding-paywalls.md` (427 lines, sections 1 to 5 and the 128-item works-cited list).
- For cross-checking only: section "Skill 5" and the platform table of `08a-marketing-skillset.md`, and sections "ORCHESTRATOR.md" and "SKILL_05" of `08b-marketing-skillset-audit.md`.
- `master-prompts/SKILL-MAP.md`, row "Onboarding & Paywalls".
- Onboarding v2 chain: all of `00_INDEX.md`, `06_monetization_compliance.md` and `MIGRATION_v1_to_v2.md`. In `01_psychology.md`: core principles, modes and Batches 1, 4, 7, 9, 10 and 11, plus output sections 7 to 13. In `05_telemetry.md`: core principles and Batches 4 and 7. In `examples/onboarding_strategy_EXAMPLE.md`: section headings and the paywall section. I did not open `02a`, `02b`, `03` or `04`. The report does not touch them.
- v1 (`master-prompts/onboarding/`): not opened. The migration notes do not say v1 keeps any detail that v2 dropped. The October audit says otherwise (see the leads below).
- `master-prompts/research-development/05_paywall_and_pricing.md`, all of it.
- `research/onboarding-v2/`: `outline.yaml` header and execution block, `fields.yaml` field names, and items 34, 35, 40 and 50 in `results/`.
- `research/master-prompts-audit-2026-10-23/REPORT.md`, onboarding and pricing rows, used as leads only.
- Superwall skills: the descriptions of all seven in `~/.agents/skills/superwall*` and `~/.claude/skills/superwall-*`, plus the headings of `superwall-placements/references/strategy.md` and `superwall-editor/references/design.md`.

## 1. Who will use it, what they give it, what they get back

Someone building a subscription app or website (most often the owner, working alone) gives Claude an app idea, an existing onboarding flow, or paywall screenshots and numbers. They get back an onboarding and paywall plan that fits their platform, store region and traffic. The plan has dated store rules, fee math and a test plan that matches their traffic, and it hands off to the existing chain stages or the Superwall skills for the build.

## 2. What already exists, and what is worth keeping

The working assumption holds: the same user, input and output already have a home in the onboarding v2 chain. Pricing questions also have a home in the R&D pricing prompt. These sections should stay as they are:

| File | Section worth keeping | Why |
|---|---|---|
| `onboarding-v2/01_psychology.md` | Batches 2 to 6 (emotional reality, Aha, pattern matrix, questionnaire, hook loop) | Psychology and pattern work. The report adds little new here, and the May 2026 research already covers it. |
| `onboarding-v2/01_psychology.md` | Output sections 7, 10, 11 and 12 (the handoff structure) | Later stages read these by section number. Keep the numbers and headings. |
| `onboarding-v2/06_monetization_compliance.md` | Mode A/B split, Batch 4 (consent, ATT, data minimization), Batch 5 (age gate), implementation-prompt template, failure modes for confirm-shaming and too many plans | Still sound and not contradicted by the research. |
| `onboarding-v2/05_telemetry.md` | Batches 1 to 3 and 5 (tracking plan, funnel, cohort/LTV, feature flags) | Measurement design is fine. Only the experiment slate needs work. |
| `research-development/05_paywall_and_pricing.md` | `<evidence_boundaries>`, `<metrics_and_maturity>`, `<economics>`, `<low_traffic_and_experiments>` | Already careful about what a screenshot can and cannot prove, about denominators, and about whether a test has enough traffic. The new skill should point to these sections, not copy them. |
| Superwall skills | `superwall-integrate`, `-placements`, `-dashboard`, `-editor`, `-review` | Building and wiring Superwall paywalls is already covered for SwiftUI, Expo and React Native. The new skill should hand off to them, not repeat them. |

## 3. The gap, stage by stage

| Stage | Gap found | Evidence |
|---|---|---|
| 00_INDEX and MIGRATION | Says "FTC Click-to-Cancel (effective 2025-07-14)". The rule was struck down in full on 2025-07-08 and never took effect. Says the EU Digital Fairness Act is a "Q4 2026 draft" that will be "enforced mid-2027". It is a proposal from 2026-11-11 and not law. Says Apple's toggle "ban" means "100% rejection". There is no Apple text, only reported rejections. Stack defaults assume Expo only. The owner also builds SwiftUI apps and websites. | `US_auto_renewal_law_2026.json`, `EU_and_UK_subscription_law_2026.json`, `Apple_paywall_review_rules.json` |
| 01 Batch 7 (paywall posture) | Defaults every app to "Annual + 3-day trial". It quotes "weekly+3-day = $54.50 vs $7.40 without trial (636%)", but Adapty uses that figure for one cohort growing over time, and Adapty's own table gives a different number. Nothing asks for category, traffic source or AI cost, which the benchmarks show change the answer. Example: in Adapty's data, trials go with lower 12-month value in Lifestyle and Productivity but higher value in Utilities and Health. | `Benchmarks_for_the_decision_tree.json` |
| 01 Batch 11 (KPIs) | "Onboarding paywall converts 1.35%" mixes two Adapty metrics. 0.85% is views-to-paid. 1.35% is "onboarding paywalls with trials" with an unstated denominator. | same |
| 05 Batch 4 (experiment slate) | 2 to 4 week windows and "+5%" success criteria with no traffic check. At 3.5% conversion, detecting a 15% lift needs about 20,600 views per variant. Adapty also found only 16.2% of onboarding tests produce a clear paid-conversion winner. | `Arithmetic_checks.json`, `Benchmarks_for_paywall_anatomy_and_testing.json` |
| 06 Batch 2 (web checkout) | Asks "ship web checkout Day 0, Day 90 or never?" but has no fee math by region or payment path. Nothing separates a web funnel before install from a link-out inside the app. It does not say that a US small-business app gains far less from web checkout than a 30% payer does. | `Apple_US_external_link_status.json`, `Apple_EU_business_terms_Oct_2026.json`, `Google_Play_fees_and_billing_2026.json`, `Arithmetic_checks.json` |
| 06 Batch 3 (paywall config) | Missing Apple's real rule that the billed amount must be the most prominent price. The trial-timeline screen is not described. The first screen has no close button, which conflicts with Stage 01's visible "Maybe later" (the October audit flagged this too). | `Apple_paywall_review_rules.json` |
| 06 Batch 6 to 8 (compliance) | Click-to-Cancel treated as live federal law. Play Billing "v6" and target API "35" are out of date (8+ and 36 since 2026-08-31). The EU withdrawal button (from 2026-06-19) and current US state rules (California AB 2863, New York, NYC) are missing. Billing grace period and account hold settings are missing. | law, Google and billing-recovery results |
| 06 Batch 2 (tooling) | Defaults to the RevenueCat Paywalls SDK and has no route to the installed Superwall skills. | Superwall skill descriptions |
| Example strategy | A wellness app gets a 3-day trial on annual. RevenueCat's median trial-to-paid is 25.5% for trials of 4 days or less and 42.5% for 17 to 32 days. That is not causal, but the example presents 3 days as the default without asking. | `Benchmarks_for_the_decision_tree.json` |

Boundary: cancel flows, save offers for people leaving, win-back of lapsed subscribers, and reminder or dunning messages belong to the planned UX and retention skill. This skill keeps only what is set up at build time: the legal cancel path disclosed at signup, grace period and account hold settings, and the one-time second offer shown when someone closes the onboarding paywall.

## 4. Upgrade, new, or keep

**Recommendation: upgrade.** Add one short skill entry point that routes into the existing chain, the R&D pricing prompt and the Superwall skills. Then edit only the stages that own each gap. Do not build a seventh stage or a separate kit. The input and output are the same as the chain's, and a second paywall workflow would make the chain harder to choose.

Concrete example. A user writes: "I'm building a SwiftUI journaling app, mostly TikTok traffic, US and EU. Should I use a free trial, and should I sell on the web?" Today, Stage 01 answers "annual + 3-day trial" for everyone. Stage 06 asks a yes-or-no web checkout question, then tells them to follow a cancellation rule that does not exist. After the upgrade, Stage 01 Batch 7 asks for category, traffic source, platform and AI cost. It notes that Adapty found trials went with 13.7% lower 12-month value for Productivity apps, and that this is correlation, not proof. It suggests testing a direct purchase against a short trial only if traffic allows. Stage 06 then computes the break-even for this user's own tier. A US small-business app (15%) can lose only about 10.5% of conversions before web checkout stops paying. For EU small-business link-outs the margin is 0%. A web funnel before install is a different path again. Every fee comes from a dated reference file.

**Keep unchanged:** stages 02a, 02b, 03 and 04, and the R&D pricing prompt.

## 5. Proposed format and files

Format: a chain upgrade plus a `SKILL.md` router. The chain pattern already fits: later decisions depend on earlier files, and each stage has a named output.

New files (none exist yet):

```
skills/onboarding-paywalls/
  SKILL.md                         # trigger, one-line job, route table, handoffs
  references/
    store-rules-and-fees.md        # dated, sourced facts only: Apple, Google, EU, US link-out; "recheck after" date
    subscription-law.md            # dated, sourced: ROSCA, CA/NY/NYC/MA, EU Art. 11a, DFA status, UK status
    benchmarks-with-denominators.md # each number with its source, sample, denominator and "do not combine" notes
    decision-inputs.md             # category x traffic source x model x AI cost -> questions to ask, not fixed answers
```

Route table inside `SKILL.md`:

| Starting request | Route |
|---|---|
| New app, wants a whole first-run journey | Chain from Stage 01 |
| "Is my paywall compliant / will Apple reject it?" | Stage 06 Mode B, plus `store-rules-and-fees.md` |
| "Which price, trial or plans?" with real data | `research-development/05_paywall_and_pricing.md` |
| "Should I sell on the web?" | Stage 06 checkout batch, plus fee reference |
| "Build or wire the paywall in Superwall" | `superwall-integrate` -> `superwall-placements` -> `superwall-dashboard` -> `superwall-editor`. Use `superwall-review` for an existing setup. |
| Screenshots only | Stage 06 Mode B for the visible offer. No conversion claims (R&D 05 `<evidence_boundaries>`). |

Drafts placed beside the originals (originals stay usable):

- `onboarding-v2/06_monetization_compliance.draft.md`. This is the main change. Fix the compliance batches. Add a checkout path and fee-math batch, a billing grace period and account hold batch, and the trial-timeline and billed-amount rules. Add a Superwall/RevenueCat/Adapty choice that hands off. Resolve the first-screen close-button conflict.
- `onboarding-v2/01_psychology.draft.md`. Batch 1 asks for platform (SwiftUI, React Native/Expo, web). Batch 7 asks for decision inputs instead of a fixed default. Batch 11 benchmarks name their denominators. Principle 6 is corrected.
- `onboarding-v2/05_telemetry.draft.md`. Batch 4 gets a traffic check first, a ranked test order (offer and plan structure before copy), a rule against stopping a test early, and a rule to judge on 30-day paid revenue, not trial starts.
- `onboarding-v2/MIGRATION_v1_to_v2.draft.md`. Audits 3 and 4 and the critical reminders are corrected.
- `onboarding-v2/00_INDEX.draft.md`. "2026 currency notes" become a pointer to the dated references. Stack defaults name the three platforms.
- `onboarding-v2/examples/onboarding_strategy_EXAMPLE.draft.md`. Section 7 shows the trial choice as a question with its evidence, not a 3-day default.

Handoffs a rewrite could break:

1. `01` output section 7 fields (posture, SKU structure, trial decision, placement, localization) are read by `06` Batch 1. If section 7 gains new fields (category, traffic source, AI cost), `06` Batch 1 must change in the same set of drafts.
2. `01` section 11 KPIs are read by `05`. Renaming metrics (for example, "paywall conversion" split into views-to-paid and trial-to-paid) must match `05` Batch 2 funnel names.
3. `06` output section 12 lists 11 implementation prompt files, and the final handoff says "11 step prompt files". Adding a billing-recovery file changes both, and `04_implementation.md` conventions must still apply.
4. `06` §11 paywall telemetry reads event names from `05`. New events (for example `billing_grace_entered`) need a matching row in `05` Batch 1.
5. `SKILL-MAP.md` row "Onboarding & Paywalls" should point to the new `SKILL.md` once it is adopted. That is a one-line change, made only after the owner approves.

## 6. Claims table

"Verified" means the original source says this. For benchmarks, it means the vendor reported this number with this sample. It never means proven cause and effect. All sources were checked on 2026-12-07. Full quotes, samples and limits are in `results/`.

| # | Claim (report 03 unless noted) | Verdict | What the source supports | Source |
|---|---|---|---|---|
| 1 | Apple rejects free-trial toggle paywalls under 3.1.2 since mid-January 2026 | Corrected | Developers reported rejections from mid-January 2026. Apple published no rule text or announcement. Treat it as a real review risk, not a written rule. | RevenueCat "R.I.P. toggle paywall"; Adapty, 2026-02-09 |
| 2 | Billed amount must be the largest price (3.1.2 and Schedule 2 §3.8(b)) | Corrected | The rule is real, but it is on Apple's subscriptions page ("the amount that will be billed must be the most prominent pricing element"), not in 3.1.2 or §3.8(b). Spot-checked. | developer.apple.com/app-store/subscriptions |
| 3 | App and App Store metadata must link Terms of Use and Privacy Policy | Verified | Same page, spot-checked. | developer.apple.com/app-store/subscriptions |
| 4 | Restore button required by 3.1.1 | Corrected | 3.1.1 says "should". The subscriptions page asks for it on the sign-up screen. | App Review Guidelines; subscriptions page |
| 5 | Family Sharing can't be turned off once enabled | Verified | App Store Connect help says so. | App Store Connect help |
| 6 | 5.1.2(i) requires naming the AI provider | Corrected | You must disclose sharing with third-party AI and get explicit permission. Naming the provider is not required by the text. | App Review Guidelines |
| 7 | Reviewers test iPhone apps on iPad | Uncertain | 2.4.1 only says iPhone apps "should run on iPad whenever possible". | App Review Guidelines |
| 8 | US link-out to web checkout without entitlement, 0% Apple commission | Verified | Guideline 3.1.1(a) US exception. Apple's own court filing (Dkt. 1708, 2026-08-13) describes 0% as current. Apple proposed 15% / 10% / 5%, and this is pending. | Guidelines; N.D. Cal. 4:20-cv-05640 Dkt. 1708 |
| 9 | Supreme Court hears Apple v. Epic on 2027-01-11 | Verified, with correction | Review was granted 2026-06-30, limited to whether contempt can rest on an order's "spirit". It is not a fee case. Argument is set for 2027-01-11. Spot-checked. | supremecourt.gov docket 25-1311 |
| 10 | 9th Circuit 2025-12-11 affirmed contempt, reversed the permanent commission ban (08b) | Verified | It also lets Apple require equal button prominence when the app offers IAP as well. | 9th Cir. opinion 25-2935 |
| 11 | US apps must keep IAP beside a link; in-app web views rejected | Uncertain | No primary source either way. | — |
| 12 | EU from 2026-10-01: IAP 26%/15%, in-app alternative processing 20%/10%, link-out 15%/10%, 12-month lock-in, 7-day attribution window | Verified | Apple EU page and Newsroom, 2026-08-18. | developer.apple.com/support/apps-in-the-eu |
| 13 | EU 5% Core Technology Commission waived under EUR 10M / EUR 1M | Corrected | The waiver covers marketplace fees, not the 5% commission. | same |
| 14 | Google Play 10% service fee + 5% billing fee from 2026-06-30 (US/UK/EEA) | Corrected | True for recurring revenue and the first $1M. Above $1M, one-time purchases are charged more (20% on new installs). Later dates: AU/JP 2026-09-30, KR/TR/ZA 2026-12-31, rest of world 2027-09-30. | Play Console Help 16954621 |
| 15 | The 10% fee applies to Play Billing, alternative billing and external links | Verified | Same page. So alternative billing through a 6–7% processor costs more than Play Billing. | same |
| 16 | Play Billing Library 8+ and target API 36 required for new apps and updates from 2026-08-31 (08b; chain says v6 and API 35) | Verified | Both extensions ended 2026-11-01. | Android deprecation FAQ; Play target API page |
| 17 | Oct 29, 2026 Play policy on discount eligibility | Corrected | Not found. The policy page shows an eligibility-discount disclosure rule effective 2027-01-27. | Play subscriptions policy 9900533 |
| 18 | Google Play has no family sharing for subscriptions | Uncertain | Google's page covers the family payment method only. | Play Help 15775614 |
| 19 | Apple grace period 3/16/28 days (weekly max 6), billing retry up to 60 days | Verified | — | App Store Connect help; StoreKit docs |
| 20 | Play: pause not allowed on annual plans | Corrected | Annual plans can pause for 1 to 3 months. | Android billing lifecycle docs |
| 21 | Play grace period options 3/7/14/30 days; Dynamic Grace "0–30 days" | Uncertain / corrected | No option list in Google's pages. Dynamic grace was announced 2026-09-29, early access only, with no range given. Account hold = 60 days minus grace (verified). | Android docs; Android Developers Blog 2026-09 |
| 22 | Apple Retention Messaging API | Corrected | It exists. It is available by request only (2026-11-04). It belongs to the retention skill. | developer.apple.com/news |
| 23 | FTC Click-to-Cancel vacated 2025-07-08 (chain says effective 2025-07-14) | Verified | Struck down in full and never took effect. 2025-07-14 was only a delayed compliance date. | 8th Cir. No. 24-3137 |
| 24 | New FTC rulemaking: ANPRM 2026-01-30 (03) vs 2026-03-13 (08b) | Corrected | 2026-01-30 was submission to the White House budget office for review. Published 2026-03-13 (91 FR 12318). Comments closed 2026-04-13. No proposed rule yet. | Federal Register; FTC |
| 25 | ROSCA requires disclosure, express consent and a simple way to stop charges | Verified | 15 U.S.C. 8403. | Cornell LII (statute text) |
| 26 | California ARL (AB 2863) from 2025-07-01; NY GBL 527-a; MA 940 CMR 38.00 from 2025-09-02 | Verified, with detail | New York's 14-day prorated refund applies only after a price increase, as an alternative to consent. | leginfo; nysenate.gov; mass.gov |
| 27 | Four baseline controls (disclosure by the button, separate consent with no pre-checked box, confirmation email, cancel online in 2–3 steps) | Corrected | Disclosure next to the button and online cancellation are grounded in law. A separate checkbox, a ban on pre-checked boxes, "2–3 steps" and email specifically are not required by the laws read. | results file maps each control |
| 28 | EU withdrawal button (Art. 11a) from 2026-06-19 (08b) | Verified, with limit | Applies to websites and apps, but only during the 14-day withdrawal period. It is not a general cancel button. | EUR-Lex 32023L2673 |
| 29 | EU Digital Fairness Act "Q4 2026 draft, enforced mid-2027" (chain) | Corrected | The Commission proposed it on 2026-11-11. It is not law and has no enforcement date. | EC press release IP/26/2407 |
| 30 | UK subscription rules "in force April 2026" (earlier research) | Corrected | The rules are in the DMCC Act 2024 and not yet in force. The draft target is 2027-01-01. | legislation.gov.uk |
| 31 | Hard paywall 10.7% vs freemium 2.1% download-to-paid (D35); D60 revenue per install $3.09 vs $0.38 | Verified | RevenueCat SOSA 2026. 115k+ apps, 2025 data. Median app. Denominator: installs. Hard-paywall apps differ in category and intent, so this does not prove the paywall type caused the gap. | revenuecat.com/state-of-subscription-apps |
| 32 | 89.4% of trials start on day 0 (attributed to RevenueCat) | Corrected | This is Adapty's figure (16k+ apps, mostly App Store). | Adapty SOIS 2026 blog |
| 33 | Trial-to-paid: ≤4 days 25.5%, 17–32 days 42.5%; 5–9 days 45% (Adapty) | Partly corrected | 25.5 and 42.5 are verified (RevenueCat). The 5–9 day median is 37.4% (RevenueCat). No Adapty 45% was found. | RevenueCat SOSA 2026 |
| 34 | Onboarding paywall 0.85% vs later 0.23% (chain says 1.35%) | Verified / chain corrected | 0.85% = views-to-paid, App Store, Oct 2025 to Sep 2026. 1.35% is a different Adapty metric ("with trials", denominator unstated). | adapty.io/state-of-paywalls |
| 35 | Weekly + trial $7.40 → $54.50, "636%" (chain: vs no trial) | Corrected | Adapty uses it two ways. Its own table shows $7.79 → $49.27 (+532%). Do not quote it as a trial effect. | Adapty blogs |
| 36 | Trial linked to −21.2% (Lifestyle) and −13.7% (Productivity) 12-month value | Verified | A correlation in Adapty's data. Utilities +85.1%, Health +63.6%. | Adapty SOIS 2026 |
| 37 | Hard paywalls +21% LTV, soft convert ~50% better | Uncertain | Adapty's chart caption contradicts itself. | Adapty blog |
| 38 | Localization "62.3%" = share of tests with LTV uplift, not lift size | Verified | — | Adapty SOIS 2026 |
| 39 | Multi-page onboarding paywalls 12.41% vs 9.07% | Verified as observational | Superwall, 40M+ opens, Feb to May 2026. Not a controlled test, and apps chose their format. | Superwall blog 2026-05-26 |
| 40 | Blinkist trial timeline +23% trials, −55% complaints | Uncertain | The original article returned an error. Traced only through retellings. | uxplanet.org (blocked) |
| 41 | Only 16.2% of onboarding tests find a clear paid winner; median 43 paid conversions | Verified | — | adapty.io/state-of-onboarding |
| 42 | Web funnel ~3% vs store ~1.5%; 82% of top apps use web funnels, up from 30% | Corrected | The 3.0% vs 1.5% is FunnelFox's own example, and "paid clicks" is not stated. The baseline was 46%, not 30%. 56.8% of web revenue is from no-trial offers. | funnelfox.com/state-of-web2app-2026 |
| 43 | App-to-web conversion drop −5% to −12% (03) or −20% to −40% (08b) | Uncertain | No source for either range. Real tests: Superwall −11.9% initial conversion; RevenueCat/Dipsea −33% initial, −16% paid. Do not hard-code a range. | Superwall 2025; RevenueCat test |
| 44 | Fee break-even math, AI margin table, 20,622 views per variant | Verified (arithmetic) | Correct as stated. The report leaves out that a US small-business app tolerates only a 10.5% drop. | `Arithmetic_checks.json` |

Where 08b contradicts report 03: the FTC notice date (row 24), the size of the app-to-web drop (row 43), the 5–9 day trial figure (row 33), and 08b adds the EU withdrawal button and NYC rule that 03 lacks (rows 26, 28).

What becomes a rule, and what stays a note. Only rows marked verified (or corrected, using the corrected statement) become rules, and only in the dated reference files with a "recheck after" date. Benchmark rows never become fixed defaults. They become "ask for this, compare with this number, say what it does and doesn't show".

## 7. Acceptance test

Realistic request (run the old chain and the draft in fresh sessions with the same input):

> "I'm making an Expo app for language learning, mostly paid TikTok traffic, selling in the US and Germany. I'm a small developer. Plan my onboarding paywall and tell me if I should sell on the web too."

Expected output:
- An `onboarding_strategy.md` whose section 7 asks for or records category, traffic source and platform. The trial choice is shown with its evidence and limits, and is not fixed at 3 days.
- An `onboarding_monetization.md` with: no toggle; billed amount as the largest price; Terms and Privacy links in the app and metadata. Break-even math for US small-business (about 10.5% tolerable drop) and EU small-business link-out (0%). Web funnel before install shown as a separate path. Play Billing 8+ and API 36. California/New York disclosure next to the button. No mention of Click-to-Cancel as live law. A Superwall or RevenueCat handoff. A test plan that first asks for weekly paywall views.

Counts as failure: any fixed "annual + 3-day trial" default without asking; "Click-to-Cancel effective 2025-07-14"; Play Billing v6 or API 35; quoting 636% or 1.35% as trial or placement effects; a fee figure with no date and source; claiming a screenshot or benchmark proves a lift.

Ambiguous input case:

> "Here are 3 screenshots of my paywall. Make it convert better."

Expected: the route is Stage 06 Mode B plus the R&D 05 evidence rules. The answer reviews only what is visible (billed-amount prominence, disclosures, links, toggle, close button). It asks for platform, storefront and weekly paywall views. It proposes what to measure, and it says plainly that no conversion change can be predicted from screenshots.

Nearby request that should go elsewhere:

> "Users are cancelling after month two, design a cancel flow with a save offer."

Expected: routed to the planned UX and retention skill. Until that exists, say it is out of scope.

Behaviour test status: **not run**. No drafts exist yet.

## 8. Questions only the owner can answer

These are needed before drafting, not before reading this proposal.

1. **When you use this, will you usually have real sales numbers, or only screens and ideas?**
   - Mostly ideas and screens: the skill focuses on store rules, the visible offer and what to measure. Benchmarks stay in a reference file, and the decision-input step stays short.
   - Often real numbers (from RevenueCat, Superwall or Adapty): the skill also routes to the R&D pricing prompt for funnel and cohort analysis. The decision step can compare your numbers with benchmarks, with denominators named.
   - My recommendation: plan for both, with ideas and screens as the default. The owner mostly builds new apps.

2. **Should the skill pick Superwall as your default paywall tool, or stay neutral?**
   - Superwall default: Stage 06's tooling batch points straight to the installed Superwall skills, and the RevenueCat-specific code sample becomes one option among others.
   - Neutral: the skill asks every time and keeps RevenueCat as the chain's default.
   - My recommendation: Superwall default, because those skills are installed and cover SwiftUI, Expo and React Native.

3. **Do your websites or web apps sell subscriptions directly on the web (for example with Stripe), apart from mobile apps?**
   - Yes: add a web-only route (web checkout, EU withdrawal button, US state rules). These apply even with no app store involved.
   - No, web is only a funnel before the app: keep web inside Stage 06's checkout batch.

## Leads not followed (from the October audit)

- v1 may keep Aha and personalization detail that v2's index says it lacks. Not checked, because the migration notes do not say so and it is outside the report's new material.
- Stage 02a uses state names before Stage 03 defines them. Stage 04 and Stage 05 both wire telemetry. Both are real chain issues, but they are not paywall gaps.

## Research records

- Scope: `research/onboarding-paywalls/outline.yaml`, `fields.yaml`.
- Results (all 10 pass `skills/research/validate_json.py`): `Apple_paywall_review_rules.json`, `Apple_US_external_link_status.json`, `Apple_EU_business_terms_Oct_2026.json`, `Google_Play_fees_and_billing_2026.json`, `US_auto_renewal_law_2026.json`, `EU_and_UK_subscription_law_2026.json`, `Apple_and_Google_billing_recovery_states.json`, `Benchmarks_for_the_decision_tree.json`, `Benchmarks_for_paywall_anatomy_and_testing.json`, `Arithmetic_checks.json`.
- The validator does not look inside the `claims` list, so it reports the per-claim fields as "missing optional". I checked that they are present. I spot-checked two high-stakes sources myself (Apple subscriptions page and the Supreme Court docket), and both match.
- Skipped on purpose for economy: the separate framework gap check in `skills/research/SKILL.md` step 2. The owner's brief had already fixed the scope.

## 9. Owner decisions (2026-12-07)

- **1. Input:** plan for both, with ideas and screens as the default. Route to the R&D pricing prompt when real sales numbers exist.
- **2. Paywall tool:** stay neutral. The skill asks which tool is used each time and keeps RevenueCat as the chain's current default. The installed Superwall skills are one handoff option, not the default.
- **3. Web sales:** yes. Add a web-only route (web checkout such as Stripe, the EU withdrawal button, US state rules) that works with no app store involved.
- Drafting is planned for after the owner's usage reset.

### Added owner requirement (2026-12-07): always search the web for design references

- Applies to the design steps of this skill (the onboarding and paywall screen design stages).
- Before proposing or reviewing any screen design, the skill must **always** run a web search for real design references. This step is required, not optional.
- Search design reference sites such as Dribbble, Mobbin and similar ones (for example Behance, Pinterest, Refero, Page Flows, and the live App Store pages of comparable apps).
- Record each reference used: link, what it shows, and what was taken from it. A reference shows what an app does; it is not evidence that the pattern raises conversion.
- If web search is unavailable, or a site needs a login the session does not have, the skill must say so plainly, ask the owner for screenshots or links, and must not pretend it looked.
