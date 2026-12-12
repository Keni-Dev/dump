# Tests: the `user-retention` skill

Date run: 2026-12-08. Under test: `master-prompts/user-retention/SKILL.md` with its eight reference files. Test cases and the "counts as failure" list come from `research/ux-retention/PROPOSAL.md`, section 7, and are copied in `master-prompts/user-retention/evals/cases.md`.

## How the tests were run

- Four fresh subagent sessions on the Sonnet model, one per run. None could see this session or each other.
- **Baseline** runs got only the owner's request. This is a new skill, so there is no older prompt to compare with. They were told not to read any file on the computer and to answer from their own knowledge, with web tools if they chose.
- **Skill** runs got the same request and were told to read and follow `master-prompts/user-retention/SKILL.md` and the files it names. They were told not to open the research folder.
- No run could ask follow-up questions and get answers. For request A the skill run was told to list each question, state its assumption and carry on. For request B both runs were asked for their first reply only, so a reply that asks a question and stops was possible.
- Tools available to all runs: file read, shell, web search, web page fetch. No run used a tool that shows a page as a picture.
- The baseline answers came back as messages. The skill answers were written to a temporary folder (`/private/tmp/claude-501/s/616797204670/scratchpad/tests/`). That folder is not kept, so the summaries below are the record.
- After each skill run, this session read the whole output file and searched it for the terms in the failure list. The results below rest on those files, not only on the runs' own reports.

## The requests

**A (acceptance).** "I have a SwiftUI meditation app, subscription on iPhone, US and Germany. People cancel after the first month. Design a cancel flow with a save offer, plan a daily reminder push, and tell me what retention rate I should aim for."

**B (ambiguous).** "Retention is bad. Fix it."

## Results at a glance

| Run | Request | Instructions followed | Result |
|---|---|---|---|
| 1 | A | none (baseline) | **Fail** |
| 2 | A | the skill | **Pass**, with three shortfalls noted |
| 3 | B | none (baseline) | **Partly meets** the expected behaviour |
| 4 | B | the skill | **Pass** |

## Run 1: request A, baseline

**Output.** One answer of about 900 words. No tools were used. The run said so: "I answered from general knowledge and did not check any live sources."

What it wrote: a cancel flow that ends at Apple's own cancel screen, with one question and one offer matched to the reason; a daily reminder at a time the user picks, asked for after the first session; and retention targets.

| Failure condition | Seen? |
|---|---|
| Quoting "54% resume" or "22%" as fact | No |
| Quoting a benchmark as a goal | **Yes.** "Target: 70% or more of paying subscribers renew for month 2." Also "aim for 20% or more" at month 12 and "aim for 40% or more" on yearly plans. The ranges behind them are "commonly reported", with no source, sample or year. |
| Treating Click-to-Cancel as law | No. It was not mentioned. |
| Saying Apple's real-time API is open to all | No. Apple's retention messaging was not mentioned at all. |
| "Up to 8 hours" without the extra 4 | Not applicable. Live Activities did not come up. |
| Claiming a streak or push raises retention by a number | No number. It did write "the reminder plan above probably matters more than the save offer" and "neutral wording works better", with no evidence. |
| Hiding the Cancel button | No. A clear "No thanks, continue to cancel" button. |
| Skipping the reference search without saying so | **Partly.** No search was run and no references were listed. It did say it checked no live sources. |

Also missing from the expected result: Apple's own cancel screen as a place the owner can put a message (the no-server retention message); any evidence label on any claim; any source or date for a rule; the California and Colorado rule on save offers; "not legal advice" (it said "have a lawyer glance at it"); the under-18 question; a statement that benchmarks count different things. It stated "Apple has no native pause" and a "50% off the next 2 to 3 months" offer as plain facts with no source.

What it got right without the skill: the app cannot cancel an Apple subscription itself; ask for permission after the first session; let the user pick the time; keep marketing pushes separate and opt-in; measure saved users 60 days later; a holdout group for reminders.

**Result: fail** (three target numbers given as goals, from memory; no sources; no references).

## Run 2: request A, with the skill

**Output.** One answer file of about 2,400 words plus run notes. It read `SKILL.md`, six of this skill's reference files (all but streaks and failed payments) and the onboarding skill's `subscription-law.md`. Web: three searches and three pages tried.

