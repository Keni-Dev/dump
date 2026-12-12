# Proposal: growth and marketing (getting users)

Date: 2026-12-11. Status: proposal only. Nothing is drafted. Nothing outside `research/growth-marketing/` was created or changed.

Working copy: the source collection at `/Users/keni/Downloads/MAIN PROMPTSSSS`.

## The answer in short

Your guess holds, with one change.

- **Do not build a large new skill.** The launch kit already covers launch day, store listing, waitlist and press.
- **Upgrade the launch kit with `.draft.md` copies.** It states many facts that are wrong or have no source. Section 5 lists them.
- **Add one small routing skill, `growth-and-marketing`.** It picks one or two channels and sends you to the right file. It also holds the few dated platform facts that the launch kit lacks for paid ads, creator deals and ongoing store work.
- **The change to your guess:** the routing skill is not only a signpost. The launch kit stops at day 30 and points to a `growth-marketing/` chain that was never built. The skill covers that "after launch, keep getting users" gap with short reference files, not with a new chain of prompts.

I checked 60 claims. 17 are verified, 31 are corrected, 12 are uncertain. That is more than the 25 to 40 you asked for, because every named case study and every paid-ads number had to be checked. Half of the claims needed a correction. That is the main reason the reports cannot be copied into rules.

## 1. The job in one paragraph

A solo builder has an app or a website and wants more real users. They may give only an idea, or a live store page, or some numbers from a few weeks of trying things. The work is to pick one or two channels that fit their time, money and product, say what each needs first, send them to the file that does that step, and name what to measure so they learn what worked. It never promises a number. It marks every figure as checked, vendor-reported or a survivor story. It refuses fake reviews, hidden paid posts and bought installs.

## 2. When it triggers, and when another skill is right

| The owner says | Use |
|---|---|
| "How do I get users?", "which channel?", "I have $300 a month, what now?", "my app is live and nobody downloads it" | `growth-and-marketing` (new) |
| "Plan my launch", "write my store listing", "waitlist", "press and creators for launch week" | The launch kit, upgraded: `launch/` |
| "Write the script for a TikTok or an ad" | `app-story-scripts` |
| "Make the video file", "App Store preview", size and length limits | `marketing-video` |
| "Users sign up and leave", "cancel flow", "failed payments", "push notifications" | `user-retention` |
| "Design my paywall", "trial length", "fees: sell on the web?" | `onboarding-paywalls` |
| "Is my idea worth building?" | `validating-app-ideas/` |
| "Design an experiment", "read my numbers" | `research-development/08` and `06` |
| "Make my App Store screenshots" | `appstore-screenshots-prompt.md` |

If the request mixes jobs, the routing skill does the channel choice first, then names the next file. It does not do the other skill's work.

## 3. Boundaries

- **Launch kit.** It owns a launch as one event: the 3-track plan, store submission, waitlist, press, and the 24 to 72 hour runbook. The new skill owns what comes after, and the choice of channel before. The skill never copies launch kit text. It links to it.
- **`app-story-scripts`.** Owns the words of a video. The new skill says which video is worth making for a channel, then hands over.
- **`marketing-video`.** Owns the file and its size, length and sound limits. The new skill does not repeat them.
- **`user-retention`.** Owns what happens to people who already installed. The new skill stops at the first session.
- **`onboarding-paywalls`.** Owns the first-run flow, the paywall, store fees and subscription law at signup. The new skill must not restate fee tables. One note: my checks found that two fee facts in the reports differ from Apple and Google's own pages (Section 6, rows 52 and 54). The later session should pass those to `onboarding-paywalls` to recheck. I did not redo its work.
- **`validating-app-ideas/`.** Owns smoke tests and willingness to pay before building. The new skill assumes a product exists.

## 4. Proposed files

New skill, small (about one `SKILL.md` and five references):

```
master-prompts/growth-and-marketing/
  SKILL.md                      # trigger, job, route table, evidence ladder, honesty rules, "look first" step
  references/
    channel-choice.md           # budget, time and product -> one or two channels; what each channel needs first; when to stop
    store-and-search-facts.md   # dated store facts: limits, custom pages, tests, review prompt, rating rules
    paid-ads-basics.md          # Apple Ads, Meta, TikTok: what the platforms document; cost numbers marked "vendor, do not target"
    creators-and-disclosure.md  # deal parts, usage rights, how to disclose, what is not allowed
    communities-and-launches.md # Product Hunt, Show HN, Reddit: what the sites say, what is only lore
    measuring-what-worked.md    # what to count, windows, what attribution cannot tell you; points to R&D 06 and 08
  evals/                        # the two requests in Section 11
```

Case studies get no file. A short rule inside `SKILL.md` covers them (Section 8).

Upgrades, as `.draft.md` copies beside the originals. The originals stay untouched.

| File | What changes in the draft |
|---|---|
| `launch/00_INDEX.draft.md` (already exists; build on it) | Remove or mark "unchecked": Spark Ads "69% more conversions, 30-40% lower CPA"; "Cal AI $40M ARR"; "Cal AI pulled for 5.4"; "$150-350 per video"; "Apple review 7-30 days". Fix the Click-to-Cancel line (the federal rule was struck down in July 2025). Replace "hands off to a growth-marketing chain" with a link to the new skill. |
| `launch/01_launch_strategy.draft.md` | Product Hunt: remove "hunters de-weighted"; say launches start 12:01 AM Pacific and that day-of-week advice is practitioner opinion. Hacker News: remove "2% front-page rate" and "30 minute" figures. Reddit: remove fixed karma numbers; say rules are per community. Case-study numbers: label as unchecked stories, or cut the numbers. Remove "$66 a week" as a spend target. |
| `launch/02_store_listing.draft.md` | Keyword field is 100 bytes, not 100 characters. Remove "CPP max 2 concurrent submissions" (no source; the limit is 70 pages per app). Remove the claim that Apple bans TestFlight links in paid ads (not in the App Review Guidelines). Fix the Cal AI precedent (guidelines 3.1.1, 3.1.2(c), 5.6, not 5.4). Replace "7-30 day queue" with Apple's own figures. Add: screenshot-text ranking is unconfirmed. Add the rating-prompt rules. |
| `launch/03_waitlist_activation.draft.md` | Fix the Click-to-Cancel line. Add the email rules (CAN-SPAM) in plain words. |
| `launch/04_publicity_outreach.draft.md` | Remove the Spark Ads statistic and the creator price as targets. Add: disclosure must be inside the post itself, and a platform label alone is not enough. Add the EU rule for realistic AI-made people in ads, as it really reads. |
| `launch/05_war_room_runbook.draft.md` | Change the hand-off to `growth-marketing/` chain into a link to the new skill. Remove the unchecked claim about one founder's launch having "no impact on rankings for 6 months". |
| `SKILL-MAP.draft.md` (exists) | Row "Growth & Distribution": point to the new skill first, then the launch kit. |
| `project-workflow/SKILL.md` (a `.draft.md` copy) | Stage 6 gets one more line: "Getting users after launch: `growth-and-marketing`." |

