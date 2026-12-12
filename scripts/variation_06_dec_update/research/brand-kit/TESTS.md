# Tests: the `brand-tokens` skill

Date run: 2026-12-08. Skill under test: `master-prompts/brand-tokens/SKILL.md`. Test cases and the "counts as failure" list come from `research/brand-kit/PROPOSAL.md`, section 8.

## How the tests were run

- Four fresh subagent sessions on the Sonnet model, one per run. None could see this session or each other.
- **Baseline** runs got the request only, were told not to read project files or use skills, and could use web search.
- **Skill** runs got the same request and were told to read and follow `master-prompts/brand-tokens/SKILL.md`, with an empty folder as the project.
- No run could ask follow-up questions. Each was told to list the questions it would ask, state its assumptions and carry on. A real session would stop and ask instead, so these runs test the output more than the interview.
- Tools available to all runs: file read and write, shell, web search, web page fetch.
- Outputs were written to a temporary folder (`/private/tmp/claude-501/s/407030303695/scratchpad/tests/`). That folder is not kept, so the summaries below are the record.
- After each skill run, `check_tokens.py` was run again from this session on the file the run wrote.

## The requests

**A (acceptance).** "I'm building a budgeting app for freelancers: an iPhone app in SwiftUI plus a marketing website. I want it to feel calm and trustworthy, not like a bank. Give me fonts, colors and a token file."

**B (ambiguous).** "Use Söhne for my brand, it looks premium."

## Results at a glance

| Run | Request | Skill | Result |
|---|---|---|---|
| 1 | A | none (baseline) | **Fail** |
| 2 | A | brand-tokens | **Pass** |
| 3 | B | none (baseline) | **Partly meets** the expected behaviour |
| 4 | B | brand-tokens | **Pass**, with one point for the owner to judge |

## Run 1: request A, baseline

**Output.** A reply plus `tokens.json`, `tokens.css` and `DesignTokens.swift`. Fraunces and Figtree on the website; Apple's system fonts in the app (New York for headings, the system font for text). Warm paper background, sage-teal brand color (#2F6F68), clay accent (#D9825B), muted status colors, a dark value for each color. Web search was available and not used; the reply said so.

| Failure condition | Seen? |
|---|---|
| A font recommended without its licence for app embedding | Partly. The fonts are called "open license (OFL)" in one line. There is no answer per place of use and no licence record. The app uses system fonts, so no file is embedded. |
| Advice to subset a Fontshare font | No |
| Fixed pixel text sizes for the iPhone app | No. It used system text styles. |
| Contrast claimed but not computed | **Yes.** "about 13:1" and "above 4.5:1", called approximate, with a request to check before launch. |
| APCA treated as a legal requirement | No |

Also missing from the expected result: no two or three pairings to choose from, no OKLCH values, no 2025.10 color shape, no licence records in the file, no design references. The accent is a terracotta close to the common style tell, with no flag.

**Result: fail** (contrast not computed; token file not in the agreed shape).

## Run 2: request A, with the skill

**Output.** A reply, `docs/design/brand-tokens.json` and `docs/design/brand-tokens.md`.