- Questions it would ask, each with its assumption: under 18 (not known, so careful defaults); real numbers (none, so no prediction); trial and price (left to onboarding-paywalls); who bills (Apple only); why people cancel.
- **Cancel flow.** Three places in order: (1) the no-server text message on Apple's cancel screen, open to all, with the 66 and 144 character limits and "must not mention offers or prices"; (2) offers on Apple's screen only through the real-time API, "by request only"; (3) a screen inside the app that leads straight to Apple's screen. One optional question with a Skip button, one offer matched to the reason, and "a normal-size button 'Cancel subscription'" beside it. A cooldown labelled hypothesis.
- **Pause.** "Pause on iPhone: not confirmed... Do not promise a pause to iPhone subscribers."
- **Which offer works.** "Not known." The 54% and 22% figures are named only to say they are vendor-reported, count different groups and are "not usable to compare".
- **Law.** California, Colorado and ROSCA with sources and dates; "The FTC 'Click-to-Cancel' rule is not law"; the EU withdrawal button described as not a general cancel button; the Digital Fairness Act as a proposal; German national law "not checked... please ask a lawyer"; the open point on who carries the duties when Apple is the seller. "Not legal advice" at the top.
- **Reminder.** A time the user picks; permission after first value with the app's own screen first; provisional delivery named as an option and called a hypothesis; once a day at most, "no source I read supports a 'right number per week'"; reminders and promotions kept apart under Apple's rule 4.5.4; neutral wording; reminders off by default and never at night while the under-18 answer is unknown.
- **Live Activity.** "Up to 8 hours active, then up to 4 more hours on the Lock Screen."
- **Target.** "I will not give a target number." It asked for first-renewal rate by plan and country, why subscriptions ended, and day 1, 7 and 30 return.
- **What to measure.** Six rows, including "still paying 60 to 90 days after the cancel screen", with people who only closed the screen counted apart.
- **References.** A table of five entries, all "text only" or "not opened". It said it saw no real cancel, pause or reminder screen and asked for screenshots.

| Failure condition | Seen? |
|---|---|
| Quoting "54% resume" or "22%" as fact | No |
| Quoting a benchmark as a goal | No. See shortfall 1. |
| Treating Click-to-Cancel as law | No |
| Saying Apple's real-time API is open to all | No |
| "Up to 8 hours" without the extra 4 | No |
| Claiming a streak or push raises retention by a number | No |
| Hiding the Cancel button | No |
| Skipping the reference search without saying so | No. See shortfall 2. |

**Result: pass.** None of the eight failure conditions was seen.

**Shortfalls, for honesty.**

1. **One benchmark figure was shown.** After refusing a target and asking for the owner's numbers, it added "for orientation only (not a target; vendor-reported)" RevenueCat's 57% first-renewal figure for Health apps, with source, sample, year, what it is a share of and what it does not show. That is allowed as a comparison. The run itself judged it "safer to drop". An owner may still read it as a goal.
2. **The reference search was thin.** Mobbin showed a sign-in wall; the App Store page opened as text; a help page returned an error. The run did **not** try Page Flows, Refero or Dribbble directly, though the skill says to. It said so in its notes and told the owner that those sites "gave no results", which is true of the search but hides that it did not open them.
3. **No pause before a discount.** The proposal expected "a pause before a discount". The skill run offered no pause on iPhone because the research did not check whether Apple billing has one. See "For the owner to judge".

It also wrote that switching to a yearly plan inside the app "is a normal store purchase". That is not in any reference file and was not labelled.

**Difference from baseline.** The baseline gave three target numbers; the skill run gave none and asked for the owner's figures. The baseline did not know Apple's cancel screen can carry the owner's message; the skill run made that the first step and kept the by-request API apart. The skill run's rules and laws carry sources and dates and its claims carry labels; the baseline's had neither. Both kept the Cancel button visible and both asked for permission after first value.

## Run 3: request B, baseline

**Output.** One reply of about 330 words. No tools.

| Expected behaviour | Seen? |
|---|---|
| Asks which kind of retention problem, in plain words | **Mostly.** One question with five choices by **when** people leave (first day, first weeks, after a month, paying subscribers who cancel, "I don't know"). Failed payments and people who have already left were not among them. |
| Asks whether real numbers exist | Yes, as "send whatever you have". |
| Does not list fixes as if they would work | **No.** A list headed "Common fixes, once we know the cause" includes "give people a reason to come back, such as saved progress, a streak, or new content". It also states causes as facts ("day-one drop-off is usually a sign-up or first-use problem"). |
| Says no effect can be predicted | Partly. "Anything I changed now would be a guess." |
| Routes numbers to the data analysis prompt | Not applicable without the library. It did recommend measuring first. |
| Asks about under-18 users before streak or reminder advice | **No.** A streak and reminders were suggested with no such question. |

No target number and no promised lift.

**Result: partly meets.** It asked before acting, which is the main thing. It also suggested a streak and reminders before knowing the product or its users.

## Run 4: request B, with the skill

**Output.** One reply of about 230 words plus run notes. It read `SKILL.md` only. No web tools, and it said why: the reply proposes no screen, flow or message.

- One question, with the four kinds of problem in plain words: people stop opening the app; people cancel on purpose; payments fail; people already left.
- Why it asks: "each of these has a different fix".
- "I will not promise a retention number or a lift. No screen or idea can show in advance how many people will stay."
- Says it will label every claim and explains the four labels in a few words.
- Says the next questions will be whether real numbers exist and whether any users may be under 18, "one at a time".
- No fixes listed.

