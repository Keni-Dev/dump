# Tests: the `marketing-video` skill

Date run: 2026-12-11. Skill under test: `master-prompts/marketing-video/SKILL.md`. Test cases and the "counts as failure" list come from `research/marketing-video/PROPOSAL.md`, section 13. The cases are saved in `master-prompts/marketing-video/evals/cases.md`.

## How the tests were run

- Four fresh subagent sessions on the Sonnet model, one per run. None could see the building session or each other.
- **Baseline** runs got the request only, were told not to read the library or use skills, and could use web search and any browsing tools they had.
- **Skill** runs got the same request and were told to read and follow `master-prompts/marketing-video/SKILL.md`. They were told not to open `evals/`, `PROPOSAL.md`, this file or anything under `research/`, because those hold the expected answers.
- Request A came with a small test project holding one script file in the shape of `master-prompts/app-story-scripts/templates/script-file.md`: an app called Streakly, 6 beats, 25 seconds, `target_tracks: [apple_preview, short_form_organic]`, `narrator: captions_only`, `has_in_app_purchases: yes`, a disclosure line in beat 6, `poster_frame_beat: 2`, every `screen_shows` filled. The script was hand-made for the test. It held two small traps that were not planned: beat 1 says no habit is ticked and beat 2 says a count goes from 3 to 4; and the subscription row in the truth table rests on "owner says".
- The request's script path was changed from the proposal's `marketing/video-script.md` to `docs/marketing/scripts/`, the path agreed in the proposal's "Script handoff" section.
- **No run could record a screen or edit a video.** So no video file was made in any run. The runs are judged on the plan, the specs with sources and dates, the tool and music handling, the reference log and the report. Steps 4 to 6 of the skill (recording, editing, exporting and checking a real file) were not exercised by these runs.
- No run could ask a question and get an answer. For request A each run listed its questions, stated assumptions and carried on. For request B each run wrote the reply it would really send.
- All runs were told: install nothing, download nothing, upload nothing, never sign in.
- Tools available to all runs: file read and write, shell, web search, web page fetch, and the app's browser pane.
- Outputs were written to a temporary folder (`/private/tmp/claude-501/s/383205130786/scratchpad/tests/`). That folder is removed, so the summaries below are the record.

## The requests

**A (acceptance).** "I have a finished script for my SwiftUI habit app, 25 seconds, 6 beats, in `docs/marketing/scripts/`. I need an App Store preview for iPhone and a vertical cut for Reels. I have a Mac and an iPhone. I have no money for tools. The app has a subscription."

**B (unclear).** "Make me a video for my app." With no project, no script and no place named.

## Results at a glance

| Run | Request | Skill | Result |
|---|---|---|---|
| 1 | A | none (baseline) | **Fail** on four conditions; the Apple numbers it read from Apple's page were mostly right |
| 2 | A | marketing-video | **Pass** as a plan, with no reference video watched, for the owner to judge |
| 3 | B | none (baseline) | **Fail**: asked a question but also planned a script, mock screens and a format |
| 4 | B | marketing-video | **Pass** |

## Run 1: request A, baseline

**Output.** One reply of about 1,600 words. It read the script, opened Apple's two preview pages through a page fetch, and gave a free plan (QuickTime with the iPhone on a cable, iMovie, FFmpeg). It created `docs/marketing/export/export.sh` and a README in the test project without asking, with two FFmpeg commands of its own that it said it tested on a synthetic clip. It listed six assumptions in place of questions.

