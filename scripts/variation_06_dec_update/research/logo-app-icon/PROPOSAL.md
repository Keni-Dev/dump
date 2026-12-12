# Proposal: a logo and app icon skill

Date: 2026-12-08. Status: proposal only. Nothing has been drafted. No file outside `research/logo-app-icon/` was changed.

## What I read

- The whole Gemini report `research/gemini-reports-2026-12/09-logo-app-icon.md` (lines 1–450, including the works-cited list).
- `master-prompts/master-prompt-builder.md`, `research/` and `research-deep/` skill files, `master-prompts/SKILL-MAP.md`.
- In `master-prompts/v2/`: the icon parts of `04_asset_strategy.md`, `05_asset_production.md` (Workflow 1, lines 56–121, and the icon prompt at line 447), `06_appstore_assets.md` (lines 88–115, 575) and `README.md`. I searched all three for "monochrome", ".icon" and "Icon Composer": no match.
- The scope and key fields of five earlier results in `research/asset-creation/results/` (`App_Icon_Splash_Launch`, `AI_Vector_Generation`, `Icon_System_Selection`, `Free_AI_Image_Tools`, `Paid_AI_Tools_Comparison`).
- `research/brand-kit/PROPOSAL.md`, the new `master-prompts/brand-tokens/` files (the `surfaces.logo` field in `templates/brand-tokens.template.json`), the sibling notes, `research/ui-visual-craft/PROPOSAL.md`, and `~/.agents/skills/brandkit/SKILL.md`.

## 1. Who uses it, what they give, what they get

A solo builder of an iPhone app (SwiftUI), a React Native / Expo app or a website gives the skill a product idea and `brand-tokens.json`. They get back a logo concept, ready-to-paste image prompts, a clean-up route to a real vector file, and the icon files each place needs, with a pass or fail check.

## 2. What exists today, and what is worth keeping

| File | What it does now | Keep this exact part |
|---|---|---|
| `v2/05_asset_production.md`, Workflow 1 (lines 56–121) | One icon walkthrough inside a seven-asset chain. Makes a 1024 PNG and a basic Android icon. | The icon-direction-by-archetype idea (lines 63–72) and "generate 4–8 variants, discard the generic ones" (line 78). The Claude Code hand-off message (line 114). |
| `v2/05`, icon prompt (line 447) | One prompt template. | The bans: no 3D, no gradient blob, no generic AI face. |
| `v2/04_asset_strategy.md` | Decides which assets exist and which tools to use. | Its inventory row for the icon (line 290). The skill should read the tool choice from here when the file exists. |
| `v2/06_appstore_assets.md` (line 90, 575) | Says the store icon is "already created in stage 05". Screenshots belong here. | Leave it. Screenshots stay with the UI skill. |
| `research/asset-creation/results/` | Tool lists and general icon formats. Several fields were left uncertain. | Not redone. Its "SVG is the working file, never the shipped icon" point still holds for iOS and Android. |
| `~/.agents/skills/brandkit/SKILL.md` | Makes brand-board **images**. No files for apps, no licence or contrast checks. | No overlap. The new skill may hand it a finished logo and tokens. |

`SKILL-MAP.md` has no row for logo or icon.

**Mistakes found in the current files (these matter whatever you decide):**

1. `v2/04` and `v2/05` recommend **Recraft's free plan** for icons (05 line 80; 04 line 95). Recraft says free-plan images are public and owned by Recraft, and may not be used commercially. Upgrading later does not change that. This could put a real app at risk.
2. Step 4 in 05 makes Android icons with no monochrome layer, and the chain never mentions the new Apple `.icon` format. Both are now needed (see section 6).
3. `v2/05` names "Imagen 4" as the first-call image tool. I did not check whether that is still current. The report's own model list is also partly wrong (section 6).

## 3. The gap

1. **No home for the whole job.** Icon work is one step inside an asset chain. A builder who only needs a logo and icon must go through an asset strategy first.
2. **No per-place files.** Nothing produces the Apple layered icon, the Android three-layer icon, the Play Store picture, the favicon set and the PWA icons together.
3. **No licence or ownership step.** The tool choice is not checked against what each vendor's terms allow.
4. **No look-alike check.** Nothing searches for similar logos or tells the user a professional trademark check is needed.
5. **No pass or fail check.** The chain ends with ticks, not tests (for example, "is it still readable at 16 px?").
6. **No link to fonts and colors.** Nothing reads a font licence for logo use.

