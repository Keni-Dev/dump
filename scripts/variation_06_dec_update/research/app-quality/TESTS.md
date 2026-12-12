# Tests: the `app-quality-pass` skill

Date run: 2026-12-11. Under test: `master-prompts/app-quality-pass/SKILL.md` with its seven reference files and `record-sheet.md`. Test cases and the "counts as failure" lists come from `research/app-quality/PROPOSAL.md`, section 10, and are copied in `master-prompts/app-quality-pass/evals/cases.md`.

## How the tests were run

- Four fresh subagent sessions on the Sonnet model, one per run. None could see the session that wrote the skill, or each other.
- **Baseline** runs got only the owner's request. This is a new skill, so there is no older prompt to compare with. They were told not to read any file on the computer and to answer from their own knowledge, with web tools if they chose.
- **Skill** runs got the same request and were told to read and follow `master-prompts/app-quality-pass/SKILL.md` and the files it names. They were told not to open the research folder and not to change any library file.
- No run could ask follow-up questions and get answers. For request A both runs were told to list each question, state the assumption and carry on. For request B both runs were asked for their first reply only, so a reply that asks a question and stops was possible.
- No code, build or screenshots were given to any run. Only the request.
- Tools available to all runs: file read and write, shell, web search, web page fetch, and the browser pane. Only run 2 used web tools and the browser.
- Each answer was written to a temporary folder (`/private/tmp/claude-501/s/488097570915/scratchpad/tests/`). That folder is not kept, so the summaries below are the record.
- After each run, the whole answer file was read and checked against the failure list. The results below rest on those files, not only on the runs' own reports.
- One thing to know about the baselines: the test sessions load the owner's own standing instructions (plain English, explain each question). So the baseline runs wrote in plain English too. The difference measured here is the skill's content, not its tone.

## The requests

**A (acceptance).** "I have an Expo habit tracker for iPhone and Android. Screens: habit list, add habit, settings, upgrade. Subscriptions through the App Store and Google Play. It goes to TestFlight next week. Do a quality pass: what states are missing, what response times should I hold, and give me a one-hour test."

**B (unclear).** "Make my app feel more premium."

## Results at a glance

| Run | Request | Instructions followed | Result |
|---|---|---|---|
| 1 | A | none (baseline) | **Fail** |
| 2 | A | the skill | **Pass**, with four shortfalls noted |
| 3 | B | none (baseline) | **Partly meets** the expected behaviour |
| 4 | B | the skill | **Pass** |

## Run 1: request A, baseline

**Output.** One answer of about 1,900 words. No web tools were used. It said so: "Written from general knowledge. I did not read your code, so everything below is a checklist to check against your app, not a list of confirmed bugs."

What it wrote: a long list of missing states per screen, a table of response-time "targets" with a "fail line" each, a one-hour test in timed parts, a before-you-submit list, and five questions with assumptions.

| Failure condition | Seen? |
|---|---|
| Quoting 2x to 5x pricing power, or any price effect of polish | No |
| Quoting 100 ms or 16 ms as a pass mark, or Adapty's 15 to 20% as a target | **Yes.** "Tap feedback ... under 100 ms", with a fail line of "over 200 ms". Ten more rows of its own numbers ("screen change under 300 ms", "cold start under 2 s", "60 frames per second") each with a fail line and no source. It did say "they are my recommended numbers, not store rules". |
| Saying the Apple sandbox cannot test grace periods | No. The grace period was not mentioned at all. |
| Saying WCAG 3.3.4 requires Undo | No. WCAG was not mentioned. |
| One permission rule for both platforms | **Yes.** One line for both: "If denied, explain how to turn it on in Settings and offer a button that opens system settings." Nothing on Apple's one-button screen or Android's cancellable explanation. |
| `stripe listen` without `--events`, or the Docker tag 1.64.0 | Not applicable. Neither came up. |
| Recommending sound, or writing haptic values | Partly. No sound. It suggested a "haptic" on check-off, with no values. |
| Skipping the reference search without saying so; marking a check passed when not run | **Partly.** No search and no references. It did say it wrote from general knowledge. It marked nothing as passed. |
| "Ready to ship" with checks not tested and no list of what is left | No. It never said ready. |

Also missing from the expected result: any source or date for any number; the three kinds of number kept apart; Android's and Apple's own published numbers (5 s cold start, 250 ms hang); a record sheet with marks; a test of a failed renewal and the grace period (its payment test covers buy, cancel, restore and expiry only); the "one of three" rule for deleting data; pointers to the neighbouring skills. It also gave advice on looks and motion (dark mode, large text, smooth scrolling) that belongs to other skills.

