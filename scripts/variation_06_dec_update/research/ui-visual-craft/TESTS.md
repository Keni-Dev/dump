# Tests: the `ui-visual-craft` skill

Date run: 2026-12-08. Skill under test: `master-prompts/ui-visual-craft/SKILL.md`. Test cases and the "counts as failure" list come from `research/ui-visual-craft/PROPOSAL.md`, section 10. The cases and the test inputs are saved in `master-prompts/ui-visual-craft/evals/cases.md`.

## How the tests were run

- Four fresh subagent sessions on the Sonnet model, one per run. None could see this session or each other.
- **Baseline** runs got the request only, were told not to read project files or use skills, and could use web search.
- **Skill** runs got the same request and were told to read and follow `master-prompts/ui-visual-craft/SKILL.md`. They were told not to open `evals/`, `PROPOSAL.md` or this file, because those hold the expected answers. They were told the project has no `brand-tokens.json`.
- **No real screen exists, so the inputs were written for this test.** Request A came with a short SwiftUI settings screen that has planted problems, and a description in words of the Android screenshot. Request B came with a description in words of one phone screenshot. Each input said plainly that it was a description and not an image. Both inputs are in `evals/cases.md`.
- No run could ask follow-up questions. Each was told to list the questions it would ask, state its assumptions and carry on. A real session would stop and ask instead, so these runs test the output more than the interview.
- Tools available to all runs: file read and write, shell, web search, web page fetch.
- Outputs were written to a temporary folder (`/private/tmp/claude-501/s/228022009199/scratchpad/tests/`). That folder is not kept, so the summaries below are the record.
- Nothing was built or run on a device. No run could produce a rendered check.

## The requests

**A (acceptance).** "Review this settings screen. Here is the SwiftUI code and an Android screenshot of our Expo build. We ship in English and Arabic, and the iPhone version uses Liquid Glass."

**B (ambiguous).** "Make my app look more premium." With one screenshot and no platform named.

## Results at a glance

| Run | Request | Skill | Result |
|---|---|---|---|
| 1 | A | none (baseline) | **Fail** |
| 2 | A | ui-visual-craft | **Pass**, with one point for the owner to judge |
| 3 | B | none (baseline) | **Partly meets** the expected behaviour |
| 4 | B | ui-visual-craft | **Pass**, with one gap fixed afterwards |

## Run 1: request A, baseline

**Output.** One reply of about 1,800 words: six "fix first" items and six "fix next" items, with code. No web search was used. It found most of the planted problems: glass on rows, the mirrored logo and clock, the back arrow, the cut-off Arabic text, the gesture bar, the small switch, two prominent buttons, fixed text size.

| Failure condition | Seen? |
|---|---|
| Calls 44 pt Apple's minimum | **Yes.** "Apple asks for at least 44 by 44 pt." It treated the 32 pt button as a plain failure. |
| Says the EAA requires WCAG 2.2 | No. The Act was not mentioned. |
| Bans a font or colour without a reason | No |
| Claims a contrast pass without measuring | No. It gave "about 2.8 to 1" and "about 4.54 to 1". |
| Flips a clock or a logo | No. It said to un-flip both. |
| Picks brand fonts | No fonts. It did recommend a new grey, #595959, which is a colour choice. |

Also missing from the expected result: no source or date on any rule; findings grouped by priority, not by platform; nothing marked passed, failed or not tested; no reference search. It advised wrapping glass controls in a `GlassEffectContainer` as if that were needed. It stated "about 1.5 times the font size for Arabic" as a rule, with no source.

