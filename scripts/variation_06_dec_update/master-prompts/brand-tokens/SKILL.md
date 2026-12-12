---
name: brand-tokens
description: Choose a brand's fonts and colors, check each font's licence and each color pair's contrast, and write the token file (brand-tokens.json plus a short summary) for an iPhone app in SwiftUI, a React Native or Expo app, or a website. Use for choosing fonts and colors and writing the token file. For brand-board images, logo boards or identity decks, use the brandkit skill instead.
---

# Brand tokens

Help the owner pick one font pairing and one light and dark color palette, then write them to a file that other tools can read. Every font in the file has a licence record. Every color pair in the file has a measured contrast ratio.

The finished output is two files:

- `brand-tokens.json`: the fonts, text sizes, colors and spacing, with the licence records and contrast results inside it.
- `brand-tokens.md`: one page in plain words that says what was chosen, why, and what was not checked.

## When to use this, and when not

Use it when someone asks for fonts, colors, a palette, a type scale, a brand kit as tokens, or a token file.

| The request is about | Use |
|---|---|
| A brand-board image, logo board or identity deck | the `brandkit` skill |
| Motion, haptics, sound, microcopy, icons | the design chain in [v2](../v2/README.md) |
| Judging type, color and spacing on a finished screen | the [AI design workflow](../../research/ai-design-workflow/SKILL.md) |

This skill covers iPhone (SwiftUI), React Native / Expo and websites. It suggests free fonts only: fonts under the SIL Open Font License (OFL) and Fontshare's free licence.

## Read first

1. Look in the project for anything that already fixes a choice: an existing `brand-tokens.json`, a strategy file such as `emotional_strategy.md`, a Tailwind or theme file, an asset catalog, brand colors or fonts the owner already uses. Say what you found. An approved font or color stays unless the owner asks to change it.
2. Open a reference file only when you reach the step that needs it:

| Step | File |
|---|---|
| Any font choice | [references/font-licences.md](references/font-licences.md) |
| Offering pairings | [references/pairings.md](references/pairings.md) |
| Building and checking colors | [references/color-and-contrast.md](references/color-and-contrast.md) |
| Notes for SwiftUI, Expo or the web | [references/platform-handoff.md](references/platform-handoff.md) |
| Writing the output | [templates/brand-tokens.template.json](templates/brand-tokens.template.json), [templates/brand-tokens.summary.md](templates/brand-tokens.summary.md) |

## Ask only what is missing

Ask at most these six questions, in one message, and skip any the request or the project already answers. Offer a recommended answer for each so the owner can reply "go with your picks".

1. What is the product, and who is it for?
2. Where will it run: iPhone app, React Native / Expo app, website, or more than one?
3. What should it feel like? Three words are enough. What should it not feel like?
4. Which is the main look: light or dark? (Both are always delivered.)
5. Will it launch in any language that does not use the Latin alphabet, such as Arabic, Chinese, Japanese or Russian?
6. Are there fonts or colors you already use and want to keep?

If the owner cannot answer right now, state the answer you assumed for each question, carry on, and list the assumptions at the top of the summary.

Do not ask about paid fonts. If the owner names one, follow "When the owner names a paid font" below.

## Steps

### 1. Search for real design references (required)

Do this before proposing any font or color. It is not optional.

- Run a web search for real, current design references for this kind of product. Look on sites such as Dribbble, Mobbin, Behance, Pinterest, Awwwards, Land-book, Godly and Refero, and on the live App Store pages of comparable apps.
- Collect at least three references from at least two different places. Include one live, shipped product when one exists.
- Record each reference: its link, what it shows, and what direction you took from it.
- If you could read a page's words but could not see its design, record it as "text only". Do not describe colors, fonts or layout you did not see.
- References guide direction. Never copy a palette, a font choice or a layout from one.
- **Use a browser when the session has one.** A plain web search often cannot see these sites: they do not show up in results, or they sit behind a sign-in. If this session has a browser tool (for example the browser pane in the Claude desktop app, or Claude in Chrome), open the sites there and look at the designs themselves, with a screenshot where that helps. The owner may already be signed in there. If a sign-in page appears, ask the owner to sign in on that page, then carry on. Never type a password, create an account or sign out. Record a reference as "seen in browser" only when you looked at the design itself; words read without the design stay "text only".
- If web search is not available, or a site needs a sign-in this session does not have, say so plainly and name the site. Ask the owner for screenshots or links. Never say or imply you looked at something you did not open. If the owner says to go on without references, go on, and record "no references seen" in both output files.

### 2. Offer two or three pairings

Start from [references/pairings.md](references/pairings.md) and what the references showed. For each pairing give:

- the display font and the body font, and one line on the feeling;
- the licence for each place it will be used: app, website, logo;
- anything not confirmed, in those words.

Recommend one and say why in a sentence. If a launch language needs another script, check the font's own page for that script before offering it. If you cannot open the page, say the coverage is not confirmed.

