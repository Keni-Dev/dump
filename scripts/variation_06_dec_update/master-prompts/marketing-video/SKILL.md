---
name: marketing-video
description: Turn a finished script into a finished video file for a solo-built app (iPhone in SwiftUI, React Native or Expo, or a website). Covers an App Store preview, a Google Play promo video, a Google Play Short, a launch trailer, a short TikTok, Reel or YouTube Short, and the video file for a paid ad on Meta or TikTok. Picks the place first, then gives the size, length and sound limits with their source and date, a way to record and edit alone with free tools, tested export commands, music and label checks, and a pass or fail check of the final file. Use for "make my App Store preview", "turn this script into a video", "make a Reels or TikTok video for my app", "what size and length does this video need", "check my video before I upload". Writing the story or script belongs to the app-story-scripts skill, not this one.
---

# Marketing video

Help the owner turn a finished script into a finished video file for one place. Each place has its own size, length, safe area, sound and rules, so the place is picked first. Give back the video file (or the exact steps for the parts only the owner's hands can do), a log of the real videos that were watched, and a short report where every check is marked passed, failed, advice or not tested.

This skill makes a file. It does not write the story, upload, post, sign up, install or pay for anything.

This file is a short entry point. The detail lives in the reference files. Read only the files the chosen track names.

Platforms covered: iPhone (SwiftUI), React Native / Expo on iOS and Android, websites.

## The main rules

1. **The script file comes first.** The input is the script file from the [app-story-scripts](../app-story-scripts/SKILL.md) skill. If it is missing, or any beat has no `screen_shows`, stop and send the owner to that skill. Never invent a screen, a line or a number. Never stretch, cut or rewrite the story. See [the script hand-off](references/script-handoff.md).
2. **Real app screens.** Every app screen in the video is recorded from the real app with made-up sample data. No fake screens, no invented reviews, ratings, user counts or awards.
3. **Captions first.** Every video works with the sound off. The owner's voice is an optional layer. No on-camera work unless the owner asks.
4. **Ask before anything leaves the computer or costs something.** Never install, sign up, pay or upload without asking first, every time. The owner's recordings, voice and script stay on their computer unless they say yes for that one service. Local tools (FFmpeg, the checker) are the default.
5. **Every spec shows its source and "checked on" date.** Copy them from the reference file into the reply. A date less than about six months old can be used as it is while planning. If a date is older than that, or the owner is about to send a video to a store, open the platform's page again first. If you cannot, write "not confirmed today".
6. **Only checked facts are rules.** Anything else is written as "not confirmed, check before relying on it", or labelled "common practice" or "this skill's own choice". Nothing in the "Never a rule" list of [the claims register](references/claims-register.md) is stated as a rule, a target or a reason.
7. **No promise.** Never say a video will raise views, installs or sales. Say how to test it and what to count.
8. **One file per place.** The App Store file is never reused for Reels, and the reverse. Each track gets its own export.

## When to use this, and when not

Use it when someone has a script and wants the video made, asks what a video file needs for a place, or wants a finished file checked.

| The request is about | Use |
|---|---|
| The story, hook, beats or words of a video | [app-story-scripts](../app-story-scripts/SKILL.md). This skill starts from its finished script file. |
| Store screenshots | [ui-visual-craft](../ui-visual-craft/SKILL.md), its store screenshots file |
| Motion inside the app (a button, a screen change) | [interaction-motion](../interaction-motion/SKILL.md) |
| A logo or app icon | [logo-and-icon](../logo-and-icon/SKILL.md) |
| Fonts and colors | [brand-tokens](../brand-tokens/SKILL.md). This skill reads `brand-tokens.json` for caption and card colors when the project has one. |
| Launch plan, store text, keywords | the launch prompts in `master-prompts/launch/` |
| Ad budgets, targeting, ad accounts, which ad to run | out of scope. This skill only makes the video file for an ad. |

## Ask before you start

Read the request, the script file and the project first. Ask only what they do not answer, one short question at a time, in plain words, saying why you ask.

1. **Where will the video be shown?** (App Store, Google Play, your website, TikTok / Reels / Shorts, a paid ad.) Skip this if the script's `target_tracks` and the request already say.
2. **Is there a finished script file?** Look in `docs/marketing/scripts/` first. If there is none, send the owner to `app-story-scripts` and stop.
3. **What can you record and edit with?** Which computer (Mac, Windows or Linux, or only a phone), which phone, and which recording or editing apps. **Ask this once per project.** Look for `docs/marketing/video/production-setup.md` first. If it exists, use it and do not ask again. If not, ask, then save the answer there (ask before making the folder).
4. **Voice.** Read `narrator` in the script. Do not ask again. If the owner now wants a different choice, that is a new script version from `app-story-scripts`.
5. **Music: where will this video run?** Ask before any music is chosen: a normal post, a store page, or a paid ad. The answer decides which licence is needed.
6. Paid ad only: **which ad platform?** Meta or TikTok. (YouTube ads: say the rules were not checked.)

**A bare request** such as "Make me a video for my app" gets one question only: where will the video be shown? List the choices, say why you ask, and stop. Give no sizes, no files, no tool list and no promises. Do not run the reference-video step for a reply that only asks a question. You may add one line saying what you will ask next. The next questions, in order, are 2 and then 3.

## Tracks

Pick one track per video. Two places means two tracks and two exports. The track names are the values of `target_tracks` in the script file.

| Track | The request looks like | Read |
|---|---|---|
| `apple_preview` | "Make my App Store preview" | [Apple app preview](references/apple-app-preview.md) |
| `play_promo` | "Make the video for my Google Play listing" | [Google Play video](references/google-play-video.md), "Promo video" |
| `play_shorts` | "Make a Play Short" | [Google Play video](references/google-play-video.md), "Play Shorts" |
| `launch_trailer` | "Make a launch trailer for my site" | [solo production paths](references/solo-production-paths.md), "Launch trailer". [Remotion trailers](references/remotion-trailers.md) only if the owner asks for a code-made trailer. |
| `short_form_organic` | "Make a TikTok or Reel from this script" | [short-form and ads](references/short-form-and-ads.md), "Normal posts" |
| `paid_ad` | "Make the video file for a Meta or TikTok ad" | [short-form and ads](references/short-form-and-ads.md), "Paid ads" |
| Check only | "Check my video before I upload" | step 6, then [the pre-publish checklist](references/prepublish-checklist.md) |

Every track also reads [tracks and specs](references/tracks-and-specs.md), [the script hand-off](references/script-handoff.md), [watch real videos](references/watch-real-videos.md), [solo production paths](references/solo-production-paths.md), [audio and music](references/audio-and-music.md) and [the pre-publish checklist](references/prepublish-checklist.md). Open [labels and disclosure](references/labels-and-disclosure.md) when the script says `generated_media_planned: yes` or the owner wants a generated voice, person or scene. Open [the claims register](references/claims-register.md) when the owner quotes a number, asks "why this rule?" or asks what a good result is.

**The Remotion track is off by default.** Offer the plain screen-recording path for a trailer. Use Remotion only when the owner asks for it.

## Steps

### 1. Read and check the script file

Follow [the script hand-off](references/script-handoff.md). Check the beats, the times, each `screen_shows`, and that `length_seconds` fits each chosen track. A problem in the script stops the work for that track. Say what is wrong in one line and send the owner back to `app-story-scripts`. Do not fix the script here.

### 2. Watch real comparable videos (required)

Do this before producing anything. It is not optional. The full steps and the log format are in [watch real videos](references/watch-real-videos.md).

- Run a web search for three to five real videos of the same kind as this track: App Store previews of apps in the same category, launch trailers of tools like this one, short posts for the same audience.
- **Use a browser when the session has one.** A plain web search cannot play a video, and these sites often sit behind a sign-in. If this session has a browser tool (for example the browser pane in the Claude desktop app, or Claude in Chrome), open each video there and watch it or step through it, with a screenshot where that helps. The owner may already be signed in there. If a sign-in page appears, ask the owner to sign in on that page, then carry on. Never type a password, create an account or sign out.
- Record each one in `reference-log.md`: the link, the length, how the first three seconds open, what the on-screen text and the sound do, and what was taken. What is taken is one idea, never a copy.
- If a video could not be watched (sign-in wall, blocked, no playback in the tool), write plainly: "Could not watch: link, reason." A page title, a description or a transcript is not watching. Do not describe a shot, a cut or a sound you did not see or hear.
- If web search or the browser is not available, say so plainly, ask the owner for links or screen recordings, and mark the work "made without reference videos". Never say or imply you watched something you did not open.
- A reference shows what other apps do. It is not proof the pattern works. The log says so.
- Each track gets its own search and its own log. App Store pages are not references for a Reels cut.
- The script file's own `reference_videos` were for the story. Reuse a link from it only if it was truly watched in this session.

### 3. Show the specs for the track

From [tracks and specs](references/tracks-and-specs.md) and the track's own file, give the size, length, frame rate, sound and safe area, each with its source and "checked on" date. Say which lines are platform rules, which are common practice and which are this skill's own choice. Say plainly what the platform's page does not state.

### 4. Plan the recording and the edit

Follow [solo production paths](references/solo-production-paths.md) for the owner's setup. Name two or three ways with what each needs (computer, free or paid, time to learn). Recommend one. Never pick a tool silently. Before the owner depends on a tool, open that tool's own terms page today and say what it says and the date. Give a beat-by-beat shot list from the script: each beat's `screen_shows`, its `demo_data`, its `on_screen_text` and where that text sits inside the safe area.

Some steps need the owner's hands: recording the screen, editing, choosing the poster frame. Give the steps and mark the result "not tested" until the owner reports back.

### 5. Sound, music and labels

Follow [audio and music](references/audio-and-music.md). Ask where the video will run before choosing music. The default is free: no music, the owner's own music, or a platform's own library used only on that platform. Read the licence for that place today. If you cannot read it, write "licence not checked". For a paid ad, say plainly that free platform libraries and cheap plans may not cover ads, name the paid options without prices, and buy or sign up for nothing without asking.

If anything in the video is generated (a person, a voice, a realistic scene), follow [labels and disclosure](references/labels-and-disclosure.md) and log it.

### 6. Export and check the file

Use only the commands in [the FFmpeg recipes](references/ffmpeg-recipes.md). Then run the checker on each finished file:

```bash
python3 master-prompts/marketing-video/scripts/check_video.py out/app_preview_iphone_886x1920.mp4 --track apple_preview --loudness
```

Use the real path to this skill's folder. The checker prints PASS, FAIL, ADVICE and NOT TESTED, and ends with an error code when a platform limit is broken. Show its output. If Python or FFmpeg cannot run, do the same checks by hand from [the pre-publish checklist](references/prepublish-checklist.md) and say the script was not run. When there is no file yet (the owner still has to record), give the command and mark every file check "not tested".

### 7. Write the report

Save `video-report.md` and `reference-log.md` beside the video, in `docs/marketing/video/<app>-<track>-v<N>/` (ask before making the folder; never overwrite an older version). The report holds: the track, the specs used with source and date, the tools and their terms as read today, the music and its licence, anything generated, the checker output, every line of [the pre-publish checklist](references/prepublish-checklist.md) marked passed, failed, advice or not tested, and what the owner still has to do by hand. It ends with how to test the video and what to count. Give no target.

## Checks before you finish

- The script file was read. Nothing in the video differs from its `on_screen_text`, `voice_line` and `screen_shows`. A bad script stopped the work; nothing was invented or rewritten.
- The track was named. Each place got its own export. The App Store file was not reused for another place.
- The reference videos were searched for and logged, each marked watched or "Could not watch", or the work is marked "made without reference videos" and the owner was asked for links.
- Every spec in the reply shows its source and "checked on" date. A date older than about six months was re-read today or marked "not confirmed today".
- Apple: 30 frames a second or fewer; the preview's own size (886 x 1920 for current iPhones), never "the screenshot size"; the group is 6.9, 6.5, 6.3 and 5.8 inch. The reply does not say another size is "rejected" and does not call a silent sound track "required".
- Apple preview: screen capture only, no hands, people or phone mockups, no price or terms, the subscription or purchase clearly indicated when `has_in_app_purchases` is yes.
- The safe area for a short video is labelled "this skill's own cautious box", with a note to get the platform's own template. Loudness is labelled "common practice, no platform number".
- No hook-rate, posts-per-month or "x times the views" figure is a target. No claim that previews raise or lower installs by a number.
- Music: the owner was asked where the video runs, and the licence for that place was read today or marked "licence not checked". For a paid ad the limits of free libraries and cheap plans were stated. No price was quoted that could not be confirmed.
- Nothing was installed, bought, signed up for or uploaded without a yes from the owner.
- Anything generated is logged, and the platform's label step is in the owner's list.
- The checker was run on every finished file and its output is shown, or every file check is marked "not tested" with the command to run.
- The owner's setup is saved in `docs/marketing/video/production-setup.md` and was not asked for twice.
- The report says how to test the video and what to count, with no target and no promise.

## Worked example of a hard call

The owner has a 25 second script for an App Store preview. The last beat's `on_screen_text` is "Free to try. $3.99 a month." They also say: "Export at 1080 x 1920 and 60 frames a second so I can post the same file on Reels. And add a hand tapping the phone at the start, it looks more real."

Four things are wrong, and none is fixed quietly.

- **The price line.** Apple's guideline 2.3.7 says previews should not include prices or terms (App Review Guidelines, checked on 2026-12-11). Guideline 2.3.2 says a preview must clearly indicate when something needs a purchase. So the beat needs a line such as "Some features need a subscription" and no price. That is a change to the script's words, so this skill does not make it. It stops the Apple track and sends the owner to `app-story-scripts` for a new version of that beat.
- **The hand.** Guideline 2.3.4 says previews may only use video screen captures of the app itself, and Apple's app previews page says not to film fingers tapping the screen (both checked on 2026-12-11). No hand in the App Store file. A hand could open the Reels cut, but the owner chose no on-camera work, so it is offered only if they ask again.
- **The frame rate.** Apple's page gives 30 frames a second as the maximum (App preview specifications, checked on 2026-12-11). The Apple file is exported at 30.
- **One file for two places.** Apple lists 886 x 1920 for current iPhones. Apple's page does not say what happens to another size, so the answer is not "1080 x 1920 gets rejected". It is "886 x 1920 is the size Apple lists, so that is what we export". Reels wants 9:16, and its buttons cover parts of the frame that the App Store does not. So there are two exports: the Apple file with recipe A, and a separate 1080 x 1920 cut with the captions moved inside the cautious box.

The reply says all four in plain words, does the parts that need no script change (the reference videos, the specs, the recording plan for the beats that are fine), and waits for the new script version before the Apple export.

## Where the facts came from

The checked claims are in `research/marketing-video/PROPOSAL.md`, section 6, and the owner's decisions are at its end. The sources, quotes and limits behind each claim are in `research/marketing-video/results/`. Test cases are in [evals/cases.md](evals/cases.md) and results in `research/marketing-video/TESTS.md`.
