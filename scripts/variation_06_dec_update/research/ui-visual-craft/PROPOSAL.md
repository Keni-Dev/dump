# Proposal: a UI visual craft skill

Date: 7 December 2026. Status: proposal only. Nothing has been drafted, and no file outside this folder was changed.

## Short version

**Recommendation: an upgrade, delivered as a small companion skill on top of the existing UI/UX design kit.** The kit already owns the process: references, direction choice, rendered checks, honest records. What it lacks is the current platform facts and the per-screen checks: iPhone (iOS 26/27), Android 16, web accessibility numbers, store screenshot sizes, dark mode, right-to-left layouts, and a list of old rules that are now wrong. The new skill adds only those things and points back to the kit for everything else. The kit's files stay as they are.

About a third of the report's rule-worthy claims were wrong or overstated. Examples: Apple's 44 pt is a default size, not the minimum; the European Accessibility Act does not yet require WCAG 2.2; Google allows a 2.3:1 screenshot aspect, not 2:1; Hoober criticised thumb-zone charts in 2013, not 2022. The skill must use the corrected versions.

## 1. Who uses it, what they give, what they get (one sentence)

A person building or reviewing an iPhone app (SwiftUI), a React Native/Expo app (iOS and Android), or a website gives Claude a screen (screenshot, code, link or plan) plus the platform. They get back a per-platform list of visual-craft fixes and checks, each tied to a dated source, with every check marked passed, failed or not tested.

## 2. What I read

- The report `research/gemini-reports-2026-12/01-ui-visual-craft.md`, all 385 lines (the export ends mid-way through works-cited item 152).
- `master-prompts/master-prompt-builder.md`, `master-prompts/SKILL-MAP.md` (row "UI/Visual Craft"), `skills/research/SKILL.md`, `skills/research-deep/SKILL.md`.
- Kit: `SKILL.md`, `README.txt`, `references/visual-craft.md`, `references/product-types.md`, `references/verification.md`, `references/research-notes-2026-11.md`, `claim-audit.json`, `outline.yaml`, `fields.yaml` (start), `results/Visual_craft_and_distinctive_UI.json` (all keys, all sources and findings, the start of each long field), `kit-prompts.json` (all nine prompt titles, plus the full text of `directions`, `system` and `evaluate`), and the chapter headings of `guide-content.json`.
- Searched for absolute rules (not read in full): `master-prompts/v2/02_emotional_spec.md`, `master-prompts/mobile-master-prompt.md`, `master-prompts/web-master-prompt.md`, `research/master-prompts-audit-2026-10-23/REPORT.md` (used as leads only).

## 3. What the kit already covers (keep these as they are)

| Kit section | Why it stays |
|---|---|
| `SKILL.md` → "Choose the scope" (new surface / extension / small repair / review) | The new skill should reuse these four routes, not invent new ones. |
| `references/visual-craft.md` → "Hierarchy and visual load", "Padding, spacing and alignment", "Font family, size, weight and line height", "Icons and initials", "Tables, filters and motion" | Good inspection method. It deliberately avoids universal values. The new skill adds platform numbers beside it and does not replace it. |
| `references/verification.md` → "Rendered composition", "Interaction and accessibility", "Record evidence honestly" | Already says 24×24 CSS px is the WCAG AA floor and 44 px is a comfort target. Already says unrun checks cannot pass. The new skill reports into this format. |
| `references/product-types.md` table | Surface-first branching (staff tool vs marketing vs native mobile). The new skill's screen checklists hang off these rows. |
| `claim-audit.json` → `universal_style_bans`, `conversion_91` | Already settled: no universal font/colour bans, and no "AI slop converts 91% lower" claim. The report repeats a ban list, so the new skill must keep the kit's position. |
| `kit-prompts.json` → `system` prompt ("Measure actual color pairs… Do not write a checkmark for an unperformed evaluation") | The same honesty rule applies to every number in the new skill. |

