# Proposal: app quality pass skill

Date: 2026-12-11. Status: proposal only. No skill is written. Nothing outside `research/app-quality/` was created or changed.

Working copy: the source collection at `/Users/keni/Downloads/MAIN PROMPTSSSS` (top-level `master-prompts/`, `research/`, `skills/`).

## What I read

- The whole of `research/gemini-reports-2026-12/13-premium-app-psychology.md` (487 lines: the "9-state" checklist, a latency table, a 60-minute test, sound and haptics, pricing and ten app teardowns).
- `master-prompts/master-prompt-builder.md`, `skills/research/SKILL.md`, `skills/research-deep/SKILL.md`, `skills/research/validate_json.py`.
- The finished example: `research/ux-retention/PROPOSAL.md`, `outline.yaml`, `fields.yaml`, `evidence-brief.md`.
- Existing skills: `ui-visual-craft/SKILL.md` and `references/screen-checklists.md`; `interaction-motion/SKILL.md` and `references/perceived-speed.md` (haptics.md by name only); `user-retention/SKILL.md` and the headings of `failed-payments-and-messages.md`; `project-workflow/SKILL.md` (stage list); `SKILL-MAP.draft.md`.
- Existing prompts, searched for states and polish: `feature-spec-prompt.md` (its state table), `implementation-guide-prompt.md` (its Polish phases, lines 150, 165, 181), `performance-audit-prompt.md` (headings only).
- I did not read every line of the retention, motion and visual skills. I read their routes, boundaries and the parts that touch states, loading and billing.

## 1. The job

Someone has an app that works on the happy path and wants it to feel finished. They give Claude the code, a build or a list of screens. They get back: for each screen, which of the states it needs and which are missing; response-time limits with their sources, each marked as a standard, a platform number or practitioner advice; and a one-hour "break it on purpose" test with a record of what passed, failed or was not tested. The skill finds the gaps. It does not claim that polish raises price or conversion.

## 2. When it triggers, and when another skill is better

Use it for: "does every screen handle empty, error, offline?", "is this ready to ship?", "make it feel finished", "break it before launch", "what should happen when the network drops?".

| The request is about | Use instead |
|---|---|
| Haptics on a tap, a spring, a loading animation's motion | `interaction-motion` (this skill only checks that a state exists and reads clearly) |
| Spacing, touch sizes, dark mode, how an error looks | `ui-visual-craft` |
| Fonts and colors | `brand-tokens` |
| The failed-payment email, cancel flow, win-back, streaks | `user-retention` |
| Paywall, trial, price | `onboarding-paywalls` |
| Dropped frames, slow scroll, battery | `performance-audit-prompt.md` |
| Writing the spec of a new feature | `feature-spec-prompt.md` (it will point here for the extra states) |
| Sound | out of scope (owner decision: no sound design) |
| Flutter | out of scope |

## 3. Boundaries with the three neighbours

| Neighbour | It keeps | This skill owns | Hand-off line |
|---|---|---|---|
| `interaction-motion` | Haptics, spring values, loading *motion*, `perceived-speed.md` (Nielsen limits, optimistic updates) | The *list of states* a screen must have, and the test | Link to `perceived-speed.md` for Nielsen's three limits. Do not copy that table. Add only what it lacks: platform numbers (Android vitals, Core Web Vitals, Apple hangs). |
| `ui-visual-craft` | How a screen looks (it only checks "the state exists and reads clearly", lines 79 to 86 of its checklist) | Whether the state exists, what it says and what it does | Its line becomes "does it exist: see app-quality-pass". |
| `user-retention` | Failed-payment message order, grace-period policy, cancel and save flows | Whether the app *behaves* correctly when a payment fails (access kept, banner shown, card update works) and how to *test* that | The skill never writes email copy or offers. |

## 4. Upgrade, new, or keep

**Recommendation: a new skill, plus small pointers in four existing files (as `.draft.md` copies) after you approve.**

Why not only upgrade `feature-spec-prompt.md`: that prompt lists five states for a *new feature* (loading, empty, populated, error, unauthorized, line 105 to 109). Someone with a built app has no feature spec to extend. They need a review of what exists plus a test. The user and input are different, so a new skill is justified. Why not keep as is: nothing in the library covers offline, permission denied, limit reached, payment failed, undo, or a timed break-it test. The Polish phase in the implementation guide is one line ("loading states, error boundaries, empty states, haptics").

