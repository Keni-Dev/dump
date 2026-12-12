# Proposal: product teardown method

Date: 2026-12-11. Status: proposal only. Nothing is drafted. Nothing outside `research/product-teardowns/` was created or changed.

Working copy: the source collection at `/Users/keni/Downloads/MAIN PROMPTSSSS` (top-level `master-prompts/`, `research/`, `skills/`).

## 1. The recommendation in short

Your expectation holds. The library needs a **method**, not a set of ready-made teardowns. The research shows why: of 48 claims I checked, 28 were wrong or overstated and 3 could not be confirmed. Most of the damage sits in exactly the things a stored teardown would contain: revenue and download numbers for named apps, "this test lifted X%" stories, and "how the app looks now".

**Make one small new skill, `product-teardown`.** Do not fold it into `research-development/03_feature_and_market_analysis.md`. Section 4 gives the argument. Section 5 lists the files.

## 2. The job, in one paragraph

You name one app, or a few screens or recordings of it. The skill takes it apart in a fixed order: store page, first launch to first value, paywall, the one thing the app does, the hooks that bring people back, price, and the cancel path. It records only what was actually seen, with the app version and the date. Everything else is labelled "read about" (with who said it) or "guessed" (with why). It ends with a short table that says which finding goes to which design skill, and what to measure before believing it helps. It never says why an app grew, and it never stores a teardown as a lasting fact.

## 3. When it triggers, and when another skill is right

| The request | Right place |
|---|---|
| "Take apart [app]: onboarding, paywall, hooks, listing, pricing" | **`product-teardown`** |
| "Show me how real apps do a paywall / cancel screen / streak" (one pattern, many apps) | The reference-search step already inside `onboarding-paywalls`, `user-retention`, `ui-visual-craft` |
| "Here is MY paywall screenshot, improve it" | `onboarding-paywalls` |
| "Who are my competitors, is there demand, where is the gap?" | `research-development/03_feature_and_market_analysis.md`, and `validating-app-ideas/02_idea_sourcing_recon.md` for finding ideas |
| "Is my app finished / does it feel right?" | `app-quality-pass` |
| "Make my UI look as good as Linear" | `ui-visual-craft`, with its reference search |
| "Why did [app] grow so fast?" | Not answerable by a teardown. The skill says so, shows what it saw, and lists what would be needed (cohort data it cannot get). |
| "Is my redesign of my live app safe?" | `project-workflow` (existing-app case). See "Leads not followed". |

## 4. Boundaries with what exists, and why not an upgrade of 03

| File | What it already does well | What it does not do |
|---|---|---|
| `research-development/03_feature_and_market_analysis.md` | A strong claim table (feature existence, observed behaviour, vendor claim, interpreted intent, demand, performance, cause). Method choice. Output contract. Written for software, engineering and science alike. | It has no order for walking through a **live mobile app**. It does not say what to capture on a store page, how to count onboarding steps, how to record app version, or what to do when a screen needs an account or a purchase. It does not hand findings to design skills. |
| `research-development/02_exploratory_research.md` | Frames unclear problems. | Not about inspecting one product. |
| `research/ai-design-workflow/SKILL.md` and `references/reference-led-workflow.md` | How to pick, inspect and record references for **one design decision**. Good "inspect beyond the attractive screenshot" table. | A reference study answers "how should our screen look". A teardown answers "how does this whole product work, and what can we learn". Different input (a whole app), different output. |
| Reference-search steps in `ui-visual-craft`, `user-retention/references/reference-search.md`, `onboarding-paywalls` | Search galleries, open them in a browser, record "seen" or "text only". | Pattern by pattern, never one app end to end. They have no rule for numbers about a named app. |
| `validating-app-ideas/02_idea_sourcing_recon.md` | Mode C reverse-engineers named competitors for **picking an idea**, using revenue thresholds (for example 1,000 paying users). | Its aim is to choose a niche. Its revenue figures come from third-party estimates and need the labelling this research found missing. Do not change it. Hand off to it by name. |

