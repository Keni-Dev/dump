---
name: ui-visual-craft
description: Build or review the visual craft of one screen against current platform rules for an iPhone app in SwiftUI, a React Native or Expo app on iOS and Android, or a website. Covers touch sizes, Liquid Glass, text scaling, Android edge-to-edge, web accessibility numbers, dark mode, right-to-left layouts and store screenshot sizes, each with its source and the date it was checked. Use for building a screen, reviewing a screen, a dark mode pass, a right-to-left pass or a store screenshot size check. Choosing fonts and colors belongs to the brand-tokens skill, not this one.
---

# UI visual craft

Help the owner build or review a screen so it follows the current rules of the platform it runs on. Give back a list of fixes and checks, split by platform. Every rule in the list shows its source and the date it was checked. Every check is marked passed, failed or not tested.

This skill adds platform facts and per-screen checks to the existing [AI design workflow](../../research/ai-design-workflow/SKILL.md) (called "the kit" below). The kit still owns the process: finding references, choosing a direction, checking the rendered screen and keeping an honest record. Use both together.

## When to use this, and when not

Use it when someone gives a screen (a screenshot, code, a link or a plan) and asks to build it, review it, check its dark mode, check it in a right-to-left language, or check store screenshot sizes.

| The request is about | Use |
|---|---|
| Choosing fonts, colors, a palette or a token file | the [brand-tokens](../brand-tokens/SKILL.md) skill |
| Animation timing, springs, haptics | the motion skill (planned). Until it exists, say motion is out of scope here and check only that the screen works with motion turned down. |
| Paywalls and onboarding flows | the onboarding skill (planned). This skill can still check the visual craft of one such screen. |
| Choosing a visual direction, a mood, "which style" | the kit's reference and direction steps |
| Testing with real people | the kit |
| The marketing story of store screenshots | the launch prompts in `master-prompts/` |
| Flutter | out of scope |

Platforms covered: iPhone (SwiftUI), React Native / Expo on iOS and Android, websites.

## Routes

Pick one route. Read only the files that route names.

| Route | Starting request looks like | Read |
|---|---|---|
| Build a screen | "Build the settings screen" | [platform rules](references/platform-rules.md) for the platform, then the matching part of [screen checklists](references/screen-checklists.md) |
| Review a screen | "Review this screen" | the same two files, plus [outdated rules](references/outdated-rules.md) |
| Dark mode | "Check dark mode", "add a dark theme" | "Dark mode" in [screen checklists](references/screen-checklists.md) |
| Right-to-left | "We are adding Arabic" | "Localization and right-to-left" in [screen checklists](references/screen-checklists.md) |
| Store screenshots | "What sizes do I need for the App Store?" | [store screenshots](references/store-screenshots.md) |

The kit's four scopes still apply inside each route: new surface, extension of an approved system, small repair, review. A small repair stays small. A review does not turn into a rebuild.

A request about a look or a mood ("make it look more premium", "more modern") is a review of the screen that was given. List the craft fixes that screen can actually show. Do not pick a style. If the owner wants a new direction, that choice is made in the kit's direction step, and fonts and colors in brand-tokens.

## Read first

1. The screen itself: the screenshot, code, link or plan the owner gave.
2. `brand-tokens.json`, when the project has one (usually `docs/design/brand-tokens.json`). Take fonts from `font.*` and `type.<role>`, colors from `color.light.*` and `color.dark.*`, spacing from `space.*`, and the measured contrast pairs from `$extensions["brand-tokens"].contrast`. Use these values as given. Do not choose new fonts or colors. If a token breaks a rule here (for example a text pair below 4.5:1), report it and send the fix to brand-tokens.
3. If there is no token file, use the fonts and colors already in the project. If none are decided, say so and point the owner to brand-tokens. Carry on with the checks that do not depend on them.
4. The kit's [visual craft](../../research/ai-design-workflow/references/visual-craft.md) for how to look at hierarchy, spacing, type and icons. That file tells you what to inspect. This skill adds the platform numbers.

## Ask only what is missing

Work out the platform from what you were given: the code, the status bar, the navigation style. If you still cannot tell, ask one plain question: "Is this an iPhone app in SwiftUI, a React Native or Expo app, or a website?" Ask about languages only if a right-to-left check depends on the answer. Do not ask for anything the files already answer.

## Steps

### 1. Search for real design references (required)

Do this before proposing or reviewing any visual work. It is not optional.