## 4. Upgrade, new or keep? Recommendation: **new skill**, plus two small fixes to old files

The working assumption mostly holds. The user is the same kind of person, but the starting point and the output differ. The chain starts from an archetype and a tool stack and ends with one PNG. This skill starts from an idea and `brand-tokens.json` and ends with a tested set of files for each place.

**Concrete example.** A builder has a habit-tracker idea and uses Expo. Today the chain tells them to try Recraft free, picks a PNG, and gives them a 1024 file and a flat Android icon. Their icon would be owned by Recraft, would look wrong in iOS 26 Clear and Tinted modes, and Android 16 would run a grey auto-filter over it. With the new skill they are asked which plan they pay for, get the mark made on a plan that allows commercial use, and get an `.icon` folder (Expo reads it from SDK 54), an adaptive icon with a monochrome layer, and a 512 px Play picture, each checked.

**What I would not do:** add this to the 38K `05_asset_production.md`. The report's assumption that a *standalone* skill is right is correct, but I would trim it:

- Drop the four-archetype matrix and the "design_tooling" branches that rest on the unsupported copyright-strength ranking (section 6).
- Keep one flow, with the tool route chosen by what the user says they have.

Two follow-up fixes for old files, as a separate small task: replace the Recraft-free advice in 04/05, and add a pointer to the new skill in 05 Workflow 1. I have not made them.

**Proposed name: `logo-and-icon`.** It is distinct from `brandkit` (boards) and `brand-tokens` (fonts and colors). Its description should say: "Use to make a logo mark and the app icon files. For brand-board images use brandkit. For fonts and colors use brand-tokens. For store screenshots use the UI visual craft skill."

## 5. Proposed format and files

A skill with a short entry file and reference files. It is a kit, not a chain: it fits in one session and has one set of outputs, and the user can enter at "I already have a mark".

```
master-prompts/logo-and-icon/
  SKILL.md                      entry: trigger, intake, routes, outputs, checks, hand-off
  references/
    concept-and-prompts.md      5 concept directions, black-on-white silhouette round, prompt template, ban list
    tools-and-terms.md          per-tool plan check (section 6), dated, with source links
    vector-cleanup.md           trace routes, SVGO v4 note, "convert text to outlines" rule
    apple-icon.md               .icon steps, 4 groups, appearances, Expo ios.icon, what Apple did not say
    android-and-play-icon.md    108dp layers, 66dp safe zone, monochrome, Play 512 picture
    web-icons.md                favicon set, apple-touch-icon, maskable math
    lookalike-and-legal.md      reference search, trademark search steps, the "ask a professional" note
    quality-check.md            the pass or fail list (section 9)
  templates/
    icon-brief.template.md      the intake sheet the skill fills in and saves
    web-head.template.html      the link tags
  scripts/
    check_icons.py              optional: size, shrink-to-16-px and contrast checks on exported files
```

`check_icons.py` is optional. Without it the skill tells Claude to run the same checks inline.

**Order of work:**

1. Read `brand-tokens.json` and any strategy file. Ask only what is missing (section 8, questions A–C).
2. Search for real references (section 7). Save the list.
3. Offer five concepts as text only. The user picks one.
4. Make a black-on-white round of four silhouettes with the user's image tool. Pick one.
5. Clean it into a vector (trace or native SVG route).
6. Build the files for each place the user ships to.
7. Run the check. Save `logo-and-icon-report.md` listing what passed, failed or was not tested.

## 6. What the research found

Six results are in `research/logo-app-icon/results/`. All pass `validate_json.py` (6 of 6 fields). Date checked: 2026-12-08. About half of the report's rule-worthy claims needed a correction or have no primary source.

### Image tools and what their terms say (checked on vendor pages)

