# The iPhone icon

Used in step 6. Facts were checked on 2026-12-08. Re-open Apple's pages before relying on a number, because Apple changes them.

Covered: iPhone and iPad apps in SwiftUI and in Expo. Not covered: Mac and Apple Watch. If the owner asks for those, say they are out of scope.

## What Apple asks for

| Rule | Source, checked 2026-12-08 |
|---|---|
| The icon is made in Icon Composer and saved as an `.icon` file. Xcode makes the images for older systems from it when it builds. | developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer |
| The canvas is 1024 × 1024 for iPhone and iPad. | developer.apple.com/design/human-interface-guidelines/app-icons |
| Give square layers. Do not round the corners yourself; the system applies the mask. Layers that are already masked hurt the highlight and make edges jagged. | same page |
| Do not add highlights, drop shadows, bevels, blurs or glows. The system adds its own. | same page |
| A background you import must be opaque and cover the whole square. | same page |
| Prefer vector layers (SVG). Use PNG only for things a vector cannot hold. | same page; WWDC25 session 361 |
| An SVG layer does not keep fonts. Convert text to outlines first. | WWDC25 session 361 |
| At most four groups of layers. | Xcode page above; WWDC25 session 361 |
| There are six looks: default, dark, clear light, clear dark, tinted light, tinted dark. | Apple's app icon guide |
| The mono version needs at least one white element. | WWDC25 session 361 |
| Each alternate icon needs its own dark, clear and tinted versions. | Apple's app icon guide |
| Keep the main content centered. Avoid thin lines and sharp fine detail. | same page |

## What Apple did not say

Do not state these as Apple rules.

- **A glyph size such as "65% of the canvas".** Apple gives no number. Use the grid in Apple's icon template and Icon Composer's preview.
- **"Clear and tinted are made only from the mono version."** Apple does not say that. Look at all six previews.
- **A hand-written `icon.json` compiles without errors but makes no icon.** One report, not confirmed. The safe rule: always save the file from Icon Composer, never write `icon.json` by hand, and after any build check that the app shows the icon.
- **File-size figures for alternate icons.** A forum report, not confirmed.
- **Where the `.icon` file must sit next to `Assets.xcassets`, and build-setting names.** Forum reports, not confirmed, check before relying on them.

Icon Composer 2 and iOS 27 exist (WWDC26, June 2026). Apple says older `.icon` files are drawn again without a rebuild. Preview on the oldest and newest system the app supports, and never rely on a glass effect to make the mark readable.

## Steps

The owner does these in Icon Composer. Claude prepares the layers and the instructions.

1. Export from the cleaned vector:
   - `apple/layer-glyph.svg`: the mark alone, no background, square canvas, no text elements.
   - a background: either a solid brand color set inside Icon Composer, or `apple/layer-background.svg` covering the whole square with no transparency.
2. In Icon Composer, start a new icon, add the background and the glyph. Use one or two groups. Never more than four.
3. Set the default, dark and mono versions. In mono, make the glyph white.
4. Look at all six looks, at large and small sizes. Take a screenshot of each for the report. This is a required check and only a person can do it.
5. Save as `AppIcon.icon`.

### SwiftUI (Xcode)

1. Add `AppIcon.icon` to the project in the Project navigator.
2. In the target's General tab, set App Icon to the file name without the extension (`AppIcon`).
3. Build. Run on a simulator. Check the icon on the Home Screen in light, dark, clear and tinted modes.
4. After the build, confirm the app bundle contains `Assets.car` and the icon appears. If the icon is blank, the build did not pick up the `.icon` file.

### Expo

- From SDK 54, `ios.icon` in the app config can point to the `.icon` folder (docs.expo.dev/develop/user-interface/app-icons, checked 2026-12-08):

  ```json
  { "expo": { "ios": { "icon": "./assets/app.icon" } } }
  ```

- Below SDK 54, give PNG files instead: `ios.icon` with `light`, `dark` and `tinted`, each 1024 × 1024, square, no rounded corners, no transparency.
- Run a prebuild and a development build, then check the icon on an iPhone simulator. This was not tested in a build during the research, so mark it "not tested" until the owner runs it.

## What goes in the report

- The path to `AppIcon.icon` and how many groups it has.
- The six screenshots, or "six looks: not tested" with the steps above.
- Whether the built app showed the icon.
- Mac and Apple Watch: not covered.
