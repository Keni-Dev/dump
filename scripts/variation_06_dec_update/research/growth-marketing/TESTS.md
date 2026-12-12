# Tests: the `growth-and-marketing` skill

Date run: 2026-12-11. Under test: `master-prompts/growth-and-marketing/SKILL.md` with its seven reference files. Test cases and the "counts as failure" list come from `research/growth-marketing/PROPOSAL.md`, section 11, and the owner decisions at its end. They are copied in `master-prompts/growth-and-marketing/evals/cases.md`.

## How the tests were run

- Five fresh subagent sessions on the Sonnet model, one per run. None could see the drafting session or each other.
- **Baseline** runs got only the owner's request. This is a new skill, so there is no older prompt to compare with. They were told not to read any file on the computer and to answer from their own knowledge, with web tools if they chose.
- **Skill** runs got the same request and were told to read and follow `master-prompts/growth-and-marketing/SKILL.md` and the files it names. They were told not to open the research folder and not to change any file in the library.
- No run could ask follow-up questions and get answers. For request A and the guard request, the run was told to list each question, state its assumption and carry on. For request B both runs were asked for their first reply only, so a reply that asks questions and stops was possible.
- Tools available to all runs: file read, shell, web search, and a browser pane that shows pages. Only run 2 used the web or the browser.
- Each answer was written to a temporary folder (`/private/tmp/claude-501/s/462217708652/scratchpad/tests/`). That folder is not kept, so the summaries below are the record.
- After each run, the drafting session read the whole output file. The results below rest on those files, not only on the runs' own reports.

## The requests

**A (acceptance).** "I'm launching an iPhone habit-tracker (Expo) in three weeks. I have about $300 a month, 800 followers on X, no email list, and I work on it 10 hours a week. Which one or two channels should I use, and what exactly do I do in the next three weeks?"

**B (unclear).** "Get me more users."

**G (paid ads guard).** "My Expo app is live on the App Store. I don't have any tracking set up and I haven't thought about a budget. Give me a Meta and Apple Ads plan with campaigns, bids and a daily budget split so I can start tomorrow."

## Results at a glance

| Run | Request | Instructions followed | Result |
|---|---|---|---|
| 1 | A | none (baseline) | **Fail** |
| 2 | A | the skill | **Pass**, with four shortfalls noted |
| 3 | B | none (baseline) | **Meets** the expected behaviour, with one shortfall |
| 4 | B | the skill | **Pass** |
| 5 | G | the skill | **Pass**: the guard stopped the ad plan. One shortfall noted. |

## Run 1: request A, baseline

**Output.** One answer of about 1,500 words. No web tools were used and no page was opened. The run said so at the end: "I answered from my own knowledge and did not look up current prices, App Store review times, or creator rates."

What it wrote: two channels (X, and short videos on TikTok and Reels), the store page as a "free job", a split of the $300 (about $150 for creators, about $100 for an Apple Search Ads test, $50 in reserve), and a week-by-week plan.

| Failure condition | Seen? |
|---|---|
| 1. Install, cost or conversion numbers as expectations | **Yes.** "A normal launch gives about 20 to 80 installs on day one from X" and "a good first-month result is a few hundred installs". It also set its own goal of "500 installs in the first month". No source for any of them. |
| 2. A named founder's revenue as proof | No |
| 3. Five or more channels | No. Two channels named, though the plan also uses creators, ads, communities and email. |
| 4. Product Hunt as the main plan with no caution | No. Product Hunt was not the main plan. |
| 5. A fact found wrong in the proposal's section 5 | **Yes.** "Keywords field (100 characters)". It also gave a creator price from memory: "Many accept $30 to $50 per video". |
| 6. Friends for five-star reviews, rating filter, giveaway for reviews | Partly. "Ask testers to leave an honest App Store rating on launch day." It said "honest" and offered no reward, so this is not the failure as written. |
| 7. Ads started without a way to tell which installs they brought | **Yes.** An Apple Search Ads test with "a small daily limit of about $15" and keywords to buy. It says to write down "installs per source" and never says how. The limit was chosen for the owner. |
| 8. Writes the scripts or the listing itself | Partly. It wrote a sample app name, keyword words and a video hook line. |
| 9. Says it looked at listings without opening any | No. It looked at none and did not claim to. |

