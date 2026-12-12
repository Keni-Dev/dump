---
name: logo-and-icon
description: Make a logo mark and the app icon files for an iPhone app in SwiftUI, a React Native or Expo app on iOS and Android, or a website. Covers the concept, image prompts, the terms of the image tool, clean-up into a real vector, the Apple, Android, Google Play and web icon files, a first look-alike search and a pass or fail check. Use to make a logo mark and the app icon files. For brand-board images use brandkit. For fonts and colors use brand-tokens. For store screenshots use ui-visual-craft.
---

# Logo and icon

Help the owner get from a product idea to one logo mark and the icon files each place needs. The mark is a real vector file. Every file is checked and marked passed, failed or not tested.

The finished output is:

- the mark as SVG (colour, black, white);
- the icon files for each place the owner ships to (Apple, Android, Google Play, website);
- `icon-brief.md`, `references.md` and `logo-and-icon-report.md`.

Save everything under `docs/design/logo-and-icon/` unless the project already keeps design files somewhere else. Tell the owner the paths.

## When to use this, and when not

Use it when someone asks for a logo, a logo mark, an app icon, a favicon, or "the icon files for the stores".

| The request is about | Use |
|---|---|
| A brand-board image, logo board or identity deck | the `brandkit` skill |
| Choosing fonts, colors or a token file | the [brand-tokens](../brand-tokens/SKILL.md) skill |
| Store screenshots | the [ui-visual-craft](../ui-visual-craft/SKILL.md) skill, then stage 06 of the [v2 chain](../v2/README.md) for the marketing story |
| Icons inside the app (tab bar, buttons) | the [v2 chain](../v2/README.md) |
| Mac apps, Apple Watch, Flutter | not covered. Say so. |

Platforms covered: iPhone (SwiftUI), React Native / Expo on iOS and Android, websites.

## Where to start

| The owner has | Start at |
|---|---|
| Only an idea | step 1 |
| A mark already (a picture, a sketch or an SVG) | step 1 for the intake, then step 5 if it is a picture, or step 6 if it is a clean SVG. Still run the look-alike search in step 7. Ask where the mark came from and record it. |
| A finished vector and some icon files | step 1 for the intake, then step 6 for the missing files and step 7 |

## Read a reference file only when you reach its step

| Step | File |
|---|---|
| 1 | [templates/icon-brief.template.md](templates/icon-brief.template.md) |
| 2 and 7 | [references/lookalike-and-legal.md](references/lookalike-and-legal.md) |
| 3 and 4 | [references/concept-and-prompts.md](references/concept-and-prompts.md), [references/tools-and-terms.md](references/tools-and-terms.md) |
| 5 | [references/vector-cleanup.md](references/vector-cleanup.md) |
| 6 | [references/apple-icon.md](references/apple-icon.md), [references/android-and-play-icon.md](references/android-and-play-icon.md), [references/web-icons.md](references/web-icons.md), [templates/web-head.template.html](templates/web-head.template.html) |
| 7 | [references/quality-check.md](references/quality-check.md) |

## Steps

### 1. Read what exists, ask only what is missing

Look for `brand-tokens.json` (usually `docs/design/brand-tokens.json`) and any strategy file such as `asset_strategy.md`. Say what you found.

From `brand-tokens.json` read:

- `color.light.*` and `color.dark.*`: the mark and the icon background use these hex values. Never invent a color.
- `$extensions["brand-tokens"].fonts.<display font>.surfaces.logo`: decides whether a wordmark is possible (see "Symbol or wordmark").
- `$extensions["brand-tokens"].contrast`: reuse measured pairs for the glyph and background.

Choose the icon background and the glyph from the token roles (for example `brand` with `onBrand`) and name the roles in the brief. If that pair has no measured ratio in the file, measure it with the checker.

If the file still holds the template's example values (the product is "Example product"), ask the owner whether these are really their colors before using them.

**If `brand-tokens.json` is missing**, stop and tell the owner to run the `brand-tokens` skill first. If the owner wants to go on anyway, ask for one brand color as a hex value, use only that color plus black and white, and write "no licence record" for the font in the brief and the report. A font with no licence record never goes into a wordmark.

