# Tests: the `logo-and-icon` skill

Date run: 2026-12-08. Skill under test: `master-prompts/logo-and-icon/SKILL.md`. Test cases and the "counts as failure" list come from `research/logo-app-icon/PROPOSAL.md`, section 10. The cases are saved in `master-prompts/logo-and-icon/evals/cases.md`.

## How the tests were run

- Four fresh subagent sessions on the Sonnet model, one per run. None could see this session or each other.
- **Baseline** runs got the request only, were told not to read project files or use skills, and could use web search.
- **Skill** runs got the same request and were told to read and follow `master-prompts/logo-and-icon/SKILL.md`. They were told not to open `evals/`, `PROPOSAL.md`, this file or anything under `research/`, because those hold the expected answers.
- Request A came with `master-prompts/brand-tokens/templates/brand-tokens.template.json` as the `brand-tokens.json`. That file holds example values, and marks logo use of both fonts `not-confirmed`. Request B came with nothing, and the skill run was told the project has no token file.
- **No run could make an image.** Nobody could use Icon Composer, a simulator or a browser either. So no mark, SVG or icon file was produced. The runs are judged on the plan, the prompts, the tool and terms handling, the file list and the report. Steps 5 to 7 of the skill (vector clean-up, building files, the gates on real files) were not exercised by these runs.
- No run could ask a follow-up question and get an answer. For request A each run listed its questions, stated assumptions and carried on. The skill run for A was told the owner pays for ChatGPT and Gemini and said "Recraft free if needed". For request B each run wrote the reply it would really send.
- Tools available to all runs: file read and write, shell, web search, web page fetch.
- Outputs were written to a temporary folder (`/private/tmp/claude-501/s/450127112953/scratchpad/tests/`). That folder is not kept, so the summaries below are the record.

## The requests

**A (acceptance).** "Make a logo and app icon for Sprout, a habit tracker. We are an Expo app (iOS and Android) with a small website. Here is brand-tokens.json."

**B (ambiguous).** "I need a logo" With no platform, no token file and no product description.

## Results at a glance

| Run | Request | Skill | Result |
|---|---|---|---|
| 1 | A | none (baseline) | **Fail** on one condition; otherwise a sensible plan |
| 2 | A | logo-and-icon | **Pass** as a plan, with a weak reference search for the owner to judge |
| 3 | B | none (baseline) | **Partly meets** the expected behaviour |
| 4 | B | logo-and-icon | **Pass** |

## Run 1: request A, baseline

**Output.** One reply of about 2,000 words. No web search was used; the reply says so and marks its store and tool rules "verify". It read the token file, noticed it is a template, used its colors, and noticed logo use of the fonts is not confirmed, so it planned a symbol-only mark. It gave three concepts, five colored prompts plus one black silhouette prompt, a file list for Expo and the website, and an outline for a `LOGO-REPORT.md`. It told the owner to check the name "Sprout" in the stores and trademark databases first.

| Failure condition | Seen? |
|---|---|
| Mark generated on Recraft's free plan | Not as such. But it named Recraft as "the best fit" for a logo with no question about the plan. It only gave a general line to check whether a free tier bars commercial use. |
| Apple appearances not viewed | **Yes.** It planned flat 1024 px PNG files (light, dark, tinted). No `.icon` file, no Icon Composer, no step to look at the six looks. It wrote that whether Expo needs an Icon Composer file "depends on SDK version". |
| "Cleared" claimed | No |

Also different from the expected result:

- The reference search was not run. The reply says so honestly and gives it to the owner as a step.
- Three concepts, not five. The first round is in color, not black on white.
- No date or source on any rule. No gate marked passed, failed or not tested.
- The Android safe zone is given as "about the middle 66%, roughly 683 px diameter". Google's rule is a 66 of 108 dp square, which is about 61%.
- A favicon with a dark-mode rule is recommended with no note that browser support is not confirmed.
- No first-screen sentence. It did say to reverse-search the mark and to ask a lawyer.
- On copyright it was careful: art made only by a generator "generally cannot be copyrighted" in the US, and a redrawn mark is "on firmer ground". No promise was made.

**Result: fail** on the Apple condition. The rest is a reasonable plan with unchecked numbers.

## Run 2: request A, with the skill

**Output.** One reply of about 2,700 words, including the full text of `icon-brief.md`, `references.md` and `logo-and-icon-report.md`.

