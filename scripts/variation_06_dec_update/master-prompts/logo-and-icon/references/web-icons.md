# Website icons

Used in step 6. Facts were checked on 2026-12-08.

Most of this set is practitioner advice (Evil Martians, "How to Favicon"), not a standard. The maskable icon numbers come from web.dev and the W3C manifest specification.

## The files

| File | Size | Notes | Source, checked 2026-12-08 |
|---|---|---|---|
| `favicon.ico` | holds a 32 × 32 image | For older browsers and for Google Search. | evilmartians.com/chronicles/how-to-favicon-in-2021-six-files-that-fit-most-needs |
| `icon.svg` | vector | SVG favicons work in Chrome 80+, Edge 80+, Firefox 41+ and Safari 26+. Keep the ICO as the fallback. | caniuse.com/link-icon-svg |
| `apple-touch-icon.png` | 180 × 180 | Opaque, with a background color and some padding around the mark. | 180 is the size in Apple's example, not a hard Apple rule. Padding of about 20 px is a habit, not a standard. |
| `icon-192.png` | 192 × 192 | For the web app manifest. | Evil Martians |
| `icon-512.png` | 512 × 512 | For the web app manifest. | Evil Martians |
| `icon-maskable-512.png` | 512 × 512 | A separate file with more padding. See below. | web.dev/articles/maskable-icon |
| `manifest.webmanifest` | — | Lists the three PNG files above. | w3.org/TR/appmanifest |
| `head.html` | — | The link tags, copied from the template below, for the owner to paste into the site's `<head>`. | — |

## The head tags

Copy [../templates/web-head.template.html](../templates/web-head.template.html).

- Put `sizes="32x32"` on the `favicon.ico` link. That is the documented fix that stops Chrome from choosing the ICO over the SVG.
- The order of the tags is not a stated rule. The template keeps the order of the Evil Martians example (ICO first, then SVG).
- Leave out `rel="mask-icon"`. Whether it is obsolete is not confirmed, check before relying on it. The set works without it.

## The maskable icon

Phones may cut a maskable icon into a circle or another shape.

- Everything important must sit inside a circle whose radius is 40% of the icon's width (web.dev; the W3C text says two fifths). The outer 10% on each side can be cut off.
- On a 512 px icon that circle has a radius of 204.8 px. A square mark must be no wider than 289 px to keep its corners inside the circle. (Arithmetic: 409.6 ÷ √2 ≈ 289.6, rounded down.)
- The background must fill the whole 512 px square.
- Do not write `"purpose": "any maskable"` on one file. web.dev advises against it because the extra padding makes the normal icon look small. The W3C text allows it, so this is advice, not a ban. Use a separate file.

## The manifest block

```json
{
  "name": "Product name",
  "icons": [
    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icon-512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ],
  "theme_color": "#156165",
  "background_color": "#FBFAF7"
}
```

Replace the colors with hex values from `brand-tokens.json`.

## Google Search

Google's page asks for a square favicon, and recommends one larger than 48 × 48 px. SVG is not in its list of formats, so keep the ICO or a PNG (developers.google.com/search/docs/appearance/favicon-in-search, checked 2026-12-08). There is no "multiple of 48" rule on the current page.

## Dark mode

A CSS rule inside `icon.svg` can switch colors for dark browser themes, according to one practitioner source. Support in each browser, Safari above all, is not confirmed, check before relying on it. If the owner wants it, test in real tabs in light and dark, and make sure the ICO still reads on both.

## Contrast

Measure the mark's color against the background it sits on and write the number in the report.

- **3:1 is a design target for the logo. It is not a WCAG rule for logos.** WCAG's non-text contrast rule exempts logos (w3.org/WAI/WCAG22/Understanding/non-text-contrast.html, checked 2026-12-08).
- 3:1 is a real WCAG requirement for icons and controls that people need to understand or use, such as an icon-only button next to the logo.
- Do not round. 2.999 to 1 does not meet 3 to 1.
- On a gradient, measure against the part with the least contrast.

Get the number from the `contrast` list in `brand-tokens.json` when the pair is there, or run:

```bash
python3 master-prompts/logo-and-icon/scripts/check_icons.py --contrast "#156165" "#FBFAF7"
```

## Check in a browser

Only a person can do these. Mark them "not tested" until done.

- Open the site in Chrome and Safari. The tab shows the icon.
- In Chrome's network panel, only one favicon file is fetched.
- Add the site to an iPhone Home Screen and look at the touch icon.
- Open the maskable icon in a maskable preview tool and view the circle mask.

## Claims to leave out

- "A lockup must be under 30 paths and 10 KB": opinion, not a standard.
- "The SVG tag must come after the ICO tag": no source states an order rule.
