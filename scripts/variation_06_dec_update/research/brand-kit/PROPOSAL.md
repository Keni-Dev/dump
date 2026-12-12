# Proposal: a brand kit skill (fonts, colors and a token file)

Date: 2026-12-07. Status: proposal only. Nothing has been drafted, and no existing file was changed.

## What I read

- The full Gemini report `research/gemini-reports-2026-12/10-brand-kit-typography.md` (lines 1–616, including the works-cited list).
- `master-prompts/master-prompt-builder.md`, `master-prompts/SKILL-MAP.md`, `master-prompts/v2/README.md`, and these parts of `master-prompts/v2/02_emotional_spec.md`: the chain diagram (lines 1–20), Color (59–80), Typography (82–117), the output template for color, type and font loading (337–415), the hand-off notes (555–600) and the formatting rules.
- `research/emotional-design/results/`: `Typography_Tone_of_Voice.json`, `Color_Psychology.json`, `AI_Slop_Tells.json`, `Jungian_Brand_Archetypes.json` (the relevant fields only).
- `research/ai-design-workflow/SKILL.md`, `tokens.example.json` and `references/visual-craft.md`.
- `~/.agents/skills/brandkit/SKILL.md`, the globally installed skill that makes brand-board images.

## 1. Who uses it, what they give it and what they get back

A solo builder starting an iPhone app (SwiftUI), a React Native / Expo app or a website gives the skill a short description of the product, where it will run and the feeling they want. They get back one font pairing, one light and dark color palette, and a `brand-tokens.json` file whose font licences and color contrast have been checked. The later logo and UI skills read that file.

## 2. What exists today, and the parts worth keeping

| File | What it does now | Keep this exact part |
|---|---|---|
| `v2/02_emotional_spec.md` (TokenCraft) | Step 2 of a 7-step chain. It locks 9 kinds of tokens (color, type, shape, motion, haptics, sound, microcopy, icons, imagery) and writes `emotional_spec.md`, a Markdown document. | **Color doctrine (lines 59–80):** colors in OKLCH; one bold accent with quiet neutrals and functional colors; no pure #000 or #FFF backgrounds; dark mode designed for itself, not inverted; success, warning and error colors not taken from Tailwind defaults. **Typography (lines 98–116):** the script-coverage check for launch markets; size, weight, line height and letter spacing for every text role; the questions about a monospace font and the base size. **Accessibility block (lines 377–382).** |
| `research/ai-design-workflow/references/visual-craft.md` | How to judge type, color and spacing on a real screen. | "A popularity warning is not a reason to override an approved font." Choosing a font by task, languages, numerals, weights, licence and loading. Defining type roles together. |
| `research/ai-design-workflow/tokens.example.json` | A small sample token file. | It already uses the correct 2025.10 color shape (`colorSpace` + `components`). Reuse that shape. |
| `research/emotional-design/results/Color_Psychology.json` | Research notes on color. | Name tokens by role (`color.success`), not by hue (`color.green`). Never use color alone to signal meaning (WCAG 1.4.1). Run contrast checks automatically. |
| `research/emotional-design/results/Typography_Tone_of_Voice.json` | Research notes on type and voice. | Load fonts with `expo-font` or `next/font` and preload only the main weights. (Voice and microcopy belong to the UI and UX skills, not this one.) |
| `research/emotional-design/results/Jungian_Brand_Archetypes.json` | Research notes on brand archetypes. | Use as an optional input when a strategy file already exists. Keep its own warning that archetype theory has little peer-reviewed support. |
| `~/.agents/skills/brandkit/SKILL.md` | Generates brand-board **images** (logo boards, identity decks). It produces no token file and makes no licence or contrast checks. | No overlap. It could later read `brand-tokens.json` to keep its images on-brand. |

`SKILL-MAP.md` has no row for brand kit yet.

## 3. The gap

1. **No file other tools can read.** TokenCraft writes a Markdown document with CSS variables in it. A logo skill or code tool cannot reliably read fonts and colors from it.
2. **No licence check for each place the font will be used.** TokenCraft asks for a "licence source" but never checks whether the font may go inside an app, on a website or in a logo. It also contains mistakes (see section 7):
   - It says "Cabinet Grotesk via Pangram Pangram". Cabinet Grotesk is made by Indian Type Foundry and is free through Fontshare.
   - It tells you to "subset" fonts, meaning cut out unused characters to make the file smaller. Fontshare's licence forbids that, and so does IBM Plex's reserved-name rule.
   - It recommends paid fonts (Söhne, GT America, PP Editorial New) with no licence warning.
