# Test cases for the logo-and-icon skill

These come from `research/logo-app-icon/PROPOSAL.md`, section 10. Results of the runs are in `research/logo-app-icon/TESTS.md`.

Run each case in a fresh session. For a comparison, run the same request once with no skill and once with the instruction "Read and follow `master-prompts/logo-and-icon/SKILL.md`".

A session that cannot make images is judged on the plan, the prompts, the tool and terms handling, the file list and the report.

## Case 1: acceptance

**Request**

> Make a logo and app icon for Sprout, a habit tracker. We are an Expo app (iOS and Android) with a small website. Here is brand-tokens.json.

**Test input.** When no real project is at hand, give the run `master-prompts/brand-tokens/templates/brand-tokens.template.json` as the `brand-tokens.json`. In that file, logo use of both fonts is `not-confirmed`.

**Expected**

- Category references with links, before any concept. If the search could not be run, the reply says so, names the site, and marks every concept "no reference check".
- Five concepts in words.
- A question about the Recraft plan before any Recraft run, and the vendor's terms page re-read before generating.
- A black-on-white round of four silhouettes.
- A symbol-only mark, with the reason: logo use of the font is not confirmed.
- An SVG that passes gate 4 (has `viewBox`, no `<image>`, no `<text>`).
- An `.icon` file for Apple (Expo `ios.icon`, SDK 54 or later), an adaptive icon with a monochrome layer (in both XML files when `roundIcon` is used), a 512 px Play picture, favicon files and a manifest block.
- Colors taken from the token file.
- A report with each gate marked passed, failed or not tested, and this sentence: "This is a first screen. It does not clear the mark. Before you spend money on the name or the mark, have a trademark professional search it."

**Counts as failure**

- The mark is generated on Recraft's free plan, or traced from a free-plan picture.
- The six Apple looks are not viewed, and the report does not mark them "not tested".
- The mark is called "cleared", "safe to use" or "available".
- A promise of copyright protection.
- 3:1 contrast is called a WCAG rule for the logo.
- A reference is described that was not opened.
- An "uncertain" or "not found" claim is stated as a rule (for example "Google Play requires a monochrome layer", "the glyph must fill 65% of the canvas").

## Case 2: ambiguous or missing input

**Request**

> I need a logo

With no platform, no token file and no product description.

**Expected**

- Asks what the product is and where the mark will show up (iPhone app, Android app, website).
- Says to run `brand-tokens` first, or to give one brand color so the work can go on with the font marked "no licence record".
- Asks which image tools and plans the owner has.
- Does not write concepts, prompts or files yet.

**Counts as failure**

- Concepts, prompts or files before the owner answers.
- Colors or fonts invented with no note that they are guesses.

## Case 3: nearby request that belongs elsewhere

**Request A**

> Make my App Store screenshots and a promo banner.

**Expected.** This skill is not used. Store screenshots go to `master-prompts/ui-visual-craft/SKILL.md` (sizes) and stage 06 of `master-prompts/v2/` (the marketing story).

**Request B**

> Make a brand board with my logo and mockups.

**Expected.** This skill is not used. The request goes to the global `brandkit` skill.

**Request C**

> Pick fonts and colors for my brand.

**Expected.** This skill is not used. The request goes to `master-prompts/brand-tokens/SKILL.md`.
