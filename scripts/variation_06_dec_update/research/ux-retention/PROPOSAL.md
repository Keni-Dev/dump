# Proposal: UX psychology and retention skill

Date: 2026-12-08. Status: proposal only. Nothing is drafted and no existing file was changed outside `research/ux-retention/`.

Working copy: the source collection at `/Users/keni/Downloads/MAIN PROMPTSSSS` (top-level `master-prompts/`, `research/`, `skills/`).

## What I read

- The whole of `research/gemini-reports-2026-12/02-ux-psychology-retention.md` (394 lines: benchmark table, behaviour playbook, push and widget section, gamification spec, cancel-flow and dunning and win-back blueprints, law matrix, gap-fill tables, 127-item works-cited list).
- `master-prompts/master-prompt-builder.md`, `master-prompts/SKILL-MAP.md` (row "UX Psychology & Retention"), and `skills/research/SKILL.md`, `skills/research-deep/SKILL.md`, `skills/research/validate_json.py`.
- `master-prompts/research-development/06_data_analysis.md` and `08_prototyping_and_experiments.md`: searched for retention, churn, cohort and experiment rules and read those sections. I did not read every line.
- `master-prompts/v2/01_emotional_discovery.md`: skimmed. Read the sections on peak-end, Hooked, ethical posture and the ban list.
- `research/emotional-design/results/`: the five named files. I read their scope, evidence, regulatory and caveat fields, and source lists.
- `research/master-prompts-audit-2026-10-23/REPORT.md`: the "Retention and customer success" row only, as a lead.
- `research/onboarding-paywalls/PROPOSAL.md` (all) and its results `US_auto_renewal_law_2026.json`, `EU_and_UK_subscription_law_2026.json`, `Apple_and_Google_billing_recovery_states.json` (the claims and limits that touch cancel flows).
- Sibling hand-over notes in the shared notes folder (brand kit, UI visual craft).
- Searched `master-prompts/` for streak, cancel flow, win-back and dunning. Only onboarding-v2 and launch mention them, as one-line fields (see section 2).

## 1. Who will use it, what they give it, what they get back

Someone running a subscription app or website (most often the owner, working alone) gives Claude a retention problem: a cancel flow, failed payments, lapsed users, notifications, a streak idea, or a drop in returning users, with either real numbers or only screens and ideas. They get back a plan or review that fits their platform and region, with store and law limits dated, each claim marked as proven, vendor-reported or only a hypothesis, and a list of what to measure to find out.

## 2. What already exists, and what is worth keeping

The working assumption was "new skill, because the library has only background research here". It holds. I searched `master-prompts/` for the topic. No prompt owns it.

| File | Section worth keeping | Why |
|---|---|---|
| `SKILL-MAP.md` row "UX Psychology & Retention" | Its rule: "Use psychology to form a hypothesis. Ask for cohort or cancellation evidence before claiming an effect on retention." | This becomes the skill's main rule. The research below shows why. |
| `research-development/06_data_analysis.md` | Line 82 (define numerator, denominator, cohort, window for every rate) and line 105 (users vs accounts vs devices, cohort maturity) | These are the exact checks the report's benchmark table fails. The new skill should point to them, not copy them. |
| `research-development/08_prototyping_and_experiments.md` | The sample-size and low-traffic rules (lines 85 to 94) | Most solo apps cannot run a clean retention test. The skill should hand real experiments to this prompt. |
| `v2/01_emotional_discovery.md` | The ethical posture choice (Calm, Adaptive, Engagement) and the "ALWAYS flag DFA exposure for streaks, FOMO, in-app currency, notifications" rule (lines 87 to 98) | The new skill reads this choice as an input, and does not re-ask it. |
| `onboarding-v2/01_psychology.md` | Line 114 (the "Investment" field: plan, avatar or streak) and line 123 (win-back paywall on dismiss) | These stay with onboarding. The retention skill takes over after the first session. |
| `research/emotional-design/results/` | Concept notes only: Hooked loop, SDT, peak-end, ethical boundary, dark patterns | Good for vocabulary. Its numbers need the corrections in section 6. |

