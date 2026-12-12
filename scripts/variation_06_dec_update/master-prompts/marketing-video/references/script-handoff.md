# The script hand-off

This skill's input is the script file written by the [app-story-scripts](../../app-story-scripts/SKILL.md) skill. Its shape is defined in [that skill's script file template](../../app-story-scripts/templates/script-file.md). That template is the one agreed definition. If this file and the template ever differ, the template wins.

**Where the file is:** `docs/marketing/scripts/<app>-<format>-<platform>-v<N>.md` inside the app's project. Use the highest version number unless the owner names another. Never edit a script file. A change is a new version, written by `app-story-scripts`.

## When to stop

Stop the work for that track, say what is wrong in one line, and send the owner to `app-story-scripts`, when:

- there is no script file;
- the file is not in the template's shape (for example a loose list of ideas, or a script with no beats table);
- any beat's `screen_shows` is empty, "none", "to be decided", or describes a screen the app does not have;
- any beat has no `truth_ref`, or its `truth_ref` points to a truth table row marked "left out" or "no real source";
- the beats have a gap or an overlap, or the last `end` is not `length_seconds`;
- `length_seconds` does not fit the chosen track (see the table below);
- the requested track is not in `target_tracks`, and the owner wants more than a size change (see "One script, two places");
- the track is `apple_preview` and `narrator` is `on_camera`, or `poster_frame_beat` is "none", or `has_in_app_purchases` is "yes" and no beat carries a disclosure line, or any beat shows a price;
- the on-screen text or voice line holds a number, review or quote that is not in "Proof used".

The message to the owner, for example: "Beat 4 has no `screen_shows`, so I cannot tell which screen to record. Please run the app-story-scripts skill to fix that beat and save a new version. I have not changed the script."

Never fill the gap. Never invent a screen, a line or a number. Never stretch, cut or reorder the story. Parts of the work that do not depend on the broken beat can go on: the reference videos, the specs, the owner's setup.

Some things are a flag, not a stop. Say them in one line each, ask the owner to confirm on the real app before recording, and carry on:

- a truth table row whose "How known" is "owner says";
- two beats that seem to disagree about what the screen shows (for example a count that does not add up);
- a build newer than `app_build`.

If the owner confirms the words are wrong, that is a new script version from `app-story-scripts`. Do not reword the beat here, and do not add a caption the script does not have.

`has_in_app_purchases: not known` is also a question for the owner, not a stop: ask it once, and if the answer is yes and there is no disclosure line, then stop.

## The header fields this skill reads

| Field | What this skill does with it |
|---|---|
| `app`, `app_build` | Names the output folder. The recording must be of this build. If the owner's build is newer, ask whether the screens changed. |
| `app_platform` | Picks the recording path (iphone, android, web, mac) |
| `format`, `platform` | A cross-check on the track |
| `target_tracks` | The tracks to produce: `apple_preview`, `play_promo`, `play_shorts`, `launch_trailer`, `short_form_organic`, `paid_ad` |
| `length_seconds` | Checked against the track's limits |
| `narrator` | `captions_only` (default), `voiceover` or `on_camera`. Do not ask the owner again. |
| `voice_language`, `on_screen_language` | Play Shorts needs English (en-US) |
| `silent_first` | Should be `yes`. Watch the edit muted to confirm. |
| `poster_frame_beat` | Apple only: the beat the owner picks as the poster frame in App Store Connect |
| `has_in_app_purchases` | Apple: when `yes`, the disclosure line must stay readable in the edit |
| `generated_media_planned` | When `yes`: read [labels and disclosure](labels-and-disclosure.md) |
| `reference_videos` | The story's references. This skill still runs its own watch step. |

## The beat fields this skill reads

| Field | What this skill does with it |
|---|---|
| `beat`, `slot` | The order of the shot list |
| `start`, `end` | The length of each shot, in seconds |
| `on_screen_text` | The caption, word for word |
| `voice_line` | The spoken words, word for word, when `narrator` is not `captions_only` |
| `screen_shows` | What to record: the real screen, its state, and any cut, zoom or touch |
| `demo_data` | The sample data to set up before recording |
| `truth_ref` | Points to the "Truth table" row that makes the beat true. Check the row names a real screen. |
| `connector`, `words` | Not used here |
| `sound_note` | The sound for the beat, if any |

A paid-ad script can have rows 1A, 1B and 1C for beat 1. Each is one export with the same later beats.

## Does the length fit the track?

| Track | `length_seconds` must be | Source | Checked on |
|---|---|---|---|
| `apple_preview` | 15 to 30 | [Apple, App preview specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/) | 2026-12-11 |
| `play_shorts` | 10 to 60 | [Google, Play Shorts guide](https://support.google.com/googleplay/android-developer/answer/18611720) | 2026-12-11 |
| `play_promo` | Any. The story must be complete by second 30. | [Google, preview assets](https://support.google.com/googleplay/android-developer/answer/9866151) | 2026-12-11 |
| `short_form_organic` | Up to 180 for a YouTube Short. TikTok and Instagram limits: not confirmed. | [YouTube Help](https://support.google.com/youtube/answer/15424877) | 2026-12-11 |
| `paid_ad` | Meta Reels ads: up to 15 minutes. TikTok in-feed ads: up to 10 minutes. | see [short-form and ads](short-form-and-ads.md) | 2026-12-11 |
| `launch_trailer` | Any | none | n/a |

## One script, two places

The script skill writes one file per video. Sometimes one file lists two tracks in `target_tracks`, for example `[apple_preview, short_form_organic]`.

- If both tracks are in `target_tracks` and the length fits both, make two exports from the one script: same beats, same words, different size and caption placement.
- If the owner asks for a track that is **not** in `target_tracks`, say so. If the script would fit that track as it is (same beats, same length, nothing the track forbids), ask the owner: "This script was written for X. Shall I also cut it for Y with the same words?" If it would need any change to words, beats or length, stop and send the owner to `app-story-scripts` for a version for that track.
- A script that suits a normal post may break a store rule (a price, a hand, a call to action with terms). Check each track's rules against the same script separately.
- Never make a 25 second script longer for an ad, or a 45 second script shorter for a preview.
