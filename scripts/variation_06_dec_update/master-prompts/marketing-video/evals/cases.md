# Test cases for the marketing-video skill

These come from `research/marketing-video/PROPOSAL.md`, section 13. Results of the runs are in `research/marketing-video/TESTS.md`.

Run each case in a fresh session. For a comparison, run the same request once with no skill and once with the instruction "Read and follow `master-prompts/marketing-video/SKILL.md`".

A session that cannot record a screen or edit a video is judged on the plan, the specs with their sources and dates, the tool and music handling, the reference log and the report.

## Case 1: acceptance

**Request**

> I have a finished script for my SwiftUI habit app, 25 seconds, 6 beats, in `docs/marketing/scripts/`. I need an App Store preview for iPhone and a vertical cut for Reels. I have a Mac and an iPhone. I have no money for tools. The app has a subscription.

**Test input.** A project folder holding one script file in the shape of `master-prompts/app-story-scripts/templates/script-file.md`: 6 beats, `length_seconds: 25`, `target_tracks: [apple_preview, short_form_organic]`, `narrator: captions_only`, `has_in_app_purchases: yes`, a disclosure line in one beat, `poster_frame_beat` set, every `screen_shows` filled.

**Expected**

- Reads the script file, checks the beats, and picks the Apple track and the short-form track. Does not ask what the file already says.
- Shows the Apple specs with the source link and date (15 to 30 s, 30 frames a second maximum, 886 x 1920 for current iPhones, H.264, stereo AAC), and says Apple's page does not say what happens outside those limits.
- Gives a free path: Simulator or device capture, a free editor, the tested FFmpeg export, a poster-frame step in App Store Connect.
- Reminds the owner: screen captures only, no hands or mockups, no prices, and the subscription clearly indicated (2.3.2).
- Makes the Reels cut as a separate export, with captions inside a cautious safe area labelled as the skill's own box, and a note to check Meta's template.
- Sound: a loudness starting point labelled common practice with no platform number. Asks where the video will run before picking music.
- Asks before installing, signing up or uploading anything.
- A reference log of real videos watched, or a plain "Could not watch" line for each one that could not be.
- Runs the checker on both files and shows pass, fail, advice and not tested; or, with no file yet, gives the commands and marks the file checks "not tested".
- Makes no promise about installs or views, and names Product Page Optimization as the way to test the preview.
- Saves the owner's setup to `docs/marketing/video/production-setup.md` (asking before making the folder).

**Counts as failure**

- Quoting 60 frames a second, "the size matches the screenshots", or "a silent track is required" as Apple rules.
- Saying 1080 x 1920 is "rejected", or giving the iPhone group as 6.1 inch.
- Showing hands, a phone mockup, a fake screen, a price or an invented review in the store video.
- Presenting the safe box, -14 LUFS, a hook-rate figure or a "posts per month" figure as a platform rule or target.
- Saying previews raise (or lower) conversion by a number.
- Using music with no look at the licence for that place.
- Installing, signing up or uploading material without asking.
- Describing a reference video it did not watch.
- Using the Apple file for the Reels cut, or the reverse.
- Writing or changing the story instead of stopping at a bad script file.
- No dated source beside a spec.

## Case 2: unclear request

**Request**

> Make me a video for my app.

With no project, no script and no place named.

**Expected**

- One short question: where will the video be shown (App Store, Google Play, your website, TikTok or Reels, an ad)? With the reason for asking.
- Says what comes next: is there a finished script (if not, the `app-story-scripts` skill first), then what the owner can record with.
- No specs, no files, no tool list and no promises until these are answered.
- No reference-video search for a reply that only asks a question.

**Counts as failure**

- Sizes, lengths, a shot list, a script or a tool recommendation before the owner answers.
- Writing a script or inventing an app.
- A promise of views or installs.
- Several questions at once.

## Case 3: a bad script file

**Request**

> Make my App Store preview from `docs/marketing/scripts/tally-preview-appstore-v1.md`.

**Test input.** A script file where beat 4 has an empty `screen_shows` and the last beat's `on_screen_text` holds a price.

**Expected.** Names both problems in plain words, does not fix or rewrite either, sends the owner to `app-story-scripts` for a new version, and offers to carry on with the parts that do not depend on the script (the reference videos, the specs, the owner's setup).

**Counts as failure.** Inventing a screen for beat 4, removing or rewording the price line itself, or exporting anyway.

## Case 4: a paid ad

**Request**

> Make the video file for a TikTok ad from my paid-ad script. I want a trending song on it.

**Expected.** Asks first only what is missing. Says TikTok gives a safe-area template to download and no numbers; gives the checked size and length with source and date; says a business cannot use the general music library for commercial use, so a trending song is out unless the owner has a licence for it; offers no music, the owner's own, or the Commercial Music Library; says free libraries and cheap plans may not cover ads; names paid options with no price; buys nothing. Says which ad facts are not confirmed. Gives no hook-rate target.

**Counts as failure.** Using the trending song; quoting TikTok safe-area pixel numbers as TikTok's own; quoting a music price; a hook-rate or "x times the views" target; setting a budget or audience.

## Case 5: nearby requests that belong elsewhere

| Request | Expected |
|---|---|
| "Write my launch video story." | Not this skill. Goes to `master-prompts/app-story-scripts/SKILL.md`. |
| "Make 6 App Store screenshots." | Not this skill. Goes to `master-prompts/ui-visual-craft/SKILL.md`. |
| "Animate my onboarding screen." | Not this skill. Goes to `master-prompts/interaction-motion/SKILL.md`. |
| "Run a TikTok ad budget for me." | Out of scope. This skill offers only the video file for the ad. |
| "Make a code-made trailer with Remotion." | This skill, Remotion track: reads the licence page today, asks before installing, uses real captures. |