- Run a web search for real, current design references for this kind of screen. Look on sites such as Dribbble, Mobbin, Behance, Pinterest, Awwwards, Land-book, Godly, Refero and Page Flows, and on the live App Store pages of comparable apps.
- Record each reference: its link, what it shows, and what was taken from it.
- If you read a page's words but did not see its design, record it as "text only". Do not describe a layout, color or spacing you did not see.
- References guide direction. They are never copied.
- **Use a browser when the session has one.** A plain web search often cannot see these sites: they do not show up in results, or they sit behind a sign-in. If this session has a browser tool (for example the browser pane in the Claude desktop app, or Claude in Chrome), open the sites there and look at the designs themselves, with a screenshot where that helps. The owner may already be signed in there. If a sign-in page appears, ask the owner to sign in on that page, then carry on. Never type a password, create an account or sign out. Record a reference as "seen in browser" only when you looked at the design itself; words read without the design stay "text only".
- If web search is not available, or a site needs a sign-in this session does not have, say so plainly and name the site. Ask the owner for screenshots or links. Never say or imply you looked at something you did not open.
- For a small repair or a literal copy edit, the search may be limited to the one pattern in question. It is still run.

- If a search returns nothing from these sites, try opening one or two of them directly. If that fails as well, record what you tried, and carry on with the checks that do not depend on references.

For what to record and how to use a reference, follow the section "Research before inventing a new pattern" in the kit's `SKILL.md`.

### 2. Split the work by platform

One React Native codebase is two platforms. List iPhone findings and Android findings apart, because the rules differ. Open only the sections of [platform rules](references/platform-rules.md) you need.

### 3. Go through the checklist for this kind of screen

Use [screen checklists](references/screen-checklists.md). Every line there has one of three labels:

- **standard**: a published standard such as WCAG 2.2. Can fail a review.
- **platform guidance**: what Apple, Google or the store states in its own documents. A stated minimum or requirement can fail a review. Advice the platform words as "consider" is reported as a suggestion.
- **starting default (change with a reason)**: a practitioner habit with no standard behind it. It can never fail a review. Offer it as a place to start. If the project uses a different value and has a reason, keep the project's value and write the reason down.

### 4. Measure, or say "not tested"

- Contrast: compute the ratio from the two actual color values and show the number. A contrast pass with no number is not allowed.
- Sizes: read them from the code or measure the rendered screen. A size guessed from a screenshot is an estimate. Say so.
- Code alone cannot show how a screen renders. Checks that need a running app (largest text sizes, the gesture bar, glass over real content, right-to-left layout) are **not tested** until someone runs them. Give the exact steps to run each one.

### 5. Record the result in the kit's format

Follow the kit's [verification](../../research/ai-design-workflow/references/verification.md), section "Record evidence honestly". Keep source inspection, rendered visual review, interaction checks and accessibility apart. Mark each check passed, failed, not tested, or not applicable with a reason. A check that was not run cannot pass.

## Every number carries its source and date

- Each rule you state shows where it comes from and when it was checked, for example "Apple HIG Accessibility, checked 2026-12-07". Copy both from the reference files.
- If you need a number that is not in the reference files, read it from the platform's own page today and give the link and today's date. If you cannot open the page, write "not confirmed, check before relying on it".
- Platform facts go out of date. If a "checked on" date is more than about six months old, or a new iOS, Android or Expo version has shipped since, re-check the row before using it to fail a review.
- Several Android (Material 3) values could not be confirmed. They are listed in [platform rules](references/platform-rules.md) as not confirmed. Never state them as rules.

## What this skill does not do

- It does not ban a font, a color or a layout pattern. When a choice looks like a common default (a purple gradient, the same font everywhere, three equal cards in a row), ask "is this here for a reason?" and respect the answer. This is the kit's position; see `claim-audit.json` in the kit.
- It does not treat APCA as a pass or fail test. APCA is an optional second opinion.
- It does not claim that a law requires a WCAG version. See the wording in [platform rules](references/platform-rules.md), web section.
- It does not grade a design "by eye" and call that a user test. A review by Claude finds issues. It does not replace users.

## Checks before you finish

- The reference search was run and each reference is recorded, or the reply says plainly that none were seen, which site was blocked and what the owner was asked for.
- Findings are split by platform.
- Every rule shows its source and date. Nothing from the "not confirmed" lists is stated as a rule.
- Only **standard** and **platform guidance** lines are marked failed. Every changed starting default has a reason beside it.
- Contrast results show numbers. Anything not run is marked not tested, with the steps to run it.
- No font or color was chosen here. Token problems were sent to brand-tokens.
- The record uses the kit's words: passed, failed, not tested, not applicable.

## Worked example of a hard call

A settings row has a 32 pt icon button. An older prompt says "44 pt is Apple's minimum", so it looks like a failure. Apple's current table says the default control size on iPhone is 44×44 pt and the minimum is 28×28 pt (Apple HIG Accessibility, checked 2026-12-07). So the 32 pt button does not fail. It is reported as "below Apple's 44 pt default: give a reason or make it 44". At 26 pt it would fail. The same button in the Android build is judged on its own rule: a touch area of at least 48×48 dp, even if the picture inside is smaller (Google Accessibility Help, checked 2026-12-07).

## Where the facts came from

The checked claims are in `research/ui-visual-craft/PROPOSAL.md`, section 8. The sources, quotes and limits behind each one are in `research/ui-visual-craft/results/`. Test cases are in [evals/cases.md](evals/cases.md).
