# The Android icon and the Google Play picture

Used in step 6. Facts were checked on 2026-12-08. Re-open Google's pages before relying on a number.

Android needs two different things: the icon on the phone (an "adaptive icon" made of layers) and the picture on the Google Play listing (one 512 px file).

## The icon on the phone

| Rule | Source, checked 2026-12-08 |
|---|---|
| Every layer is 108 × 108 dp. | developer.android.com/develop/ui/views/launch/icon_design_adaptive |
| A foreground and a background layer are required. A monochrome layer is optional. | same page |
| The outer 18 dp on each side is kept for the mask and effects. Different phones cut different shapes. | same page |
| Keep the logo at least 48 × 48 dp and no larger than 66 × 66 dp. The middle 66 × 66 dp square is the safe zone and is never cut. | same page |
| Layers have clean edges. Do not add a mask or a background shadow. | same page |
| With a monochrome layer, the phone can tint the icon to match the user's theme (Android 13 and later). | developer.android.com/develop/ui/compose/system/icon_design_adaptive |
| From Android 16 QPR2, Android makes a themed icon by itself for apps that give no monochrome layer. | same page |

So: always give a monochrome layer. It is optional, but without one the system's automatic version is used, and that can turn fine detail muddy.

In pixels, at the largest density, 108 dp is 432 px and the 66 dp safe zone is 264 px. On a 1024 px canvas the safe zone is the middle 625 px (66 ÷ 108 ≈ 61%). These numbers are arithmetic from Google's dp values, not printed on Google's page.

**Not confirmed, check before relying on it:**

- "Google Play requires a monochrome layer." No Play policy was found. Do not state it as a Play rule. Say a monochrome layer is recommended.
- "Apps cannot opt out of automatic theming." Reported by the press only.
- "`roundIcon` needs its own monochrome layer." Google's docs show `monochrome` only in `ic_launcher.xml`. As a precaution, if the app declares `roundIcon`, put all three layers in both XML files.
- That the background must be opaque and the foreground transparent. This is the usual practice; the page read does not state it.

### Layers to make

| File | What it is |
|---|---|
| `android/adaptive-foreground.png` | The mark alone on a transparent square, inside the middle 61%. |
| background | A brand color hex, or `android/adaptive-background.png` at the same size. |
| `android/adaptive-monochrome.png` | The mark as one flat color with clean edges, same size and position as the foreground. |

Use a square canvas of at least 512 × 512 px. 1024 × 1024 is a safe choice.

### Expo

Keys in the app config (docs.expo.dev/develop/user-interface/app-icons, checked 2026-12-08):

```json
{
  "expo": {
    "android": {
      "adaptiveIcon": {
        "foregroundImage": "./assets/adaptive-foreground.png",
        "backgroundColor": "#156165",
        "monochromeImage": "./assets/adaptive-monochrome.png"
      }
    }
  }
}
```

Replace the color with the brand hex from `brand-tokens.json`. Expo says the images should be at least 512 × 512. Expo's page gives no safe-zone numbers, so apply Google's.

### Native Android

`res/mipmap-anydpi-v26/ic_launcher.xml`:

```xml
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
    <monochrome android:drawable="@drawable/ic_launcher_monochrome" />
</adaptive-icon>
```

If the manifest declares `android:roundIcon`, write the same three lines in `ic_launcher_round.xml` (precaution, see above). Vector drawables are preferred; bitmaps are allowed.

### Check on a device

Only a person or an emulator can do these. Mark them "not tested" until done.

- View the icon under a circle mask and a rounded-square mask. Nothing of the mark is cut.
- Turn on themed icons and look at the monochrome version on a light and a dark wallpaper.

## The Google Play listing picture

| Rule | Source, checked 2026-12-08 |
|---|---|
| 512 × 512 px | developer.android.com/distribute/google-play/resources/icon-design-specifications |
| 32-bit PNG, sRGB color space | same page |
| At most 1024 KB | same page |
| A full square. Google Play applies the rounded corners (30% of the icon size). Do not round them yourself. | same page |
| No drop shadow around the icon. Google Play adds it. | same page |
| Transparency is allowed ("32-bit PNG (with alpha)"), but Google advises an opaque background, because see-through areas show the color of the Play page. | support.google.com/googleplay/android-developer/answer/9866151 |

Make `play/play-icon-512.png`: the mark on the brand background, filling the square, no rounded corners, no outer shadow, opaque.

`scripts/check_icons.py` checks the size, the bit depth and the file weight. It cannot confirm the color space unless the file says so, and it cannot see corners or shadows. Look at those yourself.

## What goes in the report

- The three layers and where they are wired (Expo keys or XML files).
- Safe zone: measured or "not tested".
- Mask and themed-icon checks: seen on a device, or "not tested" with the steps.
- The Play picture's size, format and weight from the checker.
