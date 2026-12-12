# Store video rules that change a script

These are the store rules about what a preview video may **show and say**. Rules about size, frame rate and file format are not here. They belong to the video skill and to [the store assets prompt](../../v2/06_appstore_assets.md).

**All rows were checked on 2026-12-11. Recheck after 2027-06-11**, or sooner if Apple or Google announce changes to store listings. If today is past that date, open the source again before using a row to reject a beat, or write "not confirmed today".

When you use a row in a reply, copy its source and its "checked on" date beside it.

## Apple App Store

| Row | Rule | What it means for the script | Source | Checked on |
|---|---|---|---|---|
| SV1 | An app preview may only use video screen captures of the app itself. Do not film people using a device. Narration and text overlays are allowed. | Every `screen_shows` is a capture of the app. No hands, no faces, no room. A voiceover and text cards are fine. `narrator` is never `on_camera`. | [App Review Guidelines, 2.3.4](https://developer.apple.com/app-store/review/guidelines/) and [App previews](https://developer.apple.com/app-store/app-previews/) | 2026-12-11 |
| SV2 | A preview is 15 to 30 seconds long. Up to 3 previews for each device size and language. The default poster frame is the frame at 5 seconds, and the owner can choose a different frame. | `length_seconds` is between 15 and 30. Mark one beat as `poster_frame_beat`: a screen that explains the app as a still picture. | [App preview specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications) | 2026-12-11 |
| SV3 | Do not include specific prices. Apple advises avoiding dates and timely references. Disclose features that need an in-app purchase, a subscription or a login. | No price in any text or voice line. No date, no "new this month". If a shown feature needs a purchase, a subscription or a sign-in, one beat carries a short disclosure line and the header has `has_in_app_purchases: yes`. | [App previews](https://developer.apple.com/app-store/app-previews/) | 2026-12-11 |

Notes on the wording:

- "Don't include specific prices" is a plain instruction. The line about dates is advice ("avoid"). Treat both as things this skill does not write into a preview.
- Apple's page does not give the exact words for the disclosure. A short plain line is this skill's choice, for example "Some features need a subscription." The owner should check it against Apple's page.

## Google Play

| Row | Rule | What it means for the script | Source | Checked on |
|---|---|---|---|---|
| SV4 | The listing's preview video is one YouTube video, public or unlisted, with ads turned off. Google states no maximum length. Only the first 30 seconds play inside the listing, and they play muted. | The story must be complete in the first 30 seconds with the sound off. Text carries it. | [Play Console Help: preview assets](https://support.google.com/googleplay/android-developer/answer/9866151) | 2026-12-11 |

## Not checked here

- Whether a store allows a rating, an award or a review quote inside a preview video. **Not confirmed, check before relying on it.** This skill leaves them out of previews unless the owner supplies them and confirms the store allows them.
- Google Play's own short vertical videos ("Play Shorts"). The video skill holds those rules.
- The advert policies of Meta, TikTok and YouTube. **Not confirmed, check before relying on it.**
- Any claim that a poster frame, a preview or a video length lifts installs by a stated amount. One widely repeated figure (a 66% lift) comes from a vendor's slide deck with no store, date or sample. Do not quote it.