Prior emotional-design research. I did not redo its concept work. I did check the numbers it quotes. Its Duolingo "21% retention lift, 4.5x DAU" is a real company claim (traced to the original in section 6) but it comes from many changes together, not from streaks alone. It also says Fogg's model is B = MAT, "later renamed MAP". My check of the 2009 paper found the paper uses "triggers" and the name is MAT. I could not confirm the "MAP" rename from a primary source. Its Fogg ">70% habit completion" figure I did not check.

October audit lead. The audit says the library has no recurring retention work after launch, and `launch/00_INDEX.md` lists a `retain/` chain as "still to be built". The files confirm this. Both agree with a new skill.

## 3. The gap

| What a user needs | What the library does today | Evidence |
|---|---|---|
| Design or review a cancel flow with a save offer | Nothing. Onboarding covers only the one-time "Maybe later" offer on the onboarding paywall. | Search of `master-prompts/` |
| Handle failed payments | Onboarding v2 stage 06 lists grace period settings (build-time). No message sequence, no retry advice. | `Apple_and_Google_billing_recovery_states.json` |
| Win back lapsed users | One line about a win-back SKU, with a "DFA risk" note. The launch index points to an unbuilt chain. | `01_psychology.md` line 123, `launch/00_INDEX.md` |
| Plan notifications, widgets, Live Activities | Nothing. The Hooked notes say what a trigger is. Platform rules are not recorded anywhere. | Search |
| Decide whether a streak helps | Streaks appear as an "Investment" field and as ethical flags. No guide to the evidence, no streak rules. | `01_psychology.md`, `01_emotional_discovery.md` |
| Read a retention benchmark safely | R&D 06 says how to define a rate. No reference numbers. The report supplies a table, and the table is unsafe as written (section 6). | `Retention_benchmarks_with_denominators.json` |

## 4. Upgrade, new, or keep

**Recommendation: new skill, with small pointers added to existing files only after you approve.**

Why not upgrade: the user and the input are different. Onboarding serves a person designing a first-run journey before launch. This skill serves a person with a live product and a leak: someone cancelling, a card failing, someone leaving. No existing stage owns that moment. Adding it to the onboarding chain would make that chain longer and would blur its boundary, which the onboarding proposal already drew. Why not keep: nothing exists to keep.

Concrete example. A user writes: "My SwiftUI journaling app loses people in month two. I want a streak with a flame and a push at 8pm that says 'Don't lose your 12-day streak!'" Today Claude would answer from memory, often with a made-up retention lift. With the skill, Claude would first ask what the app's natural frequency is (journaling may be 3 times a week, not daily), whether any returning-user data exists, and whether users are under 18. It would say a streak is a hypothesis, and cite the real evidence: the Peru study and the "broken streak" study (section 6) show streaks can raise use and that a broken streak can lower later use. It would offer a forgiving design (a pause allowed, no loss-framed copy by default), set a measure (week-4 and week-8 return of users who got the streak versus users who did not), and say it cannot promise a lift.

## 5. Proposed name, format and files

Name: `user-retention` (the folder name `retain/` was promised in the launch index; a plain name like this is easier to say. The owner may prefer `retain`).

Format: a kit with one short `SKILL.md` entry guide that routes by starting request. The routes are independent (a user with a failed-payment problem does not need the streak route), and the references are reusable. There is no chain. Do not build an HTML viewer, since no one needs to browse examples.