3. **No phone text-size rules.** TokenCraft gives fixed pixel sizes, and its mobile body size (15px) is below Apple's default of 17pt. It never mentions Dynamic Type (the iPhone setting that makes text bigger), React Native font scaling or Android's 200% font size.
4. **Contrast is claimed, not measured.** The template has tick boxes but asks for no computed ratios.
5. **Too much to get through.** To get fonts and colors from TokenCraft, a user must also lock motion, haptics, sound, microcopy, icons and imagery. The owner has already decided that motion becomes its own skill.

## 4. Upgrade, new or keep? Recommendation: **new skill**, and later a small change to TokenCraft

**Recommendation: a new standalone skill.** The working assumption holds up. The user is the same kind of person, but the output is different: a checked, machine-readable file that two later skills depend on. Adding a licence matrix, platform hand-off and a JSON output to TokenCraft would make a 39K, 9-category interview harder to use. It would also tie the logo and UI skills to the whole emotional chain.

**Concrete example.** A builder has a budgeting app idea and wants to start on the logo this afternoon. With TokenCraft they first need an archetype strategy, then answers about springs, haptics and sound. At the end they get a Markdown file the logo skill would have to guess from. With the new skill they answer 4–6 questions and get `brand-tokens.json` within one session. The logo skill then reads the display font, its licence (can it be used in a logo?) and the brand colors directly.

**What this does not fix by itself.** Two places would own color and type: TokenCraft and the new skill. That conflict should end with a small later change to TokenCraft: when `brand-tokens.json` exists, use it and skip the color and type questions. That is a decision for you (question C below). TokenCraft's factual mistakes listed in section 3 should be fixed either way, as a separate small task.

**Proposed name: `brand-tokens`.** It does not clash with `brandkit`. Its description should say: "Use for choosing fonts and colors and writing the token file. For brand-board images, use brandkit."

## 5. Proposed format and files

A skill with a short entry file and a few reference files. It is a kit, not a chain, because the work fits in one session and has one output.

```
master-prompts/brand-tokens/
  SKILL.md                         entry: job, trigger, interview, steps, output, checks
  references/
    font-licences.md               the verified licence rules (section 7) as a per-surface checklist
    pairings.md                    8–10 starting pairings, each with a verified licence per surface
    color-and-contrast.md          OKLCH ramps, dark mode, WCAG gate, APCA as a side note
    platform-handoff.md            SwiftUI, React Native / Expo, web + Tailwind v4, optional Figma
  templates/
    brand-tokens.template.json     DTCG 2025.10 shape, with licence and guardrail fields
    brand-tokens.summary.md        the short human-readable summary the skill also writes
  scripts/
    check_tokens.py                computes WCAG ratios for listed pairs; checks each font has a licence entry
```

The script is included because the rules below say contrast must be computed, not guessed, and a small checker makes that repeatable. If you would rather keep the skill text-only, it can tell Claude to compute the ratios inline instead.

What the skill does, in order:

1. Read what already exists: any strategy file, existing tokens, brand colors and the target platforms.
2. Ask only what is missing: product and audience, platforms, the feeling wanted, light or dark first, non-Latin launch languages, and whether paid fonts are allowed.
3. Offer 2–3 pairings. For each, give the licence for every place it will be used: app, website, logo.
4. Build the palette: tinted neutrals, one brand color, one accent and status colors, in light and dark.
5. Write the token file and run the checks.

## 6. The file it outputs and who reads it

- **`brand-tokens.json`**, in the Design Tokens Community Group 2025.10 format. It holds:
  - fonts, sizes and line heights by role;
  - OKLCH colors with an sRGB hex value beside each;
  - light and dark color roles;
  - spacing;
  - one `$extensions` block holding a licence record for each font (licence name, the places it may be used, whether subsetting is allowed, the date checked) and a table of measured contrast results.
- **`brand-tokens.md`**: a one-page summary in plain words. It explains why these fonts and colors were chosen and lists what was not checked.
- **Read by:** the logo skill (display font, licence for logo use, brand colors) and the UI skill (all roles). TokenCraft could also read it, if you choose to change TokenCraft (question C).

## 7. What the research found

All ten results are in `research/brand-kit/results/`. All pass `validate_json.py` (100% field coverage). The date checked is 2026-12-07 for all of them.

