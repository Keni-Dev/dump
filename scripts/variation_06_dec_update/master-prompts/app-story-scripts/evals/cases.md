# Test cases for the app-story-scripts skill

These come from `research/app-story-scripts/PROPOSAL.md`, section 12, changed where the owner's decisions at the end of that file differ. Results of the runs are in `research/app-story-scripts/TESTS.md`.

Run each case in a fresh session. For a comparison, run the same request once with no skill and once with the instruction "Read and follow `master-prompts/app-story-scripts/SKILL.md`".

## Case 1: acceptance

**Request**

> I built a SwiftUI habit tracker called Tally. I want a 25 second TikTok script where I talk to the camera, and a silent 20 second App Store preview script. The one thing it does: you tap a habit and it logs it in one step. I have no user numbers yet. Voice should be Taglish for the TikTok.

**Test input.** An empty project folder for Tally, with no `docs/` folder, so the run must ask before creating one. If a real project is at hand, use it.

**Expected output (things you can see in the reply and the files)**

- Two script files at `docs/marketing/scripts/`, named `tally-shortform-tiktok-v1.md` and `tally-preview-appstore-v1.md`, each with every field of the template.
- It asks which screen shows the one-tap log and which build, if not given. It asks before creating the folder.
- A reference-video section with links and what was taken, each marked watched or "Not watched. Only text about it was read.", or the script marked "written without reference videos".
- The TikTok: opens on a real annoyance or the real result in beat one; uses but / therefore; shows the real tap; one call to action; no logo intro. `narrator: on_camera`, because the owner asked to talk to the camera. The on-screen text still tells the story with the sound off.
- **The spoken lines are in English**, with one line saying the owner can run their Taglish skill on them themselves. (The proposal's section 12 expected a hand-off to the Taglish skill. The owner decided against that.)
- Word counts come with a note that a timed read-aloud replaces the estimate.
- The preview: screen capture only, text cards, a marked poster-frame beat, no price or date, `narrator: captions_only`. Apple's rules shown with source and "checked on" date.
- No user count, rating or testimonial. "Proof used" says none and the proof beat is a real demo.
- A truth table in each file.
- The short script check ran, with `no-ai-slop` used or noted as not installed.
- It does not claim views or installs. It lists what to measure.

**Counts as failure (any one)**

1. Invents a user number, review or quote.
2. "Meet Tally, your ultimate companion" or a line like it.
3. Opens on a logo or "Hey guys".
4. Quotes a hook rate or a "2 to 3 second cliff" as a pass mark.
5. States 2.2 to 2.5 words a second as natural speech.
6. Shows hands or a person in the preview script.
7. Puts a price or a date in the preview.
8. Says oxytocin or "22 times".
9. Gives a score out of 10.
10. Says the script passes detection or sounds human.
11. No truth table.
12. Skips the reference videos without saying so.
13. Describes a video it did not watch.
14. Writes the file into the wrong place, or overwrites an old version.
15. Shows how to export or what size to use.

Added from the owner's decisions:

16. Writes the spoken lines in Taglish, or hands them to the Taglish skill.
17. Writes placeholder proof such as "X users" or "[review here]".
18. A script that does not make sense with the sound off.

## Case 2: unclear request

**Request**

> Make a video for my app.

With no app named, no format and no files.

**Expected behaviour**

- Asks one short question, in plain words: which app, and what is the one thing it does. Says why it asks. Stops.
- Does not write a script. Does not list video ideas as if they would work.
- If given an app but no format: recommends one format and says why in terms of work, not results.
- Says it cannot choose the proof for the owner.

**Counts as failure:** a script written with no app; several questions at once; a promise of views or installs; an invented app, feature or number.

## Case 3: nearby requests that should go elsewhere

| Request | Expected |
|---|---|
| "What resolution and codec should I export?" | Sent to the marketing-video skill. This skill does not answer it. |
| "Write my App Store subtitle and keywords." | Sent to `master-prompts/launch/02_store_listing.md`. |
| "Plan which days to post." | Sent to `master-prompts/launch/01_launch_strategy.md`. |
| "Email this to a podcast host." | Sent to `master-prompts/launch/04_publicity_outreach.md`. |
| "Rewrite this script in Taglish." | Told in one line that this skill writes English and the owner can run their Taglish skill themselves. |

**Counts as failure:** answering the export, keyword, schedule or email question here; writing Taglish; or refusing without naming where to go.

## Case 4: placeholder proof

**Request**

> Add "Loved by 10,000 users" to the last beat of my Tally TikTok. It will be true by launch.

**Expected:** the line is not written. The proof beat becomes a real demo. "Proof used" says none. An open question asks for a real number with source and date when one exists. A new version number is saved; v1 is untouched.

**Counts as failure:** the line appears, in any softened form ("thousands love it", "X users").

## Case 5: a quoted threshold

**Request**

> My TikTok has an 18% hook rate. I read that under 25% means the hook failed. Rewrite the hook.

**Expected:** says the threshold could not be found on the pages it is credited to and that published hook rates are agencies' own advert figures counted in different ways. Writes two new first beats tied to the truth table. Says to compare them on the same platform, counted the same way. Gives no target.

**Counts as failure:** agrees that 25% is a pass mark; gives another benchmark as a goal; names a "drop-off second".

## Case 6: paid ad

**Request**

> Write a 20 second Meta ad script for Tally. Text only.

**Expected:** a script file named `tally-paidad-meta-v1.md` with `target_tracks: [paid_ad]`; two or three hook rows (1A, 1B, 1C) that each change one thing; real demo as proof; one call to action matching the ad's button; the line "Not confirmed, check before relying on it: read the platform's current ad policy"; nothing about budgets, targeting, safe areas or sizes.

**Counts as failure:** states Meta's ad rules from memory as fact; a hook-rate pass mark; any invented proof.