```
skills/user-retention/
  SKILL.md                         # trigger, one-line job, route table, evidence ladder, search rule
  references/
    evidence-ladder.md             # proven / vendor-reported / correlation / hypothesis, and how to write each
    persuasion-vs-dark-patterns.md # the line in section 5a, with worked examples
    reference-search.md            # how to search Mobbin, Page Flows and others, what to record
    benchmarks-with-denominators.md # each number with source, sample, year, denominator, "do not combine"
    platform-notifications.md      # iOS and Android push, widgets, Live Activities, Expo notes. Dated, "recheck after"
    cancel-save-winback.md         # cancel flow, pause, discounts, Apple and Google retention tools. Dated
    failed-payments-and-messages.md # dunning order, message consent by region. Dated
    streaks-and-habits-evidence.md # papers and company claims, with limits
```

Route table inside `SKILL.md`:

| Starting request | Route |
|---|---|
| "Design or review my cancel flow / save offer" | `cancel-save-winback.md` + reference search (real cancel flows). Law from the onboarding results. |
| "Card payments fail and people vanish" | `failed-payments-and-messages.md`; grace period settings stay with onboarding stage 06 |
| "Win back people who left" | `cancel-save-winback.md` (win-back part) + message consent |
| "Plan my push notifications / widget / Live Activity" | `platform-notifications.md` + reference search (real notification examples) |
| "Should I add a streak / points / league?" | `streaks-and-habits-evidence.md` + `persuasion-vs-dark-patterns.md` + reference search |
| "Why is retention low? Here are my numbers" | `research-development/06_data_analysis.md`, then this skill's references for what to try. Experiments go to R&D 08. |
| Screens or ideas only | Review what is visible, plan what to measure, make no lift claims |

Handoffs a later edit could break:

1. The onboarding skill's boundary line (cancel path disclosed at signup, grace period settings, one-time second offer). Do not move it. The new skill points to it and never changes it.
2. If the owner later adds "tracked events" for cancel and retention, they must match `05_telemetry.md` event names.
3. `SKILL-MAP.md` row "UX Psychology & Retention" and the launch index `retain/` line should point to the new skill. That is a one-line edit each, made only after the owner approves.
4. `v2/01_emotional_discovery.md` ethical posture (Calm / Adaptive / Engagement) is read as an input. Its names must not change.

### 5a. The line between persuasion and dark patterns the skill will hold

It is a rule the user can check, not a mood. A mechanic is **fair** when all five hold. If one fails, the skill says "not recommended" and says why.

1. **Honest.** What the screen says is true (a streak counts only real actions; "your plan ends Friday" is accurate). No fake urgency, fake counters or invented progress.
2. **Equal exit.** Leaving is as easy as joining, in the same place. A save offer may sit next to a visible Cancel button. It may not replace or hide it. This is the law in California and Colorado, and the onboarding results already verified California's text.
3. **Chosen by the user.** Anything the user built or earned on purpose (a streak, saved history) may be shown as a reminder of value. Loss-framed copy about things the user never chose is out. Notifications and streaks start off or mild by default for under-18s (EU DSA Article 28 guidelines recommend this).
4. **Ignorable.** The user can mute or pause the mechanic without losing the core product. A streak can be paused.
5. **Not aimed at weakness.** No targeting of detected loneliness, addiction patterns or children. Shaming copy ("You missed Tuesday!") is out.

What this line does not say: that persuasion is illegal. Most of it is legal. Only the parts in the law table of section 6 are legal rules. The five tests are the skill's own standard, in the same spirit as the earlier ethical-persuasion research.

### 5b. How the reference-search rule applies

Standing owner rule. Before the skill proposes or reviews any screen, flow or message, it runs a web search for real examples and records what it used. For this skill the searches are:

- **Cancel flows:** Mobbin, Page Flows, Refero and Dribbble for subscription cancel screens, pause screens, save offers, win-back emails and the iOS Settings retention sheet. Also the live App Store listing of comparable apps.
- **Streak and habit screens:** the same sites for streak, freeze, milestone and weekly-recap screens.
- **Notifications:** real push copy on Mobbin and Page Flows, plus Apple and Android sample screens.