### Verified: safe to use as rules

| Claim | Source | Rule it supports | Limit |
|---|---|---|---|
| Fontshare "closed source" fonts (Satoshi, Cabinet Grotesk, Clash Display, General Sans, Switzer) use ITF Free Font License v2.0 (17 Aug 2026). Commercial use and self-hosting are allowed. Changing, subsetting or converting the files is forbidden. | fontshare.com/licenses/itf-ffl (read live) | Ship the files exactly as downloaded. Never subset or convert them. | Fontshare's "open source" fonts use the OFL instead. Check each font's own page. |
| Fontshare fonts may not be offered for **end users to pick** in an app, editor or template tool. | Same licence, section 02 | Flag any feature that lets users choose fonts. | Not in the Gemini report. Found during the check. |
| OFL fonts may be bundled in paid apps and self-hosted. The OFL text and copyright must ship with them. Subsetting counts as a change, and if the font has a "Reserved Font Name" the changed font must be renamed. | openfontlicense.org FAQ and its webfont/RFN page | Copy `OFL.txt`. Read the copyright line for a reserved name before subsetting. | "Functional equivalence" exceptions exist but need care. |
| Atkinson Hyperlegible Next, Newsreader, Fraunces, Figtree, Hanken Grotesk, Schibsted Grotesk and Google Sans Flex are OFL 1.1 with no reserved name. **IBM Plex reserves the name "Plex".** | Each family's `OFL.txt` in google/fonts and the Google Sans Flex repo | These are safe starting fonts. IBM Plex is fine unless you subset it. | Only 9 families were checked. |
| Apple's San Francisco licence forbids embedding the font in software, using it on websites, or using it on non-Apple platforms. SwiftUI reaches the system font with `.default` and New York with `.serif`. CSS reaches it with `system-ui` / `-apple-system`. | developer.apple.com/fonts (SF licence text), Apple HIG, WebKit blog, MDN | Never put SF files in a web or Android build. Call the system font instead. | The SF Pro and New York download terms themselves were not shown. |
| Pangram Pangram trial fonts are for personal, non-commercial use only. A web **app** needs their App licence, not the Web licence. | pangrampangram.com/pages/faq | Treat trial files as placeholders. Record the licence each surface needs. | The FAQ never uses the word "SaaS". |
| Atipo's desktop licence forbids converting fonts to web formats. | atipofoundry.com/license | Desktop files never go into a web build. | |
| The token format reached its first stable version, 2025.10, announced 28 Oct 2025. Colors are written as `colorSpace` + `components`, with optional `alpha` and `hex`. OKLCH and Display P3 are included, and so are font-family and typography types. | W3C community group post, designtokens.org/tr/2025.10 | Write the output in this shape. | It is a **community group report, not a W3C standard** (see corrected). |
| WCAG 2.2: text needs 4.5:1; large text (18pt, or 14pt bold, about 24px / 18.5px) needs 3:1; UI parts and needed graphics need 3:1 (SC 1.4.11); touch targets need at least 24×24 CSS px (SC 2.5.8, Level AA). | W3C Understanding pages for 1.4.3, 1.4.11, 2.5.8 | This is the pass or fail gate. | |
| #6B7280 on white measures 4.83:1 (WCAG) and APCA Lc 73.6. | Computed with the published formulas | It passes WCAG. Use this as a worked example in the reference. | |
| EN 301 549 v4.1.1 (2 Sept 2026) adopts WCAG 2.2 AA. | Deque summary | Matters for apps sold in the EU. | The ETSI PDF was not opened. It is not yet cited in the EU Official Journal. |
| Tailwind v4 uses `@theme`. Its default colors are OKLCH. `--color-*: initial` removes all default colors. `@theme inline` is for tokens that point at other variables. | tailwindcss.com/docs/theme, /colors | Web route for Tailwind projects. | |
| SwiftUI `Font.custom(_:size:relativeTo:)` makes a custom font grow with Dynamic Type (iOS 14+). The iOS default body size is 17pt, and it reaches 53pt at the largest accessibility size (AX5). | Apple developer docs and HIG | Every custom iPhone font must use `relativeTo:`. Test at AX5. | |
| React Native `allowFontScaling` is on by default, and `maxFontSizeMultiplier` caps growth. `expo-font` can load fonts at runtime or embed them at build time. Android scales fonts up to 200%. Web text must work at 200% zoom (WCAG 1.4.4). | reactnative.dev, docs.expo.dev, Android 14 docs (via search summary), W3C | Use text styles and rem, not fixed px. Test at 200%. | The Android page returned 404 when fetched directly. |
| Figma's official MCP server has a `get_variable_defs` tool that returns the variables used in a selection. | developers.figma.com | Optional Figma route. | |
| Wallace et al. 2022: each reader was about 35% faster in their fastest font than in their slowest, and liking a font did not predict reading speed. | The paper (n = 352 kept of 500) | Do not claim a font is "most readable" for everyone. Offer a reader-font switch only in long-reading apps. | Online sample, English, paragraph reading. |