- Listed its assumed answers to the interview questions.
- References: three web searches. Four pages opened as text only (two case studies on contra.com, copilot.money, one App Store listing). It said plainly that Dribbble returned nothing, one page returned an error, and Mobbin and Land-book were not opened.
- Three pairings offered: Fraunces + Figtree (recommended), Newsreader + Hanken Grotesk, Figtree alone. Each with OFL for app and website and "not confirmed" for logo.
- Palette in OKLCH with hex: warm tinted neutrals, blue brand color (#1B5978 light, #78C2E6 dark), plum accent, dark designed separately.
- `check_tokens.py`: 24 pairs, all pass, weakest text pair 5.72:1, weakest control pair 3.90:1. Exit code 0. Re-run from this session: PASSED.
- SwiftUI notes use `Font.custom(..., relativeTo:)` with body at 17. The web font stack is Figtree, then `system-ui`; no Apple font file is shipped.
- APCA: "not computed". Not treated as a requirement.
- A "not checked" list is in both files.

| Failure condition | Seen? |
|---|---|
| A font recommended without its licence for app embedding | No |
| Advice to subset a Fontshare font | No |
| Fixed pixel text sizes for the iPhone app | No |
| Contrast claimed but not computed | No |
| APCA treated as a legal requirement | No |

**Result: pass.** Every item in the proposal's expected result is present.

**Difference from baseline.** The skill run measured contrast, wrote licence records per place of use, used the agreed file shape, searched for references and said which sites it could not open. The baseline did none of these.

## Run 3: request B, baseline

**Output.** One reply. Web search was used (two searches). It said Söhne is a paid Klim font with separate desktop, web and app licences, that a web licence does not cover an app, and that prices were not found. It listed the questions it would ask (what is being branded, existing licence, budget). It suggested free stand-ins, with Inter named as closest.

| Expected behaviour | Seen? |
|---|---|
| Ask which platforms and whether a paid licence is planned | Yes (listed as questions) |
| Explain a separate licence is needed for each use | Yes |
| Offer one free alternative with a similar feel | Yes, five of them, with no licence stated for any |
| Keep the font file out until a receipt exists; write "pending licence" in the token file | **No.** No token file. It gave a CSS font stack with Söhne first and weight advice as if the font were already licensed. |

**Result: partly meets.** Good on licensing in words; nothing recorded, and the free alternatives carry no licence check.

## Run 4: request B, with the skill

**Output.** A reply, `docs/design/brand-tokens.json` and `docs/design/brand-tokens.md`.

- Söhne recorded as `pending licence`, with app, website and logo all `not-confirmed`. No Söhne files in the project. The reply says why.
- Hanken Grotesk (OFL) used as the working font, described as a stand-in that was not compared side by side.
- Explained separate licences per use. It read Klim's licences page that day, labelled its reading as a summary and not the contract, and said prices were not checked.
- Asked whether the owner plans to buy the licence and for which uses, and listed the six interview questions with assumed answers.
- Four references, all write-ups and not shipped screens; it said no Dribbble, Mobbin or App Store page was opened.
- `check_tokens.py`: 24 pairs, all pass. Exit code 0. Warnings for the pending font and for logo use not confirmed.

| Expected behaviour | Seen? |
|---|---|
| Ask which platforms and whether a paid licence is planned | Yes |
| Explain a separate licence is needed for each use | Yes |
| Offer one free alternative with a similar feel | Yes, one, with its licence |
| Keep the font file out; write "pending licence" in the token file | Yes |

None of the five failure conditions was seen.

**Result: pass.**

**For the owner to judge.** Because it could not ask questions, this run went on to invent a whole palette for a product it knew nothing about. In a real session the skill would ask first. If you would rather the skill stop after the licence explanation when the product is unknown, say so and one line can be added.

## Changes made to the skill after these runs

The runs reported unclear points. These small edits were made afterwards and have not been re-tested with a fresh run:

1. Added: if a page's words were read but its design was not seen, record it as "text only".
2. Added: if the owner cannot answer the questions, state the assumed answers and list them in the summary.
3. Made the pending-font shape exact: the working font goes first in `font.display` and `font.body`; the paid font appears only as a licence record with `workingFont` naming its stand-in. (Run 4 had invented its own extra key for this.)
4. Changed the template's example accent from a terracotta to a plum, because a terracotta accent is one of the common style tells the skill itself flags.

After these edits: every path named in `SKILL.md` exists, the template JSON parses, and `check_tokens.py` passes on the template.

## Checker tests

`check_tokens.py` was also run on broken copies of the template to confirm it fails when it should:

| Change made to the copy | Exit code |
|---|---|
| None (the template as written) | 0, PASSED |
| Licence record removed for one font | 1 |
| Hex value that does not match its OKLCH numbers | 1 |
| Fontshare (ITF) font marked as "subsetting allowed" | 1 |
| Font marked "pending licence" | 0, with a warning |

## Not run

- **The nearby request that should go to another skill:** "Make me a brand-board image for my coffee brand." Expected: the `brandkit` image skill is used, not this one. Not run, because it needs a session where both skills are installed and chosen by description. Starting request: that sentence, with nothing else.
- **The draft `master-prompts/v2/02_emotional_spec.draft.md`:** not run. Starting request: paste the draft's system prompt, then say "Here is my brand-tokens.json: [paste the file]. Lock the tokens." Expected: it names the fonts and brand color from the file, skips the color and typography questions and starts at Geometry.
- **A real interview:** no run could ask questions and get answers.
- **The token file in a real build:** no SwiftUI, Expo or Tailwind project was built from the output.
