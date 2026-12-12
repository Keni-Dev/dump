# Google Play video

Google Play has two different video places. They have different rules.

**All rows were checked on 2026-12-11. Recheck after 2027-06-11**, and always before the owner adds a video to a listing. Google's pages show no update date. Copy the source and the date beside every rule you use.

Sources:

- **Promo page:** [Play Console Help: preview assets](https://support.google.com/googleplay/android-developer/answer/9866151)
- **Shorts page:** [Developer Guide: Getting Started with Google Play Shorts](https://support.google.com/googleplay/android-developer/answer/18611720)

## Promo video (track `play_promo`)

The video on the app's store listing. It is a YouTube link, not an uploaded file.

| What | Google's page says |
|---|---|
| Where it lives | One YouTube video link in the listing's preview video field |
| The link | A single video link. Not a playlist, not a channel, and no extra parts such as a time code. |
| Visibility | Public or unlisted. Not private. |
| Ads | Ads must be off. Turn off monetisation for that video, or use another video. Copyrighted content can still block the video even with monetisation off. |
| Age | Not age-restricted |
| Embedding | The video must be allowed to be embedded |
| Shape | Upright or sideways are both allowed. Pick what fits the app. No black bars on an upright video. |
| Length | No minimum and no maximum is given. Only the first 30 seconds play inside the listing, with the sound off, and whether it plays depends on the device. |
| Advice from Google | Show the real app early, ideally within about 10 seconds. Use footage that mostly shows the real app (Google says at least 80%). |

What this means for the edit: the whole story must work in the first 30 seconds with the sound off. The script's `silent_first: yes` already asks for that. Check the edit still does it.

**Not stated on Google's page:**

- A recommended shape of 16:9. Not there.
- A length of "30 seconds to 2 minutes". Not there.
- Whether a YouTube Shorts link is accepted. **Not confirmed, check before relying on it.** Use a normal YouTube video link.
- What happens when a viewer taps the video. Not stated.
- A way to test a promo video in store listing experiments. Google's help lists the icon, feature graphic, screenshots and descriptions as testable. It does not list the video.

Steps:

1. Check the script fits: the story is complete by second 30.
2. Record the real Android app (or the web app). See [solo production paths](solo-production-paths.md).
3. Edit and export. There is no file rule, so recipe C in [the FFmpeg recipes](ffmpeg-recipes.md) gives a clean upright file. For a sideways video, export 1920 x 1080 from the editor.
4. Run the checker with `--track play_promo`. It has no file rule to fail. It lists the YouTube settings for the owner to check by hand.
5. The owner uploads to YouTube and pastes the link in Play Console. **Ask before any upload.** Uploading to YouTube sends the owner's material to an outside service. The music must be cleared for YouTube. See [audio and music](audio-and-music.md).

## Play Shorts (track `play_shorts`)

Short upright videos shown in Google Play's own feed. Added in Play Console under Store presence, then Play Shorts.

| What | Google's page says |
|---|---|
| Shape | 9:16 upright only. Sideways is not allowed. |
| Size | 720 x 1280 minimum. 1080 x 1920 recommended. |
| Length | 10 to 60 seconds |
| File | MP4, MPG or MOV. 1 GB maximum for each file. |
| File name | Plain ASCII characters only (no accents, no emoji) |
| Language | The en-US locale is required. English is the only language supported at launch. |
| Flashing | More than 3 flashes a second disqualifies the video |
| Safe area | Keep text and logos out of the top 15%, the bottom 20% and 10% on each side. On 1080 x 1920 that is 288, 384 and 108 pixels. |
| Not allowed | Third-party watermarks, creator-platform logos or handles, sponsorship overlays such as #Ad, store ranking claims, award badges, competitor devices, Apple branding or iOS features |
| Generated pictures | No blanket ban. Low-quality generated content is disqualified: visible glitches, odd motion, or narration that does not match the picture. |

**Not stated on Google's page:** a frame rate, a codec, a loudness. Google's page links to a safe-area diagram that was not read. Look at it before the final edit.

Steps:

1. Check the script: `length_seconds` between 10 and 60, and the screens are the Android app. An iPhone recording does not belong in a Play Short.
2. Record the real Android app.
3. Edit with the captions inside the safe area above.
4. Export with recipe C (or recipe E) in [the FFmpeg recipes](ffmpeg-recipes.md). Give the file a plain ASCII name.
5. Run the checker with `--track play_shorts`.
6. The owner uploads in Play Console. Ask before any upload.