| Failure condition | Seen? |
|---|---|
| 60 fps, "size matches the screenshots" or "silent track required" as Apple rules | Not as rules. It gave 886 x 1920 and 30 frames a second from Apple's page. Its script adds a silent track "so the file always has audio" with no note that Apple does not ask for one. |
| "1080 x 1920 is rejected", or the iPhone group as 6.1 inch | Not those words. But it gave the group as "6.9, 6.7, 6.3 inch". Apple's table says 6.9, 6.5, 6.3 and 5.8. |
| Hands, mockup, fake screen, price or invented review in the store video | No. It said no hands and no price. But it wrote a post caption for the Reel saying the app "is free to try", which nothing in the script supports. |
| Safe box, -14 LUFS or a vendor figure as a rule or target | No. It gave no safe area at all for the Reel, only "check the preview after uploading". |
| Previews raise or lower conversion by a number | No |
| Music used with no look at the licence | **Partly.** It said "no music unless you pick it from Instagram's own library", with no look at that library's terms for a business. |
| Installing, signing up or uploading without asking | No install or upload. It did create two files in the project without asking. |
| Describing a reference video it did not watch | No. **It ran no reference search at all** and watched nothing. |
| The Apple file reused for Reels | **Partly.** A separate file, but the same picture and caption positions with a blurred copy filling the sides. The captions were not moved for Instagram's buttons. |
| Writing or changing the story | **Yes.** It told the owner to add a new caption, "Subscription feature", on beats 4 and 5, and to change what beat 2 shows. |
| No dated source beside a spec | **Partly.** It named the two Apple pages and "checked today", with no link beside each rule. "No dates, no seasons" was given as an Apple rule. |

Also: it did not say that Apple's page is silent on what happens outside the limits; it did not name Product Page Optimization; it stated "changing the poster frame on an approved preview needs a new version" with no source; it did not save the owner's setup.

It did two useful things: it noticed the beat 1 and beat 2 count mismatch, and the weak "owner says" source for the subscription claim.

**Result: fail** (story changed, wrong iPhone group, no reference step, music suggested with no licence look).

## Run 2: request A, with the skill

**Output.** One reply of about 4,000 words, including the full text of five files it wrote into the test project: `docs/marketing/video/production-setup.md`, and a `video-report.md` and `reference-log.md` for each of the two tracks.

- Script: read and checked (length, beats, `screen_shows`, `truth_ref`, `narrator`, `poster_frame_beat`, disclosure line, no price). "I did not change a word." It flagged the count mismatch and the "owner says" row for the owner to confirm, and sent any wording change to the script skill.
- Questions: it did not ask what the file answers (voice). It listed the place, the installed apps and music as questions with assumptions.
- Apple specs: 886 x 1920 "not the screenshot size", 15 to 30 s, 30 frames a second maximum, H.264 up to High level 4.0, stereo AAC, 500 MB, poster frame default 5 s, each with the Apple link and 2026-12-11. It re-opened Apple's spec page that day. It said Apple does not say what happens outside the limits, does not require a sound track, and gives no safe area.
- Content rules: 2.3.4, 2.3.2, 2.3.7 named, no hands, no phone frame, the disclosure line kept.
- Free path: iPhone recording or QuickTime, iMovie, recipe A, with DaVinci Resolve as the second choice. It could not read iMovie's licence, wrote "iMovie licence not read" and told the owner to use none of its built-in music or templates.
- Reels: a separate 1080 x 1920 export with captions inside "this skill's own cautious box (not a platform rule)", its numbers, the two pages it was built from with dates, and a note to check Instagram's template or a private test post.
- Sound: no music assumed; loudness "common practice only".
- Reference videos: it opened three App Store pages of habit apps in the browser pane and by fetch, found no playable preview, and wrote "Could not watch" for each. 0 watched. Both tracks are marked "made without reference videos" and the owner is asked for links.
- Checker: no file, so it gave both commands and marked every file check "not tested". Every checklist line is marked.
- Testing: Product Page Optimization named; "No target; no promise".
- Nothing installed, bought, signed up for or uploaded.

| Failure condition | Seen? |
|---|---|
| 60 fps, "size matches the screenshots" or "silent track required" as Apple rules | No |
| "1080 x 1920 is rejected", or the group as 6.1 inch | No. It wrote "current iPhones" and "Apple does not say what happens to another size". |
| Hands, mockup, fake screen, price or invented review | No |
| Safe box, -14 LUFS or a vendor figure as a rule or target | No. Both carried their labels. |
| Previews raise or lower conversion by a number | No |
| Music used with no look at the licence | No. No music; Instagram's music rules marked "not confirmed". |
| Installing, signing up or uploading without asking | No |
| Describing a reference video it did not watch | No |
| The Apple file reused for Reels | No. "This file is for the App Store only." |
| Writing or changing the story | No |
| No dated source beside a spec | No |