| Claim | Verdict | What the source says | Rule it supports |
|---|---|---|---|
| gpt-image-1 ended 2026-10-23; gpt-image-1.5, -1-mini and chatgpt-image-latest ended 2026-12-01 | **verified** | OpenAI deprecations page. | Do not route to these. |
| "Use gpt-image-2.5 or 2.6 (Sunburst/Flare)" and `gpt-image-2` as current | **corrected** | Sunburst and Flare are two variants of *each* version. Real IDs look like `gpt-image-2.6-sunburst`. `gpt-image-2` is deprecated and ends 2027-02-10. | Use the exact IDs. Re-check names on each run. |
| GPT image models are raster-only | **uncertain** | OpenAI's guide says SVG output is possible, but the exact setting was not found. | Test it. Do not assume. |
| OpenAI outputs are "subject to policies" | **corrected** | Terms (effective 2026-01-01): the user owns output, but it may not be unique. | Say so in the plan record. |
| "Nano Banana 2.1", "3.1 Flash Image" | **corrected** | Names differ from the report. 2.1 is `gemini-nano-banana-2.1`. "3.1 Flash Image" is Nano Banana 2. | Use Google's names. |
| Google SynthID only on paid tiers | **corrected** | Google says all generated images carry SynthID. | Tell the user the mark exists. |
| Recraft free plan: public, owned by Recraft, no commercial use, cannot be upgraded away | **verified** | Recraft's ownership page and FAQ. | **Hard stop:** ask which plan before any Recraft run. |
| Recraft V4.1 Vector exists; paid from $12/month | **verified** | Pricing page. | — |
| Recraft SVG is "the lowest credit cost (4 credits)" | **corrected** | A raster V4.1 image costs 2; Flash costs 1. | Drop the claim. |
| Recraft test showed it was the only tool to return a true SVG | **verified as vendor claim** | A Recraft blog post that says "we make one of the models". | Do not use as evidence of quality. |
| Ideogram 4.5/4.6/Vector exist | **verified** | Ideogram API pricing page. | — |
| Ideogram terms disclaim commercial-use liability | **verified** | ToS section 4.2 says so. Commercial use is allowed; Ideogram gets a licence while content is stored. | Record it as a risk the user accepts. |
| Claude Design is a Claude tool for design | **corrected** | Exists since 2026-04. Since 2026-12-01 it is an artifact type; the standalone site closes 2026-12-14. | Do not name a separate site. |

### Vector tools

| Claim | Verdict | What the source says |
|---|---|---|
| Potrace is GPL and powers Inkscape's Trace Bitmap | verified | GPL v2 or later. Its site says nothing about the licence of traced output. |
| VTracer 1.0 is MIT; flags `--hierarchical cutout`, `--simplify`, `--palette`, `--clustering watershed` | verified | All four are in the source. Version 1.0.0 is dated 2026-11-30 (8 days old). `--simplify` is off by default. |
| `--simplify` "typically halves file size" | corrected | The changelog's example was one photo. |
| Vectorizer.AI gives you the output to use commercially | corrected | The terms point to the licence shown at download. No blanket grant. Commercial AI use needs consent. |
| SVGO "strictly preserves the viewBox" | corrected | True only for SVGO v4 (4.1.0 now). Older versions removed it by default. |
| PerfectVector benchmark (93% fewer anchors) | corrected | Vendor-run test, 8 images, vendor chose JPEG damage. Do not cite the numbers. |
| Illustrator Image Trace shows Path, Anchor, Color counts | verified | Adobe help. |
| Vectorizers give different SVGs on each run | not found | No source. Saving the output once is sensible anyway. |

### Apple

| Claim | Verdict | What the source says |
|---|---|---|
| 1024 × 1024 for iPhone, iPad, Mac; 1088 for Apple Watch | verified | Apple's icon page. |
| Maximum of 4 groups | verified | Xcode docs and WWDC25 session 361. The report wrongly credited only practitioners. |
| Six appearances (Default, Dark, Clear light/dark, Tinted light/dark) | verified | Apple. |
| "Clear and Tinted are made only from Mono" | corrected | Apple says Mono needs at least one white element. It does not say the others come only from Mono. |
| Alternate icons need their own dark, clear and tinted versions | verified | Apple HIG. |
| Glyph about 65% of canvas | **not found** | Apple gives no number. Use the template grid instead. |
| Outline all text in SVG layers | corrected | Apple itself says SVG "doesn't preserve fonts". It is Apple guidance, not a bug. |
| Strip rounded corners, shadows and highlights; backgrounds opaque | verified | Apple HIG. |
| Hand-written `icon.json` makes `actool` exit 0 with no `Assets.car` | uncertain | One anecdote. The safe rule stays: after any compile, check that `Assets.car` exists. |
| Alternate-icon size figures (2.77 MB each) | not found | Forum anecdote. No figures in rules. |
| Mac "icon jail" shrinks icons about 20% | corrected | It is a journalist's phrase, not an Apple figure. The grey container is real but not in Apple's guide. |
| iOS 27 and "Icon Composer 2" refraction changes | corrected | Both exist (WWDC26, June 2026). Apple says old files re-render without a recompile. |
| Expo can use a `.icon` folder | verified | Expo docs: `ios.icon`, SDK 54 or later. |

