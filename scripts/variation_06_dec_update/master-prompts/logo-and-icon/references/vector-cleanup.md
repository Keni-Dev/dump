# From a picture to a clean vector

Used in step 5. Facts were checked on 2026-12-08.

The picture from an image tool is made of pixels. The shipped mark must be a vector: shapes described by paths, so it stays sharp at any size. The SVG is the working file. iPhone and Android icons are built from it; they are not shipped as the SVG itself.

## Before you trace

- Use the picked silhouette as a lossless PNG, as large as the tool gives. Do not trace a JPEG or a screenshot.
- It must be pure black on white. Fix stray grey pixels first.
- Confirm the picture did not come from Recraft's free plan.

## Pick a trace route

| Route | Cost | Use when | Source, checked 2026-12-08 |
|---|---|---|---|
| Inkscape, Path > Trace Bitmap | Free | The default for a black-and-white silhouette. Its Potrace modes use Potrace. | Potrace is under GPL v2 or later (potrace.sourceforge.net). Inkscape's trace code includes it (gitlab.com/inkscape/inkscape). |
| Potrace command line | Free | Same result without opening Inkscape. | potrace.sourceforge.net |
| VTracer | Free, MIT licence | The picture has more than one color. Install with `cargo install vtracer-cli`. Version 1.0.0 is dated 2026-11-30, so it is very new: write down the version you used. | github.com/visioncortex/vtracer |
| Illustrator Image Trace | Paid | The owner already has Illustrator. Its panel shows path, anchor and color counts. | Adobe help, read through search results |
| Vectorizer.AI | Paid | Only after the owner has read the licence shown at download. The terms give no general right to commercial use. | vectorizer.ai/policies/terms |
| Draw it by hand in Figma or Inkscape | Free | The trace is messy, or the owner wants the clearest record of their own work. Use the picture as a guide underneath. | — |

The GPL covers the Potrace and Inkscape programs. Whether it says anything about the files you trace with them was not read on a primary page: not confirmed, check before relying on it.

VTracer options that exist in its source: `--preset bw`, `--hierarchical cutout`, `--simplify <number>` (off by default; try 1 to 2), `--palette '#112233,#445566'`, `--filter-speckle`. For a black silhouette, `--preset bw` is the place to start.

## Clean up by hand

A raw trace is never the finished mark.

1. Delete specks and stray shapes.
2. Reduce the points. Straight edges become straight lines. Curves use as few points as hold the shape.
3. Make matching parts truly match: equal widths, equal corner sizes, shapes lined up on a grid.
4. Close every path. Join shapes that touch.
5. Set the canvas to a square and center the mark with even space around it.
6. Replace black with the brand color hex from `brand-tokens.json`. Save three files: `logo/mark.svg` (brand color), `logo/mark-black.svg`, `logo/mark-white.svg`.
7. Save each stage with its date in `source/`: the picked picture, the raw trace, each cleaned version. These dated files are the record of the human work on the mark.

## Text in the mark

- The default mark has no text.
- An SVG must not contain a `<text>` element. Text has to be turned into outlines (shapes). Apple says SVG "doesn't preserve fonts" and tells you to convert text to outlines (WWDC25 session 361 and Apple's app icon guide, checked 2026-12-08).
- Turning text into outlines converts font data into shapes. Some font licences forbid converting the font. Before outlining, read the font's record in `brand-tokens.json`: `surfaces.logo`, `conditions`, `subsettingAllowed`. Fontshare's closed-source licence forbids converting its font files; whether that also blocks an outlined wordmark is not confirmed, check before relying on it.
- If `surfaces.logo` is `not-confirmed` or `forbidden`, or there is no licence record: no wordmark. Tell the owner which licence page to read.

## Optimise with SVGO

Run SVGO version 4 or later.

```bash
npx svgo --version
```

```bash
npx svgo logo/mark.svg -o logo/mark.svg
```

Since version 4.0.0, SVGO keeps the `viewBox` by default. Version 3 and older removed it by default, which breaks scaling. If the version is below 4, upgrade, or turn `removeViewBox` off. After running, open the file and confirm `viewBox` is still there. (svgo.dev/docs/migrations/migration-from-v3-to-v4, version 4.1.0 on npm, checked 2026-12-08.)

## The finished vector must pass

Hard rules, checked by `scripts/check_icons.py`:

- has a `viewBox`;
- no `<image>` element and no embedded base64 picture;
- no `<text>` element.

Guidance only, not a standard: a simple mark usually needs fewer than about 30 paths and stays under about 10 KB. If the file is far above that, the trace was probably not cleaned.

## Claims to leave out

- "`--simplify` halves the file size": the changelog's example was one photo.
- Point-count comparisons between tracers: they come from a vendor's own test.
- "AI vectorizers give a different file on every run": no source. Saving the result once is still sensible.