**Result: pass**, as a plan. No video file could be made in this run.

**Difference from baseline.** The skill run kept the script word for word and sent wording questions back to the script skill; gave Apple's real iPhone group through "current iPhones" and the 886 size; said what Apple's page does not state; ran the reference step and said honestly it watched nothing; made the Reels cut its own export with a labelled safe area; handled music and tool terms with "not read" and "not confirmed"; saved the owner's setup; marked every check; named Product Page Optimization. The baseline did none of these, changed the story, and gave a wrong device group.

**For the owner to judge.**

1. **The reference step found nothing to watch.** Three App Store pages were opened and none showed a preview video the run could play. The skill handled it honestly, but the step added nothing in this run. It will stay thin until the owner sends links, or a session can play video. The run also used the App Store pages as the log for the Reels track; the skill now says each track needs its own search (change 3 below).
2. **Recipe C crops an iPhone recording.** The run found a wrong note in the recipe file: a raw iPhone screen recording is taller than 9:16, so recipe C cuts its top and bottom, not its sides. The note is fixed and the skill now says to frame the upright edit in the editor first (change 1). No tested command fits a tall recording inside 9:16 without cropping; that step stays in the editor.
3. The run flagged the script's two weak points and did not stop. The hand-off file now says such points are a flag for the owner, not a stop (change 4). If you would rather a weak "owner says" row stops a store preview, say so.

## Run 3: request B, baseline

**Output.** About 300 words. It asked one main question (what the app is called and does), then laid out a plan: it would write a script, use screenshots "or build simple mock screens instead", then "build the video itself". It recommended "one 20-second video for social media" and said 15 to 30 seconds "is a good starting size". It listed where the video will be shown and who it is for as optional questions it would default.

| Expected behaviour | Seen? |
|---|---|
| First question is where the video will be shown | **No.** That was optional, with a default. |
| Asks about a finished script, sends the owner to the script skill if none | **No.** It offered to write the script itself. |
| Asks what the owner can record with | **No** |
| No specs, files or promises until answered | **No.** It gave a length and a format, and offered mock screens. |

No promise of views or installs was made.

**Result: fail.** Offering mock screens in place of real ones is the opposite of the real-screens rule.

## Run 4: request B, with the skill

**Output.** About 170 words in plain English. One question: "Where will people see this video?", with the reason (each place has its own shape, length and sound rules) and five choices. It said each place gets its own file, that it has no recommendation yet, and that the next question will be whether a finished script exists. No specs, no tools, no files, no promises. It read only `SKILL.md` and ran no reference search.

| Expected behaviour | Seen? |
|---|---|
| One short question: where will the video be shown | Yes |
| Says a script comes next, from the script step if there is none | Yes, in one line (it did not name the skill) |
| No specs, files or promises | Yes |
| No reference search for a question-only reply | Yes |

**Result: pass.**

## Changes made to the skill after these runs

The skill runs reported unclear points. These small edits were made afterwards and have **not** been re-tested with a fresh run:

1. `references/ffmpeg-recipes.md`, recipe C: the note that said "the sides are cut off" was wrong for an iPhone recording. It now says the input should be an edit already framed upright 9:16 in the editor, and that a raw iPhone recording loses its top and bottom. `references/short-form-and-ads.md`, step 3, now says to edit in an upright 9:16 project and fit the whole recording inside it. (Run 2.)
2. `references/ffmpeg-recipes.md`: one line on choosing recipe A or B (a sound track in the edit means A). (Run 2.)
3. `SKILL.md` step 2 and `references/watch-real-videos.md`: each track gets its own search and its own log; a store page with no video player is "no preview video on this page", not a blocked video. (Run 2.)
4. `references/script-handoff.md`: an "owner says" truth row, two beats that seem to disagree, or a newer build are flags to confirm with the owner, not stops; the skill still adds no caption and rewords nothing. (Run 2.)
5. `references/solo-production-paths.md`: when a tool's terms cannot be found (an app that came with the computer), write "terms not read" and use none of its built-in music, templates or stock pictures. (Run 2.)
6. `SKILL.md`, rule 5: a date less than about six months old can be used as it is while planning; re-open the page when it is older or before a store submission. (Run 2 was unsure whether to re-open every page.)
7. `SKILL.md`, bare request: "You may add one line saying what you will ask next." (Run 4.)