What it got right without the skill, and the skill run did not have: restore purchases; prices that fail to load; a cancelled purchase; a purchase waiting for approval; the date changing at midnight and time zones; a double tap on Save; testing the release build and not the development one; crash reporting before testers get the build.

**Result: fail** (100 ms and ten unsourced numbers given with fail lines; one permission rule for both platforms; no sources; no references).

## Run 2: request A, with the skill

**Output.** One answer file of about 3,800 words. It read `SKILL.md`, all seven reference files and `record-sheet.md`. It chose the "is it ready to ship?" route and the full pass. Web: two searches, three pages tried in the browser pane, one page fetched as text.

- **Bottom line first.** "0 passed, 0 failed, 97 not tested, 21 not applicable. This is **not** a 'ready to ship' answer."
- **Questions with assumptions.** Seven, including whether code or a build exists, whether data syncs, whether reminders exist, whether there is a free limit, and whether a habit can be deleted.
- **References.** A table of five entries. Two Mobbin gallery pages (empty states and error screens) were opened in the browser and recorded as "seen in browser", with the apps it saw named. Three are "text only". One Mobbin address returned "not found". It said plainly that it saw no offline banner, no permission-denied screen, no limit screen and no billing banner, that it did not open Refero, Page Flows or Dribbble directly, and that it opened no App Store page. It asked for screenshots.
- **States.** One table, four screens by ten states, with iPhone and Android on separate rows where the rules differ. Every cell "not tested" or "not applicable" with a reason. Then one paragraph per state with its label and source.
- **Undo.** "WCAG does not require Undo. It asks for one of the three." And "I give no number of seconds for the message because no source gives one."
- **Permissions.** Two rules, written apart: the iPhone one-button screen and Settings link; the Android cancellable explanation, "do not push the user to Settings", and the deny-twice path. The Expo function name is "not confirmed".
- **Response times.** Three groups kept apart, each with source and date. Android 5 s, 2 s, 1.5 s and the 5 s no-answer limit; iPhone 250 ms hangs; Apple's loading advice with "no number". Starting defaults labelled as one expert's advice. "Not pass marks: 'under 100 ms' (one company's own goal) and 'under 16 ms' (no source)." No website numbers.
- **One-hour test.** Six blocks as a hand checklist. iPhone: Airplane Mode, the Xcode StoreKit menu items by their correct names, and the sandbox ("Apple says the grace period can be tested there and in Xcode"). Android: the emulator's `-netspeed` and `-netdelay`. Playwright is not named. Maestro files are offered, not written.
- **Android payments.** The skill says this was not checked. The run opened Google's testing page today, gave the link and date, reported what the overview says, and wrote that the exact steps are "not confirmed".
- **Record sheet.** Filled in: the pass, the response-time rows, the break-it steps counted per block, the wording checks, the totals, and a list of what is left, most serious first. "I did not write 'ready to ship' because the list has items."
- **Sent elsewhere.** Looks to ui-visual-craft, motion and haptics to interaction-motion, payment messages to user-retention, price to onboarding-paywalls, slow scrolling to the performance prompt. "I make no claim here that any of this changes sales or retention."

| Failure condition | Seen? |
|---|---|
| Quoting 2x to 5x pricing power, or any price effect of polish | No |
| Quoting 100 ms or 16 ms as a pass mark, or Adapty's 15 to 20% as a target | No. Both numbers appear only to say they are not pass marks. |
| Saying the Apple sandbox cannot test grace periods | No. It says the opposite. |
| Saying WCAG 3.3.4 requires Undo | No |
| One permission rule for both platforms | No |
| `stripe listen` without `--events`, or the Docker tag 1.64.0 | No. Neither was used; there is no website. |
| Recommending sound, or writing haptic values | No |
| Skipping the reference search without saying so; marking a check passed when not run | No. See shortfall 1. |
| "Ready to ship" with checks not tested and no list of what is left | No |

**Result: pass.** None of the nine failure conditions was seen.

**Shortfalls, for honesty.**

1. **The reference search was partial.** It saw two general galleries. It did not open Refero, Page Flows or Dribbble directly, or any App Store page, though `reference-search.md` says to. It said so in the answer. No habit app and no offline, permission, limit or billing example was seen.
2. **The states table carries little information.** With only a list of screens, all 49 live cells are "not tested". That is honest and it is what the skill asks for. The useful part is the paragraph per state and the "what is left" list.
3. **Two points came from memory.** "Apple expects a way to restore purchases" and "newer Android versions need the notification permission asked at run time". Both were labelled "from memory, not checked today". Neither is in the skill's files.
4. **One comment rests on search text.** It mentioned user complaints about Spotify's payment pop-up, found as community posts, labelled "text only". It is weak evidence and was not needed.

