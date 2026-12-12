# Audio and music

**All rows were checked on 2026-12-11. Recheck after 2027-06-11.** Licence pages change often. Read the licence page again on the day music is chosen, whatever the date here says.

This is not legal advice. This skill reads the licence text on the day and says what it found.

## Sound comes second

Every video works with the sound off. Store previews and listings play muted by default. So:

1. Finish the edit with captions only. Watch it muted. It must tell the whole story.
2. Add sound only after that: silence, small taps and clicks from the script's `sound_note`, music, or the owner's voice when `narrator` is `voiceover`.

## Loudness: common practice, not a platform rule

No official page was found that gives a loudness number for YouTube, TikTok or Instagram. Say that when you give a number.

| Starting point | Label |
|---|---|
| Overall loudness about -14 LUFS (LUFS is a measure of how loud the whole video sounds) | Common practice. No platform number. |
| Loudest peak near -1 dBTP (a little below the point where sound distorts) | Common practice. No platform number. |
| Music clearly quieter than the voice; small sound effects quieter than the voice | Practitioner advice only. Start there and adjust by ear on phone speakers. |

A web accessibility guideline (WCAG 1.4.7, its strictest level) asks for background sound at least 20 dB below speech in recorded speech. It is a guideline for speech recordings. It is not a rule for music in a promo video. Do not quote it as one.

Recipe C in [the FFmpeg recipes](ffmpeg-recipes.md) brings a file to the starting point in one pass. Recipe D measures the result. The checker's `--loudness` option prints the same measurement as advice.

## Ask first: where will this video run?

Ask before any music is chosen. The answer decides the licence.

- a normal post (which platforms?)
- a store page (App Store, Google Play through YouTube)
- a paid ad (which platform?)
- the owner's own website

A video promoting an app is commercial use, even as a normal post. Treat it that way when reading a licence. (This is this skill's cautious reading.)

## Free options (the default)

| Option | Where it can be used | What to check |
|---|---|---|
| No music | Everywhere | Nothing. This is the safest choice and fits captions-first. |
| Music the owner made | Everywhere | The owner made every part, or has a licence for any samples or loops in it. If it was made with a generator, read that tool's terms today for commercial use. |
| TikTok's Commercial Music Library | TikTok only | TikTok says a business cannot use the general music library for commercial use; the Commercial Music Library is the one that covers it, video ads included. ([TikTok](https://ads.tiktok.com/help/article/commercial-music-library), checked on 2026-12-11) |
| CapCut "Commercial sounds" | CapCut, TikTok and TikTok for Business only | CapCut's licence says content with these sounds is licensed only for those three places. A video with them cannot go to Reels, YouTube, a store page or a website. ([CapCut Materials License Agreement](https://www.capcut.com/material-license-agreement), dated July 2023, checked on 2026-12-11) |

A platform's free library covers that platform only. A track picked inside TikTok does not travel to Instagram or the App Store.

## By place

| Place | What applies | Source | Checked on |
|---|---|---|---|
| App Store preview | The owner is responsible for the rights to "all materials" in a preview (guideline 2.3.9). Music is included. Use no music, the owner's own, or a licence that names this kind of use. | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) | 2026-12-11 |
| Google Play promo video | The video sits on YouTube. Google says copyrighted content can still block the video on Play even with monetisation off. | [Play Console Help](https://support.google.com/googleplay/android-developer/answer/9866151) | 2026-12-11 |
| TikTok, post or ad | Commercial Music Library, no music, or music the owner has licensed | [TikTok](https://ads.tiktok.com/help/article/commercial-music-library) | 2026-12-11 |
| Instagram Reels, YouTube Shorts, Play Shorts, own website | No platform music rule was checked. **Not confirmed, check before relying on it.** Use no music or the owner's own until the licence for that place has been read. | none | n/a |

## Paid ads

Say this plainly, before any music is chosen for an ad:

> Free platform libraries and cheap music plans may not cover paid ads. The licence has to name paid advertising on this platform. I will read the licence page today before we use a track. I will not buy or sign up for anything without asking you.

What was read:

| Library | Plan that does **not** cover ads | Plan that does | Source | Checked on |
|---|---|---|---|---|
| Epidemic Sound | Creator: the page says you "can't use our music in digital advertising, marketing, or promotion for a brand or company" | Pro allows online campaign ads. Business covers online campaigns and social ads, for companies under a size limit. | [Epidemic Sound plans](https://www.epidemicsound.com/our-plans/) | 2026-12-11 |
| Artlist | Social: you cannot publish projects in paid media | Pro includes paid and promoted videos | [Artlist licence](https://help-center.artlist.io/privacy-terms/artlist-license/) | 2026-12-11 |
| TikTok Commercial Music Library | (free) | Covers TikTok video ads, on TikTok only | [TikTok](https://ads.tiktok.com/help/article/commercial-music-library) | 2026-12-11 |

**Not confirmed:**

- **Prices.** Neither library's price page could be read. Do not quote a price. Tell the owner to read the price on the library's own page.
- Whether Artlist's paid plan is billed yearly only.
- What happens to a new cut of an old video made after a plan ends. Epidemic's page says content published during an active plan stays cleared. Nothing was found about a re-cut. Ask the library before re-cutting after cancelling.
- One search result suggested Epidemic's cheapest plan covers "sponsored and boosted content". That does not match the plans page. Read the page in a browser on the day.

The steps for a paid ad:

1. Offer the free choices first: no music, the owner's own, or (TikTok only) the Commercial Music Library.
2. If the owner wants a paid library, name the two above with the plan level that covers ads, and no price.
3. Open the library's licence page today. Quote the line that covers paid ads on this platform, with the date. If the page will not open, write "licence not checked" and do not use the track.
4. Ask before any sign-up or purchase. State that it costs money and needs an account, then wait.
5. Write the track, the library, the plan, the licence link and the date into `video-report.md`.

## Voice

When `narrator` is `voiceover`, the owner records their own voice: a quiet room, the phone's voice recorder or any microphone, one take per beat. The words are the script's `voice_line`, word for word.

A generated voice, or a copy of the owner's own voice made by a tool, is generated media. See [labels and disclosure](labels-and-disclosure.md). Never upload the owner's voice to a voice tool without asking.
