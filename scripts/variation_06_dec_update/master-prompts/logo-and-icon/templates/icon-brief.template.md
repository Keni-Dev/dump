# Icon brief: [product name]

Date: [YYYY-MM-DD]

## Product

- What it is: [one sentence]
- Who it is for: [one sentence]
- Category for the reference search: [for example "habit tracker apps"]

## Where the mark will show up

- [ ] iPhone app: [SwiftUI / Expo, SDK version]
- [ ] Android app: [Expo / native]
- [ ] Google Play listing
- [ ] Website
- Not covered by this skill: Mac, Apple Watch, Flutter.

## From brand-tokens.json

- File: [path, or "missing: the owner chose to continue with one stated color"]
- Brand color: [hex]
- Icon background: [hex and role name]
- Glyph on the icon: [hex and role name]
- Dark icon, background and glyph: [hex values and role names]
- Glyph and background contrast: [ratio, and where the number came from]
- Display font: [name, or "none"]
- Font licence for logo use (`surfaces.logo`): [allowed / allowed-with-conditions / not-confirmed / forbidden / no licence record]
- Conditions to respect: [text from the font record]

## Symbol or wordmark

- Decision: [symbol only / symbol plus wordmark]
- Reason: [for example "logo use of the font is not confirmed"]

## Image tool record

One block per tool used.

```
Tool:
Model:
Plan:
Terms page:
Terms read on:
What the terms allow:
Used for: [ideas only / the shipped mark]
```

Recraft plan asked: [yes, answer / Recraft not used]

## References

- Reference search run: [yes, see references.md / no, because ...]
- Concepts marked "no reference check": [yes / no]

## Assumptions

[Any answer that was assumed because the owner could not reply. Empty if none.]

## The picked concept

- Direction: [literal / metaphor / abstract shape / initial as a drawn shape / negative space]
- The shape in one sentence:
- Picked by the owner on: [date]

## Where files are saved

`docs/design/logo-and-icon/`

```
icon-brief.md
references.md
logo-and-icon-report.md
source/            dated pictures, traces and edits (and ideas/ for ideas-only pictures)
logo/              mark.svg, mark-black.svg, mark-white.svg
apple/             AppIcon.icon, layer-glyph.svg, layer-background.svg (only if the background is not a solid color)
android/           adaptive-foreground.png, adaptive-monochrome.png, adaptive-background.png (only if the background is not a solid color)
play/              play-icon-512.png
web/               favicon.ico, icon.svg, apple-touch-icon.png, icon-192.png, icon-512.png,
                   icon-maskable-512.png, manifest.webmanifest, head.html
```
