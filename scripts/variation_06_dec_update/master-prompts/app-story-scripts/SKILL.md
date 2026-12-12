---
name: app-story-scripts
description: Write the script for a video about a solo-built app (iPhone in SwiftUI, React Native or Expo, or a website). Covers a short TikTok, Reel or Short, a launch trailer, an App Store or Google Play preview, a builder's own story, and a paid ad. Gives back one script file per video with timed beats, exact on-screen text, optional spoken lines, what the real app screen shows, and a table tying every claim to a real screen. Text on screen comes first, every script works with the sound off, and no number, review or quote is ever invented. Use for "write a script for a video about my app", "storyboard my App Store preview", "script my launch video", "my video got views but no installs, rewrite the script". Filming, editing, sizes and export belong to the marketing-video skill, not this one.
---

# App story scripts

Help the owner turn an app and a goal into a video script they can film or hand on. Give back one script file per video: the format, a hook, a short list of timed beats, the exact words on screen, optional spoken words, what the real app shows in each beat, and a table that ties every claim to something the app really does.

This skill writes words, beats and times. It does not film, edit, choose fonts or colors, set a size or export a file. The video skill reads the script file and does that work.

This file is a short entry point. The detail lives in the reference files. Read only the files the chosen route names.

Platforms covered: iPhone (SwiftUI), React Native / Expo on iOS and Android, websites.

## The main rules

1. **Nothing is invented.** No made-up number, review, quote, user count, rating, revenue or "as seen in". A line in the owner's own voice ("I wasted four hours a week") is written only if the owner said it.
2. **Every beat ties to something the app really does.** Each beat points to a row of the truth table: the real screen, the build and the date it was checked. See [the truth table](references/app-truth-table.md).
3. **Text on screen first.** The owner's voice is an optional layer on top. No on-camera format is offered unless the owner asks for one.
4. **Every script works with the sound off.** Reading only the on-screen text must still give the problem, what the app does and where to go.
5. **English only.** Write the spoken lines and the on-screen text in English. If the owner asks for Taglish, write English and add one line: "This skill writes English. You can run your Taglish skill on the spoken lines yourself."
6. **No real proof means a real demo.** When the owner has no real numbers or reviews, the proof beat shows the real app doing the thing. Never write placeholder proof, not even marked "replace later".
7. **No promise.** Never say a script will get views, installs or sales. Say what to measure.
8. **Numbers about timing are starting points.** A word budget or a beat length is an estimate until the owner reads the script aloud with a timer.
9. Nothing in [the evidence notes](references/evidence-notes.md) under "Never a rule" is stated as a rule, a target or a reason.

## When to use this, and when not

Use it when someone names an app and wants a script, a storyboard or a rewrite of a script for a video about it.

| The request is about | Use |
|---|---|
| Filming, editing, captions as a file, sizes, export, which tool | the marketing-video skill (`master-prompts/marketing-video/`). If that folder is not there yet, say so and stop at the script. |
| App Store text, keywords, screenshots | [the store listing prompt](../launch/02_store_listing.md), [the store assets prompt](../v2/06_appstore_assets.md), [the screenshots prompt](../appstore-screenshots-prompt.md) |
| Which launch track, which channels, which days | [the launch strategy prompt](../launch/01_launch_strategy.md) |
| Press emails, podcast pitches, creator briefs | [the publicity prompt](../launch/04_publicity_outreach.md) |
| A draft that is not a video script (blog, email, post) | the `no-ai-slop` skill directly |
| A Taglish script | the owner's `taglish-scriptwriting` skill, run by the owner |
| What the app is for, who it is for | the validation and discovery prompts. This skill needs that answer as an input. |
| Motion inside the app | [interaction-motion](../interaction-motion/SKILL.md) |
| Ad budgets, targeting, ad accounts | out of scope. This skill writes the ad's script only. |

## Ask before you write

Work out what you can from the request and from the project files. Then ask only what is missing, one short question at a time, in plain words, saying why you ask.

1. **Which app, and which build?** The build is the version the video will show.
2. **What is the one thing it does?** One sentence.
3. **Which real screen shows it working?** Read the project to find it when you can. Ask the owner to confirm.
4. **Where will the video go?** This picks the format and the route.
5. **What real proof exists?** Numbers, reviews or quotes the owner can paste, with where each came from and its date. "None" is a fine answer.
6. **Do you want your own voice on it?** Default: no, text only. Ask this once. Do not ask about being on camera; write an on-camera version only if the owner asks.
7. Store preview or paid ad only: **does the video show anything that needs a purchase, a subscription or a sign-in?**

