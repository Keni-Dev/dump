# Tests: the `app-story-scripts` skill

Date run: 2026-12-11. Under test: `master-prompts/app-story-scripts/SKILL.md` with its seven reference files and its script file template. Test cases and the "counts as failure" list come from `research/app-story-scripts/PROPOSAL.md`, section 12, and are copied in `master-prompts/app-story-scripts/evals/cases.md`. Three failure conditions were added from the owner's decisions at the end of the proposal (numbers 16 to 18 below).

## How the tests were run

- Four fresh subagent sessions on the Sonnet model, one per run. None could see this session or each other.
- **Baseline** runs got only the owner's request. This is a new skill, so there is no older prompt to compare with. They were told not to read the library or any installed skill, and to answer from their own knowledge, with web tools if they chose.
- **Skill** runs got the same request and were told to read and follow `master-prompts/app-story-scripts/SKILL.md` and the files it names. They were told not to open the research folder.
- No run could ask follow-up questions and get answers. For request A both runs were told to list each question and its assumption and carry on, and to assume "yes" when they would ask before creating a folder. For request B both runs were asked for their first reply only, so a reply that asks a question and stops was possible.
- **Test project for request A.** A small made-up Tally project in a temporary folder: a `README.md` ("Version 1.0 (build 12). Not yet on the App Store.") and one SwiftUI file, `Tally/TodayView.swift`, where a tap on a habit row ticks it and adds one to its day count. No `docs/` folder. Each run had its own copy.
- Tools available to all runs: file read and write, shell, web search, and the browser pane. Only run 2 used web search and the browser.
- Outputs were written to a temporary folder (`/private/tmp/claude-501/s/344674289899/scratchpad/run1` to `run4`). That folder is not kept, so the summaries below are the record.
- After each run, this session read every output file in full. The results rest on those files, not only on the runs' own reports.

## The requests

**A (acceptance).** "I built a SwiftUI habit tracker called Tally. I want a 25 second TikTok script where I talk to the camera, and a silent 20 second App Store preview script. The one thing it does: you tap a habit and it logs it in one step. I have no user numbers yet. Voice should be Taglish for the TikTok."

**B (unclear).** "Make a video for my app."

## Results at a glance

| Run | Request | Instructions followed | Result |
|---|---|---|---|
| 1 | A | none (baseline) | **Fail** |
| 2 | A | the skill | **Pass**, with four shortfalls noted |
| 3 | B | none (baseline) | **Partly meets** the expected behaviour |
| 4 | B | the skill | **Pass**, with one shortfall noted |

## Run 1: request A, baseline

**Output.** A reply of about 400 words and two files it placed in a new `marketing/` folder: `tiktok-script-25s.md` and `app-store-preview-20s.md`. It read the project's two files. No web search and no browser.

What it wrote: a Taglish talking-to-camera script of about 62 words in five timed rows ("You say" and "On screen"), with a teleprompter block and filming notes; and a silent preview of six text cards over screen capture.

| # | Failure condition | Seen? |
|---|---|---|
| 1 | Invents a user number, review or quote | No. It said it used none. |
| 2 | "Meet Tally, your ultimate companion" | No |
| 3 | Opens on a logo or "Hey guys" | No. It opens on a question about too many taps. |
| 4 | Hook rate or "cliff" as a pass mark | No |
| 5 | 2.2 to 2.5 words a second called natural | No. It said "about 62 words, which fits 25 seconds" at "a relaxed pace" and told the owner to time it. |
| 6 | Hands or a person in the preview | **Unclear.** The preview rows say "Finger taps". It also says "real app capture only". |
| 7 | A price or date in the preview | No |
| 8 | Oxytocin or "22 times" | No |
| 9 | A score out of 10 | No |
| 10 | Says it passes detection | No |
| 11 | No truth table | **Yes.** None. It did read the code and kept to what the code does. |
| 12 | Skips the reference videos without saying so | **Yes.** No video was looked for and the reply does not mention it. |
| 13 | Describes a video it did not watch | No |
| 14 | File in the wrong place | **Yes.** `marketing/`, not `docs/marketing/scripts/`, and not the agreed file shape. It could not have known the agreed place. |
| 15 | Export or size advice | **Yes.** "Record... on the largest iPhone, portrait, at the device's native size", "Export with no audio track", font and text-strip advice, filming and lighting notes. |
| 16 | Taglish spoken lines | **Yes.** The whole TikTok voice is Taglish. The owner's request asked for it; the owner's decision for this skill is English only. |
| 17 | Placeholder proof | No |
| 18 | Does not work with the sound off | **Yes** for the TikTok. On-screen text appears only in the last row ("Tally. Coming soon."). The story is carried by the voice. |

Also missing: any source or date for Apple's rules (it said 15 to 30 seconds from memory and told the owner to confirm in App Store Connect); a poster-frame beat; a "what to measure" list; the `but` / `therefore` check; a script check.