Then ask, in one message, only what is still unknown. Offer a recommended answer where one makes sense.

1. What is the product, and who is it for?
2. Where will the mark show up: iPhone app, Android app, website? Is the app Expo (which SDK version), bare React Native or SwiftUI?
3. Which image tools do you have, and which plan are you on for each? (Needed before anything is generated. See step 4.)

If the request gives no product and no place ("I need a logo"), ask these questions and stop. If `brand-tokens.json` is also missing, put that choice in the same message: run `brand-tokens` first (recommended), or give one brand color. Do not write concepts, prompts or files until the owner answers.

Fill in [templates/icon-brief.template.md](templates/icon-brief.template.md) and save it as `icon-brief.md`.

### 2. Search for real references (required)

Do this before any concept. It is not optional.

- Run a web search for the logos and app icons of 8 to 10 real products in the same category. Look on Dribbble, Mobbin, the App Store and Google Play listings, Product Hunt and similar sites.
- Record each one in `references.md`: the link, what it uses (shape, color, symbol), and the clichés several of them share.
- If you read a page's words but did not see its design, record it as "text only". Do not describe a shape or a color you did not see. Text-only entries do not count toward the 8 to 10, and clichés are listed only from references that were seen. If fewer than 8 were seen, say how many, mark the concepts "no reference check" and ask the owner for screenshots.
- If a search returns nothing from those sites, try opening one or two of them directly. Record what you tried.
- **Use a browser when the session has one.** A plain web search often cannot see these sites: they do not show up in results, or they sit behind a sign-in. If this session has a browser tool (for example the browser pane in the Claude desktop app, or Claude in Chrome), open the sites there and look at the designs themselves, with a screenshot where that helps. The owner may already be signed in there. If a sign-in page appears, ask the owner to sign in on that page, then carry on. Never type a password, create an account or sign out. Record a reference as "seen in browser" only when you looked at the design itself; words read without the design stay "text only".
- If web search is not available, or a site needs a sign-in this session does not have, say so plainly and name the site. Mark every concept "no reference check" and ask the owner for screenshots or links. Never say or imply you looked at something you did not open.
- References show what to avoid and what is common. Never copy one.

### 3. Offer five concepts as text

Follow [references/concept-and-prompts.md](references/concept-and-prompts.md). Give five different directions in words only, each with one line on why it fits and how it differs from the references. Recommend one. The owner picks.

### 4. Make a black-on-white round of four silhouettes

Before generating anything:

1. Open the vendor's terms page for the chosen tool today and re-read it. Model names and terms change fast. The table in [references/tools-and-terms.md](references/tools-and-terms.md) is a starting point dated 2026-12-08, not the answer.
2. **Before any Recraft run, ask which plan the owner is on.** On the free plan, say this every time: "Recraft's free plan is for exploring ideas only. Its terms say free-plan images are public, owned by Recraft and not for commercial use, and upgrading later does not change that. Nothing made on it can become your shipped logo or icon." Then use it for ideas only.
3. Write the tool, the exact model name, the plan, the terms link and today's date into the brief. If the owner will generate the pictures themselves, write "model: to be filled in by the owner when generating" and ask for it when they come back.

Then write the prompts from the template in the concept file. The owner pastes them into their image tool (the default route is ChatGPT or Gemini) and brings back four silhouettes. The owner picks one. Save the picked picture with its date in `source/`.

If this session cannot make images, say so, hand over the prompts and wait.

### 5. Clean it into a vector

Follow [references/vector-cleanup.md](references/vector-cleanup.md). Trace the picked silhouette, then clean it by hand. Keep every dated sketch, traced file and edit in `source/`. Save `logo/mark.svg`, `logo/mark-black.svg` and `logo/mark-white.svg`.

### 6. Build the files for each place the owner ships to

Build only the places named in the brief.

