# The quality check

Used in step 7. Ten gates. Mark each one **passed**, **failed** or **not tested**.

- A fail on gates 1 to 8 blocks "ready".
- Gates 9 and 10 need the owner's note.
- "Not tested" is an honest result. Say who has to test it and how. A gate nobody ran is never "passed".
- Skip a gate only when its place is not in the brief (for example, gate 6 for a website-only project). Write "not in scope".

| # | Gate | Passes when | How to check | Basis |
|---|---|---|---|---|
| 1 | No cliché motif and nothing baked in | No sparkle, glowing brain, 3D cube or swoosh. No rounded corners, mask, shadow or highlight drawn into any app layer. | Look at the mark and each layer. | The layer rule is Apple's and Google's. The motif list is a house rule. |
| 2 | Small sizes | The outline is still distinct at 16, 24, 32 and 60 px. | Shrink the mark to each size and look. If nobody looked, "not tested". | Practitioner method. |
| 3 | One color and contrast | The mark works in black on white and white on black. The glyph and background pair has a measured ratio. | `check_icons.py --contrast`, or the pair in `brand-tokens.json`. Write the number. | 3:1 is a design target. It is not a WCAG rule for logos. |
| 4 | Real vector | The SVG has a `viewBox`, no `<image>`, no `<text>`, and was run through SVGO version 4 or later. | `check_icons.py` for the first three. `npx svgo --version` for the last. | Structure. Path counts are guidance only. |
| 5 | Safe zones | Android: mark inside the middle 66 of 108 dp. Web maskable: inside the circle of 40% radius. Apple: sits on the template grid. | Measure in the design file, or view under masks. | Google, web.dev, Apple's template. |
| 6 | Apple | The `.icon` file was saved from Icon Composer. Four groups or fewer. All six looks were viewed. The built app shows the icon. | The owner does this and reports back. `icon.json` is never written by hand. | Apple's docs. |
| 7 | Android and Play | Foreground, background and monochrome exist and are wired. If `roundIcon` is used, both XML files have all three. The Play picture is 512 × 512, 32-bit PNG, at most 1024 KB, full square, no outer shadow. | `check_icons.py` for the Play picture and layer sizes. Read the config for the wiring. | Google's docs. Monochrome in both files is a precaution. |
| 8 | Web | `favicon.ico` linked with `sizes="32x32"`, `icon.svg`, a 180 px touch icon, manifest icons at 192 and 512, and a separate maskable icon. | `check_icons.py` reads the files, the head tags and the manifest. | Practitioner set. Maskable per web.dev. |
| 9 | Different from the category | The owner agrees the mark does not look like the references. | Put the mark beside the reference list and ask the owner. | Practitioner method. Owner's note needed. |
| 10 | Records | The brief has tool, model, plan, terms link and date. No Recraft free-plan picture is in a shipped file. `source/` holds dated sketches and edits. The look-alike search is saved. The report has the first-screen sentence. | Read the brief, the folder and the report. | Vendor terms, US Copyright Office, USPTO. Owner's note needed. |

## The checker

```bash
python3 master-prompts/logo-and-icon/scripts/check_icons.py docs/design/logo-and-icon
```

It reads every file under the folder and prints one line per check: `PASS`, `FAIL` or `NOT TESTED`. It ends with a count, and exits with an error when anything failed.

What it can check:

- SVG: has `viewBox`, no `<image>`, no `<text>`.
- PNG: width, height, bit depth and color type from the file header, and file weight for the Play picture. Known file names are checked against their sizes: `play-icon-512.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`, `adaptive-foreground.png`, `adaptive-monochrome.png`, `adaptive-background.png`.
- ICO: whether it holds a 32 × 32 image.
- Manifest: 192 and 512 icons, a separate maskable icon, no `any maskable` on one file.
- HTML: the `favicon.ico` link has `sizes="32x32"`.
- A contrast ratio for two hex colors (`--contrast "#156165" "#FBFAF7"`). It cuts the number instead of rounding it, so it can show 0.01 less than the ratio in `brand-tokens.json`.

What it cannot check, and prints as `NOT TESTED`:

- how the mark looks at 16 px;
- safe zones, corners, shadows, clichés;
- whether a PNG is really sRGB when the file does not say;
- anything inside an `.icon` file, and the six Apple looks;
- anything on a device, an emulator or in a browser.

If Python cannot run, do the same checks by hand and write "script not run" in the report.

## The report

Save `logo-and-icon-report.md` with these parts, in this order:

1. **What was made**: the mark and each file, with paths.
2. **Inputs**: `brand-tokens.json` found or not; colors used; font licence result and whether a wordmark was allowed.
3. **Tool record**: tool, model, plan, terms link, date read. Any Recraft free-plan use, marked "ideas only".
4. **References**: the list from step 2, or "no reference check" and why.
5. **The ten gates**: one line each, passed, failed, not tested or not in scope, with the number or the reason.
6. **Look-alike search**: the table of what was searched and when, and any close matches. Then, word for word:

   > This is a first screen. It does not clear the mark. Before you spend money on the name or the mark, have a trademark professional search it.

7. **Copyright note**: no promise of protection; which parts were generated and which were made by hand; keep the dated files in `source/`.
8. **What the owner still has to do**: every "not tested" line with its steps.
9. **Not covered**: Mac, Apple Watch, Flutter.

The report says "ready" only when gates 1 to 8 passed and the owner has noted gates 9 and 10. Otherwise it says "not ready" and lists why.