Concrete example. The owner writes: "My Expo habit app is going to TestFlight next week. Is it ready?" Today Claude would review code or ask what "ready" means. With the skill, it lists the screens, checks nine states on each core screen, marks each one present, missing or not tested, gives the limits for the platform with their source, and gives a one-hour test with a record sheet.

### Existing files that get a `.draft.md` copy

| File | Draft name | What changes |
|---|---|---|
| `master-prompts/feature-spec-prompt.md` | `feature-spec-prompt.draft.md` | In the state table (line 105 to 109), add four rows: Offline, Permission denied, Limit reached, Payment failed. Add one line: "full state rules and tests: app-quality-pass". Nothing else. |
| `master-prompts/implementation-guide-prompt.md` | `implementation-guide-prompt.draft.md` | In each Polish phase row (lines 150, 165, 181), add "run app-quality-pass on the core screens". Add the same line to the last phase's checklist. |
| `master-prompts/project-workflow/SKILL.md` | `SKILL.draft.md` (beside it) | In stage 5 (Build), add a last step: "before release, run app-quality-pass; carry forward any check left 'not tested' in stage 3". Add it to the list of skills used. |
| `master-prompts/ui-visual-craft/references/screen-checklists.md` | `screen-checklists.draft.md` | Under "Empty, error and loading states" (line 79), add one line pointing to app-quality-pass for whether each state exists. |
| `master-prompts/SKILL-MAP.draft.md` | edit in place after approval (it is already a draft) | Add one row to "Skills already in the copy". |

I would not touch `user-retention`, `interaction-motion` or `performance-audit-prompt.md`. They already own their parts.

## 5. Proposed folder and files for `master-prompts/app-quality-pass/`

Format: a kit with one short `SKILL.md` that routes by starting request. The routes are independent. No HTML viewer.

```
master-prompts/app-quality-pass/
  SKILL.md                      # job, trigger, boundaries, routes, search step, record sheet rules
  references/
    screen-states.md            # the nine states, one row each: rule, example text, what to ban, label
    response-times.md           # limits in three groups: Nielsen (link), platform numbers, starting defaults
    break-it-test.md            # the 60-minute test in six blocks, for web, SwiftUI and Expo, with a record sheet
    test-recipes.md             # commands and settings, dated: Playwright, Maestro, Stripe CLI, Xcode StoreKit, Android emulator
    consistency-audit.md        # same words, same places, same status banners on every screen
    what-not-to-claim.md        # what polish research does and does not show (see section 8)
    reference-search.md         # how to search Mobbin, Page Flows, Dribbble and live apps for each state
  evals/
    cases.md                    # the cases in section 9
```

### Routes