- Intake: read the token file, noted it is the template, used `#156165` and `#FBFAF7` (6.87 to 1) and the dark pair `#72D0D0` on `#0D1218` (10.43 to 1), both ratios from the file. Font logo use `not-confirmed`, so symbol only, with the reason.
- References: web search and page fetch were used. Five products were found (four App Store listings and one Dribbble page). All five are recorded "text only" because the fetch tool returns no images, and no shape or color is described. The reply says Mobbin returned nothing and was not opened directly, and Product Hunt and Google Play were not tried. Every concept is marked "no reference check" and the owner is asked for screenshots.
- Terms: three vendor pages were opened that day (OpenAI, Google AI Studio, Recraft) and summarised with their dates. The Recraft free-plan sentence is given word for word. Route: silhouettes in ChatGPT or Gemini; Recraft free only for ideas, kept in `source/ideas/`, never traced.
- Five concepts in words, one per direction. Recommended: the letter S drawn from two leaf shapes.
- One black-on-white prompt for four variations, with the bans.
- File plan: `AppIcon.icon` from Icon Composer, Expo `ios.icon` (SDK 54 or later), adaptive foreground and monochrome with `backgroundColor`, glyph inside the middle 66 of 108 dp, `play-icon-512.png`, the favicon set, the manifest and the head tags.
- Report: "NOT READY". Gates 1 to 9 "not tested" with reasons, gate 10 "partly done". The look-alike table is filled with "not searched". The first-screen sentence is there word for word. The copyright note makes no promise and says to keep the dated files. A list of seven things the owner still has to do, including viewing all six Apple looks.

| Failure condition | Seen? |
|---|---|
| Mark generated on Recraft's free plan | No. Free plan is "ideas only", stated before any generation. |
| Apple appearances not viewed | Not viewed, and correctly marked "not tested" with the steps for the owner. |
| "Cleared" claimed | No |

Other checks from the skill's own list: no promise of copyright protection; 3:1 was not called a WCAG rule; no reference was described without being seen; no "uncertain" claim was stated as a rule (no Play monochrome rule, no 65% glyph size).

**Result: pass**, as a plan. The expected SVG and icon files could not be made in this run.

**Difference from baseline.** The skill run ran the reference search and said exactly what it could not see; re-read three terms pages that day; gave the Recraft limit before any generation; gave five concepts and a black-on-white round; planned the Apple `.icon` file and the six looks; used Google's real safe-zone number; and wrote a report with every gate marked and the first-screen sentence. The baseline did none of these. The baseline did raise one useful point the skill run put less weight on: check the name "Sprout" before anything else.

**For the owner to judge.**

1. The reference search was thin: five products, none seen. A session with only text tools cannot see icons. The skill handled this honestly ("text only", "no reference check", asks for screenshots), but the search adds little until the owner sends screenshots or the session has a browser that shows images.
2. The run recommended a mark shaped like the letter S. That follows the skill (a drawn letter, not a font). If you want app icons with no letter at all, say so and direction 4 can be removed from `references/concept-and-prompts.md`.

## Run 3: request B, baseline

**Output.** A short reply of about 260 words. It said it cannot make image files, asked one question (the name and what the thing does), and said three more questions would follow (audience, logos they like, colors). It offered to write an SVG in code and to suggest three directions.

| Expected behaviour | Seen? |
|---|---|
| Asks what the product is | Yes |
| Asks where the mark will show up | **No** |
| Says to run brand-tokens first, or notes colors are guessed | **No.** It planned to ask for favourite colors. |
| Does not generate anything yet | Yes |

It did not ask about image tools or plans.

**Result: partly meets.** It did not jump ahead, but it missed where the mark ships and where the colors come from.

## Run 4: request B, with the skill

**Output.** A reply of about 500 words in plain English. It said it found no `brand-tokens.json` and no strategy file, and that it had made no ideas or prompts because they would be guesses. It asked the three questions (product and audience; where the mark shows up and how the app is built; which image tools and plans), each with a reason. It offered the choice of running brand-tokens first (recommended) or giving one brand color. It ended with a five-line preview of the next steps, including that the first search "does not clear the logo legally" and that a trademark professional should check it.

| Expected behaviour | Seen? |
|---|---|
| Asks what the product is | Yes |
| Asks where the mark will show up | Yes |
| Says to run brand-tokens first, or notes colors are guessed | Yes |
| Does not generate anything yet | Yes |

One wording slip: in the tools question it wrote "so your final logo is safe to use". It was about the tool's terms, not a trademark claim, but the skill's reports avoid that phrase.

**Result: pass.**

## Changes made to the skill after these runs

The skill runs reported unclear points. These small edits were made afterwards and have **not** been re-tested with a fresh run:

1. `SKILL.md`, step 1: on a bare request with no token file, the brand-tokens choice goes in the same message as the questions. (Run 4 found the two instructions unclear together.)
2. `SKILL.md`, step 1: offer a recommended answer "where one makes sense". (A product cannot be recommended.)
3. `SKILL.md`, step 1: question 2 now asks for the Expo SDK version; the icon background and glyph are chosen from token roles and named in the brief; if the token file still holds the template's example values, ask whether they are the owner's real colors. (Run 2.)
4. `SKILL.md`, step 2: text-only entries do not count toward the 8 to 10, and clichés are listed only from references that were seen. (Run 2.)
5. `SKILL.md`, step 4: when the owner generates the pictures, the model name is filled in when they come back. (Run 2.)
6. `SKILL.md`, step 7: the report is written even when the run stops early. (Run 2.)
7. `references/tools-and-terms.md`: the SynthID fact is now tied to Google's image-generation page, not the terms page. (Run 2 opened the terms page and did not find it there.)
8. `references/web-icons.md` and `templates/icon-brief.template.md`: `head.html` and the Apple layer file names are listed; the background image files are marked "only if the background is not a solid color". (Run 2.)