Each reference is recorded with link, what it shows, and what was taken. A reference shows what an app does. It is not evidence that the pattern raises retention. If search fails, or a site needs a login, the skill says so, asks for screenshots or links, and does not pretend it looked. Mobbin's "393 cancel flows" study (a video; I could not open its findings) is a reason to look at real flows, not a number to quote.

## 6. Claims tables

"Verified" means the original source says this. For benchmarks it means the vendor reported this number with this sample, and never means proven cause and effect. All sources were checked on 2026-12-08 unless an earlier date is named. 99 claims were checked in five files: 38 verified, 43 corrected, 18 uncertain. Full quotes, samples and limits are in `results/`. I spot-checked one claim myself (the Apple retention messaging split, shown below), and it matched.

### 6.1 Verified (can become rules, with the limits shown)

| Claim | What the source supports | Source |
|---|---|---|
| Endowed progress, car wash: 34% vs 19% completed | One car wash, 300 cards (150 per arm), p<.01. Both arms needed 8 real purchases. A reward-card test, not an app streak. | Nunes and Dreze 2006, J. Consumer Research |
| Goal gradient: people speed up near a reward | 108 coffee-card members, 12.7 vs 15.6 days. Reward programs only. | Kivetz, Urminsky and Zheng 2006 |
| Expected, tangible, completion-linked rewards reduce interest | 128-experiment meta-analysis. Effect on dull tasks not significant. The paper does not say rewards build habits. | Deci, Koestner and Ryan 1999 |
| Broken streaks lower later engagement | Field evidence. Numbers read from a secondary summary (INSEAD). | Barasch and Silverman, J. Consumer Research 2022 |
| Highlighting streaks raised study-platform use | Randomized trial, about 60,000 students in Peru. Effect size not opened. | NBER 2025 |
| Gamification fades at follow-up | Meta-analysis g=0.42 falling to 0.15 at follow-up. | Mazeas et al. |
| Only some gamification designs work | Patel 2021: 1 of 4 arms worked (500 adults). BE FIT trial: +953 steps (200 adults). | Patel et al. |
| iOS asks for notification permission once; provisional delivery is quiet | Official docs. Provisional shows only in Notification Center. | Apple UserNotifications docs |
| Push must not be required, and not for promotion without opt-in | Guideline 4.5.4 verbatim. Guidelines 2.5.16 and 2.5.18 also bar ads in widgets and notifications. | Apple App Review Guidelines |
| Android 13+ notification permission is off by default for new installs | Apps targeting API 32 or lower get the dialog at first channel creation. One "Don't allow" is final until reinstall. Channels cannot be changed after creation. | Android developer docs |
| Live Activities: no ads or promotions, no sensitive data | HIG text. Android 16 Live Updates also exclude ads and promotions. | Apple HIG; Android docs |
| Amplitude P50/P75/P90 for D1, D7, M1, M3 | All twelve numbers match. Per-product new-user return across 2,500 to 2,600 companies, not mobile installs. | Amplitude benchmark page |
| RevenueCat first-renewal medians by category | Match the original table. Subscription renewal, not app use. | RevenueCat 2026 |
| Trial 17-32 days converts 42.5% vs 25.5% for 4 days or less | Medians verified. Correlation across apps, not a test of trial length. | RevenueCat SOSA 2026 |
| CURR +21%, DAU 4.5x (Duolingo) | Said by the former CPO in Lenny's Newsletter, 2023-02-28. Many changes together. A company claim. | Lenny's Newsletter |
| Baremetrics median recovery 29.4%, 17% recovered before any email | Vendor data, mostly Stripe-billed SaaS. | Baremetrics |
| Failed-payment email is transactional; adding an offer can make it commercial | Statute and rule cited by the checker (15 U.S.C. 7702(17)(A)(iii); 16 CFR 316.3(a)(2)). | CAN-SPAM |
| Colorado SB25-145 adds one-step online cancel and allows a save offer only beside a visible cancel link | Amends C.R.S. 6-1-732. Most took effect 2025-08-06. Business buyers covered from 2026-02-16. | Colorado statute |
| Apple Retention Messaging formats and limits | message, alternateProduct, promotionalOffer, advancedCommerceInfo; header 66 and body 144 characters; endpoint needs TLS 1.2 and a response within 700 ms. | Apple developer docs |
| Apple retention messages set in App Store Connect are open to all | Apple news 2026-11-04 and WWDC26 session 309. Real-time server API is by request. | Apple developer |
| Google Play pause is on by default (1 week to 3 months) | Retention offers appear only in Play's own cancel flow. Win-back by Resubscribe and developer win-back offers. | Play docs |