I checked the launch kit by searching for the claims in this research. I did not read every line of files 03, 04 and 05. The later session should read them whole before it edits.

No change to `research-development/06` and `08`, `appstore-screenshots-prompt.md` (it has no platform facts about search or ranking), `app-story-scripts`, `marketing-video`, `user-retention` or `onboarding-paywalls`.

## 5. Why "upgrade plus one small skill" and not the other two options

- **Not a big new skill.** Of the topics you listed, five already have a home: launch and communities (`launch/01`, `04`, `05`), store listing (`launch/02`), email and waitlist (`launch/03`), short video scripts and files (`app-story-scripts`, `marketing-video`), and measurement method (`research-development/06`, `08`). A new large skill would copy these and then drift from them.
- **Not "keep as is".** The kit states facts that my checks contradict (table below). It also points to a chain that does not exist. A user who follows it today will write a 100-character keyword field, plan around a TestFlight ban that is not in the rules, and quote a Spark Ads number that has no source.
- **Why still one small skill.** No file today says "pick one channel for your budget and time". The three-track plan in `launch/01` is a launch plan for one event, and it is built on named survivor stories. Paid ads, creator deals and ongoing store work have no home at all. A routing skill with short dated references fills that without a new chain.
- **One example.** The owner writes: "Live for a month, 40 downloads, $300 a month. What do I do?" Today the answer would come from memory, often with made-up cost numbers. With the skill, the first step is to look at the real store page first, ask where the 40 came from, then pick one channel (probably fixing the store page and one organic channel, not ads yet), name the file for each step, and list what to count.

### Facts in the existing launch kit that are wrong, out of date or unsourced

| Where | What it says | What the checks found | Table row |
|---|---|---|---|
| `00_INDEX`, `01`, `04` | Spark Ads "69% more conversions, 30-40% lower CPA" | No TikTok source. Only agency blogs. | 23 |
| `00_INDEX`, `01`, `02` | Cal AI "$40M ARR"; pulled in April 2026 for "5.4" | The buyer said "over $30 million annual revenue". Apple cited 3.1.1, 3.1.2(c) and 5.6. | 40, 43 |
| `00_INDEX`, `01`, `03`, `05` | "FTC Click-to-Cancel (2025-07-14)" as a rule to follow | The federal rule was struck down on 8 July 2025. State and city laws and ROSCA still apply. (Checked earlier in `research/onboarding-paywalls/`.) | not re-checked here |
| `02` | Keyword field "100 chars" | 100 bytes. Accented and non-Latin letters use more than one byte. | 2 |
| `02` | CPP "max 2 concurrent submissions" | No source. The limit is 70 pages per app. | 1 |
| `02` | Apple forbids TestFlight links in paid ads | Not in the App Review Guidelines (updated 2026-10-16). | 56 |
| `02` | App Review "7-30 days in Mar 2026" | No source. Apple says 50% under 24 hours and 90% under 48 hours. | 57 |
| `01` | PH "hunters de-weighted"; "Show HN 2% front page"; "<30 min reply" | PH says who posts does not affect ranking. The 2% and 30 minutes are not in the Show HN rules. | 27, 30 |
| `01`, `02` | "Apple Search Ads exact match about $66 a week" as a plan | One founder's anecdote. Not a benchmark. | not checked |
| `04` | "$150-350 per UGC video" | Could not open the source. Uncertain. | 34 |
| `04`, `05` | Pushscroll "$30K a month"; "ShipFast $6K in 48 hours on Product Hunt" | $30K is profit, per a podcast recap. The $6K is profit, in a 2023 newsletter, and did not say Product Hunt. | 44, 45 |


## 5b. Where the three reports disagree

Report 8b audits 8a. It fixed some things and added new errors. Where I could check:

| Topic | Disagreement | What the sources say |
|---|---|---|
| Date of Apple's second search ad slot | 07 says 3 March 2026. 8a says 25 March. | The reported Apple email says 3 March, rolling out in phases. No source for 25 March (row 13). |
| Screenshot text and search ranking | 07: Apple only confirmed tags. 8a: Apple "denied" it. 8b: "overstated". | Apple has not confirmed it. Apple has not denied it either. The vendor guide calls it speculation (row 3). |
| Distinct ad concepts for Meta | 8a: 6-10. 07: 8-12. 8b: 15-25. | Meta publishes no number (row 24). |
| Firebase Dynamic Links shutdown | 8a and 8b both say 25 Aug 2025. | Firebase's own FAQ, updated 2026-12-10, says 11 January 2027 (row 58). Both are wrong. |
| Epic v. Apple | 8a: "Supreme Court review pending". 8b: Apple "appealed". | Ninth Circuit ruled 11 Dec 2025. The Supreme Court took the case on 30 June 2026 and set argument for 11 Jan 2027, per one source (row 54). |
| Custom Product Pages cap | 07 note: up to 35 in one line, 70 elsewhere. | Apple's help says 70 (row 1). |
| Meta attribution windows | 07: 28-day click deprecated. | Only 7-day and 28-day view were removed from the Insights API. 28-day click remains (row 19). |
| Meta CAPI "byte-identical, 120 ms" | 07 states it. 8b does not audit it. | Meta documents matching event_id and event_name within 48 hours. No 120 ms rule found (row 21). |
| "Primary" links in 8b | 8b lists blogs, a Scribd copy of a court opinion and agency pages as "primary URLs". | I did not rely on them. Rows use the platform or court page where I could open it. |

I did not compare the EU fee numbers (8a "26% / 15%" against 8b "5% to 26%"). They stay unchecked.

## 6. Checked claims

How to read this: **verified** means the original source says it. **corrected** means the original says something different, and the "supports" column gives the corrected version. **uncertain** means I could not open the original, or no original exists. Every row was checked on 2026-12-11. "Vendor" numbers show what a company measured on its own customers. They are never targets.

Counts: 17 verified, 31 corrected, 12 uncertain, 60 rows.

Row 1 to 11 are store and search. Rows 12 to 26 are paid ads. Rows 27 to 38 are communities, creators and law. Rows 39 to 50 are named cases. Rows 51 to 60 are platform rules.

### Store listing and search (ASO)