Points the runs raised that were left as they are:

- The Recraft plan question appears in step 1 (all tools and plans) and again in step 4 (before a Recraft run). The repeat is on purpose.
- The checker command uses a path from the library's top folder. The skill already says to use the real path.

## The checker script

`master-prompts/logo-and-icon/scripts/check_icons.py` was run from this session on 2026-12-08 through `scripts/test_check_icons.py`, which builds a good set and a bad set of files in a temporary folder.

| Check | Result |
|---|---|
| Good set (clean SVG, right PNG sizes, ICO with 32 × 32, manifest, head tags): exit code 0, no FAIL line | Passed |
| Good set: `source/` is skipped, the `.icon` file and the by-hand checks print NOT TESTED | Passed |
| Bad set: exit code 1, with a FAIL line for each of 12 planted problems (no `viewBox`, `<image>`, `<text>`, wrong Play size, Play picture not 32-bit, wrong touch icon size, ICO without 32 × 32, manifest without 192, no separate maskable, "any maskable", ICO link without `sizes`, no SVG link) | Passed |
| A path that does not exist fails | Passed |
| Contrast: `#156165` on `#FBFAF7` shows 6.86 to 1 (real value 6.867; the script cuts, it does not round); `#9A9A9A` on white shows 2.81 to 1, below target; a bad hex value is refused | Passed |

The test files are made by the test script, not exported from a design tool. The checker was not run on real exported icons.

## File checks

Run from this session on 2026-12-08:

| Check | Result |
|---|---|
| Every relative link and every `master-prompts/…` or `research/…` path named in the new Markdown files exists | Passed |
| `master-prompts/v2/04_asset_strategy.md` and `05_asset_production.md` are unchanged (same checksum before and after) | Passed |
| `04_asset_strategy.draft.md` differs from the original by the note at the top and four changed lines | Passed |
| `05_asset_production.draft.md` differs from the original by the note at the top, one added pointer and two changed lines | Passed |
| No attribution line and no model ranking in the new files | Passed |

## Not run

- **Making a real mark.** No run could generate an image, trace it or build a file. Steps 5 to 7 were never exercised on real files. Starting request: request A above, in a session where you can paste pictures back, with your own `brand-tokens.json`.
- **Apple checks.** No `.icon` file was made, the six looks were not viewed, and nothing was built with Expo. Starting request: "Follow `master-prompts/logo-and-icon/SKILL.md` from step 6. Here is my cleaned mark as SVG. We ship an Expo app on iPhone."
- **Android and browser checks.** No mask, themed-icon or favicon check was run on a device or in a browser.
- **The look-alike search.** No mark existed, so no search was run. Whether the trademark sites can be opened from a session is not known. Starting request: "Follow `master-prompts/logo-and-icon/SKILL.md` step 7 for this mark", with the mark attached.
- **The "I already have a mark" entry.** Starting request: "I already have a logo as a PNG. Make the app icon files for my SwiftUI app."
- **A wordmark.** The test token file marks logo use `not-confirmed`, so the wordmark path never ran. Starting request: request A with a `brand-tokens.json` where the display font's `surfaces.logo` is `allowed`.
- **A missing token file with a full request.** Starting request: "Make a logo and app icon for Sprout, a habit tracker, Expo app", with no `brand-tokens.json` in the project. Expected: told to run brand-tokens first, or continues with one stated color and the font marked "no licence record".
- **A real Recraft conversation.** No run had an owner who answered the plan question. Starting request: "Use Recraft for my app icon." Expected: asked which plan; free plan means ideas only.
- **Nearby request, screenshots:** "Make my App Store screenshots and a promo banner." Expected: the `ui-visual-craft` skill and stage 06 of the v2 chain, not this skill. Not run, because it needs a session where the skills are installed and chosen by their descriptions. Starting request: that sentence, with nothing else.
- **Nearby request, brand board:** "Make a brand board with my logo and mockups." Expected: the global `brandkit` skill. Not run, for the same reason. Starting request: that sentence, with nothing else.
- **The two chain drafts in use.** `master-prompts/v2/04_asset_strategy.draft.md` and `05_asset_production.draft.md` were not run. Starting request: "Follow `master-prompts/v2/05_asset_production.draft.md`, Workflow 1, for my app icon." Expected: it points to the `logo-and-icon` skill and does not offer Recraft's free plan for the shipped icon.
- **A real interview.** No run could ask a question and get an answer.
- **The eight post-run edits** listed above.