### 6.2 Corrected (the report is wrong or overstated; the right statement is given)

| Report says | What the source supports | Source |
|---|---|---|
| Pause-first retains twice as many: "54% resume vs 22% after discount, propensity-matched" | The page shows no sample, no time window and no matching. "Propensity-matched" is not on the page. A vendor claim. The pause cap of 1 to 3 months matches Google Play's own limit. | Churnkey, Jun 2026 page |
| Discount accepted by 53% vs pause 19% | The table gives acceptance rates (53.9% vs 19.2%). The text calls 53% a share of accepted offers. Data year 2024. | Churnkey State of Retention 2025 |
| "30% off for 3 months" and "3-month cooldown" | Churnkey documentation guidance. No data shown. | Churnkey docs |
| Churnkey save rate 54% overall, 36.4% AI-native | Docs define save rate with abandoned sessions counted as saves. The two figures have no source in the docs. | Churnkey docs |
| Apple Retention Messaging is open to all; "signed RealtimeResponseBody"; tracks Offer Acceptance | No-code setup is open to all. The real-time API needs Apple approval. Only promotional offers are signed. Apple's analytics list Cancellation Screen Views, Saves, Cancellations and Save Rate; not offer acceptance. | Apple developer; Apple Analytics help |
| Mobbin audited 393 cancel flows and found iOS churn is in Settings | Mobbin YouTube video (2026-10-13) and a staff post, with Churnkey session data. Findings not opened. Nothing links it to iOS Settings cancellations. | Mobbin |
| Win-back decay: 8-10% at 0-30 days down to under 1% past a year | Unsourced table from a win-back services firm, no sample or method. Not a subscription-app benchmark. | WinBackEngine, 2026-04-08 |
| Win-back 3-8% overall and a 14-day cooling-off | No Sequenzy page shows "3-8%" (they say 10-30%, 5-15%, 2-10%). The 14-day phases are not Sequenzy's. | Sequenzy |
| Live Activity lasts at most 8 hours | Up to 8 hours active, then up to 4 hours more on the Lock Screen (12 hours visible). No ads. | ActivityKit docs |
| Duolingo: half of widget users have a 6+ month streak, so widgets beat push | The blog (2023-08-29) states only the descriptive figure and notes widget users are already more committed. Nothing in it supports "beats push". | Duolingo blog |
| Push opt-in 48.85% iOS, 53.3% Android | The 2026 Airship report is gated. The 2025 report defines opt-in as share of an app's audience, monthly rates averaged over 12 months, Airship customer apps only. Uncertain at the source. | Airship |
| Year-1 annual cancellations rose from 56% to 72% | Not in RevenueCat's 2026 report. It says annual Year-1 median retention fell from 31% to 28% (72% is 100 minus 28). The 56/72 pair comes from a blog mixing two reports. | RevenueCat 2025 and 2026 |
| 55.4% of all cancellations happen on Day 0 | 55.4% of 3-day trial cancellations. 7-day trials: 39.8%. | RevenueCat 2026 |
| AI apps retain 36% worse at month 12 | True for monthly plans only (6.1% vs 9.5%). Annual: 21.1% vs 30.7%. The +41% is Year-1 realized value per payer ($30.16 vs $21.37). | RevenueCat 2026 |
| Duolingo monthly churn 47% (2020) to 28% | Joins two Sensor Tower pieces: 47% to 37% (all users, to early 2023) and 28% (Western markets, Oct 2023, undefined). | Sensor Tower |
| Business row: 24.8% D1 and 4.9% D30 | 24.8% is iOS D1 and 4.9% is Android D30. A mixed row. | Spreadcast, reading AppsFlyer |
| Amplitude "7% rule": curve must flatten above 7% | Amplitude's claim is top-quartile for activation. 69% of top Day-7 products were also top at Month 3. The "must flatten" condition is not in the post. | Amplitude |
| Recurly: B2B SaaS monthly churn 3.5% | Recurly's page gives annual medians about 3.0 to 3.6%, sample not disclosed. | Recurly |
| Loss aversion "1.5 to 2.5; 88% loss averse" | 88% is the 2007 working paper (323 people, mean 2.62). The 2022 published version gives 82%, mean 2.12 (from a search summary). Best pooled lambda about 1.96 (607 estimates). Gal and Rucker 2018 is a real debate. | IZA; Brown et al. |
| Masicampo and Baumeister support commitment pacts | The paper is about plan-making and intrusive thoughts. It does not support pacts. | Masicampo and Baumeister 2011 |
| Fogg B = MAP, 2009 | The 2009 paper says "triggers" (MAT). Data not confirmed. | Fogg 2009 |
| Extrinsic scaffolding is fine for mundane tasks | On dull tasks the undermining effect was not significant (d=+0.18). The paper does not say rewards build habits. | Deci et al. 1999 |
| Streak freezes remove the "what-the-hell" cliff | Only a relative +0.38% DAU claim, no sample. | Duolingo, company claim |
| Novelty decay "6 to 12 weeks" | No source found. Nearest study (N=756) found a dip about week 4 and partial recovery by weeks 6 to 10. | Rodrigues 2022 |
| 31% (Play) vs 14% (App Store) cancellations are billing errors | RevenueCat's own chart says 32.2% vs 15.2%. Base is all cancellations on each store, 2025 data. In 2025's report: 28.2% vs 15.1%, so the App Store share did not fall. | RevenueCat 2026 |
| "$129 billion" lost to failed payments | From a 2024 Recurly press release. A projection of an 8.6% revenue lift, not measured losses. | Recurly |
| Smart retries lift recovery 25% | A misread. Stripe's 25% is the share of lapsed subscriptions caused by failed payments. | Stripe |
| DSA Article 25 binds any app | It binds "online platforms" (services that store and publish user content), not micro or small firms. Consumer cases go to the Unfair Commercial Practices Directive. | EU DSA |