A font that is not in the pairings file needs its licence read from its source today, following [references/font-licences.md](references/font-licences.md). A font whose licence you could not read is not offered.

### 3. Build the palette

Follow [references/color-and-contrast.md](references/color-and-contrast.md). Work in OKLCH and write a hex value beside every color. Build tinted neutrals, one brand color, one accent and three status colors. Design the dark palette for itself; do not invert the light one.

### 4. Flag common style tells, do not ban them

Some choices show up very often in generated sites, according to design critics. This is opinion, not measurement. Examples: Space Grotesk, Instrument Serif, a terracotta accent near #D97757, one italic word in a headline. If the plan includes one, tell the owner it is common and ask whether it is chosen on purpose. Then respect the answer. Popularity alone is never a reason to drop an approved font or color. Record each flagged choice the owner kept in `styleFlags`.

### 5. Write the two files

Copy the shape of [templates/brand-tokens.template.json](templates/brand-tokens.template.json) exactly and replace its values. Save to `docs/design/brand-tokens.json` and `docs/design/brand-tokens.md` unless the project already keeps design files somewhere else. Tell the owner the paths.

### 6. Run the checker

```bash
python3 master-prompts/brand-tokens/scripts/check_tokens.py docs/design/brand-tokens.json
```

Use the real path to this skill's folder. The checker computes every contrast ratio from the hex values and checks every font has a licence record. If it fails, fix the colors or the records and run it again. Copy the measured ratios into the summary. If Python cannot run, compute each ratio with the formula in [references/color-and-contrast.md](references/color-and-contrast.md), show the working, and say the script was not run.

### 7. Add the platform notes

For each platform the owner named, add the short notes from [references/platform-handoff.md](references/platform-handoff.md) to the summary. Text sizes are base sizes that grow with the user's text-size setting. Never hand over fixed text sizes for a phone app.

## When the owner names a paid font

This skill does not recommend paid fonts, and it does not handle price tiers. When the owner asks for one (for example "Use Söhne"):

1. Ask where the font will be used (app, website, logo) and whether they plan to buy a licence.
2. Explain that paid foundries usually sell a separate licence for each kind of use, so a website licence does not cover an app. Pangram Pangram's FAQ says so for its fonts (pangrampangram.com/pages/faq, checked 2026-12-07). Other foundries' terms were not checked: the owner must read that foundry's licence page.
3. Offer one free font with a similar feel from the pairings file, with its licence.
4. If they still want the paid font, write it into the token file with `"status": "pending licence"` and every surface as `not-confirmed`. Use the free alternative or the system font as the working font: the working font goes first in `font.display` and `font.body`, and the paid font appears only as a licence record, with `"workingFont"` naming its stand-in and `"subsettingAllowed": false`. Keep the paid font's files, including trial files, out of the project until the owner has a licence receipt.

## The shape later skills rely on

The logo skill and the UI skill read `brand-tokens.json`. These paths are stable. Do not rename or remove them:

- `color.light.*` and `color.dark.*` with the same role names in both: `background`, `surface`, `text`, `textMuted`, `border`, `controlBorder`, `brand`, `onBrand`, `accent`, `success`, `warning`, `danger`. Each value has `colorSpace`, `components`, `alpha` and `hex`.
- `font.display` and `font.body` (and `font.mono` when used): a list with the font in use first and fallbacks after it. A font that is still "pending licence" is never in this list.
- `type.<role>` for `display`, `title`, `heading`, `body`, `small`, `caption`: `family`, `size`, `sizeWeb`, `weight`, `lineHeight`, and the iPhone text style it scales with.
- `space.*`.
- `$extensions["brand-tokens"]`: `schemaVersion`, `platforms`, `fonts` (one licence record per font), `contrast` (the measured pairs), `references`, `styleFlags`, `notChecked`.

Extra roles may be added. If a stable path must change, raise `schemaVersion` and say so in the summary.

## Checks before you finish

- The reference search was run and each reference is recorded, or the files say plainly that none were seen and why.
- Every font has a licence record with app, website and logo filled in, a subsetting answer, a source and the date checked. Anything not confirmed says "not confirmed, check before relying on it".
- No advice anywhere to subset or convert a Fontshare closed-source font.
- No Apple system font file (SF Pro, New York) is bundled or hosted. The system font is called by name.
- `check_tokens.py` passed, and the summary shows the measured ratios. No contrast claim is made without a number.
- APCA, if shown at all, is labelled advisory. It is never a requirement.
- Phone text sizes are base sizes tied to a text style. The summary tells the owner to test at the largest text sizes.
- Dated facts carry their source and the date checked.
- The summary lists what was not checked.

## Worked example of a hard call

The owner wants Satoshi and also wants a settings screen where users pick the app's font. Satoshi is listed as a Fontshare closed-source font. That licence allows bundling it in the app, and forbids offering it for users to select in an app (fontshare.com/licenses/itf-ffl, section 02, checked 2026-12-07). So: Satoshi may be the app's own font, and it may not be one of the choices in that picker. Say this before writing the file, and record it in the font's `conditions`.