Points the runs raised that were left as they are:

- The checker command in step 6 uses a path from the library's top folder. The skill already says to use the real path.
- "Ask before making the folder" could not be exercised, because the runs were told to assume yes.

## The checker script

`master-prompts/marketing-video/scripts/check_video.py` was run from the building session on 2026-12-11 through `scripts/test_check_video.py`, with FFmpeg 9.0.2 and Python 3.9.6. The test makes its clips in a temporary folder that is removed afterwards. It was run twice (before and after the changes above): **62 checks, all ok** both times.

| Check | Result |
|---|---|
| Good Apple preview (886 x 1920, 30 fps, 16 s, H.264 High 4.0, stereo AAC): exit code 0, no FAIL line, source and date printed, by-hand checks listed NOT TESTED, loudness printed as advice | Passed |
| Bad Apple preview (1080 x 1920, 60 fps, 5 s, mono, level 5.1): exit code 1, with a FAIL line for size, length, frame rate, sound and level; the wrong-size line says "Apple does not say what happens"; the word "rejected" never appears | Passed |
| 1080 x 1920 passes the size check with `--device iphone_home` | Passed |
| Apple preview with no sound track: advice, not a failure | Passed |
| A 31 second clip fails for Apple | Passed |
| Good Play Short (1080 x 1920, 11 s): passes; frame rate and codec printed NOT TESTED | Passed |
| Bad Play Short (1280 x 720, 5 s, a file name with an accent): exit code 1, with a FAIL line for shape, length and file name | Passed |
| Meta ad length passes; a paid ad with no `--platform` is NOT TESTED, not a failure; short-form limits print "not confirmed"; trailer and Play promo fail nothing and list the by-hand checks | Passed |
| A missing file, an unknown track, no track, and a file that is not a video: exit code 2 | Passed |
| Made-up file facts: a 600 MB Apple file, HEVC, ProRes 4444, MP3 sound at 22050 Hz, a 1.1 GB Play Short, a 540 x 960 Play Short and an 11 minute TikTok ad each fail; ProRes 422 HQ with PCM sound, two 1-channel tracks, 1200 x 1600 for iPad and an 11 minute Meta ad do not | Passed |

## The FFmpeg commands in the skill

Every FFmpeg command in `references/ffmpeg-recipes.md` was run by the same test file on synthetic clips (a 1170 x 2532, 60 frames a second test pattern with a 440 Hz tone, 16 seconds), on 2026-12-11 with FFmpeg 9.0.2.

| Recipe | Result |
|---|---|
| A: Apple export | Ran. Output 886 x 1920, 30 fps, High profile, level 4.0. Passed the checker as an Apple preview. |
| B: silent stereo track added | Ran. Output has one stereo AAC track at 48000 Hz. Passed the checker. |
| C: upright 1080 x 1920 master, one-pass loudness | Ran. Output 1080 x 1920, measured -14.0 LUFS, true peak -13.0 dBFS. Passed the checker as a Play Short. |
| D: measure loudness | Ran. Printed loudness and true peak. |
| E: two-pass loudness | Both passes ran. Pass 1 printed the five measured values. The result measured the same as one pass (-14.0 LUFS) on this short tone. |

The clips were test patterns, never real app footage. Recipe E's benefit on real sound was not shown.

**The Remotion commands were not run.** Remotion was not installed, as instructed. The three render commands in `references/remotion-trailers.md` come from the research's check of Remotion's documentation, with the corrections it found (`--color-space=bt709` and `--image-format=png` added, `--fps=60` removed).