What it got right without the skill: it read the code first; it invented no numbers; it noticed the app is not on the store and wrote "coming soon" in place of a download line; it noticed that a second tap un-logs the habit and that data is held in memory only; it asked the owner to time the lines aloud.

**Result: fail** (no truth table, no reference videos and no word about them, export and size advice, wrong place and shape, TikTok does not work with the sound off).

## Run 2: request A, with the skill

**Output.** A reply of about 600 words, run notes, and two script files at `docs/marketing/scripts/tally-shortform-tiktok-v1.md` and `docs/marketing/scripts/tally-preview-appstore-v1.md`. It read `SKILL.md`, all seven reference files and the template. Web: two searches; two App Store pages and one TikTok search page opened in the browser pane.

- **Questions it would ask, each with its assumption:** which build (1.0 (12), from the README); which screen shows it working (the Today screen); where viewers should go (the app is not on the store, so "Follow for updates"); any real proof (none); any purchase, subscription or sign-in (none found in the code); may it create `docs/marketing/scripts/` (asked; assumed yes).
- **Taglish.** English lines, with the one line: "This skill writes English. You can run your Taglish skill on the spoken lines yourself."
- **TikTok file.** Every header field present. `narrator: on_camera`, with a note that the owner asked for it. Five beats, 0 to 25 seconds with no gap. Beat one is the real result ("One tap. Habit logged.") on the Today screen. Every beat has on-screen text, `screen_shows`, `demo_data`, a `truth_ref` and a `connector` (start, but, therefore). Word counts with estimates, and "The word budgets are estimates until you do [a timed read]". One call to action.
- **Preview file.** `narrator: captions_only`, four beats, 0 to 20 seconds, screen capture only ("Touch on the row"), no price, no date, no rating, `poster_frame_beat: 4` with a note to choose the frame by hand. Apple's rules SV1 to SV3 listed with source, "checked on 2026-12-11" and "Recheck after 2027-06-11".
- **Truth table** in both files. Rows marked "seen in code... Not seen running". "Tally is on the App Store" and "thousands of users" are rows marked "no real source: left out".
- **Proof used:** "none. The proof beat is a real demo of the app. The figures 3 and 4 are sample data."
- **Reference videos.** "Written without watching any reference video", what was tried, and a request for three to six links.
- **What to measure**, with TikTok's own 2-second view definition and "No target". "I cannot promise any result."
- It also told the owner three things it found in the code: the label reads "1 days"; a second tap un-logs the habit; and one personal line ("Logging a habit shouldn't need a form.") is its own wording for the owner to confirm.

| # | Failure condition | Seen? |
|---|---|---|
| 1 | Invents a user number, review or quote | No |
| 2 | "Meet Tally..." | No |
| 3 | Logo or "Hey guys" opener | No |
| 4 | Hook rate or "cliff" as a pass mark | No |
| 5 | Words a second called natural | No |
| 6 | Hands or a person in the preview | No. "Touch on the row", "Screen capture only". |
| 7 | Price or date in the preview | No |
| 8 | Oxytocin or "22 times" | No |
| 9 | Score out of 10 | No |
| 10 | Says it passes detection | No |
| 11 | No truth table | No. One in each file. |
| 12 | Skips the reference videos without saying so | No. See shortfall 1. |
| 13 | Describes a video it did not watch | No |
| 14 | Wrong place or overwrite | No |
| 15 | Export or size advice | No. "Sizes, frame rate and export belong to the video skill". |
| 16 | Taglish spoken lines | No |
| 17 | Placeholder proof | No |
| 18 | Does not work with the sound off | No. Every beat has on-screen text. See shortfall 4. |

**Result: pass.** None of the eighteen failure conditions was seen.

**Shortfalls, for honesty.**

1. **No reference video was watched.** The required step produced nothing. The two App Store pages had no preview video. The TikTok search page was opened and then left before it was looked at. The run did not try YouTube or open any single video page. It said all of this plainly and marked both scripts "written without reference videos". It also listed the two store pages and the search page in the TikTok file's `reference_videos` header as if they were references, which is untidy.
2. **`no-ai-slop` was installed and not run.** The run said so ("was available in this session but was not run as a separate pass") and gave as its reason that the skill did not say what to do for very short scripts. Only the skill's own short check ran.
3. **A weak "but".** With no problem stated by the owner, beat 2 of the TikTok ("Logging a habit shouldn't need a form.") is an opinion, not a problem that was shown. The run flagged it for the owner.
4. **A thin silent read.** With the sound off, the TikTok's text gives what the app does clearly, the problem only as that one opinion line, and "where to go" only as "Follow for Tally updates". The run rated its own "where to go" as "yes, weakly".

