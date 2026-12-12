# Claims register

Every fact this skill uses as a rule, with its source, the date it was checked and when to check it again. Then the claims that are never rules.

Open this file when the owner quotes a number, asks "why this rule?", asks what a good result is, or when a date looks old.

**Checked on 2026-12-11. Recheck after 2027-06-11**, and before any store submission. To recheck: open the source, read the line, and update the date here and in the track's file. If the source will not open, write "not confirmed today" where the fact is used.

"Checked" means the platform's or vendor's own page said it on that day. Each claim was checked once, by one reader. Pages differ by country and change often. Some pages were read through a tool that turns a page into text, not in a browser.

Full quotes and limits are in `research/marketing-video/PROPOSAL.md`, section 6, and `research/marketing-video/results/`.

## Facts used as rules

| # | Fact | Source | Checked on |
|---|---|---|---|
| R1 | Apple preview: 15 s minimum, 30 s maximum, up to 3 per device size and language. Apple does not say what happens outside the range. | [Apple, App preview specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/) | 2026-12-11 |
| R2 | Apple preview: 500 MB maximum, up to 24 hours processing, poster frame defaults to 5 seconds | same | 2026-12-11 |
| R3 | Apple preview: 30 frames a second maximum | same | 2026-12-11 |
| R4 | Apple preview: H.264 up to High profile level 4.0 at a target of 10 to 12 Mbps, or ProRes 422 HQ | same | 2026-12-11 |
| R5 | Apple preview sound: stereo AAC 256 kbps, 44.1 or 48 kHz (PCM also allowed with ProRes). A silent track is not stated as required. | same | 2026-12-11 |
| R6 | Apple preview size for 6.9, 6.5, 6.3 and 5.8 inch iPhones: 886 x 1920 or 1920 x 886. Other devices have their own sizes. | same | 2026-12-11 |
| R7 | Guideline 2.3.4: previews "may only use video screen captures of the app itself"; narration and overlays allowed. Apple's previews page: do not film people using a device. | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/); [App previews](https://developer.apple.com/app-store/app-previews/) | 2026-12-11 |
| R8 | Guideline 2.3.7: previews should not include prices or terms. 2.3.2: previews must clearly indicate what needs an extra purchase. | App Review Guidelines | 2026-12-11 |
| R9 | Guidelines 2.3.8 (suits a 4+ rating), 2.3.9 (rights to all materials, fictional account data), 2.3.10 (no other platforms) | App Review Guidelines | 2026-12-11 |
| R10 | Play promo video: one YouTube video link, public or unlisted, ads off, not age-restricted, embeddable | [Play Console Help](https://support.google.com/googleplay/android-developer/answer/9866151) | 2026-12-11 |
| R11 | Play promo video: upright or sideways; no length rule; only the first 30 s play in the listing, muted | same | 2026-12-11 |
| R12 | Play Shorts: 9:16 only, 720 x 1280 minimum, 1080 x 1920 recommended, 10 to 60 s, 1 GB, ASCII file name, en-US, no more than 3 flashes a second, safe margins 15% top, 20% bottom, 10% sides | [Play Shorts guide](https://support.google.com/googleplay/android-developer/answer/18611720) | 2026-12-11 |
| R13 | Play Shorts: no blanket ban on generated pictures; low-quality generated content is disqualified; watermarks, #Ad overlays, ranking claims and Apple cues are barred | same | 2026-12-11 |
| R14 | Meta Reels ads: keep the top 14%, bottom 35% and 6% each side free; 9:16; up to 15 minutes | [Meta Ads Guide](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) | 2026-12-11 |
| R15 | TikTok in-feed ads: 9:16 recommended, 540 x 960 minimum, up to 10 minutes; safe area given as template files, not numbers | [TikTok Ads Help](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads?lang=en) | 2026-12-11 |
| R16 | YouTube Shorts can be up to 3 minutes | [YouTube Help](https://support.google.com/youtube/answer/15424877) | 2026-12-11 |
| R17 | YouTube: realistic generated or altered content must be disclosed; cloning one's own voice for a voice-over needs no disclosure | [YouTube Help](https://support.google.com/youtube/answer/14328491) | 2026-12-11 |
| R18 | TikTok ads: generated or heavily edited ads need the label or a clear disclaimer, or can be rejected or restricted | [TikTok Ads policy](https://ads.tiktok.com/help/article/tiktok-ads-policy-misleading-and-false-content) | 2026-12-11 |
| R19 | TikTok: a business cannot use the general music library for commercial use; the Commercial Music Library covers it | [TikTok](https://ads.tiktok.com/help/article/commercial-music-library) | 2026-12-11 |
| R20 | CapCut "Commercial sounds" are licensed only for CapCut, TikTok and TikTok for Business | [CapCut licence](https://www.capcut.com/material-license-agreement) (dated July 2023) | 2026-12-11 |
| R21 | Epidemic Sound: the Creator plan cannot be used for a brand's digital advertising; Pro and Business allow online campaign ads. Artlist: Social bars paid media; Pro includes it. | [Epidemic plans](https://www.epidemicsound.com/our-plans/); [Artlist licence](https://help-center.artlist.io/privacy-terms/artlist-license/) | 2026-12-11 |
| R22 | Remotion: free for individuals and companies of up to 3 people, commercial use included; the render flags used in this skill exist | [Remotion pricing](https://www.remotion.dev/docs/license/pricing.md); [CLI render](https://www.remotion.dev/docs/cli/render) | 2026-12-11 |
| R23 | The FFmpeg recipes run and give the stated output | run on this skill's test clips, FFmpeg 9.0.2 | 2026-12-11 |
| R24 | Apple's Product Page Optimization can test a product page with a preview video | [Apple, Product Page Optimization](https://developer.apple.com/app-store/product-page-optimization/) | 2026-12-11 |

## Not confirmed: say so before relying on it

- A bigger Meta bottom margin (768 pixels) when an ad has a disclaimer. Only third-party sites say it.
- TikTok's safe area in pixels, and YouTube's Shorts ad safe area in pixels. Third-party measurements.
- TikTok's and Instagram's length limits for normal posts.
- Whether a YouTube Shorts link works as a Play promo video.
- Meta's rule for unlabelled generated content (reported by two news sites on 2026-12-02; no Meta page found).
- TikTok's exceptions and penalties for labels on normal posts.
- Music library prices, and whether Artlist is billed yearly only.
- Screen Studio's terms for commercial use.
- Whether App Store Connect accepts a file with no sound, or what it does with a wrong size or length.
- Whether Apple's poster frame can be a separate picture.

## Never a rule

These must not be stated as a rule, a target or a reason. If the owner quotes one, say what it really is.

| Claim | What it really is |
|---|---|
| "1080 x 1920 is rejected for current iPhones" | Apple documents no such error. Apple lists 886 x 1920, so use that. |
| "A silent sound track is required" | Apple does not say so. It is a safe habit. |
| "The universal safe box", and "buttons cover 62% of the frame" | No platform states one box. It was built from three sources, two of them unconfirmed. The 62% has no source. This skill uses its own cautious box and says it is its own. |
| "-14 LUFS is the platform target", and fixed volume gaps for music and effects | Common practice. No official platform number was found. |
| Any hook rate, hold rate, click rate, "views per post", "posts per month" or "x times the views" figure | One vendor's own data, with no control group. Good only for knowing what one company saw. Never a target or a promise. One widely quoted TikTok figure comes from a 2022 internal test. |
| "Previews lower conversion", "previews lift conversion 15 to 25%", "18.1%" | No Apple or Google page says previews lower conversion in general. The lift figures have no readable source or no baseline. Apple describes one test where a page without the video did better. One story is a reason to test, not a finding. |
| "Test your promo video with Google Play store listing experiments" | Google's help does not list the video as testable. |
| "Play promo video: 16:9 recommended, 30 seconds to 2 minutes" | Not on Google's page. |
| "TikTok has read content credentials since January 2025", "a generated person is banned even with a label" | Not found on a TikTok page. |
| Music prices; "a re-cut after cancelling loses its licence" | Prices could not be read. The re-cut point is a guess, not licence text. |
| Second-by-second timings copied from famous product films | No frame-by-frame study was found. |
| "Render trailers at 60 frames a second because the template does" | The template's own post says 30. |
| "The poster frame must come from the video (Apple rule)" | Not checked. Picking a frame from the video is simply the safe way. |

## What a good result is

There is no checked number for a good result. Tell the owner to compare their own videos with each other, using the platform's own definitions, and to change one thing at a time. For an App Store preview, the test is Apple's Product Page Optimization.
