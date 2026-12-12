# Short-form posts and paid ads

Two tracks share this file because they share a shape (9:16 upright). Their rules differ. A normal post and an ad are separate exports.

**All rows were checked on 2026-12-11. Recheck after 2027-06-11**, and before any ad is submitted. Ad rules change often. Copy the source and the date beside every rule you use.

## Normal posts (track `short_form_organic`)

TikTok, Instagram Reels, YouTube Shorts.

### What is confirmed

| What | Fact | Source | Checked on |
|---|---|---|---|
| YouTube Shorts length | A Short can be up to 3 minutes, square or upright | [YouTube Help](https://support.google.com/youtube/answer/15424877) | 2026-12-11 |
| YouTube: generated content | Realistic generated or altered content must be disclosed when uploading. See [labels and disclosure](labels-and-disclosure.md). | [YouTube Help](https://support.google.com/youtube/answer/14328491) | 2026-12-11 |
| TikTok music for a business | A business cannot use TikTok's general music library for commercial use. The Commercial Music Library is the one for commercial use. | [TikTok, Commercial Music Library](https://ads.tiktok.com/help/article/commercial-music-library) | 2026-12-11 |

### What is not confirmed

Say "not confirmed, check before relying on it" for each of these:

- TikTok's and Instagram's length limits for normal posts. Other sites give different numbers. The platforms' own pages were not read.
- Any safe-area numbers for normal posts on TikTok, Instagram or YouTube. No official numbers for normal posts were found.
- A frame rate or a loudness number for any of the three.
- Instagram's rule for unlabelled generated content. See [labels and disclosure](labels-and-disclosure.md).

### Size and safe area

Export 1080 x 1920. This is common practice for all three.

Put captions and logos inside **this skill's own cautious box**: out of the top 15%, the bottom 35% and 10% on each side (on 1080 x 1920: x 108 to 972, y 288 to 1248). It is built from Meta's Reels ads page and Google's Play Shorts page. Say every time: "This is the skill's own cautious box, not a platform rule. Check against the platform's own template or by posting a private test."

A post that only goes to Reels can use Meta's own ad numbers (top 14%, bottom 35%, sides 6%) as a starting point. Meta states those for Reels **ads**. Say so.

### Length

The script sets the length. "15 to 45 seconds" is advice from guides. It is not a platform limit. Do not shorten or stretch the script to hit it.

### Steps

1. Check the script fits the track (see [the script hand-off](script-handoff.md)).
2. Record the real app. A phone-shot opening is used only when the script's `narrator` is `on_camera`, which the owner must have asked for.
3. Edit in an upright 9:16 project (1080 x 1920). An iPhone screen recording is taller than 9:16, so fit the whole recording inside the frame in the editor; do not let the export crop it. Burn the captions into the picture, word for word from `on_screen_text`, inside the box.
4. Sound and music: see [audio and music](audio-and-music.md). Ask where it will be posted first. A promo for an app is commercial use, so on TikTok use the Commercial Music Library, no music, or the owner's own.
5. Export with recipe C or E in [the FFmpeg recipes](ffmpeg-recipes.md).
6. Run the checker with `--track short_form_organic`. It gives advice only. It cannot see the safe area.
7. The owner posts. Ask before any upload.

## Paid ads (track `paid_ad`)

Paid ads are in scope. This skill makes the video file for an ad. It does not set budgets, pick audiences or open ad accounts.

Ask which platform before anything else. Meta and TikTok have checked facts below. **YouTube ads were not checked from a readable page**: Google's ad safe-area numbers sit inside a picture that was not read. Say so and tell the owner to read Google Ads Help before making a YouTube ad file.

### Meta: Reels ads

| What | Meta's page says | Source | Checked on |
|---|---|---|---|
| Shape and size | 9:16. The listed size is 1440 x 2560. 1080 x 1920 is accepted. | [Meta Ads Guide, Instagram Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) | 2026-12-11 |
| Length | Up to 15 minutes | same | 2026-12-11 |
| Safe area | Keep at least the top 14%, the bottom 35% and 6% on each side free of text and logos | same | 2026-12-11 |

On 1080 x 1920 the safe-area numbers are about 269, 672 and 65 pixels. Meta states percentages. The pixel numbers are arithmetic.

**Not confirmed for Meta:**

- A bigger bottom margin (about 768 pixels, or 40%) when the ad carries a disclaimer. Only other sites say it. Meta's own help article would not open.
- The 4:5 size for feed ads. Not checked.
- Meta's rule for generated content in ads. Not checked.
- Frame rate and file size limits. Not checked.

### TikTok: in-feed ads

| What | TikTok's page says | Source | Checked on |
|---|---|---|---|
| Shape and size | 9:16 recommended. 540 x 960 minimum. | [TikTok Ads Help, in-feed ads](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads?lang=en) | 2026-12-11 |
| Length | Normal in-feed ads: up to 10 minutes. Spark Ads (an ad made from an existing post): no length limit. | same | 2026-12-11 |
| Safe area | TikTok's page gives safe-area template files to download. Its text gives no numbers. | same | 2026-12-11 |
| Music | A business cannot use the general music library for commercial use. The Commercial Music Library covers commercial use, video ads included. | [TikTok, Commercial Music Library](https://ads.tiktok.com/help/article/commercial-music-library) | 2026-12-11 |
| Generated or heavily edited content | The ad needs TikTok's generated-content label, or the advertiser's own clear disclaimer, caption, watermark or sticker. Without it the ad can be "rejected or restricted". Small edits (lighting, color, background, noise removal) do not count. | [TikTok Ads policy](https://ads.tiktok.com/help/article/tiktok-ads-policy-misleading-and-false-content) | 2026-12-11 |
| Likeness | A public figure's likeness without permission, and false endorsements, are prohibited | same | 2026-12-11 |

**Not confirmed for TikTok:**

- Pixel numbers for the safe area. Numbers on other sites were measured from the template by third parties. Download TikTok's own template and use that.
- Frame rate and file size limits. Not checked.

### Steps

1. Check the script: `format` is `paidad` and `target_tracks` has `paid_ad`. A paid-ad script may have several hook rows (1A, 1B, 1C). Each one is its own export. Do not write new hooks here.
2. Get the platform's own safe-area template. For Meta use the percentages above. For TikTok, tell the owner where the template is on TikTok's page and ask them to download it. Do not download files yourself without asking.
3. Re-cut inside the template. An ad is a separate export from the normal post, even when it starts from the same edit.
4. **Music.** Read [audio and music](audio-and-music.md), "Paid ads". Free platform libraries and cheap plans may not cover ads. Say so before any music is chosen.
5. **Labels.** Anything generated needs the platform's label or a clear disclaimer. See [labels and disclosure](labels-and-disclosure.md).
6. Export with recipe C or E in [the FFmpeg recipes](ffmpeg-recipes.md).
7. Run the checker with `--track paid_ad --platform meta` or `--platform tiktok`.
8. The owner uploads the file in their ad account. Ask first. This skill never touches an ad account.

### Numbers that are never targets

Vendors publish hook rates, hold rates, "views per post", "posts per month" and "x times the views" figures. Each comes from one company's own data with no control group, and some are years old. **None is a target, a rule or a promise.** If the owner quotes one, say where it came from (see [the claims register](claims-register.md)) and that it shows what one vendor saw, not what will happen here. Tell the owner to compare their own ads against each other, using the platform's own definitions.
