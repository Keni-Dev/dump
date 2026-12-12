> **Draft note (2026-12-11).** This is a draft copy of `00_INDEX.md`. It is a full copy with only the corrections listed here, from `research/growth-marketing/PROPOSAL.md` (sections 4 and 5, and the owner decisions at its end). Nothing else was restyled, reordered or shortened. The original stays in use until the owner adopts this draft.
>
> Changes:
> 1. Kept from the earlier draft: the "Video scripts" pointer line under the chain diagram.
> 2. Hand-off to the never-built `growth-marketing/` chain replaced with a pointer to the `growth-and-marketing` skill: opening paragraph, diagram box 05, "Hand-off downstream" list, pipeline diagram.
> 3. Success stories: names kept, money figures removed, label "a story, numbers unchecked, not a target" added: Track A and Track B lines of "The Spine", the "Practitioners" line and the "Case studies" line of the research base. "Maker of the Year 2026" marked "year not confirmed".
> 4. Track C line: the "$66/wk" spend figure removed (one founder's account, not a target).
> 5. "2026 currency" note, five corrections: App Review "7-30 days" (no source; Apple's own figures added); Cal AI (Apple cited 3.1.1, 3.1.2(c) and 5.6, not §5.4); FTC Click-to-Cancel (struck down 2025-07-08); Spark Ads "69% / 30-40%" (no TikTok source); "$150-350 per video" (not confirmed).
> 6. Diagram: "100-char keywords" is now "100-byte"; the Cal AI line in box 02; the creator price and Spark Ads lines in box 04. A new line under the diagram, "Corrections inside the diagram", carries the sources, because a diagram line has no room for them.
> 7. "Compliance" line of the research base: Click-to-Cancel, Cal AI §5.4 and "TestFlight paid-ad ban" corrected or marked "not confirmed".

# Launch — Master Prompt Chain

A 5-stage chain of AI personas that takes a payment-validated, designed, onboarding-architected MVP and produces a complete, **2026-current**, hybrid-doctrine (Pat Walls + Marc Lou + Adam Lyttle 2026), anti-AI-slop launch — pre-launch infrastructure, App Store + Play Store submission, waitlist activation, publicity + UGC + Spark Ads, 24-72hr war room. Hands off to the [`growth-and-marketing`](../growth-and-marketing/SKILL.md) skill for getting users after launch (the `growth-marketing/` chain named in earlier versions was never built; changed 2026-12-11), and to the (still-to-be-built) `monetize-optimize/` and `retain/` chains.

> **The Spine.** A 3-track decision tree picks the founder's launch path:
> - **Track A (Marc Lou audience-leveraged)** if founder has >1k followers in any channel — Twitter-first + PH supplement + cross-post to HN/Reddit + the ShipFast launch as the example (a story, numbers unchecked, not a target; money figure removed 2026-12-11, `research/growth-marketing/PROPOSAL.md` row 45).
> - **Track B (Pat Walls content-first)** if magic moment is screen-recordable + 3-word-rule passes — pretend product exists → TikTok demo until viral hit (≥50K views with build-this comments) → 5-day MVP sprint → launch (Pushscroll pattern, Cal AI pattern: each a story, numbers unchecked, not a target; money figures removed 2026-12-11, `research/growth-marketing/PROPOSAL.md` rows 40 and 44).
> - **Track C (Adam Lyttle 2026)** if mobile + niche keyword sweet spot + post-June-2025-ASO-nerf reality — ASO foundation + Apple Search Ads day-of-approval (exact-match → search-suggestion-slot hijack; the "$66/wk" spend figure was removed 2026-12-11: it is one founder's account, not confirmed, check before relying on it, not a spend target; `research/growth-marketing/PROPOSAL.md` section 5) + viral mechanics built INTO the app + Meta paid flywheel + sustained 90-day download velocity (not 72hr burst).
>
> Kill gates between each path. Mid-cycle switch allowed if signal doesn't manifest in first 7 days.

> **2026 currency.** Apple App Review time: the "7-30 days in Mar 2026" figure has no source (not confirmed, check before relying on it); Apple says it typically reviews at least 50% of submissions in under 24 hours and 90% in under 48 hours, and incomplete submissions can take longer (https://developer.apple.com/distribute/app-review/, checked 2026-12-11) — still submit the binary 10+ days pre-launch to leave room for a rejection and a second review. Privacy Manifests mandatory (auto-reject if missing). Cal AI April 2026: Apple briefly removed the app citing Guidelines 3.1.1, 3.1.2(c) and 5.6 (billing and paywall), not §5.4 (TechCrunch 2026-04-21, https://techcrunch.com/2026/04/21/apples-cal-ai-crackdown-signals-its-still-policing-the-app-store/, checked 2026-12-11); that AI-health wording triggers §5.4 review is not confirmed, check before relying on it. Apple Guideline 3.1.2 toggle-paywall ban (2026-01). FTC Click-to-Cancel: the federal rule was struck down on 2025-07-08 and never took effect; ROSCA and state and city laws still apply (8th Circuit No. 24-3137, https://ecf.ca8.uscourts.gov/opndir/25/07/243137P.pdf, checked 2026-12-07; see `../onboarding-paywalls/references/subscription-law.md`). EU DFA Q4 2026 draft dark-pattern audit. Google Play Target API 36 (Aug 31 2026 deadline). Closed Testing 12-tester / 14-day gate. RevenueCat 2026: hard paywalls 5x trial conversion (10.7% vs 2.1% by Day 35); iOS = 77% of new sub-app launches. Adapty 2026: weekly+3-day-trial = $49.27 / 12mo LTV; 636% LTV gap worst-vs-best paywall. TikTok Spark Ads: the "69% more conversions / 30-40% lower CPA" figure has no TikTok source (not confirmed, check before relying on it; TikTok's Spark Ads page, https://ads.tiktok.com/business/en-US/inspiration/solution/Spark%20Ads, checked 2026-12-11). UGC creator rates: the "$150-350 per video" figure could not be confirmed (the Collabstr report, https://collabstr.com/2026-influencer-marketing-report, would not open on 2026-12-11): not confirmed, check before relying on it, not a target. GummySearch shutdown 2025-11-30 (Reddit API revocation reshaped pain-mining). TechCrunch impersonator surge Mar 2026.

> **Solo-dev-first.** Every prescribed pattern includes `solo_dev_feasibility` (same_day / 1_week / 1_month / requires_team). Mobile + web with explicit branching per stage.

> Each prompt file is a **system prompt** you paste into a new AI conversation. Output of one stage becomes input to the next.

> **Strict chain integration.** This chain runs AFTER validating-app-ideas/, emotional-design v2/, and onboarding-v2/ chains complete. 01 LaunchCraft Mode A requires the full upstream artifact stack. Mode B (greenfield) discovery batches replicate the missing Q&A.

---

## The Chain

```
[VerdictCraft GO from validating-app-ideas/07]
  ↓ emotional-design v2 chain
  ↓ onboarding-v2 chain (PsychCraft → ClaudeDesign/Stitch → FlowCraft → OnboardBuild → FunnelCraft → GateCraft)
  ↓
┌──────────────────────────────────────────────────────────┐
│ 01 — LaunchCraft (Overall Strategy + 3-Track Decision)   │
│ produces: launch_strategy.md                             │
│ - 3-track pick (Marc Lou / Pat Walls / Adam Lyttle 2026) │
│ - Channel sequencing (PH + HN + Reddit + TikTok + X +    │
│   press + UGC + Spark Ads)                               │
│ - Timeline: T-minus-30d, T-minus-10d (binary submit),    │
│   T-minus-1d, launch hour 0, hours 1-6, 6-24, 24-72,     │
│   T-plus-7d, T-plus-30d                                  │
│ - Mid-cycle switch criteria (when to change tracks)      │
│ - Solo-dev calibration + founder archetype voice         │
└──────────────────────────────────────────────────────────┘
        │
        ▼
┌──────────────────────────────────────────────────────────┐
│ 02 — StoreCraft (App Store + Play Store Submission)      │
│ produces: store_listing.md                               │
│ - Apple: ASO title+subtitle+100-byte keywords (Lyttle    │
│   90/10 rule), Privacy Manifests audit, Mar 2026 review  │
│   queue (10-day buffer), Custom Product Pages per        │
│   acquisition source, In-App Events for keyword ranking, │
│   Apple Search Ads exact-match day-of-approval campaign  │
│ - Play: Target API 36 (Aug 31 2026), Closed Testing      │
│   12-tester/14-day gate, Listing Experiments, Data       │
│   Safety, content rating                                 │
│ - Apple §5.4 AI-health metadata audit (Cal AI Apr 2026   │
│   removal cited 3.1.1, 3.1.2(c), 5.6 — not 5.4)          │
│ - iOS-first vs Android+14d sequencing                    │
└──────────────────────────────────────────────────────────┘
        │
        ▼
┌──────────────────────────────────────────────────────────┐
│ 03 — WaitlistConvertCraft (Stage 04/05 → Launch-Day)     │
│ produces: waitlist_activation.md                         │
│ - Pre-built waitlist as 60%+ of PH launch-day traffic    │
│ - 200+ first-hour supporters queued                      │
│ - Stage 05 PayCraft paying-cohort onboarding sequence    │
│ - Email retention (Loops 5-emails-2-weeks, Day-0 trial   │
│   cancellation <55%)                                     │
│ - Discord + Tally Day-Zero demand capture                │
│ - Founding-member discount activation                    │
└──────────────────────────────────────────────────────────┘
        │
        ▼
┌──────────────────────────────────────────────────────────┐
│ 04 — PublicityCraft (Press + Podcast + Newsletter + UGC) │
│ produces: publicity_plan.md                              │
│ - Cold press email discipline (TechCrunch impersonator   │
│   defense Mar 2026)                                      │
│ - Podcast outreach (My First Million, Indie Hackers,     │
│   Starter Story, Lenny's, Build Your SaaS)               │
│ - Niche newsletter sponsorships (Beehiiv + SparkLoop,    │
│   sub-$500 single-blast, 5K-20K subs > 100K generalist)  │
│ - Influencer/Micro-creator UGC pipeline (Mau Baron       │
│   pattern: price not confirmed, 10-30 creators, top 10%  │
│   → Spark Ads)                                           │
│ - TikTok Spark Ads (the "69% / 30-40%" figure has no     │
│   TikTok source: not confirmed)                          │
│ - Marc Lou Twitter-first launch thread                   │
└──────────────────────────────────────────────────────────┘
        │
        ▼
┌──────────────────────────────────────────────────────────┐
│ 05 — LaunchDayWarRoomCraft (24-72hr Runbook + Dashboards)│
│ produces: launch_day_runbook.md                          │
│ - Stack: Sentry + Crashlytics + LaunchDarkly/Unleash     │
│   killswitch + RevenueCat live + PostHog + PocketHog     │
│ - 24-72hr runbook: <30min comment reply, hotfix templ.,  │
│   double-shift schedule (US PST + EU/IN co-pilot)        │
│ - Real-time dashboard: signups/min, source breakdown,    │
│   AI_plan_reveal_completed, paywall_views, crash-free %, │
│   1-star alerts                                          │
│ - Negative-feedback playbook (acknowledge → DM → fix     │
│   → public reply with screenshot)                        │
│ - 10-item launch anti-pattern audit (constitutional      │
│   refusal list — item 53)                                │
│ - Founder burnout mitigation                             │
│ - Hand-off to monetize-optimize/ and retain/ chains and  │
│   the growth-and-marketing skill                         │
└──────────────────────────────────────────────────────────┘

Stages 02, 03, 04 can run partial-parallel after 01 locks
the track. Stage 05 is the launch-day execution layer that
inherits from all prior stages.
```

**Video scripts:** for the script of a TikTok, launch trailer, store preview or paid ad, see the [`app-story-scripts`](../app-story-scripts/SKILL.md) skill.

**Corrections inside the diagram (2026-12-11):** the Apple keyword field is 100 bytes, not 100 characters (https://developer.apple.com/help/app-store-connect/reference/app-information/app-information); the Cal AI April 2026 removal cited Guidelines 3.1.1, 3.1.2(c) and 5.6, not §5.4 (TechCrunch 2026-04-21, https://techcrunch.com/2026/04/21/apples-cal-ai-crackdown-signals-its-still-policing-the-app-store/); the "$150-350/video" creator price and the Spark Ads "69% / 30-40%" figure are not confirmed, check before relying on them (see the "2026 currency" note above); the growth hand-off now points to the [`growth-and-marketing`](../growth-and-marketing/SKILL.md) skill. All checked 2026-12-11.

---

## File Catalog

| # | File | Persona | Deliverable | Lines |
|---|---|---|---|---|
| — | `00_INDEX.md` | (this file) | Chain overview + diagram + research base | — |
| 01 | `01_launch_strategy.md` | **LaunchCraft** | `launch_strategy.md` (3-track decision tree, channel sequencing, timeline, mid-cycle switch) | ~500 |
| 02 | `02_store_listing.md` | **StoreCraft** | `store_listing.md` (Apple 2026 + Play 2026 + Privacy Manifests + ASO + Apple Search Ads + Custom Product Pages + Apple §5.4 audit + iOS-first sequencing) | ~550 |
| 03 | `03_waitlist_activation.md` | **WaitlistConvertCraft** | `waitlist_activation.md` (Stage 04/05 → launch-day, 200+ first-hour supporters, email retention, Day-Zero demand capture) | ~400 |
| 04 | `04_publicity_outreach.md` | **PublicityCraft** | `publicity_plan.md` (press + podcast + newsletter + influencer/UGC + Spark Ads + Marc Lou Twitter-first) | ~500 |
| 05 | `05_war_room_runbook.md` | **LaunchDayWarRoomCraft** | `launch_day_runbook.md` (war-room stack, 24-72hr runbook, real-time dashboard, negative-feedback playbook, 10-item anti-pattern audit, founder burnout mitigation, downstream hand-off) | ~600 |

---

## How to Use

**Sequential (default).** Run 01 → 02 → 03 → 04 → 05 in order. Each stage produces a load-bearing markdown document that the next stage consumes.

**Strict chain integration.** Mode A requires the full upstream artifact stack from validating-app-ideas + emotional-design v2 + onboarding-v2 chains:
- `bias_audit.md` (Stage 01 BiasCraft)
- `idea_landscape.md` (Stage 02 ScoutCraft)
- `jtbd_synthesis.md` (Stage 03 MomCraft)
- `pretotype_plan.md` + `landing_brief.md` + `content_test_brief.md` (Stage 04 SmokeCraft)
- `wtp_validation.md` + `checkout_brief.md` (Stage 05 PayCraft)
- `mvp_blueprint.md` + `execution_prompts/*.md` (Stage 06 ShipCraft)
- `validation_verdict.md` (Stage 07 VerdictCraft — must be GO)
- `emotional_strategy.md` + `emotional_spec.md` (v2 emotional-design chain)
- `onboarding_strategy.md` + `onboarding_architecture.md` + `onboarding_telemetry.md` + `onboarding_monetization.md` (onboarding-v2 chain)

**Mode A/B/C/D operating modes** (mirroring validating-app-ideas):
- **Mode A — Chained from full upstream** (best signal, fewest batches)
- **Mode B — Greenfield** (discovery batches replicate needed upstream Q&A)
- **Mode C — Audit existing launch** (diagnose what's missing)
- **Mode D — Post-flop autopsy** (Marc Lou doctrine + harvest)

**Hand-off downstream.** Stage 05's `launch_day_runbook.md` + first-72hr metrics flow into:
- `monetize-optimize/` chain (paywall A/B, pricing power, win-back, cohort monetization)
- the [`growth-and-marketing`](../growth-and-marketing/SKILL.md) skill (choosing a channel, paid ads, creators, communities, measuring; replaces the never-built `growth-marketing/` chain, changed 2026-12-11)
- `retain/` chain (push, email, in-app, loyalty)

So the full pipeline from raw idea to sustained revenue:

```
[raw idea]
  → BiasCraft → ScoutCraft → MomCraft → SmokeCraft → PayCraft → ShipCraft → VerdictCraft
  → [if GO]
    → emotional-design v2 chain
    → onboarding-v2 chain
    → LAUNCH CHAIN (this)
    → monetize-optimize chain
    → growth-and-marketing skill
    → retain chain
```

---

## Research Base

The historical collection lists 60 items under `.agents/research/launching-apps/results/*.json`. This copy does not include that folder. Verify each claim against an accessible original source before using it. Each prompt cites items by id (e.g., "per item 21 (PH 12:01 AM PST timing)"). The research is grounded in:

- **YouTube sources:** Chris Raroque "Things I ALWAYS Do Before Launching New Apps" (item 1-7 infrastructure playbook); Adam Lyttle "$1.19M App Process Part 3" + "The app store is changing in 2026" (item 8-15 + 34 ASO doctrine + viral pivot); Tuomas Kivioja "My App Failed - Brutal 6 Months" (item 52 failure post-mortem genre)
- **Practitioners:** Marc Lou (ShipFast; Maker of the Year, year not confirmed, check before relying on it — items 38, 46, 58); Pieter Levels (Photo AI — Track A reference); Pat Walls (Pushscroll from 1 TikTok — items 32, 59); Mau Baron (3-day AI app + UGC + Spark Ads — items 35, 42); Adam Lyttle (App Store portfolio, 1.7M+ downloads, 2026 ASO-nerf pivot — items 8-15, 34, 54); Greg Isenberg (Late Checkout, ACP); Justin Welsh (5-12-3 audience building); Chris Raroque (4-apps 100% profitable infrastructure). Each named result on this line is a story, numbers unchecked, not a target (money figures removed 2026-12-11; several were wrong or had no source, `research/growth-marketing/PROPOSAL.md` rows 40-50)
- **Case studies:** Marc Lou ShipFast (item 58); Pushscroll (item 59); Cal AI → MyFitnessPal Mar 2026 exit (item 60); Lovable — each a story, numbers unchecked, not a target (money figure removed 2026-12-11)
- **Platform docs:** Apple Developer / App Review Guidelines / WWDC, Google Play Console, Product Hunt 2026 launch playbooks (LaunchList, innmind, dev.to iris1031, Marc Lou newsletter), Hacker News Show HN documentation
- **Reports:** RevenueCat State of Subscription Apps 2025/2026, Adapty State of In-App Subscriptions 2026, AppFigures / Apptweak / Sensor Tower / Phiture 2026
- **Compliance:** FTC Click-to-Cancel rule (struck down 2025-07-08, never in force; ROSCA and state and city laws still apply — 8th Circuit No. 24-3137, checked 2026-12-07), EU Digital Fairness Act Q4 2026 draft, Apple Guideline 3.1.2 toggle-paywall ban (2026-01), Apple §5.4 (the Cal AI April 2026 removal cited 3.1.1, 3.1.2(c) and 5.6, not §5.4 — TechCrunch 2026-04-21, checked 2026-12-11), COPPA 2026-04-22 deadline, Apple Privacy Manifests, TestFlight paid-ad ban (not found in the App Review Guidelines last updated 2026-10-16: not confirmed, check before relying on it — https://developer.apple.com/app-store/review/guidelines/, checked 2026-12-11)
- **Tooling 2026:** Framer + Formspark / Carrd / Lovable / Bolt / v0 (landing); PostHog / Plausible / Fathom (analytics); Canny / FeedBear (feedback); Loops / Resend / Postmark / Beehiiv (email); Sentry + Crashlytics + LaunchDarkly/Unleash (war room); RevenueCat / Adapty (mobile subscription); PocketHog (mobile dashboard); AppFigures / Apptweak / Sensor Tower / Mobbin / Refero / App Radar / ASOMobile / Astro (ASO + competitor intel); Apple Search Ads / Meta Ads / TikTok Ads / Google Ads (paid acquisition); TikTok Spark Ads (UGC scaling)