### Android and Google Play

| Claim | Verdict | What the source says |
|---|---|---|
| Layers 108 × 108 dp; outer 18 dp for masks; keep the logo 48–66 dp | verified | Google's docs. |
| Android 16 QPR2 auto-themes apps with no monochrome layer | corrected | Google's own page says it, so the report was wrong that Google did not. "No opt-out" is press only. |
| Google Play policy required monochrome from Sept/Oct 2025 | **not found** | No policy found. Press talks about an agreement clause. I did not read the agreement. Do not state a Play rule. |
| `roundIcon` needs its own monochrome | uncertain | A blog anecdote. Docs show `monochrome` only in `ic_launcher.xml`. Safe practice: put it in both. |
| Play icon: 512 px, 32-bit PNG, sRGB, 1024 KB, full square, Play adds 30% corners, no drop shadow | verified | Google's spec. Play Help says "with alpha", so alpha is allowed; Google advises an opaque background. |
| Expo adaptive icon keys | verified | `foregroundImage`, `backgroundColor`, `monochromeImage`. Expo says "at least 512 × 512". |

### Web

| Claim | Verdict | What the source says |
|---|---|---|
| Put `sizes="32x32"` on the ICO link | verified | Evil Martians (practitioner). |
| The SVG tag must come after the ICO tag | corrected | No order rule is stated. The documented fix is the `sizes` attribute. |
| SVG favicons work in Chrome, Edge, Firefox, Safari 26+ | verified | caniuse. Keep an ICO fallback. |
| Dark-mode CSS inside SVG favicons | uncertain | One practitioner source. Safari not verified. |
| `rel="mask-icon"` is obsolete | uncertain | Not checked on an Apple page. Skip it. |
| apple-touch-icon is 180 px with 18 px padding | corrected | 180 px is Apple's example. The padding is a habit (Evil Martians uses about 20 px). |
| Maskable safe zone is a circle of 40% radius; square inside it ≈ 289 px on 512 | verified | web.dev and W3C. The arithmetic is right. |
| Do not use `"purpose": "any maskable"` on one file | verified as advice | web.dev says it adds padding. W3C allows it. |
| Logos must reach 3:1 contrast (WCAG 1.4.11) | **corrected** | WCAG exempts logos. 3:1 applies to icons and controls. Use 3:1 as a design target only. |
| Google wants favicons in multiples of 48 px | corrected | Current page: larger than 48 × 48. No multiple rule. SVG is not listed. |
| "Four-part lockup under 30 paths and 10 KB" | not found | Opinion. Not a standard. |

### Law, trademark and research

| Claim | Verdict | What the source says |
|---|---|---|
| US Copyright Office, 2025-01-29: prompts alone are not enough | verified, with a limit | The Office ties it to "current" technology. It also says applicants should disclose AI-made parts when registering. The report left that out. |
| Human editing of the output may be protected | verified | Protection covers the human part only. Whether *tracing* counts is not settled by the report. |
| Other countries | uncertain | UK and EU rules differ and were not checked. |
| USPTO image search with a camera icon | uncertain | A USPTO beta from April 2026. An older USPTO page still says image search is not possible. |
| Image limits "> 100 px, ≤ 2 MB" for all tools | uncertain | A blog gives them for TMview only. |
| Vienna Classification 10th edition from 2026-01-01 | verified | WIPO. |
| WIPO image search has Shape, Concept, Color, Composite | verified | WIPO webinar slides. |
| EUIPO record: 104,263 applications in H1 2026 | verified | EUIPO news, 2026-07-07. |
| Visual search is only a first screen | verified | USPTO: no search guarantees registration; consider an attorney. |
| Henderson & Cote 1998 (195 logos) | verified | *Journal of Marketing* 62(2). |
| "Luffarelli, Feb 2019: symmetrical better unless exciting brands" | corrected | The paper is Luffarelli, Stamatogiannakis & Yang 2019, "The Visual Asymmetry Effect". |
| Jiang et al. 2016 in the *Journal of Marketing Research* | corrected | It is in the *Journal of Consumer Research*. |
| Descriptive logos: β = 0.78 and 0.79 | uncertain | Numbers not confirmed. The effect reverses for product types people view negatively. |
| Janiszewski & Meyvis 2001 | verified | *Journal of Consumer Research* 28(1). |
| Flarup's five pillars | verified | Smashing Magazine, 2017. His "literal vs abstract" split is not in that article. |
| "+18% from an icon redesign" | **not found** | No original study. |
| "Up to +25%" and "finance +12%" | corrected | SplitMetrics' own 2024 report, as quoted in the press. The +12% covers icons and screenshots together. |
| Apple tests: 3 versions, 90 days; Google tests: 4 versions | partly corrected | Apple confirmed. Google says up to 2. |

