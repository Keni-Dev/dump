# Store screenshots: size, format and readability

This file covers only what the stores accept and whether the picture can be read. The marketing story (what to say, in what order) stays with the launch prompts.

**Before every upload, open the two live pages below and check the sizes again.** Stores change these without notice. Everything here was checked on 2026-12-07. Give the owner the date and the link with every size you state.

Label used here: **platform guidance** means the store's own page says it, and a wrong size or format can fail the check.

## Apple App Store

Source for every row: [App Store Connect Help, Screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications), checked 2026-12-07.

| Rule | Value | Limits |
|---|---|---|
| Required iPhone slot | "iPhone with Dynamic Island (medium display)": **1179×2556 or 1206×2622** px, portrait. | The page was read through a summary tool, once. Re-read the row labels in a browser before upload. |
| Larger iPhone slot | "iPhone with Dynamic Island (large display)": 1260×2736, 1290×2796 or 1320×2868 px. A separate slot. 1320×2868 is still accepted; it is not the one required slot. | Same. |
| iPad | If the app runs on iPad, the 13-inch slot is required: 2064×2752 or 2048×2732 px portrait (2752×2064 or 2732×2048 landscape). | One read of the page. |
| iPhone Duo | Outer screen 1398×2034, inner screen 2007×2853 px, portrait. Required from April 2027 for apps built with the iOS 27.1 SDK or later. | The date comes from the spec page only. Check which SDK the app is built with. |
| How many | 1 to 10 screenshots **for each device size**. | — |
| Format | JPEG or PNG. No alpha channel and no transparency. | — |
| Rounded corners | Apple's spec page says nothing about rounded corners. Square corners are a safe habit, not a stated rule. Do not call it an Apple rule. | App Review guidance was not read. |

Not confirmed, do not state: that Apple changed the required slot in October or November 2026, or that Apple "retired inch labels". The page shows the medium slot as required today; no dated announcement was found.

## Google Play

Source for every row: [Play Console Help, Add preview assets](https://support.google.com/googleplay/android-developer/answer/9866151), checked 2026-12-07.

| Rule | Value | Limits |
|---|---|---|
| Phone screenshots | 2 to 8. PNG or JPEG. Up to 8 MB each. Each side between 320 and 3840 px. | Read through a summary tool, twice. |
| Shape | The longer side is at most **2.3 times** the shorter side. | The old "2 times" figure is wrong. |
| To be eligible for recommendations | Apps: at least 4 screenshots, each at least 1080 px, in 9:16 portrait (1080×1920 or larger) or 16:9 landscape (1920×1080 or larger). Games: at least 3. | Listed by Google as strongly recommended. |
| Feature graphic | 1024×500 px. JPEG or 24-bit PNG. No alpha. | — |
| Store icon | 512×512 px. 32-bit PNG **with** alpha. Up to 1024 KB. | — |

## Checks to run on each file

Mark each one passed, failed or not tested.

1. **platform guidance** Pixel size matches a size in the tables above. Read the size from the file, not from its name.
2. **platform guidance** File type is allowed. For Apple screenshots and the Play feature graphic, the file has no alpha channel.
3. **platform guidance** The count is inside the store's range for that device size.
4. **platform guidance** Play only: the longer side is no more than 2.3 times the shorter side.
5. Readability target, never a failure: caption text on the screenshot has at least 4.5:1 contrast against what is behind it, or 3:1 for large text (the WCAG 2.2 numbers for web text, 1.4.3, checked 2026-12-07). WCAG is written for web content, so on a store image a miss is reported as a suggestion. Show the measured number.
6. Readability at small size: shrink the screenshot to the width it has in a search result and check that the main caption can still be read. Report what you saw. If you could not view the image, mark this not tested.
7. If the listing is translated, check the captions in each language: short captions can need 2 to 3 times the width ([W3C, Text size in translation](https://www.w3.org/International/articles/article-text-size.en.html), checked 2026-12-07).

A quick way to read size and alpha on a Mac:

```bash
sips -g pixelWidth -g pixelHeight -g hasAlpha screenshot.png
```

## Practitioner opinion, not measured fact

Everything in this section is advice from people who make store listings. No store has published numbers for it. Say "practitioner opinion" when you pass it on.

- Put the main message in the first screenshot. Vendor blogs claim most people never scroll past the second or third screenshot, but their figures disagree with each other and name no method. Do not quote a percentage.
- One idea for each screenshot, in a few large words.
- Show the real interface. Keep captions short enough to survive translation.

## Out of date elsewhere in this library

Found during research on 2026-12-07; not fixed by this skill:

- `master-prompts/v2/06_appstore_assets.md` calls the 6.9-inch size "required". The required slot is now the medium Dynamic Island size above.
- `master-prompts/appstore-screenshots-prompt.md` uses 1320×2868 throughout. That size is still accepted, but it is not the required slot.