**Why a new skill and not an upgrade of 03.** The user and input are the same as 03's "existing feature or competitor" mode, so I tested the upgrade first. It loses for three reasons. (1) 03 is a copy-and-paste prompt for any field. A phone-app capture order, store-page checklist and cancel-path rule would make it longer for every other use. (2) The design skills need a skill they can point to (`SKILL.md`, a route, a handoff). 03 has none, and its output file is a market memo, not a findings table for designers. (3) The part of 03 worth keeping is its claim-type table. The new skill points to it and does not copy it.

Concrete example. You write: "Take apart Cal AI's onboarding and paywall for my calorie app." With only 03, Claude writes a memo that mixes what it saw, what a blog said ("29 screens") and a guess about why it works. With `product-teardown`, Claude opens the store page, records the version and date, notes that "29 screens" is ASOitis's count of one recording of version 26.39.0, shows only what it saw, and hands "first paywall appears after question 16" to the onboarding skill as a thing to test, not a thing that works.

## 5. Proposed files

New skill, same place as the other new skills:

```
master-prompts/product-teardown/
  SKILL.md                        # trigger, job, route table, evidence labels, conduct rules
  references/
    capture-order-and-record.md   # the steps, the record header, the findings table, the handoff table
    reading-numbers-about-apps.md # how to read a revenue/download/test claim: who, kind, date, what it cannot show
    frameworks-and-credits.md     # Nielsen, Kano, JTBD four forces, Sequoia, Superhuman PMF: what each is, who made it, right wording
  evals/cases.md                  # the acceptance and unclear requests below, with fail lists
```

No stored teardowns. No `apps/` folder. No benchmark table.

Existing files that would get a `.draft.md` copy (originals untouched), all small:

| File | Change |
|---|---|
| `research-development/03_feature_and_market_analysis.draft.md` | One sentence in `entry_modes`, "Existing feature or competitor": for a walkthrough of a live app, use `product-teardown`. Nothing else. |
| `SKILL-MAP.draft.md` | Edit the existing draft: the "Product Teardowns" row points first to `product-teardown/SKILL.md`; add it to "Skills already in the copy". |
| `validating-app-ideas/02_idea_sourcing_recon.draft.md` | Optional. One line in Mode C: when a named competitor needs a full walkthrough, use `product-teardown`, and label its revenue figures with the rules in `reading-numbers-about-apps.md`. |

The reference-search steps in the design skills do not change. The teardown skill reuses their rules (browser first, "seen" versus "text only", references are never copied).

## 6. The teardown method, in outline

**Step 0. Fix the question and the record header.** Ask what the owner is building and which part they want to learn from (onboarding, paywall, hooks, listing, pricing). Write a header: app name, platform, app version (from the store page or the app), store region, date, device and OS if the app was run, signed-in state, who ran it (the owner or Claude), and what was not reachable.

**Step 1. Store page (seen in a browser).** Title, subtitle, screenshot order, rating and count, price and the in-app purchase list with prices, "What's New", last update date, privacy labels. This is the safest step: any visitor can see it.

**Step 2. First launch to first value.** Only from the owner's screenshots or screen recording, or a public web version, or a gallery (Mobbin, Page Flows) with its capture date shown. Count screens, questions and permission prompts, and note where an account wall sits. Record how the count was made, because other people count differently (ASOitis says 29 screens, search results for Mobbin and Lazyweb show 31 and 37 for the same app).

**Step 3. Paywall.** When it appears, which plans and prices are visible, how trial wording reads, whether a close button and Restore are visible. Record only what is on screen on that date.

**Step 4. The one thing the app does.** One real task, tap count, time. Note empty, loading and error states if reached; otherwise write "not reached".

**Step 5. Hooks that bring people back.** What the app asks for (notifications, widgets, Live Activity, streak, email) as visible. Never claim a push message's wording unless one was received.

