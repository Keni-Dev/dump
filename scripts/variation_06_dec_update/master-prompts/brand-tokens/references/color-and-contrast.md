# Color and contrast

## The color roles

Name colors by the job they do, not by their hue: `color.light.success`, never `color.green`. Light and dark use the same role names.

| Role | Job | Contrast minimum |
|---|---|---|
| `background` | Page background | none |
| `surface` | Cards, sheets, panels | none |
| `text` | Main text | 4.5:1 on background and on surface |
| `textMuted` | Secondary text | 4.5:1 on background and on surface |
| `border` | Decorative divider only | none |
| `controlBorder` | Outline of inputs and controls | 3:1 against what is next to it |
| `brand` | The one brand color: main buttons, links | 4.5:1 where used as text; `onBrand` on it 4.5:1 |
| `onBrand` | Text and icons on the brand color | 4.5:1 on brand |
| `accent` | The one accent | 3:1 for icons and large text; 4.5:1 if used for body text |
| `success`, `warning`, `danger` | Status | 4.5:1 where used as text |

Keep the palette small: tinted neutrals, one brand color, one accent, three status colors. That is house style kept from the existing design chain, not a measured rule.

## Build it in OKLCH

OKLCH writes a color as lightness (0 to 1), chroma (how strong, 0 to about 0.4) and hue (0 to 360). Equal steps in lightness look like equal steps, which makes ramps and contrast easier to control.

1. **Pick the brand hue** from the references and the feeling wanted. Fix the hue number.
2. **Make a ramp** when the project needs one (Tailwind projects usually do): hold the hue, step lightness from about 0.97 down to about 0.20, and let chroma peak in the middle and fall toward both ends. A ramp is optional extra tokens under `color.ramp.*`; the roles above are what later skills read.
3. **Tint the neutrals.** Give grays a little chroma (about 0.004 to 0.02) at the brand hue or a warm or cool hue chosen on purpose.
4. **Avoid pure #FFFFFF and #000000 as backgrounds.** Use a tinted off-white and a tinted near-black. This is house style. If the owner wants pure white, that is their call.
5. **Stay inside sRGB.** A strong chroma at a very light or very dark lightness can fall outside what a normal screen shows, and it gets clipped to a different color. The checker fails such a color; lower the chroma until it passes.
6. **Write a hex value beside every color.** SwiftUI, React Native and most design tools take hex or sRGB. A Tailwind v4 website needs no hex fallback for old browsers, because Tailwind v4 already requires Safari 16.4 or newer (tailwindcss.com/docs/compatibility, checked 2026-12-07).

## Dark mode is designed for itself

Do not invert the light palette.

- Start from a near-black background with a little tint, and a surface slightly lighter than it.
- Raise the lightness of the brand, accent and status colors so they read on the dark background, and usually lower their chroma a little so they do not glare.
- `onBrand` usually flips: dark text on a light brand color.
- Measure every dark pair separately. A pair that passes in light says nothing about dark.

## Status colors and color alone

Choose success, warning and danger hues that sit with the brand's warmth or coolness, not a framework's default green, yellow and red. Never use color as the only signal: pair each status with an icon or words (WCAG 1.4.1).

## The pass or fail gate: WCAG 2.2 AA

Source: W3C "Understanding" pages for success criteria 1.4.3, 1.4.11 and 2.5.8, checked 2026-12-07.

| What | Minimum |
|---|---|
| Normal text | 4.5:1 |
| Large text: 18pt and up, or 14pt bold and up (about 24px, or 18.5px bold) | 3:1 |
| Parts of controls and graphics needed to understand the screen (1.4.11) | 3:1 against the colors next to them |

Disabled controls are exempt from 1.4.11. Use the 3:1 figure only when the text really is large; when unsure, use 4.5:1.

A related rule, not about color: on the web, touch targets need at least 24 by 24 CSS pixels (2.5.8). Apple's and Android's own touch-size figures were not confirmed in this skill's research; check them before relying on them.

For apps sold in the EU: EN 301 549 v4.1.1 was published on 2 September 2026 and adopts WCAG 2.2 AA. It was not yet cited in the EU's Official Journal when checked (Deque summary, checked 2026-12-07; the standard itself was not opened).

### Measure, never guess

List every pair that will appear on a screen in `$extensions["brand-tokens"].contrast`, then run `scripts/check_tokens.py`. At the least, list for light and for dark:

- `text` on `background` and on `surface`
- `textMuted` on `background` and on `surface`
- `onBrand` on `brand`
- `brand` on `background` (links)
- `success`, `warning`, `danger` on `background`
- `accent` on `background`
- `controlBorder` on `background` and on `surface`

Each row has `foreground`, `background`, `use` (`text`, `large-text` or `ui`), the measured `ratio`, and an optional `apcaLc`.

The formula, for when the script cannot run:

1. Turn each hex channel into a number from 0 to 1.
2. Linearise it: if it is 0.04045 or less, divide by 12.92; otherwise `((c + 0.055) / 1.055) ^ 2.4`.
3. Luminance `L = 0.2126 R + 0.7152 G + 0.0722 B`.
4. Ratio `= (lighter L + 0.05) / (darker L + 0.05)`.

Worked example: #6B7280 on #FFFFFF measures 4.83:1, so it passes for normal text (computed with this formula, 2026-12-07).

## APCA: a side note only

APCA is a newer way to score contrast. It is not part of WCAG 2.2, and it is not in the current WCAG 3 draft: it was removed in July 2023 and the draft says the method is yet to be decided (reported by Adrian Roselli, April 2026, quoting the draft; second-hand, checked 2026-12-07). It is not a legal or official requirement anywhere.

- The gate is WCAG 2.2 AA. A pair passes or fails on that alone.
- You may add an APCA number in `apcaLc` as extra information, labelled "advisory". Compute it with a published APCA tool; the checker does not compute it. For reference, #6B7280 on white is about Lc 73.6.
- Never fail a pair, and never call a pair compliant, because of its APCA number.