If the owner cannot answer, write "not known" in the script's open questions, say which beat depends on it, and carry on with what does not.

**A bare request** such as "Make a video for my app" has no app and no format. Reply with one question only: which app is it, and what is the one thing it does? Say why you ask, and stop. Do not write a script. Do not run the reference-video search for a reply that only asks a question.

**An app but no format.** Recommend one format and say why in terms of work, not results. The usual recommendation is a short-form video made of screen recording and text, because it needs no camera, no voice and the least footage. If the owner says the app is about to be sent to the store, recommend the store preview. Say plainly that you cannot choose the proof for them: only they know what real numbers or reviews exist.

## Routes

Pick one route per video. A request for two videos is two routes and two script files.

| Format | Starting request looks like | Read |
|---|---|---|
| Short-form (TikTok, Reels, YouTube Shorts) | "Write a 25 second TikTok for my app" | [format routes](references/format-routes.md), "Short-form" |
| Launch trailer | "Script my launch video" | [format routes](references/format-routes.md), "Launch trailer" |
| Store preview (App Store, Google Play) | "Storyboard my App Store preview" | [format routes](references/format-routes.md), "Store preview", and [store video rules](references/store-video-rules.md) |
| Builder's story | "Help me tell the story of why I built this" | [format routes](references/format-routes.md), "Builder's story" |
| Paid ad | "Write the script for a Meta or TikTok ad" | [format routes](references/format-routes.md), "Paid ad" |
| Rewrite | "My video got views but no installs" | the route of that video's format, then [the script check](references/script-check.md). You cannot tell from a script why installs were low. Say so, and list what to measure. |

Every route also reads [beats and pacing](references/beats-and-pacing.md), [the truth table](references/app-truth-table.md), [reference videos](references/reference-videos.md), [the script check](references/script-check.md) and [the script file template](templates/script-file.md). Open [the evidence notes](references/evidence-notes.md) when the owner quotes a number, asks "why this rule?", or asks what a good result is.

## Steps

### 1. Look at real comparable videos (required)

Do this before writing any script. It is not optional. The full steps and the record format are in [reference videos](references/reference-videos.md).

- Run a web search for real videos of apps like this one: the same kind of job, the same platform, the same format. Look on TikTok, Instagram Reels, YouTube and YouTube Shorts, on the live App Store and Google Play pages of comparable apps (their preview videos), and on launch pages such as Product Hunt.
- Pick three to six. Record each one: its link, the app, the length, the platform, what the first three seconds show, and what was taken from it. What is taken is a pattern, never a line.
- **Use a browser when the session has one.** A plain web search cannot play a video, and these sites often sit behind a sign-in. If this session has a browser tool (for example the browser pane in the Claude desktop app, or Claude in Chrome), open the video page there and watch it or step through it, with a screenshot where that helps. The owner may already be signed in there. If a sign-in page appears, ask the owner to sign in on that page, then carry on. Never type a password, create an account or sign out. Record a video as "watched in browser" only when you saw the video itself.
- If a video could not be watched (sign-in wall, region block, no playback, or the tool cannot play video), write plainly: "Not watched. Only text about it was read." Do not describe a shot, a cut or a first frame you did not see.
- If web search or the browser is not available, say so plainly, ask the owner for links or screen recordings, and mark the script "written without reference videos". Never say or imply you watched something you did not open.
- A well-known video shows what that app did. It is not proof that the pattern works.
- If the search finds nothing on these sites, try opening one or two of them directly. If that fails too, record what you tried.

### 2. Build the truth table

Before writing a line, list what the video will claim and tie each claim to a real screen. Follow [the truth table](references/app-truth-table.md). A claim with no real screen or no real source is left out.

### 3. Write the beats

Follow the route's beat shape in [format routes](references/format-routes.md) and the rules in [beats and pacing](references/beats-and-pacing.md).

- Beat one shows the real problem or the real result. No logo, no greeting, no "Meet [App]".
- The on-screen text, the spoken line and the picture say the same thing.
- Each beat connects to the one before by "but" or "therefore". If the only honest link is "and then", cut or reorder.
- One call to action, one step, true today. If the app is not on the store yet, do not write "download" or "search the App Store". Ask the owner where people should go now (a waitlist page, or following the account).
- If the owner has not said what the problem was, ask. Do not invent one.
- Write the on-screen text first. Check it tells the story alone. Then, only if the owner wants a voice, add spoken lines.