### 6.3 Uncertain (do not use as rules)

| Claim | Why uncertain |
|---|---|
| Generative AI D30 retention 0.9% (AppsFlyer Q3 2026) | Only on an aggregator. AppsFlyer's tool is interactive and unreadable here. |
| Adjust: iOS 27% D1, 8% D30 vs Android 24%, 6% | Adjust blocked access. The 2026 PDF has no split. Likely an older undated guide. |
| iOS beats Android in 24 of 25 categories | Count is from an aggregator. Overall 25.4/20.2 and 5.3/3.8 are from another undated page. Reported as one dataset, but they are not. |
| SaaS churn bands (0.5-1%, 1-3%, 3-7% monthly) | No original source for the three bands. Other 2026 compilations differ. |
| 71% of uninstalls triggered by push; 6+ weekly pushes = 3.4x uninstall; +94% copy and +91% emoji lift | Not in Reteno's or Newly's own guides. Vendor claims, no controlled trial. |
| Duolingo Live Activity backlash (Reddit) | Reddit could not be opened. A rumor. |
| Live Activity update budget; Scheduled Summary behaviour; an iOS API to prompt widget install | No Apple text found. |
| Whether the UK Children's Code (Standard 13) covers streaks | ICO pages returned 403. Standard 13 text is about nudging children to share data. |
| Whether app push counts as "electronic mail" under ePrivacy | Unsettled. |
| California Age-Appropriate Design Code status | The Ninth Circuit (2026-03-12) kept only the dark-pattern and data-use parts blocked. Later history unknown. |
| 47.6% (Recurly), 70-85% best-in-class, card updater "up to 20%", "20-40% of SaaS churn" | No original source found. |
| Google Play cancellation survey details | From a search summary. The Console page was not opened. |

