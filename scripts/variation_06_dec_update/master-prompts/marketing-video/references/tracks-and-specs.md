# Tracks and specs

One table for every track. The detail and the exact wording are in each track's own file.

**All rows were checked on 2026-12-11. Recheck after 2027-06-11.** If today is past that date, or the owner is about to send a video to a store, open the source again before using a row. If you cannot open it, write "not confirmed today" beside the number.

When you use a row in a reply, copy its source and its "checked on" date beside it.

"Rule" means the platform's own page says it. "Not stated" means the platform's page was read and says nothing. "Not confirmed" means the platform's own page could not be read.

| Track | Size | Length | Frame rate | Sound | Safe area for text | Source | Checked on |
|---|---|---|---|---|---|---|---|
| `apple_preview` | Rule: 886 x 1920 upright or 1920 x 886 sideways for 6.9, 6.5, 6.3 and 5.8 inch iPhones. Other devices have their own sizes. | Rule: 15 s minimum, 30 s maximum. Up to 3 previews per device size and language. | Rule: 30 a second maximum | Rule when there is sound: stereo AAC, 256 kbps, 44.1 or 48 kHz. Plays muted by default. | Not stated | [Apple, App preview specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/) | 2026-12-11 |
| `play_promo` | Not stated. Upright or sideways are both allowed. No black bars on an upright video. | No length rule. Only the first 30 s play in the listing, muted. | Not stated | Plays muted in the listing | Not stated | [Google, Play Console Help: preview assets](https://support.google.com/googleplay/android-developer/answer/9866151) | 2026-12-11 |
| `play_shorts` | Rule: 9:16 upright only. 720 x 1280 minimum, 1080 x 1920 recommended. | Rule: 10 to 60 s | Not stated | Not stated | Rule: keep clear the top 15%, the bottom 20% and 10% on each side | [Google, Getting Started with Google Play Shorts](https://support.google.com/googleplay/android-developer/answer/18611720) | 2026-12-11 |
| `launch_trailer` | No platform rule. This skill's choice: a 16:9 master (1920 x 1080) and, if wanted, a separate 9:16 cut. | No platform rule. The script sets it. | No platform rule | Common practice only | None | none (your own site) | n/a |
| `short_form_organic` | 9:16 upright, 1080 x 1920 (common practice) | YouTube Shorts: up to 3 minutes (rule). TikTok and Instagram limits for normal posts: not confirmed. | Not confirmed | No platform gives a loudness number | No platform number for normal posts was confirmed. Use this skill's own cautious box and the platform's own template. | [YouTube Help](https://support.google.com/youtube/answer/15424877) | 2026-12-11 |
| `paid_ad`, Meta Reels | 9:16. Meta's page lists 1440 x 2560; 1080 x 1920 is accepted. | Up to 15 minutes | Not confirmed | Not confirmed | Rule: keep clear at least the top 14%, the bottom 35% and 6% on each side | [Meta Ads Guide, Instagram Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) | 2026-12-11 |
| `paid_ad`, TikTok in-feed | 9:16 recommended, 540 x 960 minimum | Normal in-feed ads: up to 10 minutes. Spark Ads: no length limit stated. | Not confirmed | Music must come from the Commercial Music Library or be licensed by you | TikTok's page gives template files, not numbers. Download the template. | [TikTok Ads Help, in-feed ads](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads?lang=en) | 2026-12-11 |

## File limits

| Track | File rules | Source | Checked on |
|---|---|---|---|
| `apple_preview` | H.264, progressive, up to High profile level 4.0, target 10 to 12 Mbps, in `.mov`, `.m4v` or `.mp4`. Or ProRes 422 HQ in `.mov`. 500 MB maximum. Processing can take up to 24 hours after upload. | [Apple, App preview specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/) | 2026-12-11 |
| `play_promo` | No file is uploaded to Google Play. The listing takes one YouTube link. | [Google, preview assets](https://support.google.com/googleplay/android-developer/answer/9866151) | 2026-12-11 |
| `play_shorts` | MP4, MPG or MOV. 1 GB maximum. File name in plain ASCII characters only. Locale en-US. | [Google, Play Shorts guide](https://support.google.com/googleplay/android-developer/answer/18611720) | 2026-12-11 |

## This skill's own cautious box for short upright videos

No platform publishes one box that is safe everywhere. This is **this skill's own choice**, built from the two pages that could be read: Meta's Reels ads page (top 14%, bottom 35%, sides 6%) and Google's Play Shorts page (top 15%, bottom 20%, sides 10%). It takes the larger number on each side.

- Keep text and logos out of the top 15%, the bottom 35% and 10% on each side.
- On a 1080 x 1920 frame that leaves the area from x 108 to 972 and from y 288 to 1248.

Say this every time the box is used: "This is the skill's own cautious box. It is not a platform rule. TikTok's and YouTube's own numbers were not confirmed. Download each platform's own safe-area template and check against it."

For one platform only, use that platform's own numbers when they are in the table above.

## What is common practice and not a rule

- A loudness of about -14 LUFS with the peak near -1 dBTP. No official page was found that states a number for YouTube, TikTok or Instagram. See [audio and music](audio-and-music.md).
- Short videos of 15 to 45 seconds. That is advice from guides. It is not a limit.
- The pixel format `yuv420p` and `bt709` color tags. Apple's page states neither. The tested commands set them as a safe habit.
- A silent sound track on an Apple preview. Apple does not say one is required.
