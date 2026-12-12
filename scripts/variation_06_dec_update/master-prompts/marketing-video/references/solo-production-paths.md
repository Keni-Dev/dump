# Solo production paths

How one person records and edits each track, by what they have.

Most of this file is working practice. It was **not** checked against sources in the research, except where a source and date are shown. Say "this is the usual way; check it works on your machine" when you give a step from here.

## First: the owner's setup, asked once per project

Look for `docs/marketing/video/production-setup.md` in the project. If it exists, read it and do not ask again. If it does not, ask these in one short message, then save the answers there (ask before making the folder):

1. Which computer do you have for this project: a Mac, a Windows or Linux PC, or only a phone?
2. Which phone or phones can run the app?
3. Which recording or editing apps do you already have? ("None" is fine.)
4. Is FFmpeg installed? (Check with `ffmpeg -version` yourself when you can run commands. Do not install it without asking.)

The saved file:

```markdown
# Video production setup

Asked on: 2026-12-11

- Computer: Mac (or: Windows PC / Linux PC / phone only)
- Phones: iPhone 15; no Android phone
- Recording and editing apps already installed: QuickTime Player, iMovie
- FFmpeg: installed, version 9.0.2 (or: not installed)
- Paid tools the owner agreed to: none
- Notes: no money for tools
```

Update it only when the owner says something changed.

## Tool rules

- **Name two or three ways, recommend one.** Say what each needs: which computer, free or paid, and about how long it takes to learn. Never pick a tool silently.
- **Read the tool's own terms page today** before the owner depends on it, and say what it says with the date. This matters most for anything used commercially: editors with built-in music or templates, screen recorders with a paid plan, music libraries, generator tools.
- **When a tool's terms cannot be found or opened** (for example an app that came with the computer), write "terms not read", say where the owner can read them inside the app, and use none of that tool's built-in music, templates or stock pictures.
- **Install or sign up for nothing without asking.** State the cost and whether it needs an account in one line, then wait.
- **Never upload the owner's material without asking.** App recordings, voice, script text and face footage stay on the owner's computer unless the owner says yes for that one service. Cloud editors, generator tools and "free online converters" all count as uploads. An editor that syncs projects to its cloud counts too.
- **Local tools are the default:** the system's own screen recorder, an editor that works offline, FFmpeg and the checker.
- **No money for tools** means free and local only. Do not suggest a free trial of a paid tool.

Tool facts that were read (each on the tool's own site, checked on 2026-12-11):

| Tool | What was read | Not read |
|---|---|---|
| Screen Studio (Mac screen recorder with automatic zooms) | A paid subscription. The site recommends macOS 13.1 or later. | Its terms for commercial use. Read them before relying on it. Do not quote its price: read it on the day. |
| CapCut | Its "Commercial sounds" are licensed only for CapCut, TikTok and TikTok for Business. | Its current terms for the editor itself, and whether projects are uploaded. Read them and ask before using it. |
| Playwright (records a website in a browser by code) | A `recordVideo` option is documented. A newer screencast feature exists only from version 1.59. | Tips from blogs on making the recording smooth. Untested. |
| Remotion | See [Remotion trailers](remotion-trailers.md). Off by default. | |

## Recording the real app

Before recording, set up the app with each beat's `demo_data` from the script: made-up names, no real person, no real email. Record one beat at a time. It is easier to redo.

| The app is | With a Mac | With a Windows or Linux PC | Phone only |
|---|---|---|---|
| iPhone app | The iPhone Simulator's own screen recording, or the iPhone on a cable recorded with QuickTime Player (File, New Movie Recording, pick the iPhone) | Record on the iPhone itself, then move the file to the PC | The iPhone's built-in screen recording (in Control Centre) |
| Android app (React Native / Expo) | The Android emulator's screen recording, or the phone's own recorder | The same | The Android phone's built-in screen recorder |
| Website | The system's screen recorder on a browser window sized like the final video | The same | Screen-record the phone's browser |

Notes:

- An iPhone recording comes in the phone's own size and may be 60 frames a second. That is fine. Recipe A turns it into Apple's size at 30.
- Hide anything personal first: notifications, the real account name, the clock if it matters. Use a demo account.
- For Apple, record only the screen. No camera on hands or the phone.

## Editing

| Path | Needs | Good for |
|---|---|---|
| The computer's free built-in or offline editor (iMovie on a Mac; DaVinci Resolve's free version on any computer) | A computer. Free. iMovie takes about an hour to learn. Resolve takes longer. | Any track. Recommended when the owner has a computer and no money for tools. |
| FFmpeg alone | A computer and comfort with commands | A plain cut with no captions to add, or the final export after any editor |
| A phone editor | A phone | Short upright videos. See the fallback below. |