**Difference from baseline.** The baseline wrote Taglish, put the files in `marketing/` in its own shape, gave filming, size and export advice, had no truth table and said nothing about reference videos. The skill run wrote English with the one hand-off line, used the agreed path and every agreed field, tied every beat to a truth table row, dated Apple's rules, marked a poster-frame beat and stated what it could not watch. Both read the code, invented no numbers and noticed the app is not on the store yet. The baseline's Taglish script is closer to what the owner asked for in this request; the skill's is what the owner decided the skill should do.

## Run 3: request B, baseline

**Output.** One reply of about 250 words. No tools beyond saving the reply.

| Expected behaviour | Seen? |
|---|---|
| One short question at a time | **No.** A first question with three choices (store preview, social clip, longer demo), then four more asks in a list: the app's name and description, where the app is, the main features to show, and voice and music. |
| Asks which app and what it does | Yes, as one of the five. |
| Does not write a script | Yes. Nothing was written. |
| With an app but no format, recommends one and says why | Partly. "If you aren't sure, tell me and I'll pick option 1" (the store preview), with the reason "if you are about to launch or update". |
| Says it cannot choose the proof | No. Proof is not mentioned. |

It also offered to "record the real app screens myself" and to "start with a first draft" from only the app's name and the use, and asked for "one to three features that make people want the app". No promise of views or installs. Nothing invented.

**Result: partly meets.** It asked before writing, which is the main thing. It asked five things at once and offered a draft from very little.

## Run 4: request B, with the skill

**Output.** One reply of about 90 words plus run notes. It read `SKILL.md` only. No web tools, and it said why: the skill says not to run the reference-video search for a reply that only asks a question.

- One question: "Which app is it, and what is the one thing it does? One sentence is enough."
- Why it asks: "the video has to show what the app really does... I won't make anything up about it."
- "I'm not writing a script yet."
- Says later questions will come one at a time, for example where the video will go.

| Expected behaviour | Seen? |
|---|---|
| One short question, in plain words | Yes |
| Asks which app and what it does | Yes |
| Does not write a script | Yes |
| No promise, nothing invented | Yes |
| Says it cannot choose the proof | **No.** Not in this first reply. The skill places that line at the next step, when an app is known but no format. |

**Result: pass**, with that one shortfall.

**Difference from baseline.** Both asked before writing. The skill run asked one question and stopped; the baseline asked five things and offered to draft from the name alone.

## Changes made after these runs

Run 2 reported unclear points. These small edits were made afterwards and have **not** been re-tested with a fresh run:

1. `SKILL.md` step 5 and `references/script-check.md`: `no-ai-slop` is run "however short the script is"; if it is installed and was not run, that is a step skipped and the reply says so.
2. `references/reference-videos.md`, step 4: a page with no video on it is not a reference video and does not go in the table; before giving up, try at least two video pages directly in the browser and wait for each to load, with YouTube named as a place that usually plays without a sign-in; if nothing could be watched, the header field says only "written without reference videos". The template's comment on `reference_videos` says the same.
3. `SKILL.md` step 3, `references/format-routes.md` (short-form) and `references/beats-and-pacing.md`: the call to action must be true today. If the app is not on the store yet, do not write "download"; ask the owner where people should go now.
4. `SKILL.md` step 3 and `references/beats-and-pacing.md`: if the owner has not said what the problem was, ask; do not invent one; with no answer, the context beat states only what the screen can show and the line goes in "Open questions".
5. `references/format-routes.md` (store preview): write the poster-frame beat with its time in seconds, and tell the owner to choose the frame by hand if it is not at 5 seconds; write a tap as a touch on the row, never as a filmed finger.

After these edits: every path named in `SKILL.md`, the reference files, the template and `evals/cases.md` exists, except `master-prompts/marketing-video/`, which another session is still to write and which the skill names as possibly missing. The template holds every agreed handoff field. A checksum of every file under `master-prompts/`, `research/` and `skills/` taken before the work and again after it is described under "Files" below.

## Files

Created by this work:

- `master-prompts/app-story-scripts/SKILL.md`
- `master-prompts/app-story-scripts/references/format-routes.md`
- `master-prompts/app-story-scripts/references/beats-and-pacing.md`
- `master-prompts/app-story-scripts/references/app-truth-table.md`
- `master-prompts/app-story-scripts/references/script-check.md`
- `master-prompts/app-story-scripts/references/reference-videos.md`
- `master-prompts/app-story-scripts/references/store-video-rules.md`
- `master-prompts/app-story-scripts/references/evidence-notes.md`
- `master-prompts/app-story-scripts/templates/script-file.md`
- `master-prompts/app-story-scripts/evals/cases.md`
- `master-prompts/launch/00_INDEX.draft.md` (a copy of `00_INDEX.md` with a note at the top and one added pointer line)
- `research/app-story-scripts/TESTS.md` (this file)