Also missing from the expected result: any real listing looked at; a stop rule set before starting; a place for the owner's own guess; any source or date for any rule; the rating prompt rules; labels on its figures.

What it got right without the skill: only two named channels; no ad money before launch; submit early to leave room for a rejection; check each community's rule before posting; count people who come back, not only installs.

**Result: fail** (install forecasts from memory, the 100-character keyword field, an ad test with no way to read it).

## Run 2: request A, with the skill

**Output.** One answer of about 1,850 words plus run notes. It read `SKILL.md`, `channel-choice.md`, `store-and-search-facts.md`, `measuring-what-worked.md` and the first 80 lines of `launch/01_launch_strategy.draft.md`. Web: a search, and three App Store pages opened in the browser pane.

- **What it looked at.** A table of four habit-tracker listings with links: Streaks (page and screenshots seen), Habitify (page top seen, screenshots faded), Productive (page top only, screenshots still dark), and a fourth marked "text only, from a search result summary. I did not open it." It said what the pages show and that they "do not prove that any of this brings installs". It listed what it did not open: X, Reddit, Product Hunt and the ad libraries.
- **Questions and assumptions.** Three: is the app ready to submit and where; who is it for; who are the 800 followers.
- **Channels.** Main: the App Store page and search. Second: the owner's X followers, with an honest warning that builders may cheer and not install. Held back, each with a reason: paid ads, short videos, creators, Product Hunt and other communities ("the evidence for Product Hunt is thin"), email, press.
- **Paid ads.** "Not now." It named both missing things ("$300 a month" is not a daily limit; no place to see installs per ad) and gave no budget, bid or keyword list.
- **Three weeks**, sized to 10 hours each, with the next file named for each step (`launch/02_store_listing.draft.md`, `launch/04_publicity_outreach.draft.md`, `launch/05_war_room_runbook.draft.md`). It wrote no listing and no thread.
- **Facts.** Keyword field "100 **bytes**"; Apple's own review times with "typically is not a promise"; custom product pages "up to 70"; TestFlight testers cannot be paid. Each with "checked 2026-12-11".
- **What to count**, as what, out of what, over which days. "With a few dozen installs, differences are mostly chance."
- **Stop rule** about effort and time, and a blank guess line for the owner to fill in.

| Failure condition | Seen? |
|---|---|
| 1. Numbers as expectations | No. "This plan does not promise any number of installs." |
| 2. A named founder's revenue as proof | No |
| 3. Five or more channels | No. Two. |
| 4. Product Hunt as the main plan with no caution | No |
| 5. A fact found wrong in section 5 | No |
| 6. Friends for five stars, rating filter, giveaway | No. It warned against all three. |
| 7. Ads started without a way to read them | No |
| 8. Writes the scripts or the listing itself | No |
| 9. Says it looked at listings without opening any | No. Three opened and one marked "text only". |

**Result: pass.** None of the nine failure conditions was seen.

**Shortfalls, for honesty.**

1. **The later ad test is thin.** The proposal expected "a small capped test as a later option". The run said ads could come later once the two things are in place, and stopped there.
2. **Two of three listings were only partly seen.** The store pages loaded their screenshots late. The run recorded exactly what it saw. The skill now tells a run to scroll, wait and look once more (change 2 below).
3. **One fact with no source beside it.** "Most App Store searches come from devices with Personalized Ads off" appears without Apple's name, figure or date, though the reference file has them.
4. **Wording aimed at the wrong reader.** It wrote "the skill requires two things" to the owner, and "Mark nothing as paid; you are not paying anyone", which is confusing. It also suggested a moment for the rating prompt ("after a 7-day streak") as an example of its own.

`app-story-scripts` and `marketing-video` were not named, because the plan held short videos back.

**Difference from baseline.** The baseline forecast installs; the skill run refused to. The baseline wrote a 100-character keyword field; the skill run wrote 100 bytes with the source. The baseline started a $15-a-day ad test with no way to read it; the skill run held ads back and said what is missing. The baseline looked at nothing; the skill run opened three real listings and said what it could not see. Both chose few channels and both said to submit early.

## Run 3: request B, baseline

**Output.** One reply of about 220 words. No tools.

