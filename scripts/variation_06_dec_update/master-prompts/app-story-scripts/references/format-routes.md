# Format routes

One section per format. Read only the section for the video being written.

Three things hold in every route:

- **Narrator.** The default is text only (`captions_only`). The owner's voice over the screen (`voiceover`) is added only if the owner wants it. A person on camera (`on_camera`) is written only if the owner asks for it.
- **Sound off.** The on-screen text alone must tell the story.
- **Lengths below are starting points**, except where a store rule is named. They are habits of the format, not rules. The video skill owns each platform's real limits.

The five slot names used in every beat table are: **hook** (the first thing seen), **context** (what was wrong before), **mechanism** (the app doing the thing), **proof** (why to believe it), **action** (what to do next).

## Short-form

For TikTok, Instagram Reels and YouTube Shorts. Starting length: 15 to 30 seconds.

| Part | What to write |
|---|---|
| Narrator | Text only. Voiceover if the owner wants it. On camera only if the owner asks. |
| Hook | Beat one shows the real problem or the real result, on a real screen or in plain text. The text, the voice and the picture say the same thing. |
| Beat shape | hook → "but" (what failed before) → "therefore" (one action in the real app) → one proof → one call to action |
| Proof | A real number or review the owner pasted, or a real demo |
| Call to action | One step, true today. On the store: "Search Tally on the App Store." Not on the store yet: ask the owner where to send people (a waitlist page, or following the account). Never "download now" for an app that cannot be downloaded. |

Checks for this route:

- The real app is on screen early. Do not hold it back for a reveal at the end.
- The win shown is what a first-time user gets in the first session. Not a long-term result such as "30 days later".
- One call to action, not two.
- If the owner asked for on camera: every spoken line about themselves is something the owner said, and the on-screen text still carries the story alone.

Hands over: one script file with `target_tracks: short_form_organic`.

## Launch trailer

For a website, a launch page or a post on launch day. Starting length: 30 to 45 seconds.

| Part | What to write |
|---|---|
| Narrator | Text only, or voiceover over the screen |
| Hook | Name the old way in a few words. No logo intro. |
| Beat shape | problem → reveal of the app in use → one real task done from start to end on one real item → one honest difference from the old way → call to action with the destination on screen |
| Proof | A real number or review the owner pasted, or the finished task itself |
| Call to action | The place to go, written on screen: the store name or the web address the owner gives |

Checks for this route:

- No mockups. Every screen is the real app.
- The sample data looks like real use (a believable habit list, not "Test 1, Test 2"). Write it in `demo_data`. No real person's name or details.
- The "honest difference" is something the truth table can show. Not "faster", unless a screen shows it.
- The destination text is on screen in the last beat.

Hands over: one script file with `target_tracks: launch_trailer`.

## Store preview

For the App Store product page and the Google Play listing. Read [store video rules](store-video-rules.md) first. Those rules are binding and dated.

Apple's length rule is 15 to 30 seconds (row SV2). Most store previews play without sound, so this route is text only by default. A voiceover is allowed by Apple (row SV1) and stays optional.

| Part | What to write |
|---|---|
| Narrator | Text only. Voiceover optional. Never on camera: Apple does not allow filming people using a device (row SV1). |
| Hook | The app in use. Not a splash screen, not a login screen. |
| Beat shape | hook → the core action → one or two supporting wins → an end frame that still makes sense if the video loops |
| Proof | A real demo. Do not put ratings, review quotes or awards in a preview unless the owner supplies them and confirms the store allows them. |
| Call to action | None needed. The viewer is already on the store page. |

Checks for this route:

- Every `screen_shows` is a screen capture of the app itself. No hands, no people, no device frames filmed in a room. Write a tap as "a touch on the row" (the recording's own touch marker), never as a filmed finger.
- No price anywhere (row SV3). No date and no "new this month" wording (row SV3).
- If any shown feature needs an in-app purchase, a subscription or a sign-in, one beat carries a short disclosure line as on-screen text, for example "Some features need a subscription." Set `has_in_app_purchases` in the header (row SV3).
- Mark the poster-frame beat in the header (`poster_frame_beat`). The poster frame is the still picture shown before the video plays. Apple's default is the frame at 5 seconds and the owner can choose another (row SV2). Pick a beat whose screen explains the app without motion. Write the beat number and its time in seconds. If that time is not 5 seconds, tell the owner they must choose the frame by hand in App Store Connect.
- For Google Play, say that only the first 30 seconds play in the listing, muted (row SV4), so the story must be complete by then.
- One script can serve both stores only if it breaks neither store's rules. If the app looks different on Android, write a second file.

Hands over: one script file per store with `target_tracks: apple_preview` or `play_promo`. Sizes, frame rates and file rules are the video skill's and [the store assets prompt](../../v2/06_appstore_assets.md)'s job.

## Builder's story

The owner's own account of why the app exists. Starting length: 60 to 120 seconds.

The owner chose no on-camera work unless they ask. So the default form is **text and screen, with the owner's voice optional**: the story is told in on-screen text over real screens and, if the owner has them, real photos or screenshots from before the app existed. If the owner asks to be on camera, write the same beats with `narrator: on_camera`.

| Part | What to write |
|---|---|
| Narrator | Text only, or the owner's voice over the screen. On camera only if the owner asks. |
| Hook | The moment it went wrong, or the moment the owner saw the fix. Start close to that moment, not at the beginning of the story. |
| Beat shape | the moment → the workaround that failed → what the owner noticed → a walk through the real app → one honest limit of the app today → real proof if the owner has it → one ask |
| Proof | Only what the owner pasted. Otherwise the walk-through is the proof. |
| Call to action | One ask |

Checks for this route:

- **Every personal claim is something the owner said.** Do not invent a backstory, a job, a number of hours lost or a feeling. Ask for the story first. If the owner has not told it, the first reply is the question "What happened that made you build this?", not a script.
- Any personal line you drafted from the owner's rough words goes in "Open questions" for the owner to confirm.
- The honest limit is real and current, for example "iPhone only for now".
- One study of adverts found that a brand owner telling the story helped with some viewers (see [evidence notes](evidence-notes.md), row SP5). That is one advert study, not a test of app videos. Do not tell the owner this format performs better.

Hands over: one script file with `target_tracks: short_form_organic` or `launch_trailer`, as the owner will use it.

## Paid ad

A script for an advert on Meta, TikTok or YouTube. The owner decided paid ads are in scope. Starting length: 15 to 30 seconds.

A paid ad uses the short-form beat shape. What changes:

| Part | What to write |
|---|---|
| Narrator | Text only, or voiceover. On camera only if the owner asks. |
| Hook | As short-form. Write two or three different first beats for the same script, each tied to the truth table, so the owner can test them against each other. Mark them hook A, hook B, hook C in the beat table. |
| Beat shape | hook → "but" → "therefore" (the real app) → one proof → one call to action |
| Proof | Only real, pasted proof with source and date, or a real demo. An advert is the worst place for a claim that cannot be shown. |
| Call to action | One step that matches the ad's button, for example "Install" |

Checks for this route:

- Each hook version changes one thing (the problem named, or the result shown). The rest of the script stays the same, so a difference in results can be read.
- Every claim is in the truth table. No before-and-after that was not really recorded. No health, money or other result the app cannot show in the first session.
- **Each platform's advert policy was not checked in the research behind this skill.** Write: "Not confirmed, check before relying on it: read the platform's current ad policy before you pay to run this." Do not state from memory what Meta or TikTok allow.
- No hook-rate figure is used as a pass mark. See "What to measure" in [evidence notes](evidence-notes.md).
- Budgets, targeting and ad accounts are out of scope. Safe areas, sizes, music licences and ad file rules belong to the video skill.

Hands over: one script file with `target_tracks: paid_ad`. The video skill re-cuts it to each platform's template.