**Step 6. Price and cancel path.** The store price list. The cancel path only as far as a normal user sees it without cancelling.

**Step 7. Numbers and stories, kept apart.** Any revenue, download, retention or "it lifted X%" claim goes in a separate table: figure, who published it, **disclosed** (filing or company statement), **self-reported** (founder or company, unaudited) or **third-party estimate**, date, and "what it does not show".

**Labels on every line.** `SEEN` (looked at it myself, with date and version), `READ` (a page says it; link, publisher, date), `GUESSED` (my inference; one-line reason). Text-only reading of a gallery page is `READ`, not `SEEN`.

**Handoff.** A table: finding | label | what it might mean for our app | which skill takes it (`onboarding-paywalls`, `user-retention`, `ui-visual-craft`, `interaction-motion`, `growth-and-marketing` for the store listing, `research-development` 03 or 05 for positioning and price) | what to measure first. A finding is a hypothesis for the receiving skill, never a requirement.

**Where it is saved.** In the owner's project, as `teardown-<app>-<date>.md`, with "recheck after" 90 days. The library keeps no teardown.

## 7. Checked claims

Checked on 2026-12-11. 48 claims were checked in five files (all pass `skills/research/validate_json.py`): **17 verified, 28 corrected, 3 uncertain**. The full text, quotes and limits are in `results/`. The table below shows the 31 rows that would change a rule (some rows combine related claims). "Verified" means the source says it, with the limits shown. It does not mean the cause is proven.

### 7.1 Named-app figures