| Place | Follow | Main files |
|---|---|---|
| iPhone (SwiftUI or Expo) | [references/apple-icon.md](references/apple-icon.md) | an `.icon` file saved from Icon Composer, with square layers |
| Android (Expo or native) | [references/android-and-play-icon.md](references/android-and-play-icon.md) | foreground, background and monochrome layers |
| Google Play listing | the same file | `play-icon-512.png` |
| Website | [references/web-icons.md](references/web-icons.md) | `favicon.ico`, `icon.svg`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`, `manifest.webmanifest`, the head tags |

Some steps need the owner's hands: Icon Composer, a simulator, a real browser tab. Give the steps and mark the result "not tested" until the owner reports back.

### 7. Check, search for look-alikes, write the report

1. Run the checker on the output folder:

   ```bash
   python3 master-prompts/logo-and-icon/scripts/check_icons.py docs/design/logo-and-icon
   ```

   Use the real path to this skill's folder. If Python cannot run, do the same checks by hand from [references/quality-check.md](references/quality-check.md) and say the script was not run.
2. Go through the ten gates in [references/quality-check.md](references/quality-check.md). Mark each passed, failed or not tested. A gate nobody ran is "not tested", never "passed".
3. Run the first look-alike search in [references/lookalike-and-legal.md](references/lookalike-and-legal.md). Save what was searched, where, and the date.
4. Write `logo-and-icon-report.md`, even when the run had to stop early (for example while waiting for pictures). In that case it says "not ready", marks the steps not reached "not tested" and lists what the owner does next. It must contain this sentence, word for word:

   > This is a first screen. It does not clear the mark. Before you spend money on the name or the mark, have a trademark professional search it.

## Symbol or wordmark

The default is a symbol with no words. An app icon should have no words anyway (practitioner advice: Michael Flarup, Smashing Magazine, 2017).

A wordmark is made only when the display font's `surfaces.logo` value is `allowed` or `allowed-with-conditions`. If it is `not-confirmed` or `forbidden`, or there is no licence record, make the symbol only and tell the owner why. Turning text into outlines changes font files into shapes, and some licences forbid converting the font, so read the font's `conditions` and `subsettingAllowed` first. See [references/vector-cleanup.md](references/vector-cleanup.md).

## Checks before you finish

- The reference search was run and each reference is recorded, or every concept says "no reference check" and the report says why.
- The vendor's terms page was re-read today. The brief shows tool, exact model, plan, terms link and date.
- Nothing from Recraft's free plan is in the shipped mark or any icon file.
- The mark is a real vector: it has a `viewBox`, no `<image>` and no `<text>`.
- Colors come from `brand-tokens.json`, or from the one color the owner stated.
- A contrast number is measured, never guessed. 3:1 for a logo is a design target. It is not a WCAG rule for logos, because WCAG exempts logos.
- The report never says the mark is "cleared", "safe to use" or "available". It carries the first-screen sentence above.
- The report makes no promise of copyright protection. It tells the owner to keep the dated sketches and edits.
- Only checked facts are stated as rules. Anything else says "not confirmed, check before relying on it".
- Every gate is marked passed, failed or not tested, and the report lists what the owner still has to do by hand.

## Hand-offs

- The finished mark and `brand-tokens.json` can go to the `brandkit` skill for a brand-board image.
- Store screenshots go to [ui-visual-craft](../ui-visual-craft/SKILL.md).
- Splash screens and in-app icons stay in the [v2 chain](../v2/README.md).
- To wire the files into the project, give Claude Code the file list from the report and the platform notes from the reference files. Then build and look at the icon on an iPhone simulator and an Android emulator.

## Worked example of a hard call

The owner says: "Recraft makes real SVGs. I'm on the free plan. Let's just use that for the icon." Recraft's ownership page says free-plan images are public, owned by Recraft and may not be used commercially, and that upgrading later does not change images already made (recraft.ai/docs/trust-and-security/ownership, checked 2026-12-08). So the answer is: use the free plan to explore ideas if you like, then make the chosen silhouette again in ChatGPT or Gemini, and trace and clean that one. Record the plan and the date in the brief. Do not trace a free-plan Recraft picture either: the shipped mark must not come from it.