Whatever the editor, export its best-quality file and then run the matching recipe in [the FFmpeg recipes](ffmpeg-recipes.md) for the final size and frame rate. Many editors cannot export Apple's 886 x 1920 directly.

Captions: the words are the script's `on_screen_text`, word for word. Use the fonts and colors in `brand-tokens.json` when the project has one. Plain sentence case, strong contrast, large enough to read on a phone. Keep them inside the safe area for the track.

## By track

### Apple preview

Record (table above), edit to the beats, export with recipe A, check with the checker, the owner uploads and picks the poster frame. Details in [Apple app preview](apple-app-preview.md).

### Google Play promo video and Play Shorts

Record the Android app, edit, export, check. For the promo video the owner uploads to YouTube and sets it public or unlisted with ads off. Details in [Google Play video](google-play-video.md).

### Launch trailer

No platform rule. The default path is the simple one:

1. Record the real app or site, beat by beat.
2. Edit in a free editor with text cards from `on_screen_text`.
3. Export a 16:9 master (1920 x 1080). If an upright version is wanted, make it a separate edit with recipe C, not a crop of the wide one.

A code-made trailer with Remotion is optional and off by default. Offer it only when the owner asks. See [Remotion trailers](remotion-trailers.md).

### Short-form posts

Record the app, edit upright, burn in the captions inside the cautious box, export with recipe C. Details in [short-form and ads](short-form-and-ads.md).

### Paid ad

Start from the same recordings. Re-cut inside the ad platform's own safe-area template. One export per hook version. Details in [short-form and ads](short-form-and-ads.md).

## Phone-only fallback, for every track

When the owner has only a phone, say what works and what is not confirmed.

| Track | Phone-only path | What to say plainly |
|---|---|---|
| Apple preview | Record with the iPhone's screen recording. Edit in a phone editor. | Apple wants 886 x 1920 at 30 frames a second or fewer. Whether a phone editor can export that exact size is **not confirmed**. If yours cannot, the last step (recipe A) needs any computer with FFmpeg for a few minutes. Uploading to App Store Connect from a phone browser was not tested. |
| Play promo video | Record with the phone's screen recorder. Edit on the phone. Upload with the YouTube app (ask first). | The YouTube settings (unlisted or public, ads off, embedding on) must still be set. |
| Play Shorts | Record and edit upright on the Android phone at 1080 x 1920. | Give the file a plain ASCII name. The upload is in Play Console, in a browser. |
| Launch trailer | Record and edit on the phone. Hold it sideways for a 16:9 trailer of a website. | No Remotion on a phone. |
| Short-form posts | Record and edit on the phone. This is the track a phone suits best. | Check the editor's music and template terms before using either. |
| Paid ad | Edit on the phone. Check the safe area by eye against the platform's template picture. | The checker cannot run on a phone. Mark every file check "not tested" and list them for the owner. |

On a phone the checker and the recipes cannot run. Do the checks by hand from [the pre-publish checklist](prepublish-checklist.md), read the file's size and length from the phone's file details, and mark everything else "not tested".
