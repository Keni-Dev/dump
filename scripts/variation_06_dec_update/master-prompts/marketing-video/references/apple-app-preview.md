# Apple App Store preview

The short video on an app's App Store page. It plays with the sound off by default.

**All rows were checked on 2026-12-11. Recheck after 2027-06-11**, and always before the owner sends a preview to Apple. Apple's pages show no "last updated" date, so the only date is the day they were read. Copy the source and the date beside every rule you use.

Sources:

- **Specs:** [App preview specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/)
- **Guidelines:** [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), section 2.3
- **Previews page:** [App previews](https://developer.apple.com/app-store/app-previews/)

## File specs

| What | Apple's page says | Source |
|---|---|---|
| Length | 15 seconds minimum, 30 seconds maximum | Specs |
| How many | Up to 3 previews for each device size and language | Specs |
| Frame rate | 30 frames a second maximum, for both H.264 and ProRes | Specs |
| Video, choice 1 | H.264, progressive, up to High profile level 4.0, target bit rate 10 to 12 Mbps, file type `.mov`, `.m4v` or `.mp4` | Specs |
| Video, choice 2 | ProRes 422 HQ only, about 220 Mbps, file type `.mov` | Specs |
| Sound with H.264 | Stereo, AAC at 256 kbps, 44.1 or 48 kHz | Specs |
| Sound with ProRes | Stereo, PCM or AAC at 256 kbps, 44.1 or 48 kHz | Specs |
| Stereo means | One 2-channel track, or two 1-channel tracks | Specs |
| File size | 500 MB maximum | Specs |
| Processing | Up to 24 hours after upload | Specs |
| Poster frame | The still picture shown before the video plays. The default is the frame at 5 seconds. The owner can pick another frame from the video in App Store Connect. | Specs |

## Sizes by device

| Device | Accepted size (width x height) |
|---|---|
| iPhone 6.9, 6.5, 6.3 and 5.8 inch (phones with Face ID or the Dynamic Island) | 886 x 1920 upright, or 1920 x 886 sideways |
| iPhone 5.5 and 4 inch (phones with a Home button) | 1080 x 1920, or 1920 x 1080 |
| iPhone 4.7 inch | 750 x 1334 |
| iPad 13, 12.9, 11 and 10.5 inch | 1200 x 1600 (13 inch also lists 1600 x 1200 sideways) |
| iPad 9.7 inch, and 12.9 inch 2nd generation | 900 x 1200, or 1200 x 900 |
| Mac | 1920 x 1080, sideways only |
| Apple TV | 1920 x 1080, sideways only |
| Apple Vision Pro | 3840 x 2160, sideways only |

One 886 x 1920 file covers all current iPhones. Start there. Make another size only when the owner ships to that device. For any device other than a current iPhone, open Apple's table today and read the row, because this table was read once and is short.

A preview size is **not** the screenshot size. Apple lists preview sizes in their own table.

## What Apple's pages do not say

Say these plainly when they come up. Do not fill the gap with a guess.

- **What happens outside the limits.** Apple lists 15 to 30 seconds and the accepted sizes. It does not say whether a file outside them is refused, cut or scaled. Do not write "rejected" or "truncated". Write: "Apple lists this limit. Its page does not say what happens outside it. Stay inside it."
- **A silent sound track.** Apple does not say a sound track is required. The tested command can add a silent stereo track as a safe habit. Call it that.
- **Pixel format and color tags.** Apple states neither. `yuv420p` and `bt709` are common practice.
- **Phone mockups and 3D device frames.** Apple's wording is "only video screen captures of the app itself". It does not name mockups. This skill leaves them out of a preview and says why.
- **Whether the poster frame can be a separate picture.** Not checked. Pick a frame from the video.
- **No upload was tested.** Every rule here comes from Apple's pages. No file was sent to App Store Connect.

## Content rules that change the edit

The script skill already checks the script against these. Check the edit too, because an edit can add things the script did not have.

| Rule | Apple's wording, in short | What it means for the edit | Source |
|---|---|---|---|
| 2.3.4 | Previews "may only use video screen captures of the app itself". Narration and video or text overlays are allowed. | Every picture is a capture of the app. Text cards and a voice are fine. | Guidelines |
| Previews page | Do not film people using a device: no over-the-shoulder shots, no fingers tapping the screen. Touch markers and transitions are allowed. | No hands, no faces, no room. A drawn tap marker is fine. | Previews page |
| 2.3.2 | Previews must "clearly indicate" whether featured items or subscriptions need extra purchases. | When the script's `has_in_app_purchases` is yes, the disclosure line from the script must be on screen and readable. Do not cut it. | Guidelines |
| 2.3.7 | Previews "should not include prices, terms, or descriptions that are not specific to the metadata type". | No price. No "Free to try" style terms line: treat it as a risk, because Apple does not say how strictly "terms" is read. | Guidelines |
| 2.3.8 | Previews must suit a 4+ age rating even if the app is rated higher. | No violence, adult themes or swearing in any frame. | Guidelines |
| 2.3.9 | The owner must have the rights to "all materials" and should show fictional account information. | Music and pictures need a licence that covers the App Store. Sample data only, no real person. | Guidelines |
| 2.3.10 | No names, icons or pictures of other mobile platforms. | No Android look, no Google Play badge. | Guidelines |

Dates, calls to action and "#1" claims are **not named** in 2.3.7. Leaving them out of a preview is this skill's caution, not a quoted Apple rule. Say so if asked.

## Steps for this track

1. Check the script: `length_seconds` between 15 and 30, `narrator` not `on_camera`, `poster_frame_beat` set, a disclosure line when `has_in_app_purchases` is yes. If not, stop and send the owner to `app-story-scripts`.
2. Record the real app with the sample data from each beat's `demo_data`. See [solo production paths](solo-production-paths.md).
3. Edit to the beats. Keep every `on_screen_text` word for word.
4. Export with recipe A in [the FFmpeg recipes](ffmpeg-recipes.md). Use recipe B instead when the edit has no sound and the owner wants the silent track.
5. Run the checker: `python3 <skill folder>/scripts/check_video.py <file> --track apple_preview`. Add `--device ipad` (or another device) for other sizes.
6. The owner uploads in App Store Connect and picks the poster frame there, using the script's `poster_frame_beat`. Ask before any upload. This skill does not upload.

## Testing whether the preview helps

Never say a preview raises or lowers installs. Apple's Product Page Optimization can test a page with a preview against one without ([Apple, Product Page Optimization](https://developer.apple.com/app-store/product-page-optimization/), checked on 2026-12-11). Tell the owner to run that test and compare the conversion rate Apple reports for each version. Give no target.