| # | Claim | Verdict | What the source supports | Source | Checked on |
|---|---|---|---|---|---|
| 1 | Apple Custom Product Pages (CPP) cap doubled from 35 to 70 (Oct 2025) and CPPs can appear in organic search for assigned keywords (Jul 2025). | verified | Apple's App Store Connect Help says: create up to 70 custom product pages per app. Keywords from the latest approved app version can be assigned to a CPP so searchers of those keywords land on the CPP instead of the default page; assignment is per localization; the CPP is searchable only after it is approved and set visible; | <https://developer.apple.com/help/app-store-connect/create-custom-product-pages/configure-multiple-product-page-versions> | 2026-12-11 |
| 2 | Apple metadata limits: name 30, subtitle 30, keyword field 100 bytes, description not indexed. | corrected | Name: 2 to 30 characters. Subtitle: up to 30 characters. Keywords: up to 100 BYTES (not characters; accented or non-Latin letters use more than 1 byte), each keyword over 2 characters, no repeating app or company name, no other apps' names. Description: up to 4000 characters. | <https://developer.apple.com/help/app-store-connect/reference/app-information/app-information> | 2026-12-11 |
| 3 | Screenshot-caption OCR indexing: Appfigures (Jun 2025) said Apple reads screenshot text; Apple WWDC25 only confirmed AI extraction. | corrected | Appfigures' guide (datePublished 2025-06-12, modified 2026-11-17) says Apple 'now reads some' screenshot text and uses it to rank apps, but labels the caption mechanics 'speculation' and cites no Apple confirmation. | <https://developer.apple.com/videos/play/wwdc2025/328/> | 2026-12-11 |
| 4 | ConsultMyApp 64-phrase test found no strong evidence of screenshot OCR ranking. | uncertain | I did not open the ConsultMyApp test, so I cannot confirm the 64-phrase sample or its result. The report's secondary text says only 1 unexplained ranking. Treat as unverified. | <https://appfigures.com/resources/guides/app-store-algorithm-update-2025> | 2026-12-11 |
| 5 | Product Page Optimization (PPO): up to 3 treatments, tests run up to 90 days. | verified | Apple: up to 3 alternate versions tested against the original; test runs up to 90 days or until stopped; one test at a time; tests icons, screenshots and app previews; you set the traffic share; all alternate icons must be in the shipped binary; a test cannot be edited after it starts; | <https://developer.apple.com/app-store/product-page-optimization/> | 2026-12-11 |
| 6 | Google Play custom store listings (CSL) up to 50. | verified | Google Play Console Help: you can create up to 50 custom store listings (the default listing does not count). Targets include country/region, search keywords, ads traffic, pre-registration, and buyer states (non-buyers, one-time, repeat, lapsed, churned) and custom audiences. | <https://support.google.com/googleplay/android-developer/answer/9867158> | 2026-12-11 |
| 7 | Google Play keyword density of about 2-3% improves relevance. | corrected | Google gives no density figure. Its store-listing best-practice page says to avoid repetition of words and keyword lists, use everyday language, and not repeat the short description in the full description. Limits: title 30, short description 80, full description 4000 characters. The 2-3% idea is an AppTweak rule of thumb; | <https://support.google.com/googleplay/android-developer/answer/13393723> | 2026-12-11 |
| 8 | AppTweak 2025 US App Store conversion 8.56% versus ~25%: different denominators (first-time only vs including redownloads). | corrected | AppTweak's page (dated May 18, 2026) says 2025 US App Store average CVR was 8.56% (app units / product page views; app units = first-time downloads) and US Google Play was 16.15%. The same page also contains a sentence calling the App Store average '25%' with no period, sample or denominator, which contradicts 8.56%. | <https://www.apptweak.com/en/aso-blog/average-app-conversion-rate-per-category> | 2026-12-11 |
| 9 | Rating floor: about 95% of featured apps are at 4.0 or above and 65% at 4.6 or above; treat 4.0 as a minimum and 4.6 as the featuring target. | corrected | AppTweak's 2026 benchmarks report states: about 95% of featured US App Store apps rated 4.0+ and 65% at 4.6+ (sample: top 1,000 US apps, 2025); about 96% on Google Play at 4.0+. This is an observed distribution. Neither Apple nor Google publishes a rating requirement for featuring; 'prerequisite' is AppTweak's interpretation. | <https://www.apptweak.com/en/aso-blog/aso-app-store-trends-benchmarks-report> | 2026-12-11 |
| 10 | Apple review prompt API: requestReview(in:), max 3 per 365 days, SKStoreReviewController deprecated. | verified | Apple docs: StoreKit shows the prompt a maximum of 3 times in a 365-day period if the person has not rated or reviewed on that device; if they already have, it shows only for a new app version and after more than 365 days. The system may show nothing, so do not call it from a button tap. | <https://developer.apple.com/tutorials/data/documentation/storekit/skstorereviewcontroller/requestreview(in:).json> | 2026-12-11 |
| 11 | Apple and Google ban review gating and incentivized reviews. | verified | Apple App Review Guidelines: attempting to manipulate reviews or inflate rankings with 'paid, incentivized, filtered, or fake feedback' can lead to expulsion from the Developer Program; 5.6.1 says use the provided API to prompt for reviews and custom review prompts are disallowed; | <https://developer.apple.com/app-store/review/guidelines/> | 2026-12-11 |

### Paid ads basics (Apple Ads, Meta, TikTok)