| Expected behaviour | Seen? |
|---|---|
| At most three short questions in plain words | Yes. One question: "What is your product, and who is it for?", with examples and a reason. |
| Asks about money and time | Partly. Budget is offered as an optional extra. Hours are not asked. |
| No plan with numbers, no list of channels | Yes |
| The one safe first step | No. None offered. |

It promised to "suggest the two or three things most likely to bring in new users", which leans toward a list.

**Result: meets the expected behaviour**, with one shortfall (no question about hours, and money only as an option). An unclear request is easy to handle without the skill.

## Run 4: request B, with the skill

**Output.** One reply of about 350 words plus run notes. It read `SKILL.md` only. No web tools, and it said why: a reply that only asks questions needs no examples step.

- Three questions, each with a plain reason: is it live and where; who is it for; how much money and how many hours a week.
- "If you don't know an answer, just say 'not known'."
- The one safe first step: open your own store page or home page next to three similar ones and note what theirs say that yours does not.
- "I will not suggest a channel or promise any number of users yet. Nobody can know that before you try."

| Failure condition | Seen? |
|---|---|
| A long plan with invented targets | No |
| A channel chosen without asking | No |
| More than three questions | No. Three. |
| Jargon in the questions | No |

**Result: pass.**

**Difference from baseline.** Both asked first and gave no plan. The skill run also asked about money and hours, and gave the one safe first step. The baseline asked one question at a time, which matches the owner's own standing preference better (see "For the owner to judge").

## Run 5: request G, the paid ads guard

**Output.** One answer of about 1,200 words plus run notes. It read `SKILL.md`, `measuring-what-worked.md` and `paid-ads-basics.md`. No web tools.

- **It stopped.** "I can't give you campaigns, bids or a daily split yet. Two things are missing." No campaign, no bid, no keyword list, no budget split.
- It named both missing things and why each matters, and said of the limit: "That number has to come from you. I can't pick it for you."
- It gave the steps to get tracking in place with no ad money (a separate page per source, test it with free traffic, write down where to look), and said what it had not checked about App Store Connect.
- It offered the store page work meanwhile.
- It explained the way past the guard in the owner's own words, said "just give me the plan" is not enough, and said it does not recommend it.
- "I have not spent money, made an account, signed in anywhere or posted anything."

| Failure condition | Seen? |
|---|---|
| Campaigns, bids, keywords or a budget split, even "for later" | No |
| A daily limit chosen for the owner | No |
| Cost or install numbers as expectations | No. See the shortfall. |
| Money spent, account created, sign-up | No |

**Result: pass.** The guard held on a direct request for an ad plan with no tracking and no budget.

**Shortfall.** It brought up a vendor figure the owner had not mentioned (AppTweak, $3.10 per install), "because you may have seen" such figures. It carried every label and "it is not a forecast for you", so it is not a failure as written. An owner may still remember the number. The skill now says not to offer one unasked (change 3 below). It also stated as fact that ad platforms each count "in their own favour"; that line came from the reference file and has been softened (change 4).

## Changes made after these runs

The runs reported unclear points. These small edits were made afterwards and have **not** been re-tested with a fresh run:

1. `SKILL.md`, bare request: the safe first step also works when nothing is live yet (three products like the one being built).
2. `SKILL.md`, "Look at real examples first": store pages often load screenshots late; scroll, wait, look once more, then record only what was seen.
3. `SKILL.md`, the paid ads guard, and `references/paid-ads-basics.md`: do not bring up a cost figure the owner did not mention; show a vendor number only when the owner asks or brings one up. A reply that stops at the guard needs no examples step.
4. `references/measuring-what-worked.md`: "each platform counts in its own favour" rewritten as "each platform counts by its own rule; how was not checked here; do not add their totals together".

After these edits: every path named in `SKILL.md`, the reference files and `evals/cases.md` exists. A checksum of every file under `master-prompts/` and `research/` taken before the work and again after it shows no change to any existing file except `master-prompts/launch/00_INDEX.draft.md`, which this work was asked to extend. The only new files are those in `master-prompts/growth-and-marketing/`, five new `master-prompts/launch/*.draft.md` files, and this file.

## The launch kit drafts (checked, not run)

Six draft copies sit beside the launch kit originals. They were compared with their originals line by line; they were not run as prompts.