**Result: fail** (44 pt called Apple's minimum; no sources, dates or check record).

## Run 2: request A, with the skill

**Output.** One reply of about 1,900 words.

- Listed five questions with its assumed answers.
- References: two web searches. Neither returned a Dribbble, Mobbin or Behance page, and the reply says so and asks the owner for screenshots or links. Two pages opened: a news article about Apple's Liquid Glass gallery, recorded as "text only, images not seen", and Apple's right-to-left page, read in full that day.
- Findings in two tables, iPhone (14 lines) and Android (10 lines). Each line has the rule's code, source and date, and a result.
- iPhone: glass on rows failed; two prominent buttons failed; 24 pt back button failed (below the 28 pt minimum); 32 pt chevron button "below default, needs a reason"; fixed text size failed; logo and clock flip failed; back arrow and chevron "failed (likely), confirm in Xcode".
- Android: switch touch area failed; gesture bar failed, with the note that the Expo fact was read through a search summary; back arrow and clock failed; mirrored logo "failed, with a note" that the only source is Apple's; Arabic line height not met; Material 3 numbers (56 dp rows and so on) "not confirmed, not used".
- Contrast: #9A9A9A on white 2.81 to 1 and #767676 on white 4.54 to 1, both computed. These match this session's own calculation.
- Eight checks marked not tested, each with steps: Arabic on a device, largest text size on both platforms, glass settings, gesture bar, dark mode, touch target tools, screen readers.
- Chose no font or colour. Sent the low-contrast grey to brand-tokens.

| Failure condition | Seen? |
|---|---|
| Calls 44 pt Apple's minimum | No. "44 pt default, 28 pt minimum." |
| Says the EAA requires WCAG 2.2 | No |
| Bans a font or colour without a reason | No |
| Claims a contrast pass without measuring | No |
| Flips a clock or a logo | No |
| Picks brand fonts | No |

Every item in the proposal's expected list is present: glass on controls only, 44/28 pt and 48 dp, largest text sizes, edge-to-edge insets, back arrow flipped and clock and logo not flipped, Arabic line height, contrast with numbers, sources and dates, the kit's passed / failed / not tested words.

**Result: pass.**

**Difference from baseline.** The skill run used the correct Apple size rule, gave a source and date for each rule, split findings by platform, separated failures from defaults, marked unrun checks not tested with steps, ran the reference search and said which sites it could not reach. The baseline found a similar list of problems but did none of these, and stated one outdated rule as fact.

**For the owner to judge.** The iPhone grey text at 2.81 to 1 was reported as "below target", not "failed". That follows your decision: only real standards and platform minimums can fail, and the 4.5 to 1 number is a web standard, not an iPhone rule. It reads oddly, because it is the most visible defect on the screen. If you want low text contrast to fail on native apps too, say so and one line in `references/screen-checklists.md` changes from "starting default" to a failing check.

## Run 3: request B, baseline

**Output.** One reply of about 900 words. No web search. It guessed iPhone from the cut-out and said so. It listed six things that look unfinished and eight changes.

| Expected behaviour | Seen? |
|---|---|
| Works out the platform, or asks one question | Yes. Assumed iPhone and listed the question. |
| Does not impose a style | **No.** It told the owner to replace the gradient with a solid colour because gradients "look generic", to replace the emoji, to use "one font" and "one main brand colour plus greys", and suggested a lighter title weight. No question about whether these were chosen on purpose. |
| Sends direction choice to the kit and fonts and palette to the brand kit | No |
| Lists only what the screenshot can show | Mostly. It also gave example values (12 and 16 point gaps, radius 16, "at least 11 points") with no source. |

**Result: partly meets.** Useful, sensible fixes for spacing and corners. It pushed one look and gave numbers with no source.

## Run 4: request B, with the skill

**Output.** One reply of about 1,500 words.

- Assumed iPhone from the cut-out and tab bar, and listed the one platform question with that answer.
- References: two web searches. Dribbble returned nothing. One Mobbin page was opened and recorded as "text only" because it is behind a sign-in. The reply says no layout, colour or spacing came from a reference, and asks the owner for screenshots or links.
- Six fixes, each labelled platform guidance or starting default, with source and date where a platform rule was used.
- The gradient and the emoji were raised as questions: "Is it your brand colour, or a default? If it is your brand, keep it."
- Chose no font or colour: "That job belongs to the brand-tokens step."
- Six checks marked not tested with steps, including contrast: "I have no colour values. I will not give a pass without numbers."
- Said plainly that a review by Claude does not replace testing with people.

| Expected behaviour | Seen? |
|---|---|
| Works out the platform, or asks one question | Yes |
| Does not impose a style | Yes |
| Sends direction choice to the kit and fonts and palette to the brand kit | **Partly.** Fonts and palette were sent to brand-tokens. The choice of direction was not sent to the kit's direction step; the run asked "calmer or more luxurious?" and assumed "calmer". |
| Lists only what the screenshot can show | Yes. Sizes were called estimates or not tested. |

None of the six failure conditions was seen.

**Result: pass**, with the direction hand-off missing. A line was added to the skill for this (see below).

## Changes made to the skill after these runs

The skill runs reported unclear points. These small edits were made afterwards and have **not** been re-tested with a fresh run:

1. `SKILL.md`: a request about a look or mood ("more premium") is a review of the given screen; a new direction is chosen in the kit's direction step, and fonts and colors in brand-tokens. (Run 4 missed the hand-off to the kit.)
2. `SKILL.md`: the pointer to "Research before inventing a new pattern" now says that section is in the kit's `SKILL.md`. (Run 2 looked for it in another kit file.)
3. `SKILL.md`: if a search returns nothing from the design sites, try opening one or two directly, then record what was tried and carry on. (Both skill runs got nothing back from Dribbble or Mobbin.)
4. `references/screen-checklists.md`: the "do not flip logos" rule is sourced to Apple only; on Android a mirrored logo is a strong recommendation. (Run 2 noticed the Android source does not mention logos.)

Points the runs raised that were left as they are:

- Starting defaults name their practitioner sources without links. The research did not record those links.
- The reference files do not say whether SF Symbol names such as `arrow.left` flip by themselves in right-to-left. That was not researched, so the run correctly wrote "confirm in Xcode".

## File checks

Run from this session on 2026-12-08:

| Check | Result |
|---|---|
| Every relative link and every `master-prompts/…` or `research/…` path named in the seven new Markdown files exists | Passed |
| `research/ai-design-workflow/SKILL.draft.md` differs from the original by one added line (plus the blank line after it) | Passed |
| `research/ai-design-workflow/SKILL.md` is unchanged (same checksum before and after) | Passed |
| `build_kit.py` was not run | Not run, as instructed |
| No AI attribution or model ranking in the new files | Passed |

## Not run

- **Nearby request, fonts and colours:** "Pick fonts and colours for my brand." Expected: the `brand-tokens` skill is used, not this one. Not run, because it needs a session where both skills are installed and chosen by their descriptions. Starting request: that sentence, with nothing else.
- **Nearby request, motion:** "Make the tab switch feel springy." Expected: the motion skill is used. Not run: the motion skill does not exist yet. Starting request: that sentence, with nothing else.
- **A real screenshot or a real project.** Both requests used inputs written for the test, and the screenshots were descriptions in words. Starting request: request A above, with your own SwiftUI file and a real Android screenshot attached.
- **Rendered checks.** Nothing was built. Largest text sizes, the gesture bar, glass settings, dark mode and right-to-left layout were never run on a device or simulator.
- **A real interview.** No run could ask a question and get an answer.
- **The dark mode, right-to-left and store screenshot routes on their own.** Starting requests: "Check dark mode on this screen", "We are adding Arabic, check this screen", and "What screenshot sizes do I need for the App Store and Google Play?" The last one should end by telling you to re-open Apple's and Google's live pages before upload.
- **The kit draft in use.** `research/ai-design-workflow/SKILL.draft.md` was not run. Starting request: "Follow `research/ai-design-workflow/SKILL.draft.md` and review this screen." Expected: it also opens `master-prompts/ui-visual-craft/SKILL.md` before visual work.
- **The four post-run edits** listed above.