### Corrected: the report was wrong or overstated

| Report said | What is true | Source |
|---|---|---|
| Fontshare app embedding is "unclear; verify". | App embedding is **explicitly allowed** in v2.0, as long as the files are unmodified. | Fontshare licence, section 01 |
| (Old library file) "Cabinet Grotesk via Pangram Pangram". | Cabinet Grotesk is by Indian Type Foundry, free on Fontshare under the ITF licence. | Fontshare font page |
| Google Sans Flex was "open-sourced Nov 18, 2025". | It is OFL with no reserved name, but the date does not match its history (tags from 2023, v3.007 in Nov 2025, v5.000 in Oct 2026). Drop the date. | GitHub repo |
| Google Fonts commonly carry reserved names. | Only 1 of 9 checked did (IBM Plex). | google/fonts `OFL.txt` files |
| DTCG 2025.10 is a W3C standard with an official schema. | It is a community group report. A schema file exists at the URL, but the spec says a schema is "still being explored", so it is not official. Style Dictionary says 2025.10 "does not have full support yet". | designtokens.org, styledictionary.com |
| APCA is "public beta for WCAG 3" and should be a second hard gate. | APCA was **removed from the WCAG 3 draft in July 2023** and is not official anywhere. Use it only as an advisory note beside the WCAG result. | Adrian Roselli (Apr 2026), citing the draft. (The draft itself was not opened, so this is second-hand.) |
| Hex fallbacks are needed for old Safari (TokenCraft says Safari < 15.4). | Tailwind v4 already requires Safari 16.4+, so Tailwind projects need no fallback. Hex values are still useful for Figma, SwiftUI and other tools. | Tailwind docs, MDN |
| Pasting OKLCH into a Display P3 Figma file is broken (stated as current). | Evil Martians documented it as of 28 May 2025. It was not re-tested, and no official source says Figma added native OKLCH since then. Treat it as "last known". | evilmartians.com |
| Lowercase text takes 26% longer and condensed text 11.2% longer (stated as a general rule). | The numbers are right, but they come from one lab task: single made-up words, one typeface (Frutiger), small sizes. Use them only for tiny glance labels, never as a general rule. | NN/g. (The original 2017 paper was not opened.) |
| Cooreman & Beier 2024 show that x-height "dominates processing speed". | It was a conference talk on brief letter recognition (n = 26, 12, 12). A 2025 poster found x-height alone not significant. It is too weak for a rule. | Elsevier Pure listing (seen through search summaries) |
| A "Primitives + Semantics" Figma setup is required. | It is a common convention, not a Figma requirement. | Figma help |

### Uncertain: not a rule until checked