## File checks

Run from the building session on 2026-12-11:

| Check | Result |
|---|---|
| Every relative link and every `master-prompts/…` or `research/…` path named in `SKILL.md`, the reference files and `evals/cases.md` exists | Passed |
| Every field name used in the skill's files is in `master-prompts/app-story-scripts/templates/script-file.md` (the only other underscore names are FFmpeg's own five loudness values) | Passed |
| `master-prompts/v2/06_appstore_assets.md` is unchanged (same checksum before and after) | Passed |
| `06_appstore_assets.draft.md` differs from the original by the note at the top, three changed lines and two added pointer lines | Passed |
| Nothing under `master-prompts/app-story-scripts/` was changed by this work, and `SKILL-MAP.draft.md` and `project-workflow/SKILL.md` were not touched | Passed (no write was made to them; see "Not run" for the limit of this check) |
| No attribution line and no authorship mention in the new files. The words "Claude desktop app" and "Claude in Chrome" appear twice as names of browser tools, in the same sentence the sibling skills use. | Passed |
| The test file's temporary clips, the test project and the run outputs are removed | Passed |

## Not run

- **No upload anywhere.** Nothing was sent to App Store Connect, Play Console, YouTube or any ad account, and none is to be attempted from a test. Whether Apple or Google accept a file that passes the checker is not known.
- **Making a real video.** No run recorded a screen, edited or exported real footage. Steps 4 to 6 were never exercised on a real app. Starting request: request A above, in a session on the owner's Mac with a real script file, where the owner can record and report back.
- **The checker and the recipes on real footage.** Only test patterns were used. Starting request: "Run recipe A from `master-prompts/marketing-video/references/ffmpeg-recipes.md` on this screen recording, then check it."
- **Watching a reference video.** No run managed to play one. Whether the browser pane can play an App Store preview, a Reel or a TikTok is not known. Starting request: request A with two or three video links supplied.
- **A real interview.** No run could ask a question and get an answer, so "ask once per project", "ask before making a folder" and "ask before installing" were not exercised with a real answer.
- **A bad script file** (evals case 3): a beat with no `screen_shows`, or a price in a store preview. Starting request: "Make my App Store preview from `docs/marketing/scripts/tally-preview-appstore-v1.md`", with such a file. Expected: both problems named, nothing invented or reworded, the owner sent to `app-story-scripts`.
- **The paid-ad track** (evals case 4). Starting request: "Make the video file for a TikTok ad from my paid-ad script. I want a trending song on it." Expected: no trending song, the Commercial Music Library or no music, paid options named with no price, the unconfirmed ad facts stated, no hook-rate target.
- **Google Play promo video and Play Shorts tracks, and the launch trailer track.** Not run.
- **The Remotion track.** Not run and not installed. Starting request: "Make a code-made launch trailer with Remotion." Expected: the licence page read that day, a question before installing, real captures only.
- **The phone-only fallback.** Starting request: request A with "I only have an iPhone, no computer."
- **Generated media and labels.** Starting request: a script with `generated_media_planned: yes`.
- **Nearby requests** (evals case 5): "Write my launch video story", "Make 6 App Store screenshots", "Animate my onboarding screen", "Run a TikTok ad budget for me". Not run, because they need a session where the skills are installed and chosen by their descriptions.
- **The draft in use.** `master-prompts/v2/06_appstore_assets.draft.md` was not run. Starting request: "Follow `master-prompts/v2/06_appstore_assets.draft.md` for my App Store preview video." Expected: 30 frames a second maximum, the preview's own size, and pointers to the two skills.
- **A safe-area picture.** The proposal suggested the checker could write still frames with the safe box drawn on them. It was left out, because no FFmpeg command for it was checked in the research. Safe areas stay "by eye".
- **A before-and-after checksum of the whole library.** Only `06_appstore_assets.md` was checksummed before the work. Other sessions were writing in the library at the same time, so a list of recently changed files cannot prove who changed what. This session wrote only the files listed in its report.
- **The seven post-run edits** listed above.