**Dependency a rewrite could break:** `guide-content.json` and `kit-prompts.json` generate `index.html` through `build_kit.py`. Editing the kit would mean editing the JSON sources and rebuilding. This proposal avoids that by not touching the kit at all.

## 4. The gap

The kit tells you *how to look* but gives almost no *current platform facts*. Missing today:

1. **Platform rules with dates.** Liquid Glass layer rule and its variants. Apple control sizes (44 pt default, 28 pt minimum). Dynamic Type default sizes. Android 48 dp targets. Android 16 edge-to-edge. Material 3 Expressive components. Expo's native glass view.
2. **Per-screen checklists.** Navigation, cards/lists, forms, dashboards, empty/error/loading states, dark mode.
3. **Localization and right-to-left.** Short-label expansion budgets and what to mirror and not mirror.
4. **Store screenshots for 2026.** Required Apple slot, iPad, the coming iPhone Duo sizes, Google Play rules.
5. **An "outdated rules" list** so agents stop repeating old advice ("never #000", "48 px Android", "6.9-inch is the required screenshot", "WCAG 2.2 is EAA law").

The older master prompts (`mobile-master-prompt.md`, `web-master-prompt.md`, `v2/02_emotional_spec.md`) contain some of these numbers, but mixed with bans the kit has already rejected. Some of their numbers are also now wrong.

## 5. Upgrade, new, or keep?

**Upgrade.** The builder's test is "same user, same input, same intended output already has a home". That is true here: the kit's user and output (a reviewed screen) are the same. The owner has asked for one separate skill per area, so the upgrade ships as a **companion skill** that the kit's step "Before visual implementation, read visual craft" can lean on. It does not fork or replace the kit.

**Concrete example.** Someone asks: "Review my React Native settings screen on iPhone and Android." Today the kit makes Claude inspect hierarchy, spacing and states, then mark rendered checks, but it never tells Claude:

- Glass belongs only on the iPhone toolbar, not the list.
- A 40 dp toggle needs a 48 dp touch area on Android.
- Android 16 forces edge-to-edge, so the bottom row must clear the gesture bar.
- On iPhone, 28 pt is Apple's stated floor and 44 pt the default.

With the companion skill, those four checks appear by platform, each with its source and date. The kit's verification format records whether they passed.

**Why not "new":** a separate full workflow would duplicate the kit's research, directions and verification stages, and the two would drift apart. **Why not "keep":** the platform facts are missing and the older prompts carry wrong numbers.

## 6. Proposed format and files

A small kit-style skill with one entry file and reference files read only when needed. It is not a chain, because no step waits on another's output.