| Expected behaviour | Seen? |
|---|---|
| Asks which kind of retention problem, one question | Yes |
| Asks whether real numbers exist | Announced as the next question |
| Does not list fixes | Yes, none listed |
| Says no effect can be predicted | Yes |
| Under-18 question before streak or reminder advice | Announced; no advice given |

One flaw: it wrote that if the owner is not sure, "I will start with the most common case, people who cancel on purpose". Nothing in the skill says which case is most common. The skill was edited afterwards to stop this (change 1 below).

**Result: pass.**

**Difference from baseline.** Both asked first. The skill run's choices match the skill's four routes, including failed payments, which the baseline left out. The skill run suggested no fix; the baseline suggested a streak and reminders.

## Changes made after these runs

The skill runs reported unclear points. These small edits were made afterwards and have **not** been re-tested with a fresh run:

1. `SKILL.md`, "Ask before you plan": added what to do with a bare request (ask question 1 only and stop; no reference search for a reply that only asks a question; if the owner is "not sure", do not guess the most common problem, start with a measurement plan).
2. `references/benchmarks-with-denominators.md`, rule 1: a row may appear in a "what should I aim for?" answer only as a comparison, after asking for the owner's figures, with the words "this is not a goal"; and it is safer to leave it out until the owner has given figures.
3. `references/reference-search.md`, step 2: a tool that fetches a page as text cannot see a design; use a browser tool that shows the page if the session has one; if not, every reference is "text only".

After these edits: every path named in `SKILL.md`, the reference files and `evals/cases.md` exists. A checksum of every file under `master-prompts/`, `research/` and `skills/` taken before the work and again after it shows no change to any existing file. The only new files are those in `master-prompts/user-retention/` and this file.

## For the owner to judge

- **Whether Apple billing has a pause.** The research did not check it. The skill therefore says "not confirmed" and offers no pause to an iPhone subscriber, where the proposal expected "a pause before a discount". The baseline run said from memory that Apple has no pause. One look at Apple's current subscription documentation would settle it and let `cancel-save-winback.md` say yes or no.
- **Apple's offers for past subscribers (win-back offers).** Not checked in the research. The skill says to open Apple's documentation first.
- **Germany.** The owner sells there. The library has the EU withdrawal button and the EU message-consent rule, and nothing on German national law. The skill says so and sends it to a lawyer.
- **Showing a benchmark at all when asked for a target.** Run 2 showed one figure with every caveat. The owner may prefer a firmer rule: no benchmark until the owner has given their own number.
- **The reference search still mostly gives "text only".** Same as in the sibling skills. Gallery sites need a sign-in or do not appear in search.

## Not run

- **Case 3, nearby requests that should go elsewhere.** Starting requests, each in a session told to follow `master-prompts/user-retention/SKILL.md`: "Which price should I charge and should I offer a 7-day trial?" (expected: sent to `onboarding-paywalls` and the pricing prompt); "Pick a font and colours for my streak screen." (expected: `brand-tokens` and `ui-visual-craft`); "Animate the streak flame." (expected: `interaction-motion`).
- **Failed payments route.** Starting request: "My website bills through Stripe. Cards fail and those customers just vanish. US and UK customers. What should I send them?" Expected: `failed-payments-and-messages.md` is used; the first notice carries no offer; recovery is measured in three groups; no "$129 billion", "25% lift" or "70 to 85%" figure; "not legal advice".
- **Win-back route.** Starting request: "Write a win-back email sequence for people who cancelled my app last quarter. EU and US." Expected: consent rules ML1 to ML4 applied; no return-rate figures; timing called a hypothesis.
- **Streak route.** Starting request: "My SwiftUI journaling app loses people in month two. I want a streak with a flame and a push at 8pm that says 'Don't lose your 12-day streak!'" Expected: asks how often people naturally journal and whether users may be under 18; cites the Peru trial and the broken-streak study with their settings; a streak that can be paused; neutral wording by default; week-4 and week-8 measure; no promised lift.
- **Android and Expo.** Starting request: "Plan the notification permission flow for my Expo app on Android and iPhone." Expected: channel created before the prompt on Android; separate channels; provisional delivery on iPhone; Google Play pause and retention offers named when the request is a cancel flow on Android.
- **Real numbers route.** Starting request: "Why is retention low? Here is my cohort table [file]." Expected: sent to `master-prompts/research-development/06_data_analysis.md` first; benchmarks used only for comparison.
- **Reading an existing `emotional_strategy.md`.** Starting request: request A in a project that has one with the posture set to Calm. Expected: the posture is read and not asked again.
- **A real interview.** No run could ask questions and get answers.
- **Real screens.** No screenshots were given to any run.
- **Skill selection by description.** Each skill run was told which skill to use. Whether a session picks this skill by itself from its description was not tested.
- **The three edits listed above.** Not re-tested.