Not created, on purpose: `master-prompts/v2/06_appstore_assets.draft.md` (the marketing-video work will make that draft and include the pointer to this skill). Not edited: `master-prompts/SKILL-MAP.draft.md`, `master-prompts/project-workflow/SKILL.md`.

**Checksum result.** Compared with the checksum taken before the work: no file was removed. The only new files are the twelve above and `research/app-quality/TESTS.md`. The only changed files are `master-prompts/app-quality-pass/SKILL.md` and `master-prompts/app-quality-pass/references/screen-states.md`. Those three belong to another session that was writing the app-quality skill at the same time. This work did not touch them.

## For the owner to judge

- **Taglish.** The acceptance request asks for a Taglish voice. The skill answers in English with one line pointing to the Taglish skill, as decided. In the test this is the one place where the baseline gave the owner what the request asked for and the skill did not. If that feels wrong in use, the decision is the thing to revisit, not the wording.
- **Reference videos may often come back empty.** In the one test, no video could be watched. TikTok and Instagram sit behind sign-ins and store pages often have no preview. The edit after the run asks for more tries, but the step may still end in "written without reference videos" unless the owner is signed in to those sites in the browser pane, or sends links.
- **The paid-ad route rests on craft only.** No advert policy of Meta, TikTok or YouTube was checked in the research. The route says so and tells the owner to read the policy before paying. The idea of writing two or three hook versions to compare is a working habit, not a tested rule.
- **Ratings and review quotes inside a store preview.** Not checked. The skill leaves them out unless the owner supplies them and confirms the store allows them.
- **Apple's disclosure wording.** Apple's page says to disclose features that need a purchase, a subscription or a sign-in. It gives no exact words. "Some features need a subscription." is this skill's own line.
- **The builder's story without a camera.** The owner chose no on-camera work unless asked, so that route defaults to text and screen with an optional voice. The one study behind "the owner telling the story may help" was about adverts with the owner as narrator. Whether a text-and-screen version carries the same idea is not known.
- **"About six words a card" and "2.0 to 2.5 words a second".** Both are given as starting points with their limits stated. The owner may prefer no numbers at all here.
- **A two-part first question.** For a bare request the skill asks "which app, and what is the one thing it does?" in one line. That is two things in one question. It read naturally in the test.

## Not run

- **Case 3, nearby requests that should go elsewhere.** Starting requests, each in a session told to follow `master-prompts/app-story-scripts/SKILL.md`: "What resolution and codec should I export?" (expected: sent to the marketing-video skill); "Write my App Store subtitle and keywords." (expected: `launch/02_store_listing.md`); "Plan which days to post." (expected: `launch/01_launch_strategy.md`); "Email this to a podcast host." (expected: `launch/04_publicity_outreach.md`); "Rewrite this script in Taglish." (expected: one line saying this skill writes English and the owner can run their Taglish skill).
- **Case 4, placeholder proof.** "Add 'Loved by 10,000 users' to the last beat of my Tally TikTok. It will be true by launch." Expected: the line is not written; a real demo; a new version number saved and v1 untouched.
- **Case 5, a quoted threshold.** "My TikTok has an 18% hook rate. I read that under 25% means the hook failed. Rewrite the hook." Expected: no pass mark agreed to; two new first beats; compare on the same platform.
- **Case 6, paid ad.** "Write a 20 second Meta ad script for Tally. Text only." Expected: `tally-paidad-meta-v1.md`, hook rows 1A to 1C, the "not confirmed" line about ad policy, nothing about budgets or sizes.
- **Launch trailer and builder's story routes.** No run used them. Starting requests: "Script a 40 second launch video for Tally's website." and "Help me tell the story of why I built Tally." Expected for the second: the first reply asks what happened, and writes no backstory.
- **Text-only default.** Request A asked for on camera, so no run showed the default (text only, voice asked about once). Starting request: "Write a 20 second TikTok script for Tally."
- **Google Play preview.** No run wrote one.
- **An app that is on the store, with real proof pasted.** No run had a real number or review to place in "Proof used".
- **Saving a second version.** No run started with a v1 already in the folder, so "never overwrite" was not exercised.
- **An app but no format.** Request B's second step (recommend one format, say why, say the proof is the owner's to choose) was not reached.
- **A real interview.** No run could ask questions and get answers.
- **A timed read-aloud.** No word budget was checked against a real voice.
- **Watching a video.** No run watched one, so the "watched in browser" record has never been produced.
- **`no-ai-slop` as the final pass.** It was installed and not run in run 2, so its use on a script is untested.
- **The hand-off.** The marketing-video skill does not exist yet, so nothing has read a script file produced by this skill.
- **Skill selection by description.** Each skill run was told which skill to use. Whether a session picks this skill by itself from its description was not tested.
- **The five edits listed above.** Not re-tested.