Proposed location: `master-prompts/ui-visual-craft/` (the builder's default for a new workflow). The owner may prefer `skills/ui-visual-craft/`; see question 1.

| File | What it holds |
|---|---|
| `SKILL.md` | Trigger, routes (build a screen / review a screen / dark mode / right-to-left / store screenshots), boundaries, and the rule that every number carries its "checked on" date. It points to the kit for references, direction choice and rendered verification. |
| `references/platform-rules.md` | Three short sections (iPhone SwiftUI, Android via React Native/Expo, web), each a table: rule, value, source link, date checked, limits. Only verified or corrected items from section 8. |
| `references/screen-checklists.md` | Navigation, cards/lists, forms, dashboards, empty/error/loading, dark mode, localization/RTL. Each line is labelled **standard**, **platform guidance** or **starting default (change with a reason)**. |
| `references/store-screenshots.md` | Apple and Google size/format rules with dates, plus a reminder to re-check the live pages before upload. Visual hierarchy advice is labelled as practitioner opinion. |
| `references/outdated-rules.md` | Old rule → current rule → evidence, from the corrected rows below. |
| `evals/cases.md` | The acceptance test, the ambiguous case and the "should go elsewhere" cases from section 10. |

**How it connects without breaking anything:**

- Kit files are unchanged. The new `SKILL.md` says: for references, choosing directions and rendered checks, follow `research/ai-design-workflow/SKILL.md` and record results in its verification format.
- Its research trail is this folder: `outline.yaml`, `fields.yaml`, `results/*.json`.
- **Boundaries:**
  - Brand fonts, palette and tokens go to the brand kit skill (`research/brand-kit/`, researched in parallel).
  - Animation timing goes to the motion skill.
  - Paywalls and onboarding go to the onboarding skill.
  - Usability testing with people stays in the kit.
  - Flutter is out of scope.

## 7. What the research checked

Five checks, one per topic, saved in `results/` and each passing `skills/research/validate_json.py` (6 of 6 fields):

| File | Claims | Verified | Corrected | Uncertain |
|---|---|---|---|---|
| `Apple_iOS_26_platform_rules.json` | 15 | 9 | 3 | 3 |
| `Android_Material_3_Expressive_rules.json` | 17 | 6 | 4 | 7 |
| `Web_contrast_and_accessibility_thresholds.json` | 17 | 11 | 4 | 2 |
| `Store_screenshot_requirements_2026.json` | 9 | 6 | 2 | 1 |
| `Outdated_rules_and_cross_cutting_claims.json` | 22 | 10 | 7 | 5 |

Not redone, because the kit verified them in Oct–Nov 2026: WCAG 2.2 target size 24×24 CSS px; criterion 2.3.3 is AAA; DTCG 2025.10 is a stable format; no universal font/colour bans.

**Limits.** The m3.material.io and m2.material.io pages load their content with JavaScript, so several Android values could not be read and stay uncertain. Apple's HIG was read through Apple's own data files. I re-checked the most surprising finding (Apple 44 pt default, 28 pt minimum) against Apple's accessibility page myself and it matches. I could not re-open Apple's screenshot page myself, because it needs a full browser, so that row rests on one check.

## 8. Claims table

Verdicts: **verified** = the original source says it. **corrected** = partly true, and the right version is shown. **uncertain** = no original source could be reached, so it must not become a rule.

### iPhone (SwiftUI) and Expo on iOS

| Report claim | Verdict | What the skill may say | Source (checked 2026-12-07) |
|---|---|---|---|
| Liquid Glass only on the navigation/control layer; content stays on solid surfaces | verified | Glass is for controls and navigation floating above content, not the content layer. | Apple HIG Materials |
| `.clear` only over rich media, with a dimming layer when bright | verified | `.regular` for text-heavy controls. `.clear` over photos/video; consider a ~35% dark dimming layer if the content is bright. | Apple HIG Materials |
| Must put all glass in one `GlassEffectContainer` | corrected | The container is for blending and morphing nearby glass shapes. It is not a required wrapper. | SwiftUI docs, WWDC25 session 323 |
| One `.glassProminent` primary action, trailing side of toolbar | verified (the report's word "opaque" is wrong) | Use the prominent style for one key action such as Done. | HIG Toolbars, SwiftUI docs |
| `tabBarMinimizeBehavior(.onScrollDown)`, search tab role | verified | Exists from iOS 26. Minimizing works on iPhone only. | HIG Tab bars, WWDC25 323 |
| Remove custom sheet backgrounds so system glass shows | verified, with a limit | Apple suggests considering removal. `presentationBackground` is not deprecated. | WWDC25 323 |
| `ConcentricRectangle(corners: .concentric, isUniform: true)` | uncertain (exact signature) | `ConcentricRectangle` and `containerShape` exist from iOS 26. Check the signature in Xcode before writing it into code. | SwiftUI docs |
| 44×44 pt is the minimum touch target | **corrected** | Apple: **44×44 pt default, 28×28 pt minimum** (iOS/iPadOS). Aim for 44. Anything below 44 needs a reason. Never go below 28. | Apple HIG Accessibility (re-checked by me) |
| Dynamic Type Large sizes (Large Title 34, Title 1 28, Title 2 22, Title 3 20, Headline 17, Body 17, Caption 1 12, Caption 2 11) | verified | Use text styles, not fixed sizes. Test the largest accessibility sizes. | HIG Typography |
| SF Pro switches Text→Display at 19/20 pt | corrected | System fonts use continuous optical sizes. No manual switch is needed in code. | HIG Typography |
| iOS 26 stopped auto-uppercasing list section headers | uncertain | Do not state it. | none found |
| iOS 26.1 Clear/Tinted toggle; iOS 27 slider (Sept 2026) | verified (26.1 only through a secondary source) | Users can make glass clearer or more tinted, so test both ends. | Apple Newsroom 14 Sep 2026; 9to5Mac |
| Exact behaviour under Reduce Transparency / Increase Contrast | uncertain | Apple says glass looks different under these settings but publishes no exact rules. Test on device. | HIG Materials, Accessibility |
| (gap) Expo can render native glass | verified | `expo-glass-effect` (GlassView): iOS 26+ only, plain view elsewhere. | Expo docs |

### Android (React Native/Expo builds)

| Report claim | Verdict | What the skill may say | Source |
|---|---|---|---|
| 48×48 dp target, ~8 dp spacing | verified | 48 dp, not "48 px". A 40 dp visual can sit inside a 48 dp touch area. | Google Accessibility help |
| Edge-to-edge enforced at SDK 35; Android 16 removes opt-out | verified | Lay out for system bar insets. Expo SDK 54 is always edge-to-edge on Android. | Android 15/16 behaviour changes; Expo SDK 54 notes (vendor) |
| Surface container roles replaced elevation overlays and `surfaceVariant` | corrected | The `surfaceContainer*`, `surfaceDim` and `surfaceBright` roles exist. `surfaceVariant` is **not** deprecated. | Compose ColorScheme reference |
| BottomAppBar replaced by toolbars | corrected | Deprecated in the Views library docs. Compose 1.5.0 still ships BottomAppBar as stable, alongside the new floating toolbars. | Material Components docs; Compose release notes |
| Segmented buttons replaced by connected button groups | uncertain | ButtonGroup and SplitButton are new in Compose 1.5.0. No official "replaced" statement was found. | Compose release notes |
| Compose Material3 1.5.0 stable on 2 Dec 2026 | corrected | 1.5.0 stable on 18 Nov 2026. 1.6.0-alpha02 on 2 Dec. | Compose release notes |
| Icons: 24 dp grid, 20 dp live area, 2 dp stroke | corrected | Grid and live area are confirmed. 2 dp is a limit, not a required stroke. Material Symbols have variable weight. | Material system icons |
| Dark surface tone 10, primary tone 80, card 12 dp, sheet 28 dp, list row 56 dp, three contrast levels | uncertain | Do not state these as rules until m3.material.io is read in a browser. | m3.material.io (would not render) |
| bodyLarge 16 sp | verified | Default body size 16/24 (font can change). | Compose Material 3 guide |

### Web and accessibility

| Report claim | Verdict | What the skill may say | Source |
|---|---|---|---|
| 4.5:1 text, 3:1 large text (AA) | verified | Large = 18 pt, or 14 pt bold. | WCAG 2.2 |
| Every input outline needs 3:1 | corrected | 1.4.11 needs 3:1 for whatever is *needed* to identify a control or its state. A border is not always needed. | WCAG 2.2 Understanding 1.4.11 |
| Text spacing 1.5 / 2 / 0.12 / 0.16 | verified | A tolerance test: content must not break when a user applies these. It is not a style to use. | WCAG 2.2 |
| 2.4.11 AA, 2.5.7 AA, 3.3.7 A, 3.3.8 AA | verified | — | WCAG 2.2 |
| WCAG 2.2 AA is required by the European Accessibility Act | **corrected** | The Act names no WCAG version. The cited standard EN 301 549 v3.2.1 maps to WCAG 2.1 AA. v4.1.1 (WCAG 2.2) was published Sept 2026, and its official citation date is unconfirmed. Recommend 2.2 AA as the target, since it includes 2.1. | Ireland NDA notice; Deque (secondary) |
| APCA must pass alongside WCAG (Lc 75 body / 90 small / 45 headings) | corrected | APCA is a *candidate* for WCAG 3. The WCAG 3 draft (10 Sep 2026) says its contrast method is undecided. APCA's own levels: Lc 90 preferred body, 75 minimum body, 60 other text, 45 large heavy text. Use it as an optional second opinion, mainly for dark mode, never as a pass/fail standard. | WCAG 3.0 draft; APCA docs |
| `#6e6e6e` on white = 5.10:1 and about Lc 75 | verified (ratio); Lc is our own calculation | 5.10:1 computed. "Lc 71.6" belongs to `#767676` (4.54:1). | local calculation |
| OKLCH, `color-gamut`, `color-scheme` usable | verified | Widely supported. Relative colour syntax is newer, so use a fallback. | MDN; web-features |
| HSL is not perceptually even | verified (the report's example is wrong) | True. Evil Martians uses blue vs purple, not yellow vs blue. | Evil Martians |

### Store screenshots (2026)

| Report claim | Verdict | What the skill may say | Source |
|---|---|---|---|
| Required iPhone slot is now "Dynamic Island, medium" 1206×2622 or 1179×2556 | verified for today; the report's dating is wrong | Apple's live page requires the *medium* slot. Large (1320×2868 etc.) is a separate slot. No dated "Oct–Nov 2026 change" was found. Re-check before each upload. | App Store Connect screenshot specs |
| 1–10 screenshots, PNG/JPEG, no alpha, no rounded corners | corrected | 1–10 **per device size**, no transparency. Apple's page says nothing about rounded corners. | same |
| iPad 13-inch 2064×2752 or 2048×2732 if the app runs on iPad | verified | — | same |
| iPhone Duo sizes required April 2027 (iOS 27.1 SDK) | verified | Outer 1398×2034, inner 2007×2853. | same; Apple developer news |
| Google Play: 2–8 screenshots, 320–3840 px, aspect within 2:1 | corrected | Aspect limit is **2.3:1**. At least 4 screenshots at ≥1080 px qualify for recommendations. Feature graphic 1024×500, no alpha. Icon 512×512 32-bit PNG **with** alpha. | Play Console help |
| Most users never scroll past screenshot 3 | uncertain | Vendor blogs only, with conflicting figures. Say "put the main message first" as advice, not as a measured fact. | ASO vendor blogs |

### Old rules the report calls outdated

| Report claim | Verdict | What the skill may say | Source |
|---|---|---|---|
| Hoober repudiated thumb-zone heatmaps in 2022 | corrected | He questioned thumb-sweep charts in his **Nov 2013** column: people shift grip, and the screen centre suits dense targets. The 2013 grip data is 49% one hand / 36% cradled / 15% two hands, from 1,333 observations. "75% use one thumb" was not found. | UXmatters 2013 (two columns) |
| Keep primary actions out of top corners | uncertain | A practitioner heuristic, not Hoober's finding. Fine as a review question. | — |
| Thumb floor 9.2 mm / 9.6 mm | verified | From 2006 small-screen devices. Background support for generous targets, not a modern spec. | Parhi et al. 2006 |
| Short labels grow 200–300% in translation | verified | Labels up to 10 characters: plan for 2–3× width (English to European languages). | W3C i18n (IBM data) |
| CJK shrinks 10–50%; Arabic/Thai clip diacritics | corrected | W3C says CJK can still need *more* width, and some scripts need taller lines. The rule "no fixed-height text boxes" still holds. | W3C i18n |
| Mirror back arrows, progress and navigation in RTL | verified | — | Apple HIG Right to left; Material 1 |
| Never mirror clocks, logos, real-world objects, number digits | verified | Clocks, logos and photos stay. Digits stay in order, but a sequence showing progress reverses. | Apple HIG; Material 1 |
| Never mirror media controls; checkmarks | corrected | Media controls: Material 1 only (Apple says flip progress controls). Checkmarks: Apple only. Write the rule per platform. | Apple HIG; Material 1 |
| Hebrew keeps timelines and media left-to-right | uncertain | No source. Drop it. | — |
| Never use pure black in dark mode (halation) | corrected | Material 2 suggests #121212. Apple's own dark background is pure black (WWDC 2019, medium confidence). "Halation" is practitioner talk. Make it a per-platform choice, not a ban. | Material 2; WWDC 2019 session 214 |
| Dark text on light reads better (Piepenbrock 2013) | verified | Lab acuity/proofreading result. Supports offering light mode and testing small text in dark mode. It does not ban dark mode. | PubMed 23654206 |
| Legge & Bigelow: 0.2–2° fluent range; bold impairs reading | range verified; bold claim not found | Drop the bold claim. | J Vision 2011 |
| Baymard 2026: 75% "mediocre", 94% nav scope, 93% generic errors | verified (headline numbers only) | Large ecommerce sites. Useful as reasons for checklist items, not as targets. | Baymard (headlines public, details paywalled) |
| 60-30-10 is "superseded" | uncertain | Nothing authoritative supersedes it. It is an interior-design habit, so simply leave it out. | — |

**Practitioner numbers that stay "starting defaults" only** (no standard behind them): the 4/8/16/24/32/48/64 spacing scale, 40–60% whitespace, "3–4 dashboard sections, 6–8 cards max", the weight tiers 600–700/500/400, the tracking values, the two-layer shadow recipe, 45–75 character line length, and 300–500 px form width. Sources are Refactoring UI summaries, Kasava and LogRocket. The skill may offer them as a place to start and must allow a reasoned change. This matches the kit.

## 9. Conflicts between the report and the kit

| Topic | Report says | Kit says | Evidence supports |
|---|---|---|---|
| Fixed numbers (spacing scale, whitespace %, card limits) | Hard rules, "reject arbitrary values" | Exact values come from the chosen system and content | **Kit.** Practitioner sources only. Keep the numbers as labelled defaults. |
| "AI slop" ban list (purple gradients, flat Inter, emoji icons, three-card grids) | Deterministic linter | Reason test; no universal bans (`claim-audit.json`) | **Kit.** No outcome evidence. Turn each item into a review question ("is this here for a reason?"). The one exception: emoji as UI icons, which is an accessibility and consistency issue on its own. |
| Touch target minimum | 44 pt iOS minimum | "Commonly 44 px or larger where the platform calls for it" | **Kit's wording, refined:** 44 pt default, 28 pt Apple floor, 48 dp Android, 24 px WCAG AA floor. |
| APCA | Mandatory second gate | Measure the actual pairs | **Kit**, with APCA as an optional extra. |
| Legal standard | WCAG 2.2 AA required by the EAA | Not stated | Neither as written. Target 2.2 AA; the legal reference is still 2.1 AA via EN 301 549 v3.2.1. |
| Pure black | Banned (older prompts agree) | Not stated | Neither. It depends on the platform. |
| AI grading its own UI "by eye" | Can't be trusted | AI critique finds issues; it cannot replace users | **Agree.** Keep the kit's wording. |
| Older prompts' "48 px Android" and "6.9-inch screenshot required" | — | — | Both out of date: use 48 dp and the medium Dynamic Island slot. |

## 10. Test cases (for the drafting step; not run)

**Acceptance test.** Request: *"Review this settings screen. Here is the SwiftUI code and an Android screenshot of our Expo build. We ship in English and Arabic, and the iPhone version uses Liquid Glass."*

- **Expected:** findings split by platform. Checks:
  - glass on controls only;
  - 44 pt default / 28 pt floor and 48 dp touch areas;
  - Dynamic Type at the largest sizes;
  - Android edge-to-edge insets;
  - RTL: back arrow flipped, clock and logo not flipped;
  - Arabic line height;
  - contrast measured with numbers, or marked not tested.

  Each rule cites its source and date. Rendered checks go into the kit's verification format.
- **Failure:** any of these:
  - calls 44 pt Apple's minimum;
  - says the EAA requires WCAG 2.2;
  - bans a font or colour without a reason;
  - claims a contrast pass without measuring;
  - flips a clock or a logo;
  - picks brand fonts (that belongs to the brand kit).

**Ambiguous / missing-input case.** *"Make my app look more premium"* with one screenshot and no platform named.

- **Expected:** work out the platform from the screenshot if possible, otherwise ask one plain question. Do not impose a style. Send direction choice to the kit's "directions" step and fonts/palette to the brand kit. List only the craft fixes the screenshot can actually show.

**Nearby requests that should go elsewhere:**

- "Pick fonts and colours for my brand" → brand kit skill.
- "Make the tab switch feel springy" → motion skill.

## 11. Questions only you (the owner) can answer

Each is optional; drafting can start with my recommended answer.

1. **Should the existing UI/UX kit point to the new skill?**
   - **Recommended: no edit for now.** You call the new skill by name and the kit stays untouched.
   - **Yes:** add one line to the kit's `SKILL.md`, so the kit uses the new skill automatically. But that edits a finished kit and means rebuilding its guide.
   - The answer also decides the folder: `master-prompts/ui-visual-craft/` (the builder's default) or `skills/ui-visual-craft/` (beside your other installed-style skills).
2. **How strict should the numbers be?**
   - **Recommended:** only standards and platform minimums (WCAG levels, 28 pt / 48 dp / 24 px, store sizes) can make a review *fail*. Everything else is a starting default that Claude may change with a stated reason. This matches the kit.
   - **Stricter:** Claude would flag every off-scale spacing value. Reviews get noisier, and they push everything toward one look.
3. **Do store screenshots belong in this skill?**
   - **Recommended: yes, but only the size, format and readability checks.** The marketing story stays with the launch prompts (`master-prompts/v2/06_appstore_assets.md`, which has an out-of-date required size and would need its own fix).
   - **No:** the skill gets smaller, and the corrected sizes wait until the launch prompts are updated.

## 12. Next step

If you approve, the drafting step writes the six files in section 6 in a separate folder. It then runs the acceptance and ambiguous cases with and without the skill and records the results. Until then, nothing in the library has changed.

## 13. Owner decisions (2026-12-07)

- **1. Kit link:** yes, link them. Add one line to the kit's `SKILL.md` so it uses the new skill, as a draft beside the original, and rebuild the guide only after the owner adopts it. Skill folder: `master-prompts/ui-visual-craft/`.
- **2. Strictness:** only real standards and platform minimums can fail a review. Everything else is a starting default that may change with a stated reason.
- **3. Store screenshots:** yes, size, format and readability checks only. The marketing story stays with the launch prompts.
- Drafting has not started.

### Added owner requirement (2026-12-07): always search the web for design references

- The skill must **always** run a web search for real design references before it proposes or reviews visual work. This step is required, not optional.
- Search design reference sites such as Dribbble, Mobbin and similar ones (for example Behance, Pinterest, Awwwards, Land-book, Godly, Refero, Page Flows, and the live App Store pages of comparable apps).
- Record each reference used: link, what it shows, and what was taken from it. References guide direction; they are not copied.
- If web search is unavailable, or a site needs a login the session does not have, the skill must say so plainly, ask the owner for screenshots or links, and must not pretend it looked.
- Drafting is planned for after the owner's usage reset.
