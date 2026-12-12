# Platform notes: SwiftUI, React Native / Expo, the web

`brand-tokens.json` is the single source. Each platform reads the same roles in its own way. Add to the summary only the sections for the platforms the owner named.

One rule for all three: **text sizes in the token file are base sizes at the default text setting.** They must grow when the user asks for larger text. Never ship them as fixed sizes.

No tool is assumed to turn the token file into platform code for you. Style Dictionary's own page says the 2025.10 format "does not have full support yet" (styledictionary.com/info/dtcg, checked 2026-12-07). Terrazzo's support and its Swift output are not confirmed, and no ready React Native output was found. Write the small platform files by hand from the JSON, or test one build and open what it generated before trusting it.

## iPhone (SwiftUI)

Sources: Apple developer documentation and Human Interface Guidelines, checked 2026-12-07.

**Fonts**

- Add the font files to the app target and list them in `Info.plist`. Ship them unchanged. For an OFL font, add `OFL.txt` to the project and name the font on the acknowledgements screen.
- Every custom font must scale with Dynamic Type (the iPhone setting that makes text bigger). Use `Font.custom(_:size:relativeTo:)` (iOS 14 and later), with the base size from `type.<role>.size` and the text style from that role's `iosTextStyle`:

```swift
extension Font {
    static let brandTitle = Font.custom("Fraunces-SemiBold", size: 28, relativeTo: .title)
    static let brandBody  = Font.custom("Figtree-Regular",  size: 17, relativeTo: .body)
    static let brandCaption = Font.custom("Figtree-Medium", size: 12, relativeTo: .caption)
}
```

  Use each font file's real PostScript name.
- The iPhone default body size is 17pt and Apple's minimum is 11pt. Body text reaches 53pt at the largest accessibility size (AX5). Keep `type.body.size` at 17 unless there is a stated reason.
- To use the system font, do not add any file. `Font.system(size:weight:design:)` with `.default` gives San Francisco and `.serif` gives New York. System text styles such as `.body` scale by themselves.

**Colors**

- Create one color set per role in the asset catalog, with the light hex in "Any Appearance" and the dark hex in "Dark". Name them after the roles (`background`, `text`, `brand`).

**Test**

- Set the text size to the largest accessibility size (AX5) and look at every screen for cut-off, overlapping or truncated text.
- Look at every screen in light and in dark.

## React Native / Expo

Sources: reactnative.dev (Text, Text Style Props), docs.expo.dev (Fonts), Android 14 documentation through a search summary; checked 2026-12-07.

**Fonts**

- Load fonts with `expo-font`. Two ways: the config plugin embeds the files at build time (needs a development build, not Expo Go), or `useFonts` loads them at run time. With `useFonts`, keep the splash screen up until the fonts are ready so the first frame does not show a fallback font.
- Ship the files unchanged. For an OFL font, add `OFL.txt` to the repository.
- `allowFontScaling` is on by default. Leave it on. Set `maxFontSizeMultiplier` only on a specific piece of text whose layout truly breaks, never across the whole app.
- Android lets users scale fonts up to 200%.
- An iPhone shows San Francisco as its system font; an Android phone shows a different one. If the brand must match on both, bundle an OFL font. The exact `fontFamily` value for "the system font" on Android is not confirmed; check before relying on it.

**Colors and theme**

- React Native styles take hex. Use the `hex` values, not the OKLCH numbers. Write a plain theme object by hand from the token file:

```ts
export const light = { background: '#FBFAF7', surface: '#F4F2EE', text: '#182029', brand: '#156165' };
export const dark  = { background: '#0D1218', surface: '#161C24', text: '#ECEBE7', brand: '#72D0D0' };
export const type  = { body: { fontFamily: 'Figtree-Regular', fontSize: 17, lineHeight: 26 } };
```

  `lineHeight` in React Native is a size, not a multiplier: multiply `type.<role>.size` by `type.<role>.lineHeight`.

**Test**

- iPhone at the largest accessibility text size, and Android at 200% font size. Look for cut-off and overlapping text.

## Website (with Tailwind v4)

Sources: tailwindcss.com/docs/theme, /colors and /compatibility; W3C 1.4.4; WebKit blog; MDN; checked 2026-12-07.

**Colors**

- Tailwind v4 takes its tokens from `@theme` in CSS. Its own default colors are already written in OKLCH, so write the brand colors as `oklch()` too.
- `--color-*: initial;` removes every default Tailwind color. Use it when the brand palette replaces the defaults, so nobody reaches for a default by accident.
- Use `@theme inline` for tokens that point at another variable. That is the way to switch light and dark:

```css
@import "tailwindcss";

:root {
  --background: oklch(0.985 0.004 95);
  --text: oklch(0.24 0.02 250);
  --brand: oklch(0.45 0.07 200);
}
.dark {
  --background: oklch(0.18 0.015 250);
  --text: oklch(0.94 0.006 95);
  --brand: oklch(0.80 0.09 195);
}

@theme {
  --color-*: initial;
}

@theme inline {
  --color-background: var(--background);
  --color-text: var(--text);
  --color-brand: var(--brand);
  --font-display: "Fraunces", Georgia, serif;
  --font-body: "Figtree", system-ui, sans-serif;
}
```

- After the build, open the generated CSS and confirm each `var()` resolves.
- No hex fallback is needed: Tailwind v4 requires Chrome 111, Safari 16.4 and Firefox 128 or newer. A site without Tailwind that must support older browsers can use the `hex` values.

**Fonts**

- Self-host the font files and preload only the main weights.
- Write sizes in `rem` from `type.<role>.sizeWeb`, not fixed `px`, and check the page at 200% browser zoom: no lost content, no overlap (WCAG 1.4.4).
- **Never host Apple's font files.** To use the system font, name it in the stack: `font-family: system-ui, -apple-system, sans-serif;`. Only Apple devices will show San Francisco; check that the fallback looks acceptable elsewhere.
- **Fontshare closed-source fonts:** serve the files exactly as downloaded, or use the Fontshare API. Do not subset or convert them, and do not run them through a loader that does. See [font-licences.md](font-licences.md).
- **OFL fonts:** converting a whole font to WOFF2 is fine. Subsetting is fine when the font has no reserved name; IBM Plex has one, so a subset of it must be renamed.