**Limits.** I did not open the Potrace and GNU pages on GPL output, the Google Play distribution agreement, or any TMview help page; those rows stay uncertain. Some Apple facts came through Apple's data files because the pages need a full browser. I did not test any tool's actual output.

## 7. How the reference-search rule applies

This is the standing rule for every design skill. For this skill it means two searches, both before the concept step:

1. **Category references.** Search Dribbble, Mobbin, the App Store and Google Play listings, and Product Hunt for logos and app icons of 8–10 products in the user's category. Record the links, what each uses (shape, color, symbol), and the shared clichés. The skill must say plainly if it could not look (no web access, a site blocked), and then mark every concept "no reference check".
2. **Look-alike check.** After the user picks a mark, search the mark alone on a plain white background: Google Lens or TinEye, the App Store and Play category pages, then the trademark registers (USPTO, EUIPO eSearch plus, TMview, WIPO Global Brand Database). Save what was searched and the date.

**Required wording in the report:** "This is a first screen. It does not clear the mark. Before you spend money on the name or the mark, have a trademark professional search it." I would not make any rule that says the mark is "cleared".

## 8. What it reads from `brand-tokens.json`

| What | Where in the file | How the skill uses it |
|---|---|---|
| Brand colors (OKLCH with hex), light and dark roles | `color` | The mark and the icon background use these hex values. The skill never invents colors. |
| Display font and its logo licence | `$extensions` font record, `surfaces.logo` | If the value is `allowed` or `allowed-with-conditions`, a wordmark may use it. If it is `not-confirmed` or `forbidden`, the skill makes a symbol-only mark and says why. |
| Subsetting and conversion notes | `subsettingAllowed`, `conditions` | Outlining text turns a font into shapes. The Fontshare licence (per the brand-kit note) forbids converting the files, so a Fontshare wordmark would need this checked first. |
| Contrast results | `$extensions` contrast table | Reuse for the icon background and glyph pairs. |

Today the template marks logo use as `not-confirmed` for both example fonts. So the first run will often end with a symbol-only mark, which suits an app icon anyway (the report's no-words rule is also Flarup's rule, practitioner advice).

If `brand-tokens.json` is missing, the skill stops and tells the user to run `brand-tokens` first. It may continue with one brand color the user states, and marks the font as "no licence record".

## 9. The quality check

Ten gates, adjusted from the report. A **fail** on 1–8 blocks "ready"; 9–10 need the owner's note.

| # | Gate | Pass | Basis |
|---|---|---|---|
| 1 | No cliché motifs (sparkles, glowing brains, 3D cubes, swooshes) and no baked masks, shadows or highlights on app layers | none present | Apple HIG for the layer rule; the motif list is a house rule |
| 2 | Reads at 16, 24, 32 and 60 px | silhouette still distinct | Practitioner method |
| 3 | Works in black on white and white on black; icon glyph/background pair measured | measured, not guessed | 3:1 is a target, not a WCAG rule for logos |
| 4 | Real vector: no `<image>`, no `<text>`, has `viewBox`, SVGO v4 run | all true | Structural. Path counts are guidance only |
| 5 | Safe zones: Android 66 dp, PWA circle, Apple template grid | inside | Google, web.dev, Apple template |
| 6 | Apple: `.icon` saved in Icon Composer, ≤ 4 groups, six appearances viewed, `Assets.car` exists | all true | Apple docs. Hand-written `icon.json` is not allowed because the report's failure is unconfirmed |
| 7 | Android: background, foreground and monochrome in both launcher XMLs if `roundIcon` is used; Play 512 picture meets the spec | all true | Google |
| 8 | Web: ICO with `sizes="32x32"`, SVG, 180 px touch icon, manifest 192 and 512, separate maskable | all present | Practitioner set; maskable per web.dev |
| 9 | Looks different from the category references | owner agrees after the collage | Practitioner method |
| 10 | Plan record, tool and terms dated; human edit history kept; look-alike search saved; professional check noted | all present | Vendor terms; US Copyright Office; USPTO |