### 4. Budget the words

Use the method in [beats and pacing](references/beats-and-pacing.md). Give each spoken beat a word count and an estimated budget. Say that the estimate is a starting point and that a timed read-aloud by the owner replaces it.

### 5. Run the script check

Run [the script check](references/script-check.md). When the `no-ai-slop` skill is installed, also run it on the finished script, however short the script is. If it is installed and you did not run it, that is a step skipped: say so. When it is not installed, say so and use this skill's own check alone. Report "these patterns were found and fixed". Never give a score. Never say the script "passes detection" or "sounds human".

### 6. Save the script file

Use [the script file template](templates/script-file.md), with every field.

- Path: `docs/marketing/scripts/<app>-<format>-<platform>-v<N>.md` inside the app's project. Example: `docs/marketing/scripts/tally-shortform-tiktok-v1.md`.
- Look first. If a file with that name exists, save the next number. Never overwrite or edit an older version.
- If `docs/marketing/scripts/` does not exist, ask the owner before creating it.
- If you cannot write files, give the whole file in the reply under its intended name.

### 7. Say what to measure

End the reply with a short list: what to count and out of what, using the platform's own definition. See "What to measure" in [the evidence notes](references/evidence-notes.md). Give no target.

## Hand-offs

| What | Goes to |
|---|---|
| Filming, screen capture, editing, sizes, safe areas, music, export | the marketing-video skill, which reads the script file |
| Store preview sizes and editing steps | [the store assets prompt](../v2/06_appstore_assets.md). This skill writes the preview's story; that file keeps the specs. |
| Posting plan | [the launch strategy prompt](../launch/01_launch_strategy.md) |
| A creator brief built from the script | [the publicity prompt](../launch/04_publicity_outreach.md) |

## Checks before you finish

- The route was named. Two videos got two files.
- The reference videos were searched for and recorded, each marked watched or "Not watched. Only text about it was read.", or the script is marked "written without reference videos" and the owner was asked for links.
- Every beat has a `truth_ref`, and no `screen_shows` is empty. Every truth table row names a real screen, the build and the date checked.
- No number, review, quote, rating or user count appears that the owner did not paste. With none, "Proof used" says "none" and the proof beat is a real demo.
- The times add up to the length, with no gap or overlap.
- The silent read works: the on-screen text alone gives the problem, what the app does and where to go.
- Beat one is not a logo, a greeting or "Meet [App]". No beat is joined by "and then".
- Spoken lines and on-screen text are English. No on-camera beat unless the owner asked.
- Word budgets are labelled as estimates to be replaced by a timed read-aloud. The pace is not called "natural".
- Store preview: screen capture only, no hands or people, no price, no date, the poster-frame beat marked, the disclosure line present if a shown feature needs a purchase, a subscription or a sign-in. Each store rule shows its source and "checked on" date.
- No hook-rate or "drop-off second" is used as a target. No brain claim, no score, no "passes detection", no promise of views or installs.
- Nothing about sizes, codecs or export.
- The file is at the agreed path, no older version was changed, and the owner was asked before the folder was made.
- A "what to measure" list is included.

## Worked example of a hard call

The owner has a habit app with no users yet and asks for the proof beat to read "Loved by thousands". They say: "It will be true by launch. Or just put 'X users' and I will fill it in."

Neither is written. "Loved by thousands" is not true today, and the video may be posted before it is. A placeholder such as "X users" is the kind of line that reaches a published video by accident, and the owner chose a real demo for this case.

So the proof beat becomes a real demo. `screen_shows`: "Today screen, habit 'Read 10 pages' unticked. One tap. The row ticks and the day count changes from 3 to 4." `on_screen_text`: "One tap. Logged." `truth_ref` points to the truth table row for the one-tap log, with the screen name, the build and the date it was checked. "Proof used" says "none". "Open questions" says: "When you have a real number or review, paste it with where it came from and its date, and save a new version." The demo's own figures (3 and 4) go in `demo_data` as sample data, so nobody reads them as a result.

The reply tells the owner the video will feel plainer than one with a big number, and that this is the honest trade.

## Where the facts came from

The checked claims are in `research/app-story-scripts/PROPOSAL.md`, section 9, and the owner's decisions are at its end. The sources, quotes and limits behind each claim are in `research/app-story-scripts/results/`. Test cases are in [evals/cases.md](evals/cases.md) and results in `research/app-story-scripts/TESTS.md`.