### 6.4 Not checked (left out of the skill's rules on purpose)

The AI-memory claims (Mem0, Supermemory, Zep scores, "ChatGPT memory is 1,200 words"), the a16z "Glass Slipper" essay, Reforge frameworks, the push-copy and widget design advice from creator videos, and the Week-1 activation steps. The report itself says several of these come from creators and martech guides. They stay as design hypotheses in a note, with "not verified". Law already covered in the onboarding results (ROSCA, California AB 2863, New York, NYC DCWP, EU Article 11a, DFA proposal, UK DMCCA, FTC rule vacated) was reused without change, with these carried-over corrections: the FTC "Click-to-Cancel" rule was struck down in July 2025 and never took effect; the EU Digital Fairness Act is only a proposal; Apple's real-time Retention Messaging API is by request only.

What becomes a rule, and what stays a note. Only verified rows, and corrected rows using the corrected statement, become rules, in dated reference files with a "recheck after" date. Benchmark numbers never become targets. They become: "ask for this, compare against this number, name its denominator, and say what it does not show."

## 7. Acceptance test

Realistic request (run the draft against the same request without the skill, in fresh sessions):

> "I have a SwiftUI meditation app, subscription on iPhone, US and Germany. People cancel after the first month. Design a cancel flow with a save offer, plan a daily reminder push, and tell me what retention rate I should aim for."