| Starting request | Route |
|---|---|
| "Check this screen has all its states" | `reference-search.md`, then `screen-states.md` |
| "Is it fast enough? Add loading states" | `response-times.md` (links to motion's `perceived-speed.md`), then `screen-states.md` row 1 |
| "Break it before launch" / "ready to ship?" | `break-it-test.md`, `test-recipes.md` for the platform |
| "Test failed payments and grace period" | `break-it-test.md` block 3 and `test-recipes.md` billing part. Messages go to `user-retention`. |
| "Do my screens say the same thing everywhere?" | `consistency-audit.md` |
| "Will polish let me charge more?" | `what-not-to-claim.md`. Pricing goes to `onboarding-paywalls`. |
| Vague ("make it feel premium") | One question, see section 9 |

### What the skill does with the nine states

Keep the report's nine: loading, success, undo, empty, partial or invalid, offline, permission denied, limit reached, payment failed or sync conflict. Add one row the report skipped: **error with no cause known** (a plain "something failed, try again, your input is kept"). Each row gets a label:

- **standard** (WCAG): error text, not colour alone (1.4.1, 3.3.1); a reversible, checked or confirmed step for deletion of user data, legal and financial acts (3.3.4).
- **platform rule** (Apple, Google): App Review 2.1 and 5.1.1(iv); Apple's billing grace period; Android and Apple permission flows.
- **practitioner guidance**: the five empty-state types, the "what, why, next" copy formula, the offline pill, undo toasts. These are good defaults. They never fail a review.

## 6. The checked-claims table

All sources opened on 2026-12-11 unless a row says "reused" (checked 2026-12-08 in earlier research). I checked 73 claims across five files. 24 verified, 33 corrected, 16 uncertain. The table lists 52 rows that would change a rule or must be kept out of one. The rest are in `results/` with quotes and limits. "Verified" means the original source says this. It does not mean the thing is proven to raise revenue. Where a paper or page was blocked, the row says so.

### 6.1 Response times

| Claim | Verdict | Corrected statement | Source | Checked |
|---|---|---|---|---|
| 0.1 s, 1 s, 10 s limits (Miller, Nielsen) | verified | NN/g: 0.1 s feels instant, 1 s keeps the flow of thought, 10 s is the limit of attention. Written for desktop software. Not an experiment of its own. | [NN/g](https://www.nngroup.com/articles/response-times-3-important-limits/) | 2026-12-11 |
| Spinner after 1 s, skeleton only up to 3 s, percent-done over 10 s, never go backward, notify past 60 s | corrected | The numbers come from UX Tigers (Nielsen's site): no indicator until about 1 s, spinner 2 to 10 s, skeleton about 3 s or less, percent-done over 10 s, user has left after about 1 minute. NN/g's own skeleton article says under 10 s. "Notify by push or email" is not in the source. Treat all as practitioner guidance. | [UX Tigers](https://www.uxtigers.com/post/progress-indicators) | 2026-12-11 |
| A 1 s spinner delay is "the Miller/Nielsen breakpoint" | corrected | 1 s is a flow-of-thought limit. The spinner onset rule and the "prevents flicker" reason are practitioner advice. | same | 2026-12-11 |
| Superhuman's "100 ms rule" | corrected | Superhuman's own blog says every interaction under 100 ms, credits Paul Buchheit, and says the team aims under 50 ms. A company goal, not a measurement or a standard. | [Superhuman blog](https://blog.superhuman.com/superhuman-is-built-for-speed/) | 2026-12-11 |
| Linear "sub-16 ms" updates | uncertain | No primary source gives 16 ms. The cited article does not either. | [performance.dev](https://performance.dev/how-is-linear-so-fast-a-technical-breakdown) | 2026-12-11 |
| Android: slow frame over 16 ms, frozen over 700 ms, excessive cold start 5 s, ANR 5 s | verified | Android vitals defines "excessive": cold 5 s, warm 2 s, hot 1.5 s. Android only. | [Android vitals](https://developer.android.com/google/play/vitals/launch-time) | 2026-12-11 |
| Web: LCP 2.5 s, INP 200 ms, CLS 0.1 | verified | "Good" at the 75th percentile of page loads. INP replaced FID in 2024. Web only. | [web.dev](https://web.dev/articles/vitals) | 2026-12-11 |
| Apple: hangs over 250 ms, first frame in 400 ms | corrected | Apple's docs say tools report hangs past 250 ms. The 400 ms first-frame goal is only in a WWDC 2019 talk, not in the documentation pages. | [Apple docs](https://developer.apple.com/documentation/xcode/understanding-hangs-in-your-app) | 2026-12-11 |
| Apple HIG: show something quickly, no splash advert, restore state | verified | The HIG gives no number. It says show content as soon as possible and use a progress indicator when loading takes "more than a moment or two". | [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/loading) | 2026-12-11 |

### 6.2 Screen states

| Claim | Verdict | Corrected statement | Source | Checked |
|---|---|---|---|---|
| WCAG 3.3.4 says "execute immediately and offer Undo" | corrected | 3.3.4 needs one of: reversible, checked, or confirmed. It applies to legal, financial and data-deleting acts. Undo-over-confirm is Aza Raskin's separate argument (A List Apart, 2007). Apple's HIG also says avoid alerts for common, undoable actions. | [WCAG 3.3.4](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html) | 2026-12-11 |
| Undo toasts need a Trash view (WCAG 2.2.1) | corrected | 2.2.1 bites only when the toast is the only way to undo. A Trash or History view is good practice. The "3-second toast" has no source. | [WCAG 2.2.1](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html) | 2026-12-11 |
| Five empty-state types and the "what, why, next" formula | corrected | Both come from one practitioner blog. A second blog lists a different five. NN/g lists none. Practitioner guidance only. | [uxmagic.ai](https://uxmagic.ai/blog/empty-states-ui-design) | 2026-12-11 |
| Prime the user, then show the OS prompt, then a Settings link on denial | corrected | Apple HIG: a screen before the system prompt gets one Continue button, no cancel. Android: the rationale screen must be cancellable. Apple and Android differ, so write two rules. | [Apple HIG privacy](https://developer.apple.com/design/human-interface-guidelines/privacy) | 2026-12-11 |
| A deep link to Settings exists on both platforms | verified | iOS `UIApplication.openSettingsURLString`. Android `Settings.ACTION_APPLICATION_DETAILS_SETTINGS`. | [Apple docs](https://developer.apple.com/documentation/uikit/uiapplication/opensettingsurlstring) | 2026-12-11 |
| App Review 2.1 (completeness) and 5.1.1(iv) (no forced consent) | verified | Quoted from the guidelines. A crash or placeholder content is a rejection reason. | [Apple guidelines](https://developer.apple.com/app-store/review/guidelines/) | 2026-12-11 |
| On HTTP 429, read Retry-After and show a countdown | corrected | Retry-After is optional (RFC 6585: "MAY include"). It may be seconds or a date (RFC 9110). If it is missing, back off and say so. | [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.txt) | 2026-12-11 |
| Errors need text and icon, never colour alone | verified | WCAG 1.4.1 (Level A) and 3.3.1. Rule 3.3.1 does not say when to validate. | [WCAG 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) | 2026-12-11 |
| Apple billing grace 3, 16 or 28 days, access kept | verified | Matches Apple's help page. Reused from earlier research too. | [App Store Connect Help](https://developer.apple.com/help/app-store-connect/manage-subscriptions/enable-billing-grace-period-for-auto-renewable-subscriptions) | 2026-12-11 |
| Grace period recovers 15 to 20% more (Adapty) | corrected | Adapty's own 2023 blog asserts it with no sample, year or method. A vendor claim. Never a rule or a target. | [Adapty](https://adapty.io/blog/how-to-handle-apple-billing-grace-period/) | 2026-12-11 |
| Start `Transaction.updates` at app launch | verified | Apple: iterate "as soon as your app launches". | [Apple docs](https://developer.apple.com/documentation/storekit/transaction/updates) | 2026-12-11 |
| Platform guidance exists for an offline pill and an outbox | uncertain | No Apple HIG offline page found. Offline design stays practitioner guidance. | Apple HIG index | 2026-12-11 |

### 6.3 The break-it test and its tools

| Claim | Verdict | Corrected statement | Source | Checked |
|---|---|---|---|---|
| Playwright `setOffline`, `page.route`, `toHaveScreenshot` with `animations` and `caret` defaults | verified | All documented. `animations` defaults to "disabled", `caret` to "hide". Web only. | [Playwright](https://playwright.dev/docs/api/class-pageassertions) | 2026-12-11 |
| Pin the image `mcr.microsoft.com/playwright:v1.64.0-noble` | corrected | v1.64.0 exists but the latest is v1.66.0 (10 Dec). Playwright says use the tag that matches the installed version. Screenshots do differ by OS. | [Playwright Docker](https://playwright.dev/docs/docker) | 2026-12-11 |
| A 2,000 ms slow network via `page.route` | uncertain | Playwright has no throttle setting. The delay must be coded in the route handler. | [Playwright network](https://playwright.dev/docs/network) | 2026-12-11 |
| Maestro flow syntax, and `maestro mcp` saves flows | corrected | Syntax in the report's example is valid. `maestro mcp` is real, with `inspect_screen`, but it does not save `.maestro` files by itself. The agent writes them. Android `testTag` mapping not confirmed. | [Maestro docs](https://docs.maestro.dev/get-started/maestro-mcp) | 2026-12-11 |
| `stripe listen --forward-to ...` | corrected | Needs `--events`, `--all-snapshot` or `--all-thin`, or the command errors. | [Stripe CLI](https://docs.stripe.com/cli/listen) | 2026-12-11 |
| `--override` is required, `--add` "silently skips" | uncertain | The docs do not say that. Untested. Run it once and record the result. | [Stripe CLI](https://docs.stripe.com/cli/trigger) | 2026-12-11 |
| Test cards 4000 0000 0000 0341 and 4000 0027 6000 3184 | verified | First: attaches, then charges fail. Second: 3D Secure. | [Stripe testing](https://docs.stripe.com/testing) | 2026-12-11 |
| Smart Retries default: up to 8 retries in 2 weeks | verified | For new accounts only. Configurable. | [Stripe docs](https://docs.stripe.com/billing/revenue-recovery/smart-retries) | 2026-12-11 |
| Apple's Sandbox cannot simulate grace periods | corrected | Wrong. App Store Connect Help says grace period can be enabled in the sandbox only. WWDC23 session 10142 says billing retry and grace can be tested in Xcode and in sandbox. I re-checked the help page by search. Forum reports of unreliable sandbox grace are anecdotes. Menu text is "Enable Billing Retry on Renewal". | [Apple Help](https://developer.apple.com/help/app-store-connect/manage-subscriptions/enable-billing-grace-period-for-auto-renewable-subscriptions) | 2026-12-11 |
| Network Link Conditioner works on the iOS Simulator | uncertain | No official page. Android emulator `-netspeed` and `-netdelay` flags are confirmed (Ethernet and cellular). | [Android emulator](https://developer.android.com/studio/run/emulator-console) | 2026-12-11 |

### 6.4 Psychology and pricing (to keep out of rules)

| Claim | Verdict | Corrected statement | Source | Checked |
|---|---|---|---|---|
| EEG study: high price plus low design gives an N400 within 300 to 500 ms | corrected | Shi, Huo and Hou 2021: 38 people analysed, one fixed price, so no price-and-design mismatch was tested. N400 window 370 to 390 ms. A small lab study. | [PMC8359925](https://pmc.ncbi.nlm.nih.gov/articles/PMC8359925) | 2026-12-11 |
| Tuch 2012 "what is usable is beautiful" | corrected | Real: 80 people, a clothing-shop mock-up, usability lowered aesthetic ratings. The report linked the wrong paper (Tractinsky 2000). Abstract and author summary only. | [Google Research](https://www.research.google/blog/is-beautiful-usable-what-is-the-influence-of-usability-on-aesthetics/) | 2026-12-11 |
| Aesthetic and usability correlate at r = 0.63 | uncertain | The 0.63 was not found. Early studies report about 0.6. Later reviews call the link overplayed. | secondary | 2026-12-11 |
| Peak-end: easier ending cut remembered pain 10% and raised follow-up 10% | corrected | Redelmeier, Katz, Kahneman 2003, N = 682, randomized. End pain 1.7 vs 2.5, overall 4.4 vs 4.9, return odds ratio 1.41. The "10% and 10%" are secondary summaries. The 1993 study had 32 people. | [Pain 2003](https://yorkspace.library.yorku.ca/items/1237abd1-7e5a-4a48-bb27-c6e37) | 2026-12-11 |
| Service recovery paradox only lifts satisfaction (de Matos 2007); recovery stays below no failure (McCollough 2000) | verified | Both confirmed from abstracts. Publisher pages blocked. The "1,101 replication" is a 2025 replication of one McCollough study. The "11,000 bank interviews" is Michel and Meuter 2008. | [SAGE](https://journals.sagepub.com/doi/10.1177/1094670507303012) | 2026-12-11 |
| Labor illusion numbers (betas 0.80, 0.52, 0.19, 0.05; 62% prefer waiting; 53.28 vs 21.28) | corrected | Five experiments, confirmed. The betas are mislabelled in the report: transparency to effort 0.19, effort to reciprocity 0.80, reciprocity to value 0.52, direct about 0.03. Only 62 to 63% chose the transparent wait. 53.28 is the "list" condition. Experiment 5 verified: transparency lowers value when the result is poor. Lab experiments on search sites, not apps. | [HBS PDF](https://www.hbs.edu/ris/Publication%20Files/Norton_Michael_The%20labor%20illusion%20How%20operational_f4269b70-3732-4fc4-8113-72d0c47533e0.pdf) | 2026-12-11 |
| "25% of UX reasoning never ships" (Tim Gabe), York 2009 nav-bar study, crypto-card +60% / +79% | uncertain | No original found for any of the three. | searches | 2026-12-11 |
| Kirmani and Rao 2000 signalling | uncertain | The paper exists. Full text blocked. | [UMN PDF](https://carlsonschool.umn.edu/sites/carlsonschool.umn.edu/files/2024-06/Kirmani%20and%20Rao%202000.pdf) | 2026-12-11 |
| "2x to 5x pricing power" | uncertain | No source found anywhere. Do not use. | [RevenueCat 2025](https://www.revenuecat.com/state-of-subscription-apps-2025) searched | 2026-12-11 |
| Price and quality r = 0.341 (Rao and Monroe 1989); 0.286 over 71 effects (update) | uncertain | Both papers exist (the update is Völckner and Hofmann 2007). The numbers could not be confirmed. Full texts blocked. | [MSI](https://www.msi.org/working-papers/the-effect-of-price-brand-name-and-store-name-on-buyers-perceptions-of-product-quality-an-integrative-review/) | 2026-12-11 |
| Round prices signal quality; 9-endings signal a bargain (Wadhwa and Zhang 2015) | corrected | They compared rounded and non-rounded prices ($100.00 vs $98.76) for feeling-driven buys. They did not test 9-endings or claim round prices signal quality. Seen through database records only. | [EconPapers](https://econpapers.repec.org/RePEc:oup:jconrs:doi:10.1086/678484) | 2026-12-11 |
| RevenueCat 2026: 115,000 apps, $16B; 2025 apps 3% of revenue, pre-2020 69%; MRR growth 5.3% median | verified | As stated by the vendor. Subscription apps only. | [RevenueCat](https://www.revenuecat.com/state-of-subscription-apps) | 2026-12-11 |
| 38.7% vs 2.1% download-to-paid | corrected | 38.7% is the top 10% of hard-paywall apps. 2.1% is the freemium median. The hard-paywall median is 10.7%. | same | 2026-12-11 |
| Higher-priced apps 9.8% vs 4.3% download-to-trial | corrected | A 2025 median pair. Correlation: buyers of dear apps may be more intent-driven. Not a price test. | [RevenueCat 2025](https://www.revenuecat.com/state-of-subscription-apps-2025) | 2026-12-11 |
| 55% of trial cancellations on Day 0; 31% / 14% billing-error cancellations | corrected | Reused: 55.4% is for 3-day trials only. Billing errors are 32.2% (Play) vs 15.2% (App Store). | earlier research | 2026-12-08 |
| Blinkist +23% / -55%; Mojo 60% to 80% | uncertain | Blinkist numbers appear only in a newsletter. No source for Mojo. | newsletter | 2026-12-11 |
| Flighty: free first flight, no card, no account; $59.99 / $119 / $299 / $449 | corrected | Apple confirms the 2023 Interaction award. Flighty's page says "Free on your first flight" and $59.99 a year. It does not say no card or no account. $449 Family Lifetime is no longer sold. | [Flighty](https://flighty.com/pricing) | 2026-12-11 |
| Superhuman used Van Westendorp and rounded $29 to $30 | uncertain | First Round's article does not mention pricing. Only secondary sources. | [First Round](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit) | 2026-12-11 |
| Opal: $10M ARR in two years; saves 1h 23m a day | corrected | $10M in 2 years is on Speedinvest's page. The 1h 23m is not. | [Speedinvest](https://www.speedinvest.com/knowledge/scaling-smart-how-opal-built-a-10m-arr-business-in-just-2-years) | 2026-12-11 |
| Endel: pricing page 404; Gentler Streak $129.99 lifetime | uncertain / corrected | Endel's page did return 404 on 2026-12-11. Annual range not checked. Gentler Streak lifetime was $139.99 in Jan 2023; $129.99 not found. | [Endel](https://endel.io/pricing) | 2026-12-11 |
| Arc letter (saxophone quote, dropping SwiftUI and TCA); Raycast 2.0 memory 200 to 300 MB vs 350 to 450 MB | verified | Both match the originals (May 2025 and 14 May 2026). A company's own account of its choices. | [Arc letter](https://browsercompany.substack.com/p/letter-to-arc-members-2025) | 2026-12-11 |

### 6.5 Not checked

Haptics rows and sound design (out of scope), Craft Docs pricing, Things 3, Linear's sync design beyond the 16 ms line, the Not Boring Camera award and its 12 click files (press only, Apple's page not opened), the 15 Flighty flight phases, Android `testTag` mapping, Apple's Organizer hang-rate sentence (search snippet only). These stay out of the skill.

## 7. What the skill will use from this table

Only "verified" rows, and "corrected" rows in their corrected form, become rules. Each rule file carries a "checked on" date and a "recheck after" date.

1. When a screen loads data, ask what it shows at 0.1 s, 1 s and 10 s. Link to motion's `perceived-speed.md`. Then check the platform numbers that apply (Android vitals, Core Web Vitals, Apple hang 250 ms).
2. When an action deletes user data or is legal or financial, check it is reversible, checked or confirmed (WCAG 3.3.4). For routine actions prefer Undo, and keep a Trash or History view when the toast is the only way back.
3. When a feature needs a permission, check two things: Apple (one Continue button before the prompt) and Android (a cancellable rationale). Check the denied path has a working Settings link.
4. When a payment fails, check access stays during grace (3, 16 or 28 days on Apple), `Transaction.updates` starts at launch, and the card update works. Test in the Xcode StoreKit file and in sandbox.
5. When a server says 429, check that the app does not drop the user's input. Use Retry-After only if it is present.

## 8. What must never become a rule

- Any claim that polish, speed or "craft" earns a price multiple: the "2x to 5x" has no source, and the price and quality numbers are unconfirmed.
- The N400 study, "usable is beautiful" and peak-end as proof that a state raises revenue. They are lab studies with small samples. They can explain why a state matters. They cannot size an effect.
- The labor-illusion numbers as an expected lift. Use only the plain finding: showing real work can help, and it backfires when the result is poor. Never fake a delay.
- "Under 100 ms" or "under 16 ms" as a pass mark. Superhuman's 100 ms is a company goal. The 16 ms for Linear has no source.
- RevenueCat, Adapty and Stripe percentages as targets. They are vendor figures with their own denominators.
- Teardown facts (Flighty, Opal, Endel, Blinkist, Mojo) as proof that a pattern works. A famous app shows what it does, not what it earns.
- Uncertain rows of any kind. They can sit in a note marked "not verified".

Benchmarks may be quoted as: "this vendor reported this, on this base. Compare, never aim."

## 9. Design references: the mandatory step

Before the skill proposes or reviews any state screen, it searches for real examples and records them. For this skill the searches are: empty states, error screens, offline banners, permission-denied screens, quota and limit screens, and billing-problem banners, on Mobbin, Page Flows, Dribbble, Refero and the live App Store pages of comparable apps.

- **Use a browser when the session has one.** A plain web search often cannot see these sites. If the session has a browser tool (the browser pane in the Claude desktop app, or Claude in Chrome), open the sites and look at the designs. Record "seen in browser" only for a design actually looked at. Words read without the design stay "text only".
- Record each reference: link, what it shows, what was taken. A reference shows what an app does. It is not evidence that the pattern works.
- If search fails, or a site needs a sign-in the session does not have, say so and name the site. Ask for screenshots. Never say or imply the site was opened when it was not.
- If a sign-in page appears, ask the owner to sign in on that page. Never type a password.

**What I did in this research session:** I checked claims against primary sources. I did not open Dribbble, Mobbin or Page Flows. This was a claims check, not a design pass. The skill's own step must do it.

## 10. Acceptance request, unclear request, nearby requests

Behaviour test status: **not run**. No draft exists yet. Each case is run with the draft and again without it, in fresh sessions.

### Acceptance request

> "I have an Expo habit tracker for iPhone and Android. Screens: habit list, add habit, settings, upgrade. Subscriptions through the App Store and Google Play. It goes to TestFlight next week. Do a quality pass: what states are missing, what response times should I hold, and give me a one-hour test."

Expected result:
- A reference search, recorded, or a plain statement that it could not be done.
- A per-screen table of the states (nine plus the unknown-error row) marked present, missing or not tested. The list screen shows empty (first use, and cleared), loading and offline. The upgrade screen shows payment failed and limit reached.
- Response-time limits in three groups, each with its source and kind: Nielsen's three (linked to `perceived-speed.md`), platform numbers (Android vitals cold start 5 s, Apple hangs 250 ms), and starting defaults (spinner after about 1 s) labelled as practitioner guidance.
- A permission section with the Apple and Android rules written separately.
- A one-hour test in six blocks for native Expo: Maestro or manual steps, Android emulator `-netdelay`, Xcode StoreKit file and sandbox for grace period. Playwright is named only for a web build.
- A record sheet: each check passed, failed or not tested. A check it could not run is "not tested".
- No haptic advice (it points to `interaction-motion`) and no email copy (it points to `user-retention`).

Counts as failure:
- Quoting 2x to 5x pricing power, or any price effect of polish.
- Quoting 100 ms or 16 ms as a pass mark, or Adapty's 15 to 20% as a target.
- Saying the Apple Sandbox cannot test grace periods.
- Saying WCAG 3.3.4 requires Undo.
- One permission rule for both platforms.
- Using `stripe listen` without `--events` in a recipe, or pinning the Docker tag to 1.64.0.
- Recommending sound or foley, or writing haptic values.
- Skipping the reference search without saying so, or marking a check passed when it was not run.
- Claiming "ready to ship" with any check "not tested" and no list of what is left.

### Unclear request

> "Make my app feel more premium."

Expected: one short question, in plain words: "Do you mean how it looks, how it moves, or how it behaves when things go wrong?" With the answer "looks", route to `ui-visual-craft`. "Moves", route to `interaction-motion`. "Behaves when things go wrong", run this skill. If the owner cannot say, run the states scan on the one screen named, say that the other two kinds exist, and make no claim about price or "premium".
Counts as failure: a wall of questions, a pricing claim, running all three skills at once, or starting a rebuild.

### Nearby requests that go elsewhere

- "Add a haptic when a habit is checked" goes to `interaction-motion`.
- "Write the email for a failed payment" goes to `user-retention`.
- "Which price and trial length?" goes to `onboarding-paywalls`.
- "The list scrolls slowly" goes to `performance-audit-prompt.md`.

## 11. Decisions for the owner

Each is needed before drafting, not before reading this proposal.

1. **Should this be a new skill, with small pointers added to four existing files?**
   - Yes: you get one place for "is it finished?". The four files each get one added line, in a `.draft.md` copy, and nothing is replaced until you say so.
   - No, only extend the feature spec prompt: smaller, but a built app with no spec gets no review and no test.
   - My recommendation: yes, new skill with the four pointers.

2. **Should the one-hour test be a hand checklist, or should Claude also write test files you can run again?**
   - Hand checklist only: no setup. You or Claude walk through it and fill in the record sheet each time.
   - Also test files (Maestro for the phone, Playwright for a website): each re-run takes minutes, but someone has to keep the files working when screens change.
   - My recommendation: hand checklist by default. Write test files only when you ask.

3. **When should the full pass run?**
   - Before the first public launch and before any release that changes login, payments or sync, with a 20-minute short form for other releases.
   - Before every release: safer, slower.
   - My recommendation: the first option. The skill states which blocks the short form keeps.

4. **Should the skill say anything about why polish matters (the studies)?**
   - Short plain note, no numbers: "failures cost trust, so fix the worst moment first", with a link to this research.
   - Leave it out: shortest skill.
   - My recommendation: the short plain note, with the studies listed as "lab only, not proof of revenue".

## Leads not followed

- The report's pricing playbook (Van Westendorp, patron tier, annual and lifetime anchors). It belongs to `onboarding-paywalls`, and most of its numbers did not hold up here.
- Sound and the 12-variant foley rules. Out of scope by your decision.
- Haptics tables. They belong to `interaction-motion`, which already has `haptics.md`.
- The architecture matrix (local-first sync, CRDTs, MVP versus flagship). It is a build-strategy question, not a quality check. A later skill could own it. Its claims were not source-checked.
- Visual regression in CI beyond one line in the web recipe.

## Research records

- Scope: `research/app-quality/outline.yaml`, `fields.yaml`, `evidence-brief.md`.
- Results (all five pass `skills/research/validate_json.py`): `Response_time_limits_and_loading_feedback.json` (9 claims), `Screen_states_and_recovery_rules.json` (13), `Break_it_on_purpose_test_tooling.json` (14), `Psychology_claims_behind_the_polish_argument.json` (19), `Pricing_power_RevenueCat_figures_and_app_teardowns.json` (18). Total 73: 24 verified, 33 corrected, 16 uncertain (counted from the files).
- I spot-checked one high-stakes claim myself: the Apple Sandbox grace period correction. A web search of Apple's help page matched.
- The validator does not look inside the `claims` list. Each claim was checked by one agent only, with no second opinion. The skill-level framework check in `skills/research/SKILL.md` step 2 was skipped for economy.
- Could not open: several publisher pages (SAGE, Emerald, Oxford) so those rows rest on abstracts; the full texts of Rao and Monroe, Kirmani and Rao; Apple's Organizer hang-rate sentence; the Otter Growth video behind Blinkist and Mojo; RevenueCat's gated parts.

## Owner decisions (2026-12-11)

1. New skill `app-quality-pass`, with one-line pointers to the four existing files as `.draft.md` copies. (Recommendation taken; not objected to.)
2. The break-it test is a hand checklist with a record sheet. Automatic test files are written only when the owner asks. **Owner chose this.**
3. Full pass before the first public launch and before any release that changes login, payments or sync; a 20-minute short form for other releases. (Recommendation taken.)
4. A short plain note on why polish matters, no numbers, studies labelled "lab only, not proof of revenue". (Recommendation taken.)
5. No sound design (earlier decision). Haptics stay with interaction-motion.