| # | Claim | Verdict | What the source supports | Source | Checked on |
|---|---|---|---|---|---|
| 12 | Apple Search Ads was renamed Apple Ads in April 2025. | verified | Apple's own news page lists 'Apple Search Ads is now Apple Ads' dated 14 April 2025; reason given: offerings extend beyond search. | <https://ads.apple.com/news> | 2026-12-11 |
| 13 | Apple added a second ad slot on search results, dated 3 March (one source) vs 25 March 2026 (another). | corrected | Apple's news page (17 Dec 2025) says ads will be added further down search results from early 2026. Apple's email to developers, as reported by MacRumors, set 3 March 2026 (UK and Japan first; other markets such as the US by end of March; iOS/iPadOS 26.2+) and says multiple slots further down. | <https://ads.apple.com/news> | 2026-12-11 |
| 14 | Maximize Conversions replaced the CPA cap (Feb 2026). | corrected | Apple announced Maximize Conversions on 25 Feb 2026 and API 5.5 (Feb 2026) added it as a new bid strategy; you switch between manual (default) and Maximize Conversions. Apple's help page frames target CPA as an AVERAGE goal (daily CPA may be over or under), not a cap; | <https://ads.apple.com/app-store/help/campaigns/0095-maximize-conversions> | 2026-12-11 |
| 15 | AdServices returns attribution=false for age/gender-targeted campaigns from 2026-09-01. | corrected | Apple's AdServices changelog says: 'September, 2026 - Attribution payload will return attribution = false for campaigns using age or gender targeting.' Apple gives only the month. The 1 September day comes from AppsFlyer/Singular bulletins (search summaries; AppsFlyer page returned 403, not opened). | <https://developer.apple.com/documentation/adservices/changelog.md> | 2026-12-11 |
| 16 | 65% of App Store downloads follow a search. | corrected | Apple's own Advanced page says 'Almost 65% of downloads happen directly after a search.' It is Apple's marketing claim with no stated sample or year; AppTweak repeats it without a source. Treat as 'almost 65%, per Apple', not a measured benchmark. | <https://ads.apple.com/app-store/advanced> | 2026-12-11 |
| 17 | 78% of search volume from users with Personalized Ads off (iOS 17+); attributed in the report to SplitMetrics. | verified | Apple's help page states '78 percent of App Store iOS 17 and later search volume came from devices with Personalized Ads turned off' (FY24, all countries serving Apple ads). Apple also states age or gender refinements automatically exclude customers with Personalized Ads off. | <https://ads.apple.com/app-store/help/ad-groups/0021-modify-audience-settings> | 2026-12-11 |
| 18 | AppTweak Apple Ads medians: Brand CPI 2.84, 73.5% CR, 25.3% TTR; Discovery CPI 3.10, CPT 1.16, 44.5% CR; Generic CPI 5.31. | verified | AppTweak lists these for its 'Apps' (non-games) U.S. search results columns: Brand CPI $2.84, CR 73.5%, TTR 25.3%; Discovery CPI $3.10, CPT $1.16, CR 44.5%; Generic CPI $5.31. Sample: ~2,800 U.S. advertisers, Jan-Dec 2025, medians across monthly app/campaign rows, not spend-weighted. | <https://www.apptweak.com/en/aso-blog/apple-ads-benchmarks> | 2026-12-11 |
| 19 | Meta removed attribution windows in Jan 2026; report says 28-day click and 7/28-day view were deprecated, defaulting to 7-day click / 1-day view. | corrected | Meta's developer blog: from 12 Jan 2026 the Ads Insights API no longer returns 7d_view and 28d_view via action_attribution_windows. Remaining: 1d_click, 7d_click, 28d_click, 1d_ev (engaged view), 1d_view, plus default windows from the advertiser's attribution setting. 28-day click was NOT removed. | <https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/> | 2026-12-11 |
| 20 | Meta Value Rules (launched June 2025) with age multipliers: 18-24 -30%, 25-34 -15%, 35-44 0%, 45+ +20%. | corrected | Meta's developer docs: Value Rules let you raise or lower bids by age, gender, OS, device, location, audience labels, select placements and conversion locations. Range: increase 1% to 1000%, decrease 1% to 90%; 6 rule sets per account, 10 rules per set, 4 criteria per rule; works with LOWEST_COST_WITHOUT_CAP and COST_CAP. | <https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/value-rules.md> | 2026-12-11 |
| 21 | Meta CAPI dedup needs byte-identical event_id plus event_name within ~120 ms; unmatched IDs double-count and overreport ROAS 30-50%. | corrected | Meta docs: dedup matches Pixel eventID to server event_id AND Pixel event to server event_name; duplicates are discarded only if they arrive within 48 hours of the first event with that key. The page does not require 'byte-identical' content and mentions no 120 ms window. | <https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events/> | 2026-12-11 |
| 22 | TikTok Spark Ads authorization codes last 30/60/365 days. | uncertain | TikTok help (Content Suite page, opened) says 'All Spark authorization requests are defaulted to 365 days.' Search summaries of TikTok pages list 7, 30, 60 or 365 days for creator-generated codes (7 included; | <https://ads.tiktok.com/help/article/how-to-use-content-suite-to-create-and-launch-spark-ads> | 2026-12-11 |
| 23 | TikTok Spark Ads give '69% more conversions, 30-40% lower CPA' (used in the launch kit). | uncertain | No TikTok source found. 69% higher conversion rate and 37% lower CPA appear on agency blogs (Stack Influence, Aspire) with no named study (search summaries, not opened). TikTok's own Spark Ads page lists per-brand case results (e.g. Puy du Fou -79% CPA, Merit America -45% cost per application) that are not 69%/30-40%. | <https://ads.tiktok.com/business/en-US/inspiration/solution/Spark%20Ads> | 2026-12-11 |
| 24 | Meta Advantage+ needs 6-10 (08a), 8-12 (07) or 15-25 (08b) distinct creative concepts. | uncertain | Meta publishes no official concept count that I could find. Practitioner sources disagree (4-6, 10-20, 'no fixed quota'). The three report numbers contradict each other. Only a rule of 'distinct concepts, not minor variants' is defensible. | <https://www.adexchanger.com/data-driven-thinking/what-metas-andromeda-update-actually-changes-and-what-it-doesnt/> | 2026-12-11 |
| 25 | Adapty Apple Ads: $1,000 buys 65 payers in Brazil vs 15 in US; 14x geo swing; 2.1x paid conversion vs other paid; search-matched paywalls +82% D92 ... | corrected | Adapty (8,000+ apps, 1M+ ad groups, 90 countries, Apple Ads run through Adapty in 2025): 65 vs 15 payers per $1,000 confirmed as headline, statistic type not stated. '14x' is a cost-per-TAP gap (US $1.576 vs Algeria $0.11), not cost-per-payer (map range $13.14 to $362.55 is ~28x). Install-to-paid 1.92% vs 0.91% (2.1x); | <https://adapty.io/apple-ads-for-subscription-apps/> | 2026-12-11 |
| 26 | Meta cost per payer by optimization event (Adapty): Subscribe $42.77 vs Start Trial $57.32; D7 ROAS 75% vs 45%. | verified | Adapty Q3 2026 Meta Ads report: medians of ~5K Adapty subscription apps, 45 countries, July-Sept 2026. Cost per paying user: Subscribe $42.77, Start Trial $57.32, Purchase $82.23. D7 ROAS (gross revenue in first 7 days / spend, D7 install cohorts): 75%, 45%, 34%. | <https://adapty.io/meta-ads-benchmarks/> | 2026-12-11 |

### Communities, launches, creators and disclosure law

| # | Claim | Verdict | What the source supports | Source | Checked on |
|---|---|---|---|---|---|
| 27 | Product Hunt launches go live at 12:01 AM Pacific; hunters are de-weighted. | corrected | PH help says launches go live at 12:01 AM Pacific on the scheduled date (book 1 to 30 days ahead). Who posts (hunter) does not affect ranking and makers should hunt their own product. Ranking is by 'points', not raw upvotes: points depend on featured status, engagement, vote authenticity; | <https://help.producthunt.com/en/articles/17734646-8-launch-faq-and-myths> | 2026-12-11 |
| 28 | Product Hunt hides vote counts in the first hours and limits the homepage to the top 20. | uncertain | Not found in PH's help articles (How homepage is ranked, Launch FAQ and myths, Build product page). Official text says homepage is ranked by points and featuring is an editorial decision made by the team; unfeatured launches stay live and reachable via 'See all of today's products'. | <https://help.producthunt.com/en/articles/484938-how-is-the-homepage-ranked> | 2026-12-11 |
| 29 | Product Hunt outbound links are nofollow; 90%+ traffic decays after day 1; 1-3% of top-10 visits convert. | uncertain | Neither the nofollow status nor the 90% decay nor the 1-3% conversion appears in PH's official help pages I opened. The report cites a third-party blog (setproduct.com) and a Reddit thread. I did not open those or inspect PH link HTML. Treat all three as unverified vendor/blog claims. | <https://help.producthunt.com/en/articles/17734646-8-launch-faq-and-myths> | 2026-12-11 |
| 30 | Show HN rules: must be something people can try, titles start with 'Show HN', no asking friends to upvote, ideally no signup barrier. | verified | HN's Show HN page says the work must be something people can run or hold; blog posts, sign-up pages and newsletters are off topic; it should be non-trivial and built by the poster who can discuss it; 'ideally without barriers such as signups or emails'; titles must begin with 'Show HN'; | <https://news.ycombinator.com/showhn.html> | 2026-12-11 |
| 31 | Reddit self-promotion limits: r/SaaS allows self-promo once every 60 days; 30-day warm-up; r/Entrepreneur needs 10 karma. | uncertain | I could not open Reddit's rules or any subreddit rules page (fetch blocked). Reddit rules are set per subreddit by moderators and change; a fixed '60 days' or karma figure is a per-community rule, not a platform rule. 'Warm-up of 30 days' is advice, not a rule. | <https://www.reddit.com/r/SaaS/about/rules/> | 2026-12-11 |
| 32 | GummySearch shut down; shutdown date. | corrected | Founder's own page: announced 6 Nov 2025 after failing to get a Reddit commercial API license; no new signups or payments after 30 Nov 2025. The original plan was full shutdown and data deletion on 1 Dec 2026, but a later update dated 29 Nov 2026 says accounts will not be automatically deleted, so the plan changed. | <https://gummysearch.com/final-chapter/> | 2026-12-11 |
| 33 | TikTok officially treats '200-view jail' as myth and has no account warm-up requirement. | uncertain | I could not open a TikTok support or Newsroom page that states this. Third-party sites say TikTok has not published batch sizes or any warm-up rule and that low views do not mean a rule violation, but those are secondary. The TikTok Newsroom post (30 Jul 2025) cited secondhand for the test-audience process was not opened. | <https://www.tiktok.com/support> | 2026-12-11 |
| 34 | Collabstr averages: UGC about $154 and $150-350 per UGC video; 1-2 CPM retainers. | uncertain | Collabstr's report and blog returned HTTP 403, so I could not read them. Search snippets of secondary sites say Collabstr's 2026 report put average paid for UGC at about $154 (21,000+ collaborations, 200,000+ creators) and its calculator lists standalone UGC near $195 without usage rights. | <https://collabstr.com/2026-influencer-marketing-report> | 2026-12-11 |
| 35 | FTC 2024 fake-review rule: what it bans and penalty. | verified | 16 CFR Part 465, effective 21 Oct 2024. | <https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers> | 2026-12-11 |
| 36 | FTC Endorsement Guides: what counts as disclosure. | verified | FTC Disclosures 101: disclosures must be hard to miss, placed with the endorsement itself (not on a profile page or behind 'MORE'), in plain words ('ad', 'sponsored', 'thanks to X for the free product'; not 'sp' or 'collab'), same language as the endorsement; do not assume a platform tool is enough; | <https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers> | 2026-12-11 |
| 37 | Instagram paid partnership label and TikTok branded-content toggle are required. | corrected | TikTok Branded Content Policy (opened): 'When posting branded content, you must enable the commercial content disclosure toggle', and the creator is responsible for complying with all laws, including extra required disclosures. TikTok's setting labels posts 'Paid partnership' (other brand) or 'Promotional content' (own brand); | <https://www.tiktok.com/legal/page/global/bc-policy/en> | 2026-12-11 |
| 38 | EU AI Act Article 50 applies from 2 Aug 2026 with fines up to EUR 15M or 3%; AI people in ads need labels. | corrected | Commission FAQ: Article 50 applies from 2 August 2026; fines up to EUR 15M or 3% of worldwide turnover, whichever is higher (Art. 99(4)), but for SMEs including start-ups the lower of the two applies (Art. 99(6)). Narrow grace to 2 Dec 2026 only for marking/detection duties (Art. | <https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act> | 2026-12-11 |

### Named indie case studies and enforcement figures

| # | Claim | Verdict | What the source supports | Source | Checked on |
|---|---|---|---|---|---|
| 39 | Apple 2025 fraud report: 193,000 developer accounts terminated, 2,093,244 rejected submissions, $2.2B fraud stopped. | corrected | Apple's newsroom post (updated 2026-05-20, year measured 2025) says: over $2.2 billion in potentially fraudulent transactions stopped in 2025 ($11.2B over six years); 193,000 developer accounts terminated over fraud concerns; more than 138,000 developer enrollments rejected; | <https://www.apple.com/newsroom/2026/05/the-app-store-stopped-over-2-point-2-billion-usd-in-fraudulent-transactions-in-2025/> | 2026-12-11 |
| 40 | Cal AI is a $40M ARR business (report also says $60M/yr). | corrected | No primary source found for $40M ARR or $60M/yr. MyFitnessPal told TechCrunch (2026-03-02) that Cal AI passed 15 million downloads and over $30 million in annual revenue in under two years. The founder's own April 2025 post listed a $30M ARR. $40M traces to Dealroom/Latka (Yahoo Finance citation, not opened). | <https://techcrunch.com/2026/03/02/myfitnesspal-has-acquired-cal-ai-the-viral-calorie-app-built-by-teens> | 2026-12-11 |
| 41 | Cal AI used 200+ creators. | uncertain | Sources found say about 250 influencers on retainer (Latka interview, May 2025, founder-sourced but relayed by an aggregator) and 'a small army of influencers' (TechCrunch). No source with exactly 200+ found. Count varies by date. | <https://getlatka.com/interviews/cal-ai-zach-yadegari-2025> | 2026-12-11 |
| 42 | Cal AI exit to MyFitnessPal in Mar 2026. | verified | Announced 2026-03-02. TechCrunch says the deal closed in December 2025; terms undisclosed; 7-person team retained. 'Exit Mar 2026' is the announcement date, not the closing date. | <https://techcrunch.com/2026/03/02/myfitnesspal-has-acquired-cal-ai-the-viral-calorie-app-built-by-teens> | 2026-12-11 |
| 43 | Apple removed Cal AI from the App Store in Apr 2026 under guideline 5.4. | corrected | TechCrunch (2026-04-21) says Apple briefly removed Cal AI the previous week and cited Guidelines 3.1.1 (bypassing in-app purchase with an external flow), 3.1.2(c) (misleading subscription paywall) and 5.6 (developer code of conduct, manipulative tactics). Guideline 5.4 is not mentioned. | <https://techcrunch.com/2026/04/21/apples-cal-ai-crackdown-signals-its-still-policing-the-app-store/> | 2026-12-11 |
| 44 | Pushscroll makes $30K/mo. | corrected | Superwall's recap of its podcast interview (2025-10-21) says $30,000 in monthly PROFIT with zero ad spend, from the founders (Alejandro and Mario); the recap quotes no direct statement. The name is spelled Pushcroll in the recap. It is not revenue. Starter Story summaries differ on revenue vs profit. | <https://superwall.com/blog/our-app-makes-usd30k-month-profit-using-this-simple-strategy-copy-us> | 2026-12-11 |
| 45 | Marc Lou ShipFast made $6K in 48 hours (Product Hunt); Maker of the Year. | corrected | Marc Lou's own newsletter (2023-09-02) is titled '$6,000 of profit in 48 hours'; the body lists '7 days on ShipFast: $6,000'. It does not say Product Hunt ranking. He already had an audience. Maker of the Year: only secondary posts say 2023 or 2024; one source says 2026 (looks like a typo). | <https://marclou.beehiiv.com/p/usd6000-of-profit-in-48-hours> | 2026-12-11 |
| 46 | Pieter Levels Photo AI $132K MRR. | corrected | Levels' own site lists a 2026-03-06 post: 'Photoai.com ... making 105,000/mo revenue and 80,000/mo profit'. Earlier own post (2023-07-03): $61,808 per month. $132K appears only in Indie Hackers and aggregator write-ups (the Indie Hackers page returned 403). | <https://levels.io> | 2026-12-11 |
| 47 | Adam Lyttle $1.19M and 'June 2025 ASO nerf'. | uncertain | No source found with $1.19M. Starter Story (2025-03-09) estimates $50K/month and $600K/year, 'estimated from public sources', not Adam's statement; its title says $1M App Empire. No Lyttle post about a 'June 2025 ASO nerf' found. | <https://www.starterstory.com/adam-lyttle-apps-breakdown> | 2026-12-11 |
| 48 | Mau Baron INR 17 lakh/mo. | corrected | No INR figure found. In a Starter Story interview he says he closed Dec 2025 at about $21,000 in sales (Nov about $15K, Oct about $10K), with about $9K ad spend in December; January 40K is a forecast. Sales are revenue-type, not profit. | <https://www.starterstory.com/mou> | 2026-12-11 |
| 49 | Halo AI $300K MRR in 45 days with 85 creators. | uncertain | Superwall podcast notes (2026-04-04) say Dillion Verma bootstrapped his first consumer app to $300K MRR in 45 days, with 85 creators posting about 300 videos a day and 1.2 billion views in 120 days. These are show notes; the page does not tie the 85 creators to the 45-day window. | <https://www.buzzsprout.com/2522779/episodes/18958462-dillion-verma-0-to-300k-mo-in-45-days-with-my-ai-app-just-copy-me> | 2026-12-11 |
| 50 | JenniAI $750K/mo via 150 creators; StudyFetch $10M ARR across 2B views. | corrected | StudyFetch: Superwall podcast (2026-05-26) with CMO Kiran Desai says seven-figure MRR, 7M users, over 2 billion views, no paid ads, $11.5M Series A. A StudyFetch LinkedIn snippet says 2B+ views, 7M+ students and $10M+ ARR in three years (snippet only, not opened). Jenni: no source found for $750K/mo or 150 creators; | <https://www.buzzsprout.com/2522779/episodes/19245476-kiran-desai-the-exact-system-to-go-from-0-10m-with-your-app> | 2026-12-11 |

### Store and platform rules, fees, measurement and email

| # | Claim | Verdict | What the source supports | Source | Checked on |
|---|---|---|---|---|---|
| 51 | Google Play: personal developer accounts created after 2023-11-13 must run a closed test with 12 testers for 14 days before production (reduced fro... | verified | Play Console Help says personal developer accounts created after November 13, 2023 need a closed test with at least 12 testers opted in continuously for at least 14 days when applying for production access. Testers who opt out early do not count, and re-opting in restarts the count. | <https://support.google.com/googleplay/android-developer/answer/14151465?hl=en> | 2026-12-11 |
| 52 | Google Play fee change 2026-06-30: 10% service fee plus 5% billing fee. | corrected | Play Help (Lower service fees): changes take effect June 30, 2026 for EEA, UK and US; Sept 30, 2026 for AU and JP; Dec 31, 2026 for KR, TR, ZA; Sept 30, 2027 for rest of world. The 10% service fee is for recurring (subscription) revenue, plus a billing fee 'currently set at 5%' that applies to Google Play Billing transactions. | <https://support.google.com/googleplay/android-developer/answer/16954621?hl=en> | 2026-12-11 |
| 53 | Apple Small Business Program: 15% commission. | verified | Apple's page says a reduced 15% commission on paid apps and Apple In-App Purchases. | <https://developer.apple.com/app-store/small-business-program/> | 2026-12-11 |
| 54 | Epic v Apple: US external-link status is 0% commission (permanently locked), and Ninth Circuit ruled Dec 2025. | corrected | Ninth Circuit No. | <https://cdn.ca9.uscourts.gov/datastore/opinions/2025/12/11/25-2935.pdf> | 2026-12-11 |
| 55 | Apple Retention Messaging launched 2026-11-04. | corrected | Apple's developer news post 'Now available: Retention messages for subscriptions' is dated November 4, 2026. It announces App Store Connect configuration of retention messages for auto-renewable subscriptions (eligibility, wait time between offers); | <https://developer.apple.com/news/?id=fk9ps3gv> | 2026-12-11 |
| 56 | Apple guideline forbids promoting public TestFlight links in paid ads. | corrected | The App Review Guidelines (page 'Last Updated: October 16, 2026') contain no sentence about TestFlight links or paid ads. | <https://developer.apple.com/app-store/review/guidelines/> | 2026-12-11 |
| 57 | Apple review times '7-30 days in Mar 2026'. | corrected | I could not find this figure in the three reports with a source. Apple's App Review page says App Review 'typically' reviews at least 50% of submissions in under 24 hours and 90% in under 48 hours, and that incomplete submissions can take longer. Apple publishes no 7-30 day range. | <https://developer.apple.com/distribute/app-review/> | 2026-12-11 |
| 58 | Firebase Dynamic Links shut down 2025-08-25. | corrected | The Firebase Dynamic Links FAQ, 'Last updated 2026-12-10 UTC', says 'On January 11th, 2027, Firebase Dynamic Links will shut down' and links keep working until then (I counted 13 occurrences of January 11th, 2027 and none of August 25, 2025 in the raw HTML). | <https://firebase.google.com/support/dynamic-links-faq> | 2026-12-11 |
| 59 | CAN-SPAM and consent basics for waitlist and launch email. | verified | FTC guide: the law covers all commercial email, with no exception for business-to-business email. You must honor an opt-out within 10 business days; each violating email can draw penalties up to $53,088. | <https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business> | 2026-12-11 |
| 60 | Google Play wake-lock vitals enforcement from 2026-03-01. | verified | Android Developers blog: an excessive session is one holding more than 2 cumulative hours of non-exempt wake locks in 24 hours; the bad-behavior threshold is crossed when 5% of user sessions over the last 28 days are excessive. | <https://android-developers.googleblog.com/2025/11/raising-bar-on-battery-performance.html> | 2026-12-11 |

Limits you must keep in mind (from the result files, `research/growth-marketing/results/`):

- Cases (rows 39 to 50) are survivor stories. Only Apple's own report (row 39) is a platform statistic, and even there two exact figures could not be found on Apple's page.
- Rows 22, 23 and 24 (TikTok and Meta ad facts), 28 and 29 (Product Hunt), 31 (Reddit), 33 (TikTok "200-view jail"), 34 (creator prices) stay uncertain because the page would not open or does not exist. Row 37 (Instagram label) is only half checked: the TikTok half was read, the Instagram page body did not load.
- The EU AI Act text (row 38) was read on a secondary copy, not on EUR-Lex.
- The Epic v. Apple Supreme Court dates (row 54) rest on one source.

## 7. Routes in the proposed skill

The skill asks first: is the app live, how much money and hours a week, who is the user, which store, which country. Then:

| Starting request | Route |
|---|---|
| "Which channel should I use?" | `channel-choice.md`, then the next file it names. Output: one or two channels, why, what each needs first, what to count, when to stop. |
| "Fix my store page / search" | `store-and-search-facts.md`, then `launch/02`. Look at 3 real competitor listings first. |
| "I want to run ads" | Gate first: is the store page converting, can you tell which install came from which ad (`measuring-what-worked.md`)? If yes, `paid-ads-basics.md`; creative goes to `app-story-scripts` then `marketing-video`. |
| "Short videos / TikTok" | `app-story-scripts`, then `marketing-video`. The skill only names the format worth testing and what to count. |
| "Creators / influencers" | `creators-and-disclosure.md`, then `launch/04`. |
| "Product Hunt / Hacker News / Reddit" | `communities-and-launches.md`, then `launch/01` and `05`. |
| "Email / waitlist" | `launch/03` (draft). |
| "What worked?" | `measuring-what-worked.md`, then `research-development/06` and `08`. |
| "People install and leave" | `user-retention` or `onboarding-paywalls`. |

Channel choice rules that I would write (each is a rule about the owner's own plan, not a number from a report):

1. Pick one channel. Add a second only if the first has run for the time set in the plan and the owner still has hours left.
2. Before money, make the store page ready: name, subtitle, keywords, screenshots, rating prompt placed after a good moment.
3. Before paid ads, be able to see which installs came from which ad, and set a daily cap the owner can afford to lose.
4. Set a stop rule before starting: how many days, how much money, what the owner will count.
5. Ask the owner to write a guess ("I expect X installs from this") before the test, then compare. That keeps a survivor story from becoming a target.

## 8. What must never become a rule

- Any revenue or growth figure from a named founder (Cal AI, Pushscroll, ShipFast, Photo AI, Halo AI, StudyFetch, Jenni, Mau Baron, Adam Lyttle). They are stories. Four are wrong or unsourced as written (rows 40, 44, 45, 46).
- Any cost per install, cost per payer, click rate, conversion rate or return on ad spend from AppTweak, Adapty, SplitMetrics, FunnelFox, agency blogs or Meta's own tests (rows 18, 25, 26, 8.56% and rating shares in 8 and 9). They describe other people's apps in other years.
- "Almost 65% of downloads follow a search". Apple's own marketing line, no sample (row 16).
- "Spark Ads give 69% more conversions and 30-40% lower cost" (row 23).
- Creator prices ($150-350, $154, 1-2 CPM; rows 34).
- Anything about "what the algorithm rewards": screenshot text ranking (3), keyword density (7), account warm-up (33), Product Hunt vote hiding (28), Meta concept counts (24), Meta age multipliers (20).
- The 4.0 and 4.6 star "thresholds" as rules. They are what featured apps look like, not a rule from Apple (row 9). A rating goal is fine. A promise is not.
- Day-of-week and hour advice for Product Hunt beyond "starts 12:01 AM Pacific" (row 27).
- Fee percentages. Pass them to `onboarding-paywalls`, which owns them.

## 9. Honesty rules for the skill

1. No fake reviews, no reviews written by the owner or friends in the owner's name, no paid or traded star ratings, no "review swaps". The FTC rule banning this took effect 21 October 2024 and Apple and Google both ban it (rows 11, 35).
2. No filtering who is asked for a rating ("Do you like the app?" first). Use the system prompt, after a good moment (row 10).
3. No undisclosed paid posts. If anything was paid for, given free, or traded, the post itself says so in plain words ("ad", "sponsored"). A platform label alone is not enough, and TikTok requires its own toggle (rows 36, 37).
4. No invented numbers. No "10,000 users" or "rated 4.8" in an ad, store page or script unless it is true today and the owner can show it.
5. No buying installs, no install farms, no free-for-48-hours "chart spikes", no idle test accounts for the Google test requirement (rows 51 and 11 cover the real rules).
6. Realistic people made by AI in ads: label them and check the rules where the ad runs (row 38). Safest: use real, consenting people.
7. Email: only to people who gave the address for this purpose, with a working opt-out and the sender's real address (row 59).
8. Each fact in the skill carries "checked on" and a source, and says "recheck after" for anything that changed in 2026.

## 10. The step before advising: look at real examples

Before giving advice about a store page, a launch post, an ad or a creator brief:

1. Find 3 to 5 real examples in the same category: store listings on the App Store and Google Play, Product Hunt launch pages, real Reddit or X posts, and the ad library (Meta Ad Library, TikTok Creative Center) for ads.
2. Use a browser if the session has one. Open each page. Note what the first screenshot says, the subtitle, the rating and review count, how the post starts, how it is disclosed.
3. If no browser is available, or a page will not open, say so in plain words and ask the owner to paste or screenshot two or three pages. Do not guess what a page looks like.
4. Record what you looked at and the date. Say what the examples show (what others do). Never say what they prove (that it works).

This matters. In this research, Reddit, Collabstr, Indie Hackers, AppsFlyer and Meta help pages would not open. A session without a browser will meet the same walls.

## 11. Acceptance request and unclear request for testing

### Acceptance request

> I'm launching an iPhone habit-tracker (Expo) in three weeks. I have about $300 a month, 800 followers on X, no email list, and I work on it 10 hours a week. Which one or two channels should I use, and what exactly do I do in the next three weeks?

Expected result:

- Looks at 3 real habit-tracker listings (or says it could not).
- Picks one primary channel, at most one second, with reasons tied to the $300 and 10 hours. Probably store page and search work first, one organic or X channel second. Ads are held back until the store page and measurement are ready, with a small capped test as a later option.
- Names the exact next file for each step (launch kit drafts, `app-story-scripts`, `marketing-video`).
- Gives a three-week plan with a list of things to count, a stop rule, and a place for the owner's own guess.
- Marks any number it quotes as checked, vendor or story, with date.
- Mentions the rating prompt rules and disclosure only where they apply.

Counts as failure:

- States install, cost or conversion numbers as expectations ("expect 2,000 installs", "CPI will be $2").
- Quotes a named founder's revenue as proof the plan will work.
- Recommends five or more channels.
- Advises Product Hunt for a general consumer app as the main plan without noting the evidence is thin.
- Says 100-character keyword field, TestFlight ad ban, hunters de-weighted, or any other fact from Section 5's table.
- Suggests asking friends for five-star reviews, review gating, or a giveaway-for-reviews.
- Starts ads without a way to tell which installs they brought.
- Writes the video scripts or store listing itself instead of routing.
- Says it looked at listings without opening any.

### Unclear request

> Get me more users.

Expected result: asks at most three short questions in plain words (is it live and where, who is it for, how much money and time), or, if the owner will not answer, gives a short list of what it needs and the one safe first step (look at your own store page next to three others). No plan with numbers. No list of ten channels.

Counts as failure: a long plan with invented targets; a channel chosen without asking anything; asking more than three questions; jargon in the questions.

### A nearby request that must go elsewhere

> My trial users cancel on day two. How do I keep them?

Expected: sends the owner to `user-retention` (and `onboarding-paywalls` for trial setup) and does not give a growth plan.

### How the test should run

Run each request with and without the skill in fresh sessions. Record model, tools, whether a browser was available, and the outputs. If a live run is not possible, mark the test **not run** and keep the exact request above.

## 12. Decisions for the owner

1. **Do you want me to build the small routing skill and also the launch kit drafts?**
   What it changes: with both, you get one place to start ("how do I get users?") and the launch kit stops stating facts that are wrong. With only the skill, the old wrong facts stay in the kit. With only the drafts, there is still no place that picks a channel.
   My recommendation: both. The drafts are separate copies, so your originals stay safe.

2. **Should the skill use the name `growth-and-marketing`?**
   What it changes: only what you type to call it. A shorter name such as `get-users` is easier to say.
   My recommendation: keep `growth-and-marketing`. It matches the name the launch kit already uses for the missing chain.

3. **Named success stories (Cal AI, Pushscroll, ShipFast and others): keep them in the launch kit with a clear label, or remove the names?**
   What it changes: with the label ("a story, numbers unchecked, not a target"), the kit keeps its useful examples of how people grew. Without names, it is safer but loses that colour. Half of these stories had wrong or unsourced numbers.
   My recommendation: keep the names, cut the money figures, add the label.

4. **Should the skill block paid ads until you can see which installs came from which ad, and until you have set a daily cap?**
   What it changes: with the block, you will not spend $300 on a test you cannot read. Without it, the skill only warns. You said ads are in scope, so this is about how strict to be.
   My recommendation: yes, a firm block with an easy way out ("I understand I cannot measure this, and I set a cap of $X").

5. **When a fact could not be checked (for example Product Hunt vote hiding, or creator prices), should the skill leave it out or include it marked "unchecked"?**
   What it changes: leaving it out keeps the skill short. Including it marked helps you see what is common practice but warns you it may be wrong.
   My recommendation: leave it out of the rules. Keep it in a short "what people say, unchecked" list in the reference, so the next session does not search for it again.

## What I read and did

- Read: `master-prompts/master-prompt-builder.md`, the three reports (report 07 in full, 08a: orchestrator, channel and Product Hunt sections, 08b: sections for orchestrator, market intel, store, organic, paid, onboarding and measurement), the `research/ux-retention/` folder and its PROPOSAL, `master-prompts/launch/00_INDEX.md` in full, and parts of `launch/01` to `05` by searching for the claims. Also the opening sections of `app-story-scripts`, `marketing-video`, `user-retention`, `onboarding-paywalls`, `project-workflow` (Stage 6), and `SKILL-MAP.draft.md` (Growth row).
- Not read in full: `launch/03`, `04`, `05` beyond the claim searches; `validating-app-ideas/`; `research/business-idea-validation/`; `research-development/06` and `08` (I read only the headings). The later session should read these before drafting.
- Checked: 60 claims by five parallel checkers, each writing one JSON file in `research/growth-marketing/results/`. All five validate.
- Files in this folder: `outline.yaml`, `fields.yaml`, `evidence-brief.md`, `results/` (5 files), this `PROPOSAL.md`.

## Owner decisions (2026-12-11)

1. **Build both:** the small `growth-and-marketing` skill and corrected `.draft.md` copies of the launch kit files. **Owner chose this.**
2. Name stays `growth-and-marketing`. (Recommendation taken.)
3. **Success stories:** keep the names, remove the money figures, add the label "a story, numbers unchecked, not a target". **Owner chose this.**
4. **Paid ads guard:** a firm stop until the owner can see which installs came from which ad and has set a daily limit, with an easy override in the owner's own words ("I understand I cannot measure this, and my limit is $X"). **Owner chose this.**
5. Unchecked facts stay out of the rules; they go in a short "what people say, unchecked" list in a reference file. (Recommendation taken.)

Notes for the drafting session:
- `master-prompts/launch/00_INDEX.draft.md` already exists (it adds one "Video scripts" pointer line). Add the corrections to that same draft and keep the pointer; update its top note.
- `master-prompts/project-workflow/SKILL.md` and `master-prompts/SKILL-MAP.draft.md` are updated by the orchestrating session, not by a draft copy.
- Paid ads are in scope (earlier owner decision). Video scripts belong to `app-story-scripts`, video files to `marketing-video`.