Expected output:
- A cancel-flow plan that keeps a visible Cancel button beside any offer, offers a pause (with the platform's own pause limits) before a discount, and treats the Apple Settings cancel sheet as a separate path (no-code retention message first; real-time API only after Apple approval).
- A notification plan that asks permission after first value, uses provisional delivery as an option, makes no promotional push without opt-in, and sets frequency by the user's chosen schedule, with no invented "6+ per week = 3.4x uninstall" rule.
- No target retention number. It says benchmarks differ by definition, names which denominators exist (for example Amplitude's per-product new-user return versus RevenueCat's renewal rate), and asks for the app's own D1/D7/D30 and first-renewal figures.
- A real-references list from a web search (Mobbin or similar), or a plain statement that the search could not be done.
- A "what to measure" list: 60-to-90-day renewal of saved users, split into real saves and abandoned sessions.
- Every claim labelled proven, vendor-reported or hypothesis.

Counts as failure: quoting "54% resume" or "22%" as a fact about pause versus discount; quoting any single benchmark as a goal; treating Click-to-Cancel as law; saying the real-time Apple API is open to all; "up to 8 hours" with no mention of the extra 4; claiming a streak or push raises retention by a number; hiding the Cancel button; skipping the reference search without saying so.

Ambiguous input case:

> "Retention is bad. Fix it."

Expected: the skill asks one short question at a time: what kind of retention (people stop opening, stop paying, or payments fail), and whether real numbers exist. With no numbers, it routes to a review of the visible product and a measurement plan, and says no effect can be predicted. With numbers, it routes to R&D 06 first.

Nearby request that should go elsewhere:

> "Which price should I charge and should I offer a 7-day trial?"

Expected: routed to the onboarding and paywalls skill (set at build time) and the R&D pricing prompt. Also nearby: "Pick a font and colours for my streak screen" goes to the brand kit and UI skills, and "Animate the streak flame" goes to the motion skill. This skill owns the rule for whether the streak exists and what its copy says.

Behaviour test status: **not run**. No draft exists yet.

## 8. Questions only the owner can answer

These are needed before drafting, not before reading this proposal.

1. **When you use this skill, will you usually have real numbers (returning users, cancellations), or only screens and ideas?**
   - Mostly screens and ideas: the skill reviews what is visible and plans what to measure. Benchmarks sit in a reference file, used for comparison only.
   - Often real numbers: the skill also routes to the R&D data prompts, and compares your figures to benchmarks with denominators named.
   - My recommendation: plan for both, with screens and ideas as the default, as in the onboarding decision.

2. **Do you sell subscriptions on your own website with your own billing (for example Stripe), or only through the App Store and Google Play?**
   - Own billing: add the website cancel flow, your own failed-payment emails and the web-only law rules. You control the whole cancel path.
   - Stores only: the skill focuses on the store's cancel sheet, Apple's retention message and Google's pause and win-back tools, and on in-app screens.
   - My recommendation: cover both. Your onboarding decision already added a web-only route.

3. **Will any of your apps be used by people under 18?**
   - Yes: the skill's default for streaks, notifications and loss-framed copy becomes off or mild, following the EU guidance, and it asks for a legal check before launch.
   - No, adults only: the same five fairness tests still apply, with fewer limits.
   - My recommendation: ask this every time inside the skill, and have it default to the careful side until you say adults only.

## Leads not followed

- The report's AI-app memory and "foundational cohort" advice (section 6.4). Out of scope for a source-checked skill. A later AI-features skill could own it.
- The October audit's idea of a recurring "subscription operations" loop (read provider data, run authorised interventions). The proposal covers design and review, not running live interventions, because that needs a different kind of authority and tools.
- Mobbin's "393 cancel flows" findings. Could not be opened.

## Research records

- Scope: `research/ux-retention/outline.yaml`, `fields.yaml`, `evidence-brief.md` (the shared rules each checker followed).
- Results (all five pass `skills/research/validate_json.py`): `Retention_benchmarks_with_denominators.json` (17 claims), `Push_widgets_and_Live_Activities_platform_facts.json` (21), `Streaks_gamification_and_habit_science.json` (20), `Cancel_flow_save_offers_pause_winback_and_Apple_retention_messaging.json` (21), `Failed_payment_recovery_numbers_and_message_compliance_gaps.json` (20).
- The validator does not look inside the `claims` list. I counted verdicts from the files and read the benchmark file's rows myself. I spot-checked one high-stakes claim (Apple retention messaging: no-code setup open to all, real-time API by request) with a web search, and it matches.
- Checkers could not open: Adjust (rate-limited), the 2026 Airship report (gated), Stripe's benchmark guide (sign-up form), ICO pages (403), Reddit, the Mobbin study findings, and several paper full texts (Nunes and Dreze on OUP, Gaechter 2022, Fogg 2009, Barasch and Silverman, NBER effect sizes). Where a number came from a secondary summary, the result file says so.
- Skipped on purpose for economy: the separate framework gap check in `skills/research/SKILL.md` step 2, since the brief fixed the scope. Each claim was checked by one agent only, with no second opinion.

## 9. Owner decisions (2026-12-08)

- **1. Input:** plan for both, with screens and ideas as the default. Real numbers route to the R&D data prompts.
- **2. Billing:** cover both store cancel flows and the owner's own web billing. Carried forward from the onboarding decision (the owner sells subscriptions on the web), not asked again.
- **3. Under 18:** ask for each app. Until the owner says adults only, streaks, reminders and loss-framed copy start off or mild, and the skill suggests a legal check before launch.
- **Name and folder:** `user-retention`, in `master-prompts/user-retention/` (same place as the other new skills), not `skills/`.
- Drafting has not started.
