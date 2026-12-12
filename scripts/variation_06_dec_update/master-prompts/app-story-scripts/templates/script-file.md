# Script file template

This is the one agreed handoff file. The owner reads it. The video skill reads it. Fill every field. Do not rename a field or leave one out; write "none" or "not known" instead.

**Where it is saved:** `docs/marketing/scripts/<app>-<format>-<platform>-v<N>.md` inside the app's project.

- `<app>`: the app's name in lower case, no spaces. `tally`
- `<format>`: `shortform`, `trailer`, `preview`, `story` or `paidad`
- `<platform>`: `tiktok`, `reels`, `shorts`, `appstore`, `googleplay`, `web`, `meta`, `youtube`
- `<N>`: 1 for the first version. If a file with that name exists, use the next number. **Never overwrite or edit an older version.**
- If `docs/marketing/scripts/` does not exist, ask the owner before creating it.

Example: `docs/marketing/scripts/tally-shortform-tiktok-v1.md`

Copy everything below the line into the new file and fill it in. The values shown are examples of the form, not content to keep.

---

```yaml
title: Tally: one tap to log a habit
app: Tally
app_build: "1.0 (12)"            # the version the video shows, or "build not given"
app_platform: iphone             # iphone, android, web or mac
format: shortform                # shortform, trailer, preview, story or paidad
platform: tiktok                 # where this cut will be posted
target_tracks: [short_form_organic]   # one or more of: apple_preview, play_promo, play_shorts, launch_trailer, short_form_organic, paid_ad
length_seconds: 25
narrator: captions_only          # captions_only, voiceover or on_camera
voice_language: none             # English, or "none" when there is no voice
on_screen_language: English
silent_first: yes                # yes or no. yes = the on-screen text alone tells the story. This skill always writes yes.
poster_frame_beat: none          # store preview only: the beat number whose screen is the still picture. Otherwise "none".
has_in_app_purchases: no         # yes, no or "not known". yes = a shown feature needs a purchase, a subscription or a sign-in.
generated_media_planned: no      # optional. yes or no, and which beats. Pictures or sound made by a generator, not recorded from the app.
reference_videos:                # links to videos, each marked watched or not watched. If none could be watched, write only "written without reference videos". A page with no video on it is not listed here.
  - "https://example.com/video-1 (watched in browser)"
  - "https://example.com/video-2 (Not watched. Only text about it was read.)"
date: 2026-12-11
```

## Beats

One row per beat. Beats follow each other with no gap and no overlap. The last `end` equals `length_seconds`.

| beat | slot | start | end | on_screen_text | voice_line | screen_shows | demo_data | truth_ref | connector | words | sound_note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hook | 0 | 4 | Five taps to log one habit? | none | Text over the Today screen, 3 habits, none ticked | Habits: Read 10 pages, Walk, Water | T2 | start | 0 | none |
| 2 | mechanism | 4 | 9 | One tap. Logged. | none | Today screen. Finger taps "Read 10 pages". The row ticks. | same | T1 | therefore | 0 | tap sound |

What each column holds:

| Field | Meaning |
|---|---|
| `beat` | Number, in order |
| `slot` | hook, context, mechanism, proof or action |
| `start` / `end` | Seconds |
| `on_screen_text` | The exact words shown, short. "none" if there are none. |
| `voice_line` | The exact spoken words, or "none" |
| `screen_shows` | What is on screen: the real screen by name and its state, and any cut, zoom or touch. Never empty. |
| `demo_data` | The sample data the screen needs. Believable, fictional, no real person. |
| `truth_ref` | The truth table row or rows that make this beat true (T1, T2...) |
| `connector` | start, but or therefore. Never "and then". |
| `words` | Spoken word count and the estimated budget, for example "9 words; estimate 8 to 10 for 4 s". 0 when there is no voice. |
| `sound_note` | Optional. A note about sound or silence. "none" if there is none. |

For a paid ad with more than one hook, give each version its own row for beat 1, labelled 1A, 1B, 1C, with the same `start` and `end`.

## Truth table

| Ref | Claim | Screen and state that shows it | How known | Build | Checked on | Status |
|---|---|---|---|---|---|---|
| T1 | Logging a habit takes one tap | Today screen; tap a habit row; the row ticks | seen in code (`TodayView.swift`) | 1.0 (12) | 2026-12-11 | used in beat 2 |
| T2 | Other habit apps took the owner five taps | none (the owner's own account) | owner says | n/a | 2026-12-11 | used in beat 1; confirm in Open questions |
| T3 | "Thousands of users" | none | none | n/a | 2026-12-11 | no real source: left out |

"How known" is one of: seen running, seen in code, owner says, none.

## Proof used

Real numbers, reviews or quotes the owner pasted, word for word, each with where it came from and its date. If there are none, write:

> none. The proof beat is a real demo of the app.

## Reference videos

| Link | App | Platform | Length | What the first three seconds show | What was taken (a pattern, never a line) | Watched? |
|---|---|---|---|---|---|---|
| | | | | | | "watched in browser", or "Not watched. Only text about it was read." |

If none could be found or opened: "Written without reference videos", what was tried, and what the owner was asked for.

## Script check

- Parts run: the short spoken-script check; and the `no-ai-slop` skill, or "not installed here".
- Patterns found and fixed: each with the line before and after, or "none found".
- Silent read: the on-screen text alone gives the problem, what the app does and where to go. Yes or no for each.

## Open questions

Everything the owner still has to confirm or do. For example:

- Read the spoken lines aloud with a timer. The word budgets are estimates until you do.
- Confirm any line written in your own voice.
- Confirm each truth table row marked "owner says" on the build you will film.
- Paste real proof, with its source and date, when you have it.

## What to measure

What to count and out of what, using the platform's own definition. No target.

## Checks before handing over

- [ ] Every beat has a `truth_ref`.
- [ ] No `screen_shows` is empty.
- [ ] The times add up to `length_seconds`, with no gap or overlap.
- [ ] The silent read works.
- [ ] No number, review or quote appears that is not in "Proof used".
- [ ] Store preview: screen capture only, no price, no date, `poster_frame_beat` set, disclosure line present if `has_in_app_purchases` is yes.
- [ ] This is a new version number. No older file was changed.