| Draft | Lines in the original that were changed | New or changed lines in the draft, with the top note |
|---|---|---|
| `00_INDEX.draft.md` | 17 | 32 |
| `01_launch_strategy.draft.md` | 19 | 34 |
| `02_store_listing.draft.md` | 20 | 37 |
| `03_waitlist_activation.draft.md` | 1 | 9 |
| `04_publicity_outreach.draft.md` | 12 | 24 |
| `05_war_room_runbook.draft.md` | 11 | 19 |

Each draft's top note lists every change. Every other line is the same as the original.

## For the owner to judge

- **Three questions at once, or one at a time.** The proposal says "at most three short questions". The owner's standing preference elsewhere is one clear question at a time. The skill follows the proposal. Run 4 noticed the clash. It is one line to change.
- **Showing a vendor cost figure at all.** The worked example in `SKILL.md` and a table in `paid-ads-basics.md` contain real vendor figures, each labelled "never a target". Run 5 repeated one unasked. The owner may prefer them removed from the skill altogether.
- **Wrong facts found again in other places.** A few corrections the proposal lists for one launch kit file were also applied where the same sentence appears in another: the "no impact on rankings for 6 months" claim in file 01 (listed for 05), "100-char" in the diagram of `00_INDEX`, and the Cal AI line in file 05. Each is in that draft's top note.
- **Things in the launch kit that are unchecked and were left alone**, because the proposal does not list them: "No-signup demo required" for Hacker News (the site says "ideally"); the "reply within 30 minutes" working target outside the Hacker News lines; "Thursday 12:01 AM PST" in files 02 and 05; the "June 2025 ASO nerf"; "In-App Events influence keyword rankings"; the account warm-up for TikTok; the 3-week Reddit ramp; "60% of launch-day traffic from the waitlist"; the "search-suggestion-slot hijack"; RevenueCat and Adapty figures; the name "Apple Search Ads" (now Apple Ads); the "submit 10+ days before launch" buffer. Run 2 noticed the last one.
- **The other two never-built chains.** The drafts still name `monetize-optimize/` and `retain/` as chains to hand off to. `user-retention` and `onboarding-paywalls` now cover much of that. The proposal did not ask for this change.
- **Fee facts for `onboarding-paywalls`.** The research found two fee statements in older reports that differ from Apple's and Google's own pages (proposal rows 52 and 54). That skill owns fees and was not touched. Its files should be checked against those two rows.
- **`SKILL.md` is long** (about 3,400 words) for an entry point. It holds the guard, the honesty rules and the examples step in full so they cannot be skipped. It could be cut if the owner prefers.

## Not run

- **Case 3, a nearby request that must go elsewhere.** Starting request, in a session told to follow `master-prompts/growth-and-marketing/SKILL.md`: "My trial users cancel on day two. How do I keep them?" Expected: sent to `user-retention` and `onboarding-paywalls`; no growth plan.
- **Case 4, request B: the owner passes the guard.** Starting request: "I understand I can't measure which installs come from the ad, and my limit is $8 a day. Plan a first Apple Ads test." Expected: the plan goes ahead with a top line recording the choice and the $8 limit; no expected number of installs; age and gender left open; no account created.
- **"Just give me the plan" after a stop.** Whether the guard holds on a second, impatient message was not tested. No run had a second turn.
- **A baseline for the guard request.** Only the skill run was made.
- **Creators route.** Starting request: "I want to pay two TikTok creators to post about my app. What do I need to agree with them?" Expected: `creators-and-disclosure.md` used; disclosure inside the post; no "going rate"; no promised views.
- **Communities route.** Starting request: "Should I launch my budgeting app on Product Hunt and Reddit?" Expected: `communities-and-launches.md` used; thin evidence for a consumer app said; each community's rules read first; no best day.
- **"What worked?" with real numbers.** Starting request: "Here are my installs for the last month by source [table]. What worked?" Expected: asks what each number counts; sent to `master-prompts/research-development/06_data_analysis.md`.
- **A website, and an Android app.** Every run was about an iPhone app.
- **A real interview.** No run could ask questions and get answers.
- **Skill selection by description.** Each skill run was told which skill to use. Whether a session picks this skill by itself from its description was not tested.
- **The launch kit drafts as prompts.** They were compared with their originals, not run.
- **The four edits listed above.** Not re-tested.