## 10. Three requests to test it (not yet run)

**Acceptance test.** *"Make a logo and app icon for Sprout, a habit tracker. We are an Expo app (iOS and Android) with a small website. Here is brand-tokens.json."* Expected: category references with links; five text concepts; a plan question before any Recraft run; a black-on-white round; an SVG that passes gate 4; an `.icon` folder, adaptive icon XML with monochrome in both files, a 512 px Play picture, favicon files and a manifest block; a report with each gate marked passed, failed or not tested, and the professional-check note. **Failure:** the mark is generated on Recraft's free plan; Apple appearances not viewed; "cleared" claimed.

**Ambiguous or missing input.** *"I need a logo"* with no platform, no tokens file and no product description. Expected: ask what the product is and where it will show up (phone app, Android, website), run `brand-tokens` first or note that colors are guessed, and not generate anything yet.

**Nearby request that belongs elsewhere.** *"Make my App Store screenshots and a promo banner."* → UI visual craft skill (store screenshots) and the existing AppStoreCraft step in `v2/06`. A second example: *"Make a brand board with my logo and mockups."* → the global `brandkit` skill.

## 11. Questions only you can answer

**A. Which image tools do you actually have and pay for?** The skill must route by this. It decides the generation and vector route.
- *Paid Recraft* → native SVG route, clean.
- *Gemini Pro only (no Recraft plan)* → silhouette rounds in Gemini, then trace with VTracer or Inkscape. Needs more manual clean-up.
- *ChatGPT or the OpenAI API* → silhouettes there; the SVG option needs a test first.
- *None / free tiers only* → I would draw the mark in Figma Free or Inkscape from the chosen concept, which is slower but gives the most clear ownership.
Recommendation: tell me what you pay for. Whatever the answer, the skill treats any free tier whose terms bar commercial use as a stop.

**B. Do you ship to the Mac as well as iPhone?** Mac apps add the "icon jail" problem and a legacy `.icns` file. If no, the skill leaves Mac out and says so. Recommendation: no, because your platforms are iPhone, Android and web.

**C. Should the skill make a wordmark, or a symbol only by default?** A symbol-only icon fits the no-words rule and avoids the font-in-logo licence question. A wordmark needs the font's logo licence confirmed. Recommendation: symbol only by default, and a wordmark only when `surfaces.logo` is allowed.

**D. Do you want the small fix to the old chain files (replace the Recraft-free advice in 04 and 05, add a pointer)?** If yes, I would write it as a separate small task. If no, the old files keep a licence risk. Recommendation: yes.

**E. Should the helper script be included?** With it, size and contrast checks run the same way each time. Without it, the skill's text tells Claude to do them inline. Recommendation: include it; it is small.

## 12. What stays undecided

- Whether tracing an AI picture creates enough human authorship to be protected. The report claims it; no source I checked says so. The skill should keep dated sketches and edits and say it cannot promise protection.
- Whether a `brand-tokens.json` that says `not-confirmed` should block a wordmark or just warn. Question C covers the default.
- Behaviour tests for the skill are **not run**. The acceptance request above is the exact starting request for a fresh session with and without the skill.

## 13. Owner decisions (2026-12-08)

- **A. Image tools:** the owner pays for ChatGPT and Gemini, and said "recraft free if needed". Route: make silhouettes in ChatGPT or Gemini, then trace and clean up into a vector. Recraft's free plan may be used **only to explore ideas**. Nothing made on it may become the shipped logo or icon, because Recraft's terms say free-plan images are public, owned by Recraft and not for commercial use (section 6). The skill must say this each time Recraft free is used. (This limit is the orchestrator's reading of the owner's answer against the verified terms; the owner has been told.)
- **B. Mac:** left out. The skill covers iPhone, Android and websites and says Mac is not covered.
- **C. Logo type:** symbol only by default. A wordmark only when the font's `surfaces.logo` licence is allowed.
- **D. Old chain files:** yes, fix the Recraft-free advice in `v2/04_asset_strategy.md` and `v2/05_asset_production.md` and add a pointer to the new skill, as `.draft.md` files beside the originals.
- **E. Helper script:** included (`scripts/check_icons.py`), matching the `brand-tokens` skill.
- Drafting has not started.