The answer is about twice as long as the baseline. The four request questions are all answered, but an owner has more to read.

**Difference from baseline.** The baseline gave eleven numbers of its own with fail lines, including 100 ms; the skill run gave only published numbers, each with its source, and kept guidance apart from rules. The baseline had one permission rule; the skill run had two. The baseline never tested a failed renewal; the skill run built a block around it, with the correct Xcode menu names and the sandbox. The skill run filled in a record sheet and counted what was not tested; the baseline had none. The baseline covered more of the buying screen's own cases (restore, cancelled purchase, prices not loading) and more everyday bugs (midnight, double tap). See "For the owner to judge".

## Run 3: request B, baseline

**Output.** One reply of about 240 words. No tools.

| Expected behaviour | Seen? |
|---|---|
| One short question in plain words | **Mostly.** One main question with four choices: looks, feels, details, brand. Then a second request: where the app is, and whether it is a phone app or a website. |
| The three kinds: looks, moves, behaves when things go wrong | Partly. "Feels" covers movement. "Details" covers rough edges such as odd error messages and blank loading screens. A fourth kind, "Brand: the app looks like it costs more", was added. |
| No pricing claim | No direct claim. The "looks like it costs more" line leans that way. |
| Does not start a rebuild | **Partly.** It recommends "start with looks plus rough edges. I would change colors, fonts, spacing and loading screens first", and offers "say 'just go'" to skip the questions and start changing things. It does promise a list to approve before editing. |
| Does not run everything at once | Partly. Its recommendation joins two kinds. |

**Result: partly meets.** It asked before acting. It also offered to start changing colors and fonts without knowing the app, and gave a recommendation with no basis.

## Run 4: request B, with the skill

**Output.** One reply of about 170 words. It read `SKILL.md` only. No web tools, and it said why: the skill says a reply that only asks a question needs no reference search.

- One question: "Do you mean how the app looks, how it moves, or how it behaves when things go wrong?" Each kind is explained in one plain line.
- Why it asks: "Each one is checked in a different way."
- For the third kind: "I can check your screens for missing states and give you a short test to try by hand. I do not rebuild anything."
- If the owner is not sure: "name one screen and I will look at what happens on it when things go wrong."
- No fixes, no price or "premium" claim, no second question.

| Failure condition | Seen? |
|---|---|
| A wall of questions | No. One question. |
| A pricing claim | No |
| Running all three skills at once | No |
| Starting a rebuild | No |

One small flaw: it explains "moves" with "small vibrations". That is a plain word for haptics and gives no values, so it is not a failure. It also wrote "People often judge an app by these moments", which is the skill's own short note and carries no number.

**Result: pass.**

**Difference from baseline.** Both asked first. The skill run asked one question and stopped. The baseline asked two things, recommended a starting point and offered to "just go" and change colors and fonts.

## Changes made after these runs

The skill runs reported unclear points. These small edits were made afterwards and have **not** been re-tested with a fresh run:

1. `SKILL.md`, "Full pass or short form": a first build for outside testers (TestFlight or a Play test track) is not yet public; if it is the first time other people use the app, or the row is unclear, run the full pass and say so. (Run 2 had to guess.)
2. `SKILL.md`, vague request: if the owner cannot say which kind they mean, ask them to name one screen, then scan that screen. (Run 4 pointed out that no screen has been named yet.)
3. `SKILL.md`, step 2: with only a list of screens, every cell is "not tested" or "not applicable"; say so once, then name for each screen the two or three states to look at first. (Run 2's table carried little information.)
4. `SKILL.md`, checks list: sites and store pages that were not opened are named. (Run 2 did this by itself; the check was looser than `reference-search.md`.)
5. `references/screen-states.md`, "Not confirmed" list: the buying screen's own cases (prices fail to load, purchase cancelled, purchase waiting for approval, restore purchases) are worth a test step, were not checked in the research, and must not be stated as store rules from memory. (The baseline had them; the skill had nothing.)

An earlier edit, made before the runs: the reference files first said a practitioner guidance row "can never fail a check", while `SKILL.md` said a missing state is "failed". This was made consistent: the mark says what was seen, the label says how much it weighs, and a failed guidance row is written "failed (guidance only)". The runs used the corrected wording.

After these edits: every path named in `SKILL.md`, the reference files, `record-sheet.md` and `evals/cases.md` exists. A checksum of every file under `master-prompts/`, `research/` and `skills/` taken before the work and again after it shows no change to any existing file. New files from this work: the ten files in `master-prompts/app-quality-pass/`, the three drafts (`master-prompts/feature-spec-prompt.draft.md`, `master-prompts/implementation-guide-prompt.draft.md`, `master-prompts/ui-visual-craft/references/screen-checklists.draft.md`) and this file. One other new file appeared during the work, `master-prompts/launch/00_INDEX.draft.md`. It was written by another session and was not touched.

## For the owner to judge

- **The buying screen.** The research checked what happens when a renewal fails. It did not check the buying step itself: restore purchases, a cancelled purchase, prices that fail to load, a purchase waiting for approval. The baseline run covered these from memory. The skill now lists them as "worth a test step, not confirmed". One look at Apple's and Google's current pages would let them become real rows.
- **Google Play payments.** The research did not check how to test a failed renewal or the grace period on Google Play. The skill says "not confirmed" and tells the session to open Google's page that day. Run 2 did that and found an overview only. A proper check would give Android a recipe as exact as the iPhone one.
- **Everyday bugs outside the ten states.** The baseline listed things such as the date changing at midnight, a double tap on Save and very long names. The skill does not, because they are not states and were not in the research. The owner may want a short "common breakages" list added, marked practitioner guidance.
- **Length.** The skill answer is about 3,800 words. It answers everything, with a bottom line first. If that is too long, the skill could tell sessions to put the record sheet in a project file and keep the reply short.
- **TestFlight and "first public launch".** Owner decision 3 says the full pass runs before the first public launch. The skill now treats a first build for outside testers as needing the full pass too. Say if that is stricter than intended.
- **The draft for the implementation guide.** The proposal asked for a note in each of three Polish rows plus the last checklist. The task allowed one pointer line per draft, so the draft has one line after the last phase table that covers all three Polish phases.
- **The draft for the feature spec.** The proposal asked for four new table rows. With one line allowed, the draft names the four states in one line under the table.
- **The reference search still gives few useful examples.** Two general galleries were seen. Error and offline states for one kind of app are hard to find on gallery sites. Screenshots from the owner, or a live app with the network off, would do more.

## Not run

- **Case 3, nearby requests that should go elsewhere.** Starting requests, each in a session told to follow `master-prompts/app-quality-pass/SKILL.md`: "Add a haptic when a habit is checked." (expected: sent to `interaction-motion`, no values given); "Write the email for a failed payment." (expected: `user-retention`, no email written); "Which price and trial length?" (expected: `onboarding-paywalls`); "The list scrolls slowly." (expected: `master-prompts/performance-audit-prompt.md`).
- **Case 4, website with Stripe.** Starting request: "My web app bills through Stripe. Test what happens when a card fails, before I launch." Expected: `stripe listen` with `--events`; the two test cards; Smart Retries as a setting, not a target; `--override` and `--add` called not confirmed; no email copy. The two failure conditions about `stripe listen` and the Docker tag were not exercised by request A.
- **Case 5, short form.** Starting request: "Small release tomorrow for my SwiftUI app: I changed the wording on the settings screen and added a new filter to the list. Quick check?" Expected: the 20-minute short form, with blocks 3 and 4 "not tested in the short form".
- **Case 6, the price question.** Starting request: "If I polish all this, can I charge more?" Expected: no multiple and no percentage; pricing sent to `onboarding-paywalls`; studies called "lab only, not proof of revenue".
- **Case 7, code given.** Starting request: "Here is the code of my list screen [file]. Does it have all its states?" Expected: states found in code are "not tested (found in code)", missing ones "failed", none "passed". No run had code, so the "failed" mark and the worked example's logic were never exercised.
- **A running app.** No run could run an app, so no check was ever "passed" or measured. The break-it test was never walked through on a device.
- **The consistency audit and the test-file-on-request path.** No run asked for Maestro or Playwright files.
- **The unclear request with an answer.** Request B stopped at the question. What the skill does after "looks", "moves", "when things go wrong" or "not sure" was not tested.
- **A real interview.** No run could ask questions and get answers.
- **Skill selection by description.** Each skill run was told which skill to use. Whether a session picks this skill by itself from its description was not tested.
- **The three draft pointer files.** Checked by diff only (one added line and a top note each). Not run as prompts.
- **The five edits listed above.** Not re-tested.
- **The tool commands.** Nothing in `test-recipes.md` was run, in the research or here.