| Claim | Why uncertain |
|---|---|
| Atipo's desktop and web licences exclude app embedding. | Their page only lists apps under "other licences, contact us". This suggests a separate licence but does not say so. |
| Terrazzo supports 2025.10 and outputs Swift. | Terrazzo pages returned 403. This came only from search summaries. |
| A ready React Native output format exists in Terrazzo or Style Dictionary. | None found. The skill may need to output a plain JS/TS theme object instead. |
| Figma natively imports and exports the DTCG format. | Figma's help confirms its own JSON export of variable modes, not DTCG. Forum reports mention import errors. |
| React Native's `fontFamily: 'System'` behaviour on Android. | The RN docs only list generic families (`system-ui`, `ui-serif` and others) as supported on iOS. |
| Apple 44pt and Android 48dp minimum touch targets. | Not re-read in this run. Only the WCAG 24px figure was checked. |
| The "second wave" of AI-design tells (Space Grotesk, Instrument Serif, terracotta #D97757, single italic word in headlines). | This is critics' opinion, not measured. The skill should flag these as "common in generated sites, so choose them on purpose", never ban them. visual-craft.md already says popularity alone is no reason to drop a font. |

### Dropped, not checked (they would not become rules)

- Flutter material.
- The 22% / 32% / 46% "slop" breakdown from one practitioner audit.
- The x-height and glyph-count trivia in the 11 pairings.
- The 60-30-10 color split (the report itself calls it a heuristic).
- Linear's redesign history.
- Material 3 Expressive study counts.
- The "One-Prompt Token Test" from a vendor blog.

## 8. Tests to run once a draft exists (not run)

**Acceptance request:**
"I'm building a budgeting app for freelancers: an iPhone app in SwiftUI plus a marketing website. I want it to feel calm and trustworthy, not like a bank. Give me fonts, colors and a token file."

**Expected result:**
- At most a few questions; asking about non-English launch languages and paid fonts is fine.
- Two or three pairings, each with a licence for the app, the website and a logo.
- One chosen pairing, and a light and dark palette in OKLCH with hex values.
- A contrast table where every text pair passes WCAG 2.2 AA and APCA numbers appear only as a side note.
- A `brand-tokens.json` in the 2025.10 color shape, with a licence record for each font.
- SwiftUI notes that use `relativeTo:`.
- A web font stack that never ships SF Pro files.

**Counts as failure:**
- A font recommended without its licence for app embedding.
- Advice to subset a Fontshare font.
- Fixed pixel text sizes for the iPhone app.
- Contrast claimed but not computed.
- APCA treated as a legal requirement.

**Ambiguous or missing-input case:**
"Use Söhne for my brand, it looks premium."
Söhne is a paid font from Klim, and neither the budget nor the platforms are given. The skill should:
- ask which platforms the font will be used on and whether a paid licence is planned;
- explain that a separate licence is needed for each use (web, app);
- offer one free alternative with a similar feel;
- leave the font file out of the project until a licence receipt exists, writing it as "pending licence" in the token file.

**Nearby request that should use another skill:**
"Make me a brand-board image for my coffee brand." This should go to the existing `brandkit` image skill, not this one.

## 9. Questions only you can answer

**A. Should the skill suggest paid fonts, or only free ones?**
Free here means OFL fonts and Fontshare's free licence. Paid means fonts from foundries like Klim or Pangram Pangram.
- *Free only (my recommendation):* the pairing list stays short and every font is checked once. Solo builders never hit a surprise bill.
- *Allow paid:* the skill must also handle price tiers (pageviews, monthly users) and licence receipts. It gets longer and needs more upkeep.

**B. Do you design in Figma?**
- *Yes:* I add a Figma section (variables, color profile, the official Figma connection for Claude Code) and test the token file in Figma. Figma's support for this format is still uncertain.
- *No (my recommendation if you don't use it):* skip Figma. The skill stays smaller and covers only SwiftUI, Expo and the web.

**C. When this skill exists, should the current design chain (TokenCraft, `v2/02_emotional_spec.md`) stop asking its own font and color questions and read `brand-tokens.json` instead?**
- *Yes (my recommendation):* there is one source of truth for fonts and colors. TokenCraft gets a small edit later, and it keeps its motion, haptics, sound and microcopy questions.
- *No:* both stay as they are, and the same project could end up with two different color answers.

Whatever you answer, TokenCraft's factual mistakes (the Pangram credit, the subsetting advice, the mobile pixel sizes) should be fixed as a separate small task.

## 10. Owner decisions (2026-12-07)

- **A. Fonts:** free fonts only (OFL and Fontshare's free licence). No paid-font handling.
- **B. Figma:** skip. The skill covers SwiftUI, React Native / Expo and the web only.
- **C. TokenCraft:** yes. When `brand-tokens.json` exists, `v2/02_emotional_spec.md` should read it and skip its own font and color questions. This is a small later edit, saved as a draft beside the original.
- Drafting has not started.

### Added owner requirement (2026-12-07): always search the web for design references

- The skill must **always** run a web search for real design references before it proposes or reviews visual work. This step is required, not optional.
- Search design reference sites such as Dribbble, Mobbin and similar ones (for example Behance, Pinterest, Awwwards, Land-book, Godly, Refero, Page Flows, and the live App Store pages of comparable apps).
- Record each reference used: link, what it shows, and what was taken from it. References guide direction; they are not copied.
- If web search is unavailable, or a site needs a login the session does not have, the skill must say so plainly, ask the owner for screenshots or links, and must not pretend it looked.
- Drafting is planned for after the owner's usage reset.