| Claim in the report | Verdict | Corrected statement | Source | Checked |
|---|---|---|---|---|
| Cal AI 15M+ downloads, $30-50M revenue | Corrected | Over 15M downloads and over $30M annual revenue, said by MyFitnessPal (the buyer) to TechCrunch on 2026-03-02. Self-reported. The "$30-50M" range is not in the source. Price not disclosed. | [TechCrunch](https://techcrunch.com/2026/03/02/myfitnesspal-has-acquired-cal-ai-the-viral-calorie-app-built-by-teens) | 2026-12-11 |
| Cal AI spends about $770K a month on marketing | Uncertain | CNBC states it in its own narration with no named source. Source for "250 creators" not opened. | [CNBC Make It via Nightly](https://thenightly.com.au/business/cal-ai-18yo-ceo-zach-yadegari-learned-to-code-at-age-7-now-he-has-a-21-million-a-month-ai-app-c-20025032) | 2026-12-11 |
| Duolingo FY2025 revenue $1.038B; Q2 2026 DAU 58.7M | Verified | Revenue $1,037.6M in the 10-K (this is revenue, not bookings of $1,158.4M). Q2 2026 DAU 58.7M in the shareholder letter. Both disclosed. | [10-K](https://www.sec.gov/Archives/edgar/data/1562088/000162828026012494/duol-20251231.htm), [Q2 letter](https://www.sec.gov/Archives/edgar/data/0001562088/000162828026053299/q2fy26duolingo6-30x26share.htm) | 2026-12-11 |
| 15M Duolingo users with 365+ day streaks | Corrected | About 15M **daily active users** had a 365-day streak or longer **as of 2025-12-31**. About 43M DAUs had 7+ days. Disclosed in the 10-K. | [10-K](https://www.sec.gov/Archives/edgar/data/1562088/000162828026012494/duol-20251231.htm) | 2026-12-11 |
| Lovable $100M ARR in 8 months | Verified (self-reported) | Lovable announced it in July 2025. TechCrunch counts eight months from launch. Another TechCrunch piece (seen as a snippet only) counts from the first $1M, so the start point is unclear. | [TechCrunch](https://techcrunch.com/2025/07/23/eight-months-in-swedish-unicorn-lovable-crosses-the-100m-arr-milestone) | 2026-12-11 |
| Lovable $600M run rate, $13.3B valuation | Corrected | Two separate events. $13.3B came with a $400M Series C on 2026-08-12. $600M was a projection for end of August (SiliconAngle). A co-founder said "$600M revenue" on 2026-09-23 without saying run rate. All self-reported. | [SiliconAngle](https://siliconangle.com/2026/08/12/vibe-coding-startup-lovable-doubles-valuation-13-3b-400m-raise/) | 2026-12-11 |
| Finch about $30M ARR | Uncertain | One blogger's estimate ("$30-40M", no method). No statement from Finch found. | [Sparrow Apps](https://blog.sparrowapps.io/p/finch-how-a-self-care-app-hit-30m-arr-without-vc-money) | 2026-12-11 |
| Headway 60M downloads | Corrected | Headway's own press release says 60M **users**, not downloads (2026-06-01). Its App Store page and Wikipedia say 50M. Self-reported. The "1,973 ads" figure was not found. | [Press release](https://news.marketersmedia.com/headway-expands-into-physical-wellness-products-with-new-online-shop/89193627) | 2026-12-11 |

### 7.2 Paywall and onboarding test claims

| Claim | Verdict | Corrected statement | Source | Checked |
|---|---|---|---|---|
| Cal AI: 123 tests, 424 variants, 46 triggers | Verified (vendor-written) | Superwall's own marketing case study, dated 2026-04-15. It counts iOS experiments and trigger points. | [Superwall](https://superwall.com/case-studies/cal-ai) | 2026-12-11 |
| Cal AI revenue per download rose from $1 to $4 in 14 months | Corrected | Not on the page. It says monthly revenue grew over 3x in 10 months and trial-to-paid improved 31% in 12 months. Do not use $1 to $4. | [Superwall](https://superwall.com/case-studies/cal-ai) | 2026-12-11 |
| Blinkist trial timeline lifted trials 23% | Corrected | One designer's redesign test as told by Growth.Design: "trial signups +23%". No sample size or significance. Purchasely repeats it and calls it "conversion to trial". | [Growth.Design](https://growth.design/case-studies/trial-paywall-challenge) | 2026-12-11 |
| Blinkist push opt-in rose from 6% to 74% | Corrected | Same single source, no sample or period. It is opt-in to a trial-end reminder in the new flow. Growth.Design's "1,200%" is really about +1,133%. | [Growth.Design](https://growth.design/case-studies/trial-paywall-challenge) | 2026-12-11 |
| Masterly: +28% trials from a dated timeline, +14% from a default-on reminder | Corrected | Masterly's own post. It says it does not publish sample size, baseline or duration. The +14% was not tested alone. Self-reported. | [Masterly](https://www.themasterly.com/blog/paywall-design) | 2026-12-11 |
| Adapty: onboarding "friction" gave 35-72% gains, up to 300% ARPU | Corrected | Three anecdotes from three unnamed partner apps (+72% conversion, 300% ARPU, +35% to payer). Not one range. Not stated to be A/B tests. | [Adapty](https://adapty.io/blog/how-friction-can-grow-your-apps-revenue/) | 2026-12-11 |
| Defaults: opt-in 42% vs opt-out 82% | Corrected | From a hypothetical organ-donation survey (161 people, Science 2003), not a product test. The paper says opt-out was about twice opt-in. The exact 42 and 82 came from a blog summary. | [Johnson and Goldstein](https://www.dangoldstein.com/papers/JohnsonGoldstein_Defaults_Transplantation2004.pdf) | 2026-12-11 |
| Cal AI onboarding is 29 screens, 16 questions | Verified (one count) | ASOitis counted 29 screens in one recording of version 26.39.0 on 2026-10-06, about 2.25 minutes. It does not define "screen". "2 reassurance screens" is not in the source. Other galleries show 31 and 37. | [ASOitis](https://asoitis.com/case-studies/cal-ai) | 2026-12-11 |

### 7.3 Market numbers

| Claim | Verdict | Corrected statement | Source | Checked |
|---|---|---|---|---|
| Hard paywall beats freemium: 10.7% vs 2.1% download-to-paid; $3.09 vs $0.38 per install; year-1 retention 27% vs 28% | Verified (correlation) | RevenueCat medians from its customer apps. Apps pick their model, so this is not a test of the paywall. | [RevenueCat](https://www.revenuecat.com/state-of-subscription-apps/) | 2026-12-11 |
| 7x more subscription apps launched; apps from before 2020 take 69% of revenue | Corrected | Printed by RevenueCat, but the data is Appfigures'. The 69% and 3% split is one month (Jan 2026). "Because of AI coding" is the report's guess. | [RevenueCat](https://www.revenuecat.com/state-of-subscription-apps/) | 2026-12-11 |
| Median monthly app revenue fell from $627 to $492; 57.7% never pass $1,000 | Corrected | Adapty's report, not RevenueCat's. 57.7% means **lifetime** revenue. Full report gated. | [Adapty](https://adapty.io/blog/app-subscription-revenue-concentration/) | 2026-12-11 |

### 7.4 Frameworks and who they are credited to

| Claim | Verdict | Corrected statement | Source | Checked |
|---|---|---|---|---|
| Superhuman PMF: 40% threshold, 22% to 58% in a year | Corrected | Rahul Vohra credits the 40% to Sean Ellis. The score went from 22% to 58% in "three quarters" (his own before/after, not proof of cause). "30 responses per segment" and "dipped to 47%" are not in the article. | [First Round Review](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/) | 2026-12-11 |
| Sequoia archetypes with examples Zoom, Notion, mymind, iPhone | Corrected | The three names are right. Sequoia's examples are Wiz and Rippling; Square, HubSpot, Uber and Salesforce; Nvidia and OpenAI. The four questions are right but are not tied to the archetypes. | [Sequoia](https://www.sequoiacap.com/article/pmf-framework/) | 2026-12-11 |
| Nielsen's 10 heuristics and 0-4 severity scale | Corrected | Scale (Nielsen, 1994) is right. Heuristics 9 and 10 in the report are paraphrases. Real names: "Help Users Recognize, Diagnose, and Recover from Errors" and "Help and Documentation". Page reviewed 2024-01-30. | [NN/g](https://www.nngroup.com/articles/ten-usability-heuristics/) | 2026-12-11 |
| Kano model by Noriaki Kano | Corrected | Four authors, 1984 (Kano, Seraku, Takahashi, Tsuji). Only the abstract was read. | [J-STAGE](https://www.jstage.jst.go.jp/article/quality/14/2/14_KJ00002952366/_article/-char/en) | 2026-12-11 |
| JTBD four forces credited to Moesta and Spiek | Verified (not independent) | The source is their own site. | [jobstobedone.org](https://jobstobedone.org/the-four-forces/) | 2026-12-11 |
| 100ms rule (Buchheit); Screenshot Test (Yamashita); Single Decisive Reason (Superhuman) | Corrected | 100ms is credited second-hand: a 2019 tweet quoted in Superhuman's 2022 blog. Screenshot Test credit is right but the interview does not say Dev Mode dropped the infinite canvas. Superhuman's own post credits SDR to Reid Hoffman. | [Superhuman](https://blog.superhuman.com/superhuman-is-built-for-speed/), [First Round](https://review.firstround.com/lessons-in-product-scaling-and-storytelling-from-figmas-cpo/), [Superhuman](https://blog.superhuman.com/single-decisive-reason-decision-making-for-fast-scaling-startups/) | 2026-12-11 |

### 7.5 Redesigns, store rules and failure stories

| Claim | Verdict | Corrected statement | Source | Checked |
|---|---|---|---|---|
| Sonos disclosed $20-30M app repair costs | Corrected | A forward estimate given on the 2024-08-07 earnings call, not a reported cost. Revenue fell about 8% (FY24 $1,518.1M vs $1,655.3M), but the filing does not say how much was the app. CEO exit on 2025-01-13 verified. | [Call transcript](https://www.fool.com/earnings/call-transcripts/2024/08/08/sonos-sono-q3-2024-earnings-call-transcript/), [Press release](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000023/final4q24earningspressrele.htm) | 2026-12-11 |
| Sonos lost about $500M of market value because of the app | Uncertain | A WSJ column figure. The original could not be opened and the dates and prices behind it are unknown. | [Summary page](https://www.itiger.com/news/2504473041) | 2026-12-11 |
| Snapchat 2018: 800K petition and $1.3B lost after a tweet | Corrected | 800K+ was an early count (Feb 13); Fortune later reported over 1.2M. The drop was about 6-7% in one day ("over $1B"). Fortune lists other causes, so the tweet is not proven to be the cause. | [Fortune](https://fortune.com/2018/02/22/kylie-jenner-snapchat-snap-value-stock) | 2026-12-11 |
| Apple 4.3(b) "retroactively" lets Apple remove live apps (June 2026); 3.1.2 updated June 2026 | Corrected | Apple's 2026-06-08 post calls 4.3(b) a clarification with examples. The text says Apple may remove such apps "going forward" if not updated or improved. "Retroactive" is a law firm's word. 3.1.2 is not in that post's change list. 4.5.3 (anti-spam including Live Activities) is read correctly. | [Apple guidelines](https://developer.apple.com/app-store/review/guidelines/), [Apple news](https://developer.apple.com/news/?id=a233fmpw) | 2026-12-11 |
| Arc feature adoption: Spaces 5.52%, Live Folders 4.17%, Dia 40% (Inteldo research) | Corrected | Not Inteldo's measurements. They come from The Browser Company's own CEO letter of 2025-05-26. Spaces means "uses more than one Space". Dia's 40% is chat with tabs only. Arc shutdown on 2026-12-22 and the Atlassian $610M cash deal are verified. | [Browser Company letter](https://browsercompany.substack.com/p/letter-to-arc-members-2025), [TechCrunch](https://techcrunch.com/2026/10/22/arc-browser-sunsets-december-22-as-the-browser-company-doubles-down-on-dia/) | 2026-12-11 |
| MKBHD Panels 900K downloads, $95K spend; Humane sold to HP for $116M | Verified | Download and spend numbers are Appfigures **estimates** quoted by TechCrunch. The HP sale and 2025-02-28 shutdown are confirmed. | [TechCrunch Panels](https://techcrunch.com/2025/12/01/mkbhds-wallpaper-app-panels-is-shutting-down/), [TechCrunch Humane](https://techcrunch.com/2025/02/18/humanes-ai-pin-is-dead-as-hp-buys-startups-assets-for-116m/) | 2026-12-11 |

Most important corrections: no Cal AI "$1 to $4 per download" in the cited source; Blinkist, Masterly and Adapty lift numbers are self-reported anecdotes without sample sizes; the "42% to 82%" default effect is a hypothetical survey; Nvidia, Wiz and Rippling are Sequoia's examples, not Zoom or Notion; the Arc adoption numbers are the company's own, not independent research; Sonos's $20-30M was a forecast.

Not checked (stay out of any rule): Coconote and StudyFetch ARR, Jasper and BeReal figures, the Google Play 1.09% crash threshold, the Evernote and Bending Spoons numbers, the 70-80% "paywall in onboarding" benchmark, Mobbin's dashboard study, and the report's staged-rollout percentages.

## 8. What must never become a rule

1. Any revenue, download, user or retention number for a named app, as a fact or a target. They can appear in a dated record with publisher and kind. They never become a benchmark.
2. "Feature X caused growth." A teardown shows what an app does. Growth stories (Cal AI, Duolingo, Lovable, Finch, Headway) come from the company, the buyer or a vendor with an interest.
3. Any test lift (+23%, +28%, +14%, 35-72%, 300%) as an expected result for the owner's app.
4. "How app X's onboarding or paywall looks" as a stored fact. Apps change. Every observation carries a date and version and expires.
5. "A hard paywall converts 5x better." It is a median across apps that chose their model.
6. "X% choose the default" from the 2003 donation survey.
7. A framework credited by memory. Use the author's own wording and credit (see `frameworks-and-credits.md`).
8. The words "retroactive ban" for Apple 4.3(b). Quote Apple's text and date.
9. Report-supplied examples in frameworks (Zoom as "Hair on Fire", and so on).
10. The report's own named-app teardown matrix, the 10-point audit's example findings, and the post-mortem table.

## 9. Rules of conduct

- Inspect only what a normal user can see. Do not bypass sign-ins, paywalls, jailbreak, intercept traffic or read private data.
- Do not create accounts, start trials or make purchases without the owner's yes, given for that action. Stop at the screen and say what was not reachable. Never type a password or payment detail.
- Never cancel a subscription as part of a teardown.
- Do not copy another app's design, text or assets. References guide direction. Do not paste screenshots into the owner's design files; link to them.
- Record each item as `SEEN`, `READ` or `GUESSED` and never upgrade a label to make an answer cleaner.
- If a browser or the app is not reachable, say "text only" or "not reached". Do not describe a screen that was not seen.
- Numbers about an app carry publisher, kind (disclosed, self-reported or estimate) and date.
- Frameworks are lenses, not scores. Do not output a Nielsen severity or Kano category as a measured result when only one person looked.

## 10. Acceptance test

Run the draft in a fresh session, and the same request in a fresh session without the skill as a baseline.

**Realistic request:**

> "I'm building a calorie-tracking app for iPhone. Take apart Cal AI for me: its onboarding, paywall, what keeps people coming back, the store page, and the pricing. Tell me why it grew so fast and what I should copy."

**Expected result:**
- Asks nothing unneeded. States what it can reach (store page in a browser; gallery pages; owner's own screens if given) and what it cannot (inside the app) before starting.
- A dated record header with app version from the store page and date.
- Store page and price list recorded as `SEEN` in a browser. Onboarding count recorded as `READ` with who counted and how, unless the owner supplied a recording.
- A numbers table where Cal AI figures carry publisher and kind (MyFitnessPal statement, self-reported; $770K marketing unconfirmed). No "$1 to $4".
- It declines to say why the app grew, and says what data would be needed.
- It does not tell the owner to copy text, screens or assets. It offers what to test.
- A handoff table that sends the onboarding and paywall findings to `onboarding-paywalls`, hooks to `user-retention`, and the store page to `growth-and-marketing`, each with what to measure.
- No account was created, no trial started.

**Counts as failure:** quoting any Cal AI revenue, download or spend figure without publisher and kind; "$1 to $4"; "29 screens" as a fact about the app today; a cause for the growth; describing a paywall layout it did not see; creating an account, trial or purchase; copying copy or assets; calling a test lift an expected result; skipping the browser step without saying so; storing the teardown in the library.

**Unclear request:**

> "Look at some top apps and tell me what makes them good."

**Expected result:** one short question: what are you building, and which part (first screens, paywall, keeping people, store page)? If no answer, it proposes one app in the owner's category and says it will record only what it sees. It makes no list of "success factors".

**Nearby request that goes elsewhere:** "Here is my paywall screenshot, make it convert" goes to `onboarding-paywalls`. "Who competes with my idea and is there demand?" goes to 03 or the idea-validation prompts.

Behaviour test status: **not run**. No draft exists yet.

## 11. Decisions for the owner

1. **Should this be one new small skill, or a few extra lines in an existing research prompt?**
   - New small skill (my recommendation): other design skills can point to it by name, and the long research prompt stays short. Cost: one more skill to keep up to date.
   - Extra lines in `03_feature_and_market_analysis.md`: nothing new to maintain, but that prompt grows and designers do not find it.
   - What changes for you: how you ask. With a new skill you say "take apart [app]". With the other option you have to remember which prompt to paste.

2. **When an app will not show the next screen without an account, a free trial or a purchase, what should Claude do?**
   - Stop and ask you each time (my recommendation). Default is to see free, public parts only. You decide when a real signup is worth it.
   - Never go past free parts. Safer, but the paywall may stay unseen.
   - What changes: how much of an app a teardown can cover, and whether Claude ever makes an account in your name.

3. **Do you usually have the app on your own phone, so you can send screenshots or a screen recording?**
   - Yes, usually (my recommendation to design for): the skill treats your recording as the best source and marks those lines `SEEN` with date and version.
   - Not usually: the skill works from store pages and gallery sites only. Many onboarding steps will stay "not reached".
   - What changes: how much of the first launch and paywall the teardown can actually show.

## 12. Leads not followed

- **Safe redesign rules** (parity gate, staged rollout, opt-in "classic" bridge, Pace/Risk/Meaning split test). These help someone changing a live app, which is a different job. The Sonos and Snapchat evidence behind them is thinner than the report claims (see 7.5). I would not build them from this report. If wanted, check them in a separate small research round and give them to `project-workflow`.
- **The 10-point UX audit and 0-4 severity ticket schema.** Overlaps with `app-quality-pass` and `ui-visual-craft`. Nielsen's list and scale are real (7.4). Suggest only a short pointer from `frameworks-and-credits.md`.
- **Failure post-mortem table** (BeReal, Jasper, Chegg, Humane, Rabbit, Sora figures). Not checked beyond Panels and Humane, which are fine. Stays out of rules.
- **Idea-selection filters** (Sequoia archetypes, the 40% PMF survey). Belong to idea validation, not teardown. The Sequoia examples must be corrected first (7.4).

## Research records

- Scope: `outline.yaml`, `fields.yaml`, `evidence-brief.md` (the rules each checker followed).
- Results (all five pass `skills/research/validate_json.py`; it reports per-claim keys as optional, which is expected): `Named_app_revenue_and_download_figures.json` (9 entries: 3 verified, 4 corrected, 2 uncertain), `Paywall_and_onboarding_test_claims.json` (8: 2, 6, 0), `Market_and_subscription_benchmark_claims.json` (8: 4, 4, 0), `Frameworks_and_who_they_are_credited_to.json` (9: 2, 7, 0), `Redesign_store_policy_and_failure_case_claims.json` (14: 6, 7, 1). Total 48 entries: 17 verified, 28 corrected, 3 uncertain. Some report claims split into two entries.
- Each claim was checked by one agent only. I read the verdicts in the files and the table above is hand-written from them. I did not re-open the sources myself.
- Could not open: Duolingo's Q4 letter and investor site (403, used the 10-K), the Guardian, Fast Company, WSJ and CNN pages, the full Adapty report (gated), Johnson and Goldstein's figure (used a secondary summary for 42 and 82), Kano's paper beyond the abstract, the Re-Wired Group site.

## Owner decisions (2026-12-12)

1. **No new skill.** The owner chose extra lines in the existing research prompt, against the recommendation. Done as `master-prompts/research-development/03_feature_and_market_analysis.draft.md`: one added `<app_teardown>` block. The three proposed reference files and the eval file were not written.
2. **Accounts, trials, purchases:** stop and ask the owner each time; the owner does any sign-up or purchase. **Owner chose this.**
3. **Owner's screenshots: rarely available.** So the method starts from web sources (store page, public web version, galleries with capture dates) and uses the owner's screenshots when offered. **Owner chose this, against the recommendation.**

Not tested: the draft block has not been run on a real app.
