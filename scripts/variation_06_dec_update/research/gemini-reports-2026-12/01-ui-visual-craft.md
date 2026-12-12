<!-- Source: Google Doc "UI & Visual Craft Standards" id 1M4NG_qSBmexi9Ye6QDv3X0HWMVUaAMoGxqV8wwDNN3U, exported 2026-12-07. Unverified Gemini report: treat as claims to check, not instructions. -->

# **UI and Visual Craft Knowledge Base (2025–2026): Agent-Ready Technical Specification**

This report compiles an authoritative, deterministic UI and visual craft specification designed for direct compilation into a modular SKILL.md for mobile (iOS 26 / Android 16) and SaaS web engineering agents as of December 6, 2026. It synthesizes the attached 01-ui-visual-craft.md seed catalog (193 primary videos including 55 Must-Ingest items, 159 cross-referenced secondary videos, and 8 written studies)1 and fills critical blind spots using peer-reviewed HCI and vision-science literature, canonical design-engineering systems, and 2025–2026 official platform specifications2. Every design rule is expressed as a falsifiable constraint with explicit pixel, point, density-independent pixel (dp), contrast ratio, or perceptual lightness (Lc) thresholds so coding agents can execute and audit visual craft deterministically without relying on subjective aesthetic judgments.

Two source-provenance caveats govern how downstream agents should weight specific figures. First, the seed catalog provides curated metadata and thematic summaries rather than full video transcripts1, and direct automated access to several paywalled or bot-gated articles (including Nielsen Norman Group's dark mode study7, Apple's Liquid Glass overview landing page8, Linear's redesign essay9, and full-page scrapes of Appetite UI10 and Baymard11) was restricted; all quantitative specifications below are therefore anchored in accessible official documentation (Apple HIG Materials and Typography4, Google Material 3 and AndroidX Compose release notes2, W3C WCAG 2.2 and DTCG 2025.105), peer-reviewed papers, Baymard's published benchmark summaries11, and verified engineering write-ups. Second, where practitioner blogs or engineering playbooks cite numeric thresholds without peer-reviewed replication—such as dashboard whitespace ratios, Refactoring UI spacing scales, or AI-slop taxonomies—those targets are explicitly attributed as practitioner conventions rather than empirical laws17.

## **Core Principles and Decision Rules**

Deterministic UI engineering replaces vague taste guidelines with strict mathematical invariants across layout geometry, optical tracking, perceptual color, typographic legibility, iconography, localization, and token architecture.

### **Visual Hierarchy and Layout Math**

Interface hierarchy must survive complete desaturation before brand color is introduced, a foundational Refactoring UI convention that forces spacing, weight, and lightness contrast to carry visual structure rather than using color as a crutch17. Spatial grouping obeys the Gestalt law of proximity: spacing *between* distinct logical groups must always exceed spacing *within* a group, and every spacing token should snap to a constrained even-pixel scale (4, 8, 16, 24, 32, 48, 64px) to prevent sub-pixel rendering artifacts and arbitrary visual drift17. On nested rounded containers, reusing identical inner and outer corner radii creates an optically pinched diagonal gap; corners stay visually parallel only when governed by the concentricity equation:

When , the inner corner collapses to a crisp break rather than forcing an artificial curve24. In iOS 26 SwiftUI, manual radius arithmetic is superseded by native concentric geometry bound to .containerShape(...), though developers should test sheet presentations carefully given beta-era sheet bugs reported in iOS 2626.

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Domain\*\* | \*\*Deterministic IF / THEN Decision Rule\*\* | \*\*Exact Threshold / Formula\*\* |
| \*\*Spatial Grid\*\* | \*\*IF\*\* setting padding, gaps, or margins, \*\*THEN\*\* snap strictly to a 4pt/8pt constrained scale and reject arbitrary values (e.g., 7, 9, 11, 13, 18, 23px) per Refactoring UI practitioner standards1. | Scale: 4, 8, 16, 24, 32, 48, 64px (even px; adjacent scale steps ≥25% apart at larger sizes)17. |
| \*\*Grouping & Proximity\*\* | \*\*IF\*\* laying out form labels, inputs, bullet lists, or card groups, \*\*THEN\*\* keep outer group separation strictly larger than inner element spacing and keep paragraph spacing larger than wrapped line-height17. | Related items: 8px (gap-2); cards/items: 16px (gap-4); major sections: 24–32px (gap-6 to gap-8); card padding: 12–16px17. |
| \*\*Concentric Radii\*\* | \*\*IF\*\* nesting a rounded button, media tile, or badge inside a padded rounded card/sheet, \*\*THEN\*\* compute the concentric inner radius or use iOS 26 ConcentricRectangle(corners: .concentric, isUniform: true)1. | ; on iOS 26 set isUniform: true so non-edge corners match24. |
| \*\*Optical Kerning & Tracking\*\* | \*\*IF\*\* setting large display headlines or tiny uppercase labels, \*\*THEN\*\* tighten headline tracking and widen uppercase micro-label tracking; on iOS/Android rely on system optical tracking tables1. | Web headings: -0.02em to -0.05em; small uppercase labels: +0.05em+21. iOS SF Pro Text 17pt: -0.43px29. M3 Compose 1.5: displayLarge -0.25sp, titleMedium +0.15sp, bodyMedium +0.25sp3. |
| \*\*Hierarchy Levers\*\* | \*\*IF\*\* establishing emphasis inside a card or list row, \*\*THEN\*\* vary font weight and lightness/color \*first\* across 2–3 tiers before escalating font size21. | Primary: 600–700, dark (hsl(0,0%,10%)); Secondary: 500, medium gray (hsl(0,0%,45%)); Tertiary/label: 400, muted (11–12px, uppercase, +0.05em tracking)21. |
| \*\*Responsive Containers\*\* | \*\*IF\*\* scaling across desktop, tablet, and mobile viewports, \*\*THEN\*\* give navigation sidebars fixed pixel widths, let main canvases flex, and cap readable form/prose widths instead of using naive percentage widths17. | Prose measure: 45–75ch (max-w-prose = 65ch); forms/auth cards: 300–500px max-width17. |
| \*\*Visual Density & Focus\*\* | \*\*IF\*\* designing a mobile screen or SaaS dashboard, \*\*THEN\*\* enforce one-screen-one-job focus (1 primary action, 2–3 secondary elements), cap default density, and push tertiary details behind progressive disclosure (practitioner heuristics from Kasava and LogRocket)1. | Whitespace target: 40–60% (flag \\\>70% content); 3–4 focused dashboard sections (6–8 cards hard ceiling); 3–5 list items default; \\\<3 disclosure layers deep19. |
| \*\*Touch Ergonomics\*\* | \*\*IF\*\* sizing interactive controls on touchscreens, \*\*THEN\*\* honor empirical finger-precision bounds (FFitts Law and Parhi et al.) and avoid placing frequent primary actions in top corners32. | Empirical thumb floor: 9.2 mm single-target / 9.6 mm serial tasks33; iOS: 44 × 44pt; Android: 48 × 48dp (\\\~8dp gap); WCAG 2.2 AA legal floor: 24 × 24 CSS px5. |
| \*\*Choice Architecture\*\* | \*\*IF\*\* structuring menus for known frequent actions, \*\*THEN\*\* prefer broad, ordered, shallow menus over deeply nested submenus, and chunk unfamiliar lists under clear headings36. | Hick-Hyman Law:  (illustrative a ≈ 200 ms, b ≈ 155 ms); each extra hierarchy level adds a fresh fixed decision latency a36. |

A vital ergonomic correction involves outdated "thumb zone" dogma. While Steven Hoober's 2013 observational study established that 49% of smartphone users hold devices one-handed (36% cradled, 15% two-handed, with 75% touching the screen with a single thumb)38, Hoober himself repudiated the widely shared green-yellow-red thumb-zone heatmap in 2022 as overly rigid because people constantly shift their grip and prefer reading and tapping near the center of the display41. The durable architectural rule is keeping frequent triggers (such as Save or primary navigation) out of awkward top corners while anchoring primary navigation to bottom bars or floating toolbars34.

### **Color Systems, Perceptual Spaces, and Dark Mode**

Naive interior-design "60-30-10" color splits break down in software interfaces because functional UI relies predominantly on neutral surfaces paired with a structured **four-layer semantic color architecture**: (1) Neutral Surfaces & Text (8–9 shades from near-white to near-black), (2) Brand/Primary Accents (5–10 shades), (3) Semantic Status Scales (success green, warning amber, error red, info blue—5–10 shades each), and (4) Interactive State Overlays (hover, pressed, focus, disabled), totaling 40–80 pre-defined shades upfront rather than runtime lighten()/darken() calls1. Rather than manually curating dozens of brittle hex values—as summarized in secondary engineering notes on Linear's March 2024 redesign, which consolidated 98 legacy theme variables down to 3 perceptual inputs (base, accent, and contrast)44—modern UI systems author palettes in perceptually uniform color spaces (OKLCH for web/CSS, HCT for Android Material 3)47.

HSL is structurally flawed for UI contrast engineering because its cylindrical model assigns identical L=50% lightness to yellow and blue despite vast differences in perceived human brightness, and neither HSL nor sRGB hex can encode Display P3 wide-gamut colors (estimated in practitioner color-system write-ups at 25–30% more colors than sRGB)47. CIE LCH improves lightness uniformity but exhibits an abrupt blue-to-purple hue shift at high lightness and low chroma50. **OKLCH** (the polar projection of Björn Ottosson's OKLAB) keeps hue stable across lightness steps, maintains predictable perceived brightness across all hues, addresses Display P3 via @media (color-gamut: p3), and powers CSS Color 5 relative color derivations such as oklch(from var(--button-color) calc(l + 0.1) c h)47.

Contrast auditing in 2026 requires a **dual-gate workflow** combining legally binding WCAG 2.2 AA ratios with the perceptual **Advanced Perceptual Contrast Algorithm (APCA)**. Unlike WCAG 2.x—which is polarity-blind and treats typography as only two coarse size buckets—APCA calculates signed Lightness Contrast (Lc, spanning 0 to +106 for dark-on-light and 0 to -108 for light-on-dark) mapped directly to a granular font-size-by-weight lookup table52. Because WCAG 3.0 remains an evolving draft as of April 2026—with APCA's final formal inclusion still undetermined by the W3C Working Group53—WCAG 2.2 AA remains mandatory for legal compliance (including the European Accessibility Act), while APCA catches illegible dark-mode pairings and mid-gray body copy that WCAG 2.x falsely passes54.

As the matrix illustrates, a mid-gray on white that barely passes WCAG 2.x's 4.5:1 threshold can still score only Lc 71.6—below APCA's Lc 75 body-text floor—whereas darkening it to \#6e6e6e satisfies both 5.10:1 and Lc 75 simultaneously57. Dark mode demands equally disciplined polarity engineering. Controlled visual-ergonomics studies by Piepenbrock, Mayr, Mund, and Buchner (*Ergonomics* 2013; *Human Factors* 2013/2014; *Ergonomics* 2014) found that positive polarity (dark characters on a light background) constricts pupils, reduces optical aberration, and yields higher visual acuity and faster proofreading for both younger and older adults, with the advantage sharpest at small character sizes58. While recent ergonomics literature notes that ambient lighting modulates visual fatigue and that users often report higher subjective visual comfort in dark mode—making configurable polarity a workplace wellbeing feature rather than a one-size-fits-all mandate62—dark interfaces require deliberate contrast and surface compensation rather than naive color inversion:

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Color & Dark Mode Scenario\*\* | \*\*Deterministic IF / THEN Rule\*\* | \*\*Exact Threshold / Token Pattern\*\* |
| \*\*Dual-Gate Contrast\*\* | \*\*IF\*\* pairing text or controls with any surface, \*\*THEN\*\* pass \*both\* WCAG 2.2 AA and APCA \\\` | Lc |
| \*\*Dark Canvas & Halation\*\* | \*\*IF\*\* styling dark-mode surfaces and primary text, \*\*THEN\*\* avoid pure \\\#FFFFFF text on \\\#000000 (which causes halation and text blur); use dark neutral surfaces paired with softened white text48. | Material dark base surface: HCT tone 1048; Practitioner text-opacity hierarchy: \\\~87% white titles, \\\~60% secondary copy (verified via APCA \\\` |
| \*\*Dark Elevation Layers\*\* | \*\*IF\*\* separating elevated cards, menus, or sheets in dark mode, \*\*THEN\*\* step surface lightness upward via tonal surface container tokens rather than drop shadows13. | surfaceContainerLowest → Low → Default → High → Highest (replacing deprecated M2/early-M3 +1 to +5 elevation overlays)14. |
| \*\*Dark-Mode Accents\*\* | \*\*IF\*\* applying brand or status colors on dark surfaces, \*\*THEN\*\* desaturate and raise tonal lightness to prevent optical vibration48. | Shift primary accent from light-theme HCT tone 40 to dark-theme tone 80 (or Material 200-level desaturated shades)48. |
| \*\*Text on Colored Fills\*\* | \*\*IF\*\* placing secondary text on a colored card or alert banner, \*\*THEN\*\* never use neutral gray (which looks dirty); match the background's hue at adjusted lightness/saturation, or flip to dark tinted text on a light tint22. | Use 100-level tinted surface + 900-level hue-matched text for accessible light alerts22. |
| \*\*Redundant Encoding\*\* | \*\*IF\*\* conveying errors, status, or chart series via color, \*\*THEN\*\* always pair hue with an icon, text label, or lightness contrast step (WCAG 1.4.1)19. | Never rely on hue alone; differentiate chart series across light-to-dark luminance steps for color-vision deficiency safety22. |

### **Typography and Readability Engineering**

Vision science establishes hard physiological boundaries underneath stylistic typography decisions. Legge and Bigelow's review (*Journal of Vision*, 2011) demonstrated that fluent reading in normal vision spans a 10-fold visual-angle band from 0.2° to 2° (corresponding to x-heights of 1.4 mm / 4 points to 14 mm / 40 points at a 40 cm reading distance); reading speed drops steeply below the critical print size, while older adults free of eye disease match younger adults' speeds across 0.3°–1.0°71. Notably, their synthesis indicates that bold text does not accelerate fluent reading in normal vision and excessive stroke boldness can actually impair peripheral letter recognition72.

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Typography Dimension\*\* | \*\*Deterministic IF / THEN Rule\*\* | \*\*Exact Threshold / Implementation\*\* |
| \*\*Units & Families\*\* | \*\*IF\*\* defining a web type scale, \*\*THEN\*\* use rem or px—\*\*never em\*\* (which compounds unpredictably in nested elements)—cap families at 2 max, and ban body weights below 40017. | Modular scale stepping \\\~1.2× (12, 14, 16, 18, 20px...)17; weights 400 regular, 500 medium, 600–700 emphasis17. |
| \*\*Line-Height & Measure\*\* | \*\*IF\*\* setting line-height, \*\*THEN\*\* scale leading inversely to font size and proportionally to paragraph width, and verify containers survive WCAG 2.2 user text-spacing overrides without clipping17. | Headings: 1.0–1.25 (e.g., 1.1 at 36px); narrow body columns: 1.5; wide paragraphs (45–75ch): 1.75–2.017. WCAG overrides: 1.5× leading, 2× paragraph gap, 0.12× tracking, 0.16× word spacing63. |
| \*\*Responsive Compression\*\* | \*\*IF\*\* adapting desktop type scales to mobile viewports, \*\*THEN\*\* shrink display headings faster than body text instead of scaling proportionally22. | Compress heading-to-body ratio from \\\~2:1 on desktop to \\\~1.7:1 on mobile (mobile headlines \\\~20–24px, not 35px)22. |
| \*\*iOS SF Dynamic Type\*\* | \*\*IF\*\* building native iOS interfaces, \*\*THEN\*\* bind all text to Apple's Dynamic Type roles so SF Pro automatically switches optical cuts (SF Pro Text ≤19pt vs. SF Pro Display ≥20pt) and scales past xxxLarge into AX1–AX5 (200%+ enlargement)29. | Default Large table: Large Title 34pt/41pt, Title 1 28pt/34pt, Title 2 22pt/28pt, Title 3 20pt/25pt, Headline 17pt/22pt, Body 17pt, Caption 1 12pt/16pt, Caption 2 11pt/13pt10. Reflow horizontal rows vertically at AX sizes73. |
| \*\*Tabular Data & Motion\*\* | \*\*IF\*\* rendering tabular numbers or animating text blocks on web, \*\*THEN\*\* right-align numerals with tabular figures and animate the outer wrapper rather than the text node21. | CSS font-variant-numeric: tabular-nums; wrap text in an animated container to stop anti-aliasing shift79. |

### **Iconography Grids, Localization/RTL Resilience, and Token Pipelines**

Three systems-engineering domains largely omitted from visual-polish videos—iconography keylines, multilingual layout budgeting, and automated design-token compilers—determine whether a polished prototype survives real-world production.

For **iconography**, every screen must enforce a single stroke weight and optical keyline system1. Android Material 3 icons live on a 24 × 24dp grid with a 20 × 20dp live area (2dp perimeter padding), 2dp stroke, and four optical keyline shapes that balance an 18dp square visually against a 20dp circle82. Native iOS apps should default to Apple's 7,000+ SF Symbols across its four rendering modes (monochrome, hierarchical, palette, multicolor) to inherit automatic VoiceOver labels, optical negative side margins, and dynamic font-weight matching85. Web SaaS products should lock to one vector family (Lucide at 24 × 24px, 2px stroke, round caps/joins; or Phosphor/Tabler at 24 × 24px, 1.5px stroke) and constrain sizes to 16px inline with text, 20px inside standalone icon buttons, and 24px in navigation88. Never scale a 16–24px UI icon up to 48px+, which looks chunky and detail-starved; enclose the 20–24px icon inside a tinted circular badge instead22.

For **localization and text expansion**, the common rule of thumb that "German is 30% longer than English" applies *only* to full paragraphs over 70 characters92. IBM's globalization measurements republished by the W3C show that short UI strings up to 10 characters—buttons, tabs, badges, and table headers—expand to **200–300%** of their English length (+100–200% extra horizontal space required) in European languages, whereas CJK scripts contract horizontally by 10–50% while requiring roughly 1.5× vertical line-height, and Arabic, Thai, and Devanagari scripts clip diacritics inside fixed-height boxes92.

To survive right-to-left (RTL) locales such as Arabic, Hebrew, Persian, and Urdu, layouts must replace physical directional rules (left/right) with logical properties (inset-inline-start, inset-inline-end), mirror navigation chrome, side rails, back/forward/send arrows, predictive back gestures, and linear progress bars—except in Hebrew, where linear timelines and media controls stay LTR93. Equally important is the strict **never-mirror list**: clocks and clockwise circular refresh indicators, media playback controls (play/rewind/fast-forward reflect physical tape direction), checkmarks, right-handed physical metaphors (search magnifying glass handle, coffee cup), untranslated code/text icons, numerals, slashes, and Persian/Urdu charts must never be horizontally flipped96.

Finally, multi-platform consistency requires a **three-tier W3C Design Tokens Community Group (DTCG) 2025.10 pipeline** (the open specification reached its first stable version on October 28, 2025)6. Tokens are authored in three strict layers: **Tier 1 Primitives** (color.blue.500, space.4—strictly banned from direct component consumption), **Tier 2 Semantic** (surface.container.high, text.primary, border.control—theme-swappable across light, dark, and high-contrast modes), and **Tier 3 Component** (button.primary.bg)100. CI pipelines transform Figma Variables exported as DTCG JSON through Style Dictionary v4 into CSS Custom Properties inside a Tailwind CSS v4 @theme block, SwiftUI semantic Color/Font extensions, and Jetpack Compose MaterialTheme.colorScheme tokens so zero hardcoded hex values enter production UI files69.

## **Platform Spec Comparison: iOS 26 Liquid Glass vs. Android 16 Material 3 Expressive vs. Web SaaS**

Modern cross-platform craft rejects generic "write once, look alien everywhere" shells. Apple's iOS 26 Liquid Glass (shipped September 2025, updated with a Clear/Tinted toggle in iOS 26.1 in November 2025 and a continuous system-wide "ultraclear to fully tinted" slider in iOS 27 on September 14, 2026) and Google's Material 3 Expressive (announced May 2025, reaching Jetpack Compose Material3 stable 1.5.0 on December 2, 2026 with 1.6.0-alpha02 in alpha) diverge sharply in surface physics, primary-action placement, component geometry, and accessibility architecture2.

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Specification Dimension\*\* | \*\*Apple iOS 26 / iOS 27 (Liquid Glass)\*\* | \*\*Android 16 (Material 3 Expressive / Compose 1.5)\*\* | \*\*Modern Web SaaS (2025–2026)\*\* |
| \*\*Core Surface Philosophy\*\* | Strict \*\*two-layer separation\*\*: real-time light-bending Liquid Glass floats \*only\* on the navigation/control layer; lists, cards, and copy remain on opaque solid surfaces4. | \*\*Tone-based opaque containers\*\* + spring physics + 35-shape library with built-in shape morphing on press and state change2. | Solid neutral/tinted surfaces with subtle borders or two-part downward shadows; restrained translucency gated on prefers-contrast and forced-colors17. |
| \*\*Color Engine & Space\*\* | System vibrant semantic colors (.primary, .secondary, .tertiary), Display P3 wide gamut, automatic vibrancy over glass1. | \*\*HCT (Hue, Chroma, Tone)\*\* dynamic color (Monet) with 26+ semantic roles, 5 tonal surface containers, and 3 user contrast tiers48. | \*\*OKLCH\*\* CSS Color 4/5 (oklch()), Display P3 via @media (color-gamut: p3), color-scheme: dark, 3-tier W3C DTCG 2025.10 tokens6. |
| \*\*Minimum Touch Target\*\* | 44 × 44pt minimum interactive hit area10. | 48 × 48dp minimum hit area (with \\\~8dp clearance; e.g., 40dp visual button inside 48dp target)10. | 24 × 24 CSS px legal AA floor (WCAG 2.2 2.5.8); 44 × 44px design target for mobile web and primary CTAs5. |
| \*\*Default Body Typography\*\* | 17pt SF Pro Text (automatic Dynamic Type xSmall–xxxLarge + AX1–AX5 up to 200%+); optical cut switches at 19pt/20pt10. | 16sp bodyLarge (Google Sans Flex / variable fonts animating dynamic weight and width axes)2. | 16px (1rem) body copy, 1.5–1.75 line-height, 45–75ch max measure; rem/px only (never em)17. |
| \*\*Primary Action Placement\*\* | Single .buttonStyle(.glassProminent) opaque tinted action on the \*\*trailing side of the toolbar\*\* (no FAB by default)10. | \*\*Floating Action Button (FAB)\*\* or FloatingActionButtonMenu (optionally paired with a floating or docked toolbar)2. | High-contrast filled primary button (1 per view/panel); secondary outlined/muted; tertiary text-link style17. |
| \*\*Primary Navigation Chrome\*\* | Floating Liquid Glass TabView (tabBarMinimizeBehavior(.onScrollDown)), detached floating Search tab (role: .search), scroll edge effects43. | Shorter \*\*flexible navigation bar\*\* (64/80dp), \*\*Docked / Floating Toolbar\*\* (replacing legacy BottomAppBar), wide Navigation Rail (80/96dp) on tablets10. | Fixed-width collapsible sidebar with flexing main canvas + command palette (Ctrl/Cmd+K); full-width rows or bottom tabs on mobile web1. |
| \*\*Key Component Geometry\*\* | Top bar: 44pt; List row: 44pt; Switch: 51 × 31pt; Sheet corner: dynamic large bezel-matched radius via ConcentricRectangle (formerly 12pt)10. | Top bar: 64dp; List row: 56dp; Text field: 56dp; Switch: 52 × 32dp; Card corner: 12dp; Sheet corner: 28dp; Pill/morphing buttons10. | Concentric nested corner radii; prose capped at 45–75ch and forms at 300–500px; two-layer downward shadows (0 1px 2px + 0 4px 6px)17. |
| \*\*Selection & Feedback Controls\*\* | Sliding-pill Segmented Control; native \*\*Action Sheets / Confirmation Dialogs\*\*; tactile haptics1. | \*\*Connected Button Groups\*\* & \*\*Split Buttons\*\* (replacing segmented buttons); \*\*Snackbars\*\*; wavy progress & 7-polygon morphing LoadingIndicator2. | Segmented tabs / pill toggles; non-blocking toast notifications; geometry-matched skeleton loaders1. |
| \*\*Translucency & Accessibility Gates\*\* | .regular for text chrome; .clear \*only\* over rich media (+35% dark dimming layer when bright). Must pass 6-state audit (default, clear, tinted, Reduce Transparency, Increase Contrast, dark) + gate motion on accessibilityReduceMotion4. | Edge-to-edge enforced (SDK 35+); RTL predictive back mirroring; InsetRing focus strokes; built-in Standard/Medium/High contrast schemes3. | WCAG 2.2 AA (4.5:1 text, 3:1 large/non-text, 24px target, 2.4.11 focus not obscured, 2.5.7 drag alternatives) + APCA \\\` |

To operationalize Apple's two most commonly violated 2025–2026 visual invariants—strict Liquid Glass layer separation and concentric nested corner geometry—the schematic below contrasts native composition against the failure modes that trigger contrast collapse and corner pinching.

### **Outdated Pre-2025 Visual Rules Flagged as Superseded**

Coding agents trained on pre-2025 repositories routinely emit deprecated conventions. Any SKILL.md linter should explicitly intercept and replace the legacy rules cataloged below.

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Superseded Pre-2025 Rule / Pattern\*\* | \*\*2025–2026 Replacement Standard\*\* | \*\*Technical Reason for Deprecation\*\* |
| \*\*Material Opacity Elevation (+1 to +5) & surfaceVariant\*\*14 | \*\*5 Tone-Based Surface Roles\*\* (surfaceContainerLowest → surfaceContainerHighest) + surfaceDim / surfaceBright13. | Decouples surface hierarchy from z-elevation, scales cleanly to large screens, and supports user-controlled contrast settings14. |
| \*\*Material 3 Baseline BottomAppBar & Segmented Buttons\*\*10 | \*\*Docked / Floating Toolbar\*\* (paired with FAB) and \*\*Connected Button Groups / Split Buttons\*\* (M3 Expressive)2. | M3 Expressive replaces rigid segmented rows with shape-morphing grouped buttons and shorter flexible navigation chrome2. |
| \*\*iOS 18 .presentationBackground(Color.white) on Sheets\*\*108 | \*\*Omit custom sheet backgrounds\*\* so iOS 26 applies automatic inset Liquid Glass and bezel-matched radii85. | Hardcoded white backgrounds override system translucency and break user Clear/Tinted appearance controls107. |
| \*\*Automatic Uppercase List Section Headers on iOS\*\*85 | \*\*Explicit sentence/title casing\*\* (or intentional manual uppercasing) on iOS 26 lists and forms85. | iOS 26 dropped automatic uppercasing alongside increased row line-height and padding to improve scan legibility85. |
| \*\*Hardcoded Inner Corner Radii in SwiftUI Cards\*\*1 | \*\*iOS 26 ConcentricRectangle(corners: .concentric, isUniform: true)\*\* + .containerShape(...)26. | Dynamically adapts inner curves to varying hardware display bezels and modal sheet curvature26. |
| \*\*HSL / Hex Theme Generation & Sass darken()\*\*22 | \*\*OKLCH (oklch())\*\* + CSS Color 5 relative colors (web) or \*\*HCT\*\* (Android)47. | HSL distorts perceptual lightness across hues and cannot address Display P3 wide-gamut displays47. |
| \*\*Naive 60-30-10 Color Ratio & Pure \\\#000000 Dark Mode\*\*1 | \*\*Four-Layer Semantic Palette\*\* + dark neutral elevated surfaces (\\\~87%/60% text hierarchy)1. | 60-30-10 oversaturates software UI; pure \\\#FFFFFF on \\\#000000 triggers halation and text blur1. |
| \*\*WCAG 2.1 Only (No Level AA Target Size Floor)\*\*5 | \*\*WCAG 2.2 AA (2.5.8 ≥ 24 × 24 CSS px target, 2.4.11 focus unobscured, 2.5.7 drag alternatives)\*\* + APCA Lc verification54. | Required for European Accessibility Act (EAA) compliance and mobile motor accessibility56. |
| \*\*App Store Headline Required Size = 6.9-inch (1290 × 2796)\*\*116 | \*\*Required iPhone slot shifted to Dynamic Island medium (6.3": 1206 × 2622 or 1179 × 2556)\*\* as of Oct–Nov 2026 (6.9" 1320 × 2868 accepted as optional largest master; iPhone Duo required April 2027)116. | Apple retired inch labels in favor of Dynamic Island / Face ID display classes and updated the mandatory upload slot116. |
| \*\*Rigid Green/Yellow/Red Thumb-Zone Heatmap\*\*41 | \*\*Grip-adaptive ergonomics\*\* (keep primary triggers out of top corners; optimize center scannability + bottom nav)34. | Steven Hoober repudiated the rigid static heatmap (2022) because users continuously re-grip smartphones41. |

## **Deterministic Component and Screen Checklists**

Empirical UX benchmarking proves that even well-funded product organizations chronically miss basic visual and interaction hygiene. Baymard Institute's 2026 Mobile UX benchmark—auditing **71,000+ manually reviewed and rated UX elements across 150+ leading US and European mobile ecommerce sites**—found that **75% rate only "mediocre"** overall, only one site achieved "good," and zero achieved "perfect"11. The failure distribution below pinpoints exactly where deterministic checklists deliver the highest usability lift.

Every screen shipped by a human or autonomous coding agent must clear the following binary QA checklists prior to merge.

### **Navigation Checklist**

  - Highlight the active navigation scope unambiguously using both color and weight/fill (remediating Baymard's 94% mobile failure rate)15.
  - Anchor mobile bottom navigation to stable top-level destinations; adopt .tabBarMinimizeBehavior(.onScrollDown) on iOS 26 and shorter flexible navigation bars or docked/floating toolbars on Android 161.
  - Include a "View all" option at every catalog hierarchy level (42% fail this) and keep mobile navigation menus shallow (≤2 levels for small catalogs)15.
  - Pair every mobile search field with both a touch-keyboard "Search" submit key *and* a visible submit button next to the field (27% omit it) plus typo-tolerant autocomplete11.
  - Eliminate navigation duplication: if a destination exists in the sidebar or tab bar, do not spend a dashboard card linking to it19.
  - Satisfy WCAG 2.4.11 on web: sticky headers, floating toolbars, or chat widgets must never completely obscure keyboard-focused elements (configure scroll-padding)35.

### **Cards and Lists Checklist**

  - Separate adjacent cards or list items using whitespace (16px card gaps, 12–16px internal padding) or subtle surface-tone shifts (2% gray delta / surfaceContainerLow) before introducing 1px borders14.
  - Enforce concentric corner radii on every thumbnail, badge, or action nested inside a padded card ()1.
  - Limit typography inside a single card to 2–3 hierarchy tiers driven by weight and lightness first; right-align numbers and de-emphasize metadata labels21.
  - Consolidate product or entity variations (such as colors) into a single list card with truncated swatch overflow cues rather than duplicating rows (73% fail swatch visibility; 42% fail combining variations)11.
  - Match visual affordance strictly to interactivity: clickable/tappable cards show pressed/hover feedback and clear boundaries; static informational cards never masquerade as interactive controls1.

### **Forms and Checkout Checklist**

  - Constrain web form containers to 300–500px (max-w-md / max-w-lg) and keep labels closer to their own input (8px / gap-2) than to adjacent fields (16–24px / gap-4 to gap-6)17.
  - Enforce ≥3:1 non-text contrast (WCAG 1.4.11) on input outlines, checkboxes, and radio rings against their parent surface—using a dedicated border.control token distinct from low-contrast content dividers22.
  - Author **4–7 adaptive validation error messages** for complex fields (email, phone, password, card number, security code, cardholder name) explaining the exact failure rather than serving a single generic fallback (93% fail this)11.
  - Integrate an address validator/lookup for physical shipping (54% omit it), enable OS/browser autofill (WCAG 3.3.7 Redundant Entry), allow password managers (WCAG 3.3.8), and clearly mark optional fields15.
  - Present guest checkout prominently ahead of account creation and block stacked mobile overlays (cookie banner + promo modal + chat bubble) from covering primary buy/submit controls35.

### **Dashboards and Data-Dense Views Checklist**

  - Enforce the 80/20 hierarchy rule: surface the 20% of signals driving 80% of decisions, targeting **40–60% whitespace** (3–4 focused sections, 6–8 cards max, 3–5 list items default with "+X more") per Kasava's self-enforcing dashboard rules19.
  - Answer the user's "so what?" at a glance using pre-attentive visual cues (Healey & Enns, 2012)—such as luminance heatmaps (Front) or live spatial globes (Shopify)—rather than raw unlabeled metric grids119.
  - Display an applied-filters overview chip bar above filtered lists/tables (20% omit it), allow combining multiple values within one filter facet, and provide essential filter and sort controls11.
  - Use single-column focus for task-oriented dashboards and reserve multi-column layouts for comparison views or dense tables; use bottom/side sheets for contextual quick edits and dialogs for wide multi-section reports19.
  - Enforce right-alignment and tabular numerals (tabular-nums) for all numeric columns, and encode chart series with lightness contrast alongside hue21.

### **Empty, Error, and Loading States Checklist**

  - **Empty States:** Replace decorative illustrations ("ð Nothing here yet\!") with helpful copy explaining what belongs in the region plus a single prominent CTA (\[Create your first item →\]), or hide irrelevant empty sections19.
  - **Loading States:** Render geometry-matched skeleton screens instead of generic centered spinners; paint available chrome immediately and hydrate heavy secondary panels progressively19. On Android 16 M3 Expressive, use the native morphing LoadingIndicator or wavy progress indicators3.
  - **Edge & Error States:** Explicitly design offline, permission-denied, zero-search-results (with typo-corrected suggestions), and long-translation overflow states so users never hit unrecoverable dead ends1.
  - **Perceived Speed Targets:** Meet Core Web Vitals LCP ≤ 2.5s and INP ≤ 200ms on mid-range mobile hardware (a Google-commissioned Deloitte study across 37 brands linked a 0.1s mobile speed gain to an 8.4% retail conversion lift)35.

### **Dark Mode Checklist**

  - Respect system polarity defaults (prefers-color-scheme / isSystemInDarkTheme()) and declare color-scheme: dark on web \<html\> so native scrollbars and form controls inherit proper dark contrast1.
  - Use dark neutral surfaces (e.g., Material HCT tone 10) instead of \#000000, stepping elevated surfaces lighter through tonal container roles (surfaceContainerLowest → Highest)14.
  - Audit *every* dark-mode text/surface pairing with **APCA |-Lc|** (≥75 body, ≥90 small/thin body, ≥45 headlines/icons) alongside WCAG 2.2 AA (4.5:1 / 3:1)53.
  - Desaturate brand and semantic accents in dark mode to eliminate optical vibration, and audit custom iOS 26/27 Liquid Glass surfaces across all 6 accessibility and lighting states (default light, dark, slider clear, slider tinted, Reduce Transparency, Increase Contrast) against worst-case scrolled backgrounds70.

### **App Store and Google Play Screenshot Checklist (2026)**

  - **iOS Master Exports (Verified Oct–Nov 2026):** Upload 1–10 RGB PNG or JPEG files with **zero alpha transparency** and no baked-in rounded corners117. Note a critical late-2026 spec update where lagging blogs disagree with Apple's live documentation: as of October–November 2026, App Store Connect lists **iPhone with Dynamic Island, medium display (6.3")** at 1206 × 2622 or 1179 × 2556 as the headline required iPhone slot, while 6.9" (1320 × 2868, 1290 × 2796, 1260 × 2736) remains accepted and serves as the sharpest downscale master; iPad 13" requires 2064 × 2752 or 2048 × 2732, and iPhone Duo (1398 × 2034 closed / 2007 × 2853 open) becomes required in April 2027 for iOS 27.1 SDK builds116.
  - **Google Play Exports:** Upload 2–8 phone screenshots (320–3840px per side; at least 4 screenshots at ≥1080px in 9:16 or 16:9 to qualify for featuring and recommendations, keeping aspect ratio within 2:1 to satisfy both conservative and updated store bounds), plus a 1024 × 500 feature graphic (no alpha) and 512 × 512 32-bit PNG icon117.
  - **Conversion Visual Hierarchy:** Design the **first 2–3 screenshots** as a high-contrast search-results billboard (most users never scroll past slide 3): dedicate each slide to **one core idea**, place a **3–6 word verb-plus-benefit headline** at the top legible at thumbnail size, and showcase real, uncluttered in-app UI1.

## **Anti-Patterns and Cheap UI Failure Modes**

In 2025–2026, "AI slop" and vibe-coded interfaces exhibit consistent visual signatures caused by LLMs collapsing onto median Tailwind and generic SaaS templates1. Because asking an LLM to grade its own generated UI "by eye" reproduces the exact aesthetic bias it generated128, coding agents must enforce a deterministic banned-pattern linter and automated QA gate.

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Failure Mode / "AI Slop" Tell\*\* | \*\*Why It Signals Cheap / Vibe-Coded UI\*\* | \*\*Deterministic Fix & Automated QA Gate\*\* |
| \*\*Indigo-to-Purple Gradients & Blurred Radial Blobs\*\*18 | Ubiquitous default of unguided AI generators ("the Times New Roman of AI-generated design")129. | Ban default indigo/purple radial blobs unless explicitly specified in brand tokens. Anchor screens on disciplined neutral surfaces (8–9 gray shades) with one intentional OKLCH brand accent18. |
| \*\*Flat Inter/Roboto Typography with Zero Hierarchy\*\*21 | Every card element sits at 15–18px, weight 400, identical gray—destroying scannability21. | Enforce 3 distinct hierarchy tiers (weight 600–700 primary, 500 secondary, 400 tertiary), tight display tracking (-0.02em to -0.05em), and intentional platform/display type pairings21. |
| \*\*Cookie-Cutter 3-Card Icon Grids & Redundant KPI Tiles\*\*18 | Pads empty space with symmetrical fluff, duplicated sidebar links, and generic placeholder value19. | Cap default dashboard sections to 3–4 purposeful modules; delete cards duplicating sidebar nav; visualize concrete product signals rather than generic icon-topped boxes19. |
| \*\*Raw Emojis as UI Icons & Mixed Stroke Weights\*\*1 | Breaks optical balance, renders inconsistently across operating systems, and signals rushed assembly18. | Ban raw Unicode emojis in chrome, nav, and status controls; enforce one vector icon system (SF Symbols on iOS, Material 2dp icons on Android, Lucide 2px or Phosphor 1.5px on Web)84. |
| \*\*Glass-on-Glass & Liquid Glass Over Body Text\*\*43 | Produces a "hall of mirrors" where background noise collapses contrast (observed as low as 1.5:1 in early iOS 26 beta audits by Infinum)107. | Restrict Liquid Glass strictly to floating nav/controls inside a single GlassEffectContainer; keep all lists, cards, and paragraphs on solid opaque surfaces; run the 6-state contrast/Reduce-Transparency test107. |
| \*\*Border Clutter & Equal-Spread Glow Shadows\*\*17 | Wrapping every block in 1px gray outlines creates noisy cages; zero-offset blurred shadows read as artificial glows30. | Strip non-essential borders in favor of spacing (16–32px) or subtle 2% background tone shifts; apply two-part downward-offset shadows (0 1px 2px tight + 0 4px 6px diffuse)17. |
| \*\*Pinched Equal Nested Radii & Off-Scale Spacing\*\*1 | Reusing the outer corner radius on a padded child pinches diagonal corners; values like 7px/13px/18px disrupt rhythm21. | Lint all spacing against 4, 8, 16, 24, 32, 48, 64px; enforce  or iOS 26 ConcentricRectangle17. |
| \*\*Non-Tappable Fake Cards & Decorative Chips\*\*1 | Breaks user trust immediately when visually interactive elements ignore taps1. | Strip non-functional badges and chips; audit every styled card for explicit tap affordance, hover/pressed feedback, and ≥44pt/48dp mobile targets10. |
| \*\*Decorative Empty States & Generic Error/Loading States\*\*1 | "ð Nothing here yet\\\!", generic spinners, and "Invalid input" stall users at critical edge cases11. | Require actionable empty states with direct CTAs, geometry-matched skeleton loaders, and 4–7 adaptive field validation messages per complex input11. |
| \*\*Fixed-Width English Boxes & Unchecked Dark Mode\*\*69 | Buttons clip in German/French; dark mode shows muddy gray-on-color text or blinding \\\#FFFFFF on \\\#00000030. | Use flexible auto-layout hug containers budgeted for +100–200% expansion on ≤10-char labels; ban raw hex codes in components; test Xcode pseudolanguages / Android en-XA and APCA dark-mode scores54. |

Preventing AI-slop drift during agentic development requires replacing open-ended visual prompting with a **reference-grounded, token-locked pipeline**: anchor screen structure in verified production patterns (e.g., querying Mobbin's 600,000+ shipped screens via MCP), feed the agent a machine-readable DESIGN.md alongside compiled DTCG tokens (@theme / SwiftUI / Compose theme), and gate merges with automated contrast, target-size, and token-lint checks plus real-device inspection1.

## **Gap-Fill Discoveries and Blind-Spot Audit**

Auditing 01-ui-visual-craft.md exposed five structural gaps: (1) peer-reviewed HCI and vision-science bounds beneath ergonomic rules, (2) canonical design-engineering architecture from Refactoring UI, Evil Martians, Stripe, Linear, Vercel, Matthew Ström, Erik Kennedy, and Derek Briggs, (3) 2025–2026 official platform changelogs and accessibility standards (Android 16 M3 Expressive / Compose 1.5, Apple Liquid Glass accessibility updates, WCAG 2.2, W3C DTCG 2025.10, and Apple's late-2026 App Store screenshot shift), (4) systematic iconography keylines, and (5) localization expansion and RTL mirroring engineering. The table below catalogs the highest-signal verified resources absent from the seed catalog.

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Category\*\* | \*\*Author / Organization & Verified Resource\*\* | \*\*Why It Matters for an Agent-Ready SKILL.md\*\* |
| \*\*Peer-Reviewed HCI & Vision Science\*\* | \*\*Bi, Li, & Zhai (CHI 2013)\*\* — \[FFitts Law: Modeling Finger Touch with Fitts' Law\](https://research.google/pubs/ffitts-law-modeling-finger-touch-with-fitts-law/)32 | Shows classical mouse Fitts's Law mismodels finger touchscreens by omitting intrinsic finger-precision variance, grounding larger mobile hit targets32. |
| \*\*Peer-Reviewed HCI & Vision Science\*\* | \*\*Parhi, Karlson, & Bederson (MobileHCI 2006)\*\* — \[Target Size Study for One-Handed Thumb Use\](https://www.microsoft.com/en-us/research/publication/target-size-study-for-one-handed-thumb-use-on-small-touchscreen-devices/)33 | Establishes the empirical physical floor for one-handed thumb taps: \*\*9.2 mm\*\* for single-target and \*\*9.6 mm\*\* for multi-target/serial tasks33. |
| \*\*Peer-Reviewed HCI & Vision Science\*\* | \*\*Piepenbrock, Mayr, Mund, & Buchner (\*\*\*\*\*Ergonomics\*\*\* \*\*2013 /\*\* \*\*\*Human Factors\*\*\* \*\*2014)\*\* — \[Positive Display Polarity Advantage\](https://pubmed.ncbi.nlm.nih.gov/23654206/) & \[Small Character Sizes Study\](https://www.semanticscholar.org/paper/Positive-Display-Polarity-Is-Particularly-for-Small-Piepenbrock-Mayr/c3496d9f1c9006bb2fd116e9a6b7b41c8659b237)58 | Empirically demonstrates dark-on-light polarity improves acuity and proofreading via smaller pupil size across ages—critical guardrail against micro-type dark UIs58. |
| \*\*Peer-Reviewed HCI & Vision Science\*\* | \*\*Legge & Bigelow (\*\*\*\*\*Journal of Vision\*\*\*\*\*, 2011)\*\* — \[Does Print Size Matter for Reading?\](https://jov.arvojournals.org/article.aspx?articleid=2191906)71 | Defines the physiological 0.2°–2° fluent reading range (1.4–14 mm x-height at 40 cm) and shows excessive stroke boldness can impair peripheral reading speed71. |
| \*\*Peer-Reviewed HCI & Vision Science\*\* | \*\*Healey & Enns (\*\*\*\*\*IEEE TVCG\*\*\*\*\*, 2012)\*\* — \[Attention and Visual Memory in Visualization\](https://pubmed.ncbi.nlm.nih.gov/21788672/)119 | Provides vision-science grounding for pre-attentive visual encoding (color, size, luminance) in data-dense dashboards120. |
| \*\*Peer-Reviewed HCI & Ergonomics\*\* | \*\*Hick (1952) / Hyman (1953) & Steven Hoober (2013 / 2022)\*\* — \[Hick-Hyman Law Analysis\](https://ux360.design/hicks-law/) & \[How Users Really Hold Mobile Devices\](https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php)36 | Corrects two persistent UX myths: Hick's Law favors broad, ordered, shallow menus (logarithmic, not linear), and Hoober's rigid thumb-zone heatmap is outdated36. |
| \*\*Canonical Design Engineering\*\* | \*\*Andrey Sitnik / Evil Martians (Updated Sept 2025)\*\* — \[OKLCH in CSS: Why We Moved from RGB and HSL\](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl) & \[OKLCH Color Picker\](https://evilmartians.com/opensource/oklch-color-picker)47 | Authoritative engineering spec for migrating design systems from HSL/hex to OKLCH, Display P3 wide gamuts, and CSS Color 5 relative state colors47. |
| \*\*Canonical Design Engineering\*\* | \*\*Adam Wathan & Steve Schoger\*\* — \[Refactoring UI Agent Skill Synthesis\](https://github.com/wondelai/skills/blob/main/refactoring-ui/SKILL.md)17 | Codifies deterministic grayscale-first hierarchy, 4–64px spacing scales, no-em type scales, two-layer shadows, and banning gray text on colored fills17. |
| \*\*Canonical Design Engineering\*\* | \*\*Stripe, Linear, & Vercel Design Engineering\*\* — \[Stripe Accessible Color Systems\](https://stripe.com/blog/accessible-color-systems), \[Linear UI Redesign\](https://linear.app/now/how-we-redesigned-the-linear-ui), & \[Vercel Geist Guidelines\](https://vercel.com/design/guidelines)79 | Demonstrates perceptual color-space palette engineering (Stripe CIELAB, Linear 3-input LCH theme model) and web craft (color-scheme: dark, wrapper-only text transforms)44. |
| \*\*Canonical Design Engineering\*\* | \*\*Matthew Ström, Erik Kennedy, & Derek Briggs\*\* — \[Generating Color Palettes\](https://mattstromawn.com/writing/generating-color-palettes/), \[Ultimate Guide to Font Sizes\](https://www.learnui.design/blog/ultimate-guide-font-sizes-ui-design.html), & \[UI Engineering 101\](https://maven.com/pixeljanitor/uiengineering-101-for-designers)150 | Connects visual theory to implementation: algorithmic data-viz palettes, tabular figures in tables, cross-platform type sizing, and Figma-to-CSS concentric/elevation craft80. |
| \*\*Official 2025–2026 Platform Specs\*\* | \*\*Apple Developer HIG & SwiftUI Community\*\* — \[Materials / Liquid Glass\](https://developer.apple.com/design/human-interface-guidelines/materials), \[Typography\](https://developer.apple.com/design/human-interface-guidelines/typography), \[SF Symbols\](https://developer.apple.com/design/human-interface-guidelines/sf-symbols), \[ConcentricRectangle Reference\](https://swiftui-garden.com/Reference/ConcentricRectangle-and-ContainerRelativeShape), & \[Liquid Glass Accessibility Guide\](https://liquidglassdesign.com/blog/liquid-glass-accessibility)4 | Details iOS 26/27 Liquid Glass two-layer isolation, .regular vs. .clear rules, GlassEffectContainer, 6-state accessibility audits, and ConcentricRectangle4. |
| \*\*Official 2025–2026 Platform Specs\*\* | \*\*Google Material Design & AndroidX\*\* — \[Compose M3 Release Notes (1.5.0, Dec 2026)\](https://developer.android.com/jetpack/androidx/releases/compose-material3), \[M3 Color Roles\](https://m3.material.io/styles/color/roles), \[Tone-Based Surfaces\](https://m3.material.io/blog/tone-based-surface-color-m3), & \[iOS vs. M3 Component Comparison\](https://www.appetiteui.com/blog/ios-vs-material-3-components)3 | Supplies exact 2026 Android 16 dimensions (48dp targets, 56dp rows), M3 Expressive deprecations, and tone-based dark surface container roles3. |
| \*\*Accessibility Standards (2026)\*\* | \*\*W3C WCAG 2.2 & APCA Status\*\* — \[WCAG 2.2 Target Size 2.5.8\](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html), \[APCA Lookup Matrix\](https://contrast.tools/), & \[Adrian Roselli WCAG 3 Contrast Status (April 2026)\](http://adrianroselli.com/2026/04/wcag3-contrast-as-of-april-2026.html)5 | Pairs mandatory WCAG 2.2 AA rules (24px target floor, 1.4.11 3:1 control contrast) with APCA's exact Lc matrix while accurately flagging WCAG 3's unsettled status55. |
| \*\*Missing Sub-Topic: Dashboards\*\* | \*\*Mobbin (Written Study) & Kasava Engineering\*\* — \[Study of 2,108 Dashboards\](https://mobbin.com/blog/what-good-dashboard-design-looks-like) & \[Self-Enforcing Design System\](https://www.kasava.dev/blog/self-enforcing-design-system-claude-code)19 | Expands on the seed video with exact benchmarks (8.9% search share, 3.27× filter lead) and codifies agent-enforceable density limits (40–60% whitespace, 3–4 sections, 5 list items max)19. |
| \*\*Missing Sub-Topic: Iconography & Localization\*\* | \*\*Material Icons, W3C i18n, & Material RTL\*\* — \[Material 3 Icon Grids\](https://m3.material.io/styles/icons/designing-icons), \[W3C Text Size in Translation\](https://www.w3.org/International/articles/article-text-size.en.html), & \[M3 Bidirectionality & RTL\](https://m3.material.io/foundations/layout/bidirectionality-rtl)83 | Closes major international and asset blind spots: 24/20/18/2dp icon keylines, 200–300% short-string expansion budgets, and explicit RTL never-mirror lists83. |
| \*\*Missing Sub-Topic: Tokens & App Store\*\* | \*\*W3C DTCG, Tailwind v4, & App Store Connect\*\* — \[W3C DTCG 2025.10 Stable Spec\](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/), \[Figma-to-Tailwind v4 CI Pipeline\](https://dotpingdesign.com/figma-design-tokens-tailwind-ci-pipeline/), & \[2026 App Store Screenshot Specs\](https://butterkit.app/guides/app-store-screenshot-sizes/)6 | Standardizes 3-tier Figma-to-code token automation and documents Apple's October 2026 shift to 1206 × 2622 (6.3") required screenshots and April 2027 iPhone Duo sizes100. |

#### **Works cited**

1.  01\_ui\_visual\_craft.md
2.  Material Design 3 - Google's latest open source design system, <https://m3.material.io/>
3.  Compose Material 3 | Jetpack - Android Developers, <https://developer.android.com/jetpack/androidx/releases/compose-material3>
4.  Materials | Apple Developer Documentation, <https://developer.apple.com/design/human-interface-guidelines/materials>
5.  Understanding Success Criterion 2.5.8: Target Size (Minimum) | WAI, <https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html>
6.  Design Tokens specification reaches first stable version - W3C, <https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/>
7.  <https://www.nngroup.com/articles/dark-mode-users-issues/>
8.  <https://developer.apple.com/documentation/technologyoverviews/liquid-glass>
9.  <https://linear.app/now/behind-the-latest-design-refresh>
10. iOS vs Material 3: component differences | Appetite UI, <https://www.appetiteui.com/blog/ios-vs-material-3-components>
11. Mobile UX Trends 2026: 10 Best Practices - Baymard, <https://baymard.com/research-articles/mobile-ux-ecommerce>
12. Typography | Apple Developer Documentation, <https://developer.apple.com/design/human-interface-guidelines/typography>
13. Color roles - Material Design 3, <https://m3.material.io/styles/color/roles>
14. Introducing Tone-based Surfaces in Material 3, <https://m3.material.io/blog/tone-based-surface-color-m3>
15. Mobile Ecommerce UX Research – Baymard Institute, <https://baymard.com/research/mcommerce-usability>
16. Product List UX Best Practices 2025 – Baymard Institute, <https://baymard.com/research-articles/current-state-product-list-and-filtering>
17. skills/refactoring-ui/SKILL.md at main · wondelai/skills - GitHub, <https://github.com/wondelai/skills/blob/main/refactoring-ui/SKILL.md>
18. Eliminate AI Design Slop and Ship Production-Ready UI - Spark, <https://spark.entire.vc/skills/ag-anti-slop-design>
19. A Self-Enforcing Design System in Claude Code - Kasava, <https://www.kasava.dev/blog/self-enforcing-design-system-claude-code>
20. Refactoring ui by letruongan.com, <https://www.slideshare.net/slideshow/refactoring-ui-by-letruongancom/243589538>
21. refactoring-ui | AgentArea Skills, <https://agentarea.ai/skills/booklib-ai-skills-skills-refactoring-ui>
22. Refactoring Ui by s0xDk — AI Skill for Any LLM - TypingMind, <https://www.typingmind.com/skills/s0xdk-refactoring-ui>
23. Takeaways from Refactoring UI - Andrew Nisbet, <https://www.ajnisbet.com/blog/refactoring-ui>
24. DESIGN.md - mkbabb/glass-ui - GitHub, <https://github.com/mkbabb/glass-ui/blob/master/DESIGN.md>
25. apple-hardware-design: a Claude skill - Bartosz Sokoliński, <https://space-ei.sokolinski.com/skille/en/s/apple-hardware-design-187f9f>
26. ConcentricRectangle and ContainerRelativeShape - SwiftUI Garden, <https://swiftui-garden.com/Reference/ConcentricRectangle-and-ContainerRelativeShape>
27. Corner concentricity in SwiftUI on iOS 26 - daily.dev, <https://daily.dev/posts/corner-concentricity-in-swiftui-on-ios-26-mcsqwklcf>
28. Learnings from Refactoring UI - Jatin Gupta - Medium, <https://boowendyb00.medium.com/learnings-from-refactoring-ui-f0bcf96bc6c7>
29. Apple Human Interface Typography Guide (Figma-Centric Edition), <https://gist.github.com/eonist/b9c180a67980c6e18a5184f19bff68fa>
30. 8 Golden Rules from Refactoring UI That Transform Your Designs, <https://quizstack.io/blog/8-golden-rules-refactoring-ui-transform-designs>
31. Progressive disclosure in UX design: Types and use cases, <https://blog.logrocket.com/ux-design/progressive-disclosure-ux-types-use-cases/>
32. FFitts law: modeling finger touch with fitts' law - googleusercontent.com, <https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/41645.pdf>
33. Target Size Study for One-Handed Thumb Use on Small ... - Microsoft, <https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/parhi-mobileHCI06.pdf>
34. Ergonomics in UX Design, <https://uxplaybook.org/uxglossary/ergonomics>
35. Mobile Ecommerce UX: 12 Best Practices for Small Screens, <https://yournextstore.com/blog/mobile-ecommerce-ux>
36. Hick's Law (Hick-Hyman Law): Why More Choices Slow Decisions, <https://yukaichou.com/gamification-analysis/hicks-law-choice-reaction-time-options/>
37. Hick's Law in UX: Definition and Examples | ux360.design, <https://ux360.design/hicks-law/>
38. The Thumb Zone: Designing For Mobile Users - Smashing Magazine, <https://www.smashingmagazine.com/2016/09/the-thumb-zone-designing-for-mobile-users/>
39. Modern Touch-Friendly Design | AddyOsmani.com, <https://addyosmani.com/blog/touch-friendly-design/>
40. Mobile UI ergonomics: How hard is it really to tap different areas of, <https://medium.com/@mibosc/mobile-ui-ergonomics-how-hard-is-it-really-to-tap-different-areas-of-your-phone-interface-bb043d409af8>
41. The Thumb Zone and Button Placement on Phones - ux.center, <https://ux.center/en/patterns/thumb-zone/>
42. Thumb-Friendly Navigation & Word-Oriented Design for Mobile UX, <https://www.monterail.com/blog/thumb-friendly-navigation-word-oriented-design>
43. Liquid Glass in SwiftUI: A Practical Guide for iOS 26 - Effect UI, <https://effectui.com/blog/liquid-glass-swiftui>
44. emowave-engine/docs/UI\_PREFLIGHT\_视觉传达与UI设计调研.md, <https://github.com/x7687315-gif/emowave-engine/blob/main/docs/UI_PREFLIGHT_%E8%A7%86%E8%A7%89%E4%BC%A0%E8%BE%BE%E4%B8%8EUI%E8%AE%BE%E8%AE%A1%E8%B0%83%E7%A0%94.md>
45. Startup brand identity examples, and why they work - Alterra Studio, <https://alterra.studio/insights/startup-brand-identity-examples>
46. Linear: redesigning a dense dark UI - Front End Design Basics, <https://frontenddesignbasics.vercel.app/docs/cases/linear-redesign>
47. OKLCH in CSS: why we moved from RGB and HSL - Evil Martians, <https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl>
48. Material 3 colorScheme Explained: How Dynamic Color Really Works, <https://softaai.com/material-3-colorscheme-explained-how-dynamic-color-works/>
49. From HSL to okLCH and betterLCH | Medium, <https://medium.com/@solo_cube/from-hsl-to-oklch-and-betterlch-predictable-chroma-and-precise-contrast-for-design-systems-fc5235306145>
50. OKLCH from a UI Designer's Perspective: Moving Beyond Intuition, <https://www.designsystemscollective.com/oklch-from-a-ui-designers-perspective-moving-beyond-intuition-in-color-design-9874a536257d>
51. OKLCH in CSS: why we moved from RGB and HSL - Reddit, <https://www.reddit.com/r/programming/comments/yjemsr/oklch_in_css_why_we_moved_from_rgb_and_hsl/>
52. APCA Contrast Calculator, <https://apcacontrast.com/>
53. APCA Contrast Checker — Free Lc Contrast Calculator - FocusFlow, <https://focusflowapp.in/apca-contrast-checker>
54. WCAG vs APCA: Complete Contrast Guide 2026 - PaletaColor Pro, <https://paletacolorpro.com/en/wcag-vs-apca-guide>
55. WCAG3 Contrast as of April 2026 - Adrian Roselli, <http://adrianroselli.com/2026/04/wcag3-contrast-as-of-april-2026.html>
56. WCAG 2.5.8 Target Size Minimum: 24×24px Rule Explained, <https://callingallminds.com/resources/wcag/2.5.8-target-size-minimum>
57. APCA Contrast vs WCAG 2: The Complete Guide - CSS DNA, <https://cssdna.com/blog/wcag-vs-apca-contrast/>
58. Positive display polarity is advantageous for both younger and older, <https://pubmed.ncbi.nlm.nih.gov/23654206/>
59. Positive Display Polarity Is Particularly Advantageous for Small, <https://www.semanticscholar.org/paper/Positive-Display-Polarity-Is-Particularly-for-Small-Piepenbrock-Mayr/c3496d9f1c9006bb2fd116e9a6b7b41c8659b237>
60. Positive Display Polarity Is Particularly Advantageous for Small, <https://www.researchgate.net/publication/264940298_Positive_Display_Polarity_Is_Particularly_Advantageous_for_Small_Character_Sizes_Implications_for_Display_Design>
61. Light or Dark Mode for Studying? How Miaru's Theme Works - Medium, <https://medium.com/@miaru/light-or-dark-mode-for-studying-how-miarus-theme-works-0b65a4b8f7d0>
62. Positive display polarity is advantageous for both younger and older, <https://www.researchgate.net/publication/236662424_Positive_display_polarity_is_advantageous_for_both_younger_and_older_adults>
63. WCAG 2.2 Compliance Checklist: Complete 2025 Implementation, <https://www.allaccessible.org/blog/wcag-22-compliance-checklist-implementation-roadmap>
64. Mastering Dark Mode UI: It's Not Just Inverting Colors - Superfiles, <https://superfiles.in/mastering-dark-mode-ui-guide.php>
65. Contrast Ratio in Dark UI: A Guide to Element Visibility - KTC, <https://us.ktcplay.com/blogs/technology-hub/display-contrast-ratio-dark-ui-visibility>
66. Master Dark Mode Design: Stop Using Pure Black for Better UX and, <https://world.taobao.com/lang/en-us/shopping-guide/2018582692710318080.htm>
67. A Practical Guide to MaterialTheme.colorScheme in Jetpack, <https://medium.com/@alamiin345/a-practical-guide-to-materialtheme-colorscheme-in-jetpack-compose-material-3-1bf97cba964f>
68. Dark theme - Material Design, <https://m2.material.io/design/color/dark-theme.html>
69. Does print size matter for reading? A review of findings from vision, <https://jov.arvojournals.org/article.aspx?articleid=2191906>
70. \[PDF\] Does Print Size Matter for Reading? A Review of Findings, <https://www.semanticscholar.org/paper/Does-Print-Size-Matter-for-Reading-A-Review-of-from-Legge-Bigelow/4c8dda38e22f65d679308ace87fac2ec417df3d8>
71. Designing for scalable Dynamic Type in iOS for accessibility, <https://uxdesign.cc/designing-for-scalable-dynamic-type-in-ios-5d3e2ae554eb>
72. Fonts - Apple Developer, <https://developer.apple.com/fonts/>
73. Larger Text evaluation criteria - Manage App Accessibility, <https://developer.apple.com/help/app-store-connect/manage-app-accessibility/larger-text-evaluation-criteria/>
74. Typography System Guide — iOS & Android (V3.0) - GitHub Pages, <https://alansdead.github.io/typography-system-guide/>
75. Apple's Human Interface Guidelines for Websites - 1361 Studios, <https://1361.io/guides/apple-hig-for-websites>
76. Layout | Apple Developer Documentation, <https://developer.apple.com/design/human-interface-guidelines/layout>
77. Web Interface Guidelines - Vercel, <https://vercel.com/design/guidelines>
78. Design Better Data Tables - Medium, <https://medium.com/mission-log/design-better-data-tables-430a30a00d8c>
79. Icons: style, size and optical alignment · Visual design - Marcus Andrey, <https://marcusandrey.com/study/visual-design/icons-style-size-and-optical-alignment.html>
80. System icons - Material Design, <https://m2.material.io/design/iconography/system-icons.html>
81. Icons – Material Design 3, <https://m3.material.io/styles/icons/designing-icons>
82. Material Design's grid and keylines: how Google builds system icons, <https://iconomatic.alexeyka.com/atlas/material/>
83. iOS 26: Liquid Glass UI between design and accessibility - Let's dev, <https://letsdev.de/en/blog/ios-26-in-detail-liquid-glass-ui-between-usability-and-accessibility.php>
84. SF Symbols | Apple Developer Documentation, <https://developer.apple.com/design/human-interface-guidelines/sf-symbols>
85. What Are SF Symbols? A Beginner's Guide - Bitrig, <https://bitrig.com/blog/sf-symbols>
86. Best Icon Sets for UI Designers - UIGuides, <https://www.uiguides.com/best/icon-sets-for-ui-design>
87. Icon Libraries Phosphor Icons - UX Components, <https://www.ux-components.com/icon-libraries/phosphor-icons>
88. How to Create a Consistent Icon Set in Figma: A Step-by ... - OSILLY, <https://www.osilly.cz/how-to-create-a-consistent-icon-set-in-figma-a-step-by-step-workflow/>
89. How to vibe code UI designs : r/vibecoding - Reddit, <https://www.reddit.com/r/vibecoding/comments/1s2z4p1/how_to_vibe_code_ui_designs/>
90. How much longer your UI text gets in translation - ShotCanvas, <https://shotcanvas.app/blog/translation-text-length>
91. Text Expansion - Locale Lab, <https://lukelize.com/guide/expansion>
92. Text size in translation - W3C, <https://www.w3.org/International/articles/article-text-size.en.html>
93. Text Expansion by Language: The Cheat Sheet for Designers (2026), <https://localeproof.com/blog/text-expansion-by-language/>
94. Bidirectionality - Material Design, <https://m2.material.io/design/usability/bidirectionality.html>
95. Bidirectionality & RTL – Material Design 3, <https://m3.material.io/foundations/layout/bidirectionality-rtl>
96. RTL Guidelines — Firefox Source Docs documentation - Mozilla, <https://firefox-source-docs.mozilla.org/code-quality/coding-style/rtl_guidelines.html>
97. Design Tokens Format Module 2025.10, <https://www.designtokens.org/tr/2025.10/format/>
98. The W3C Design Tokens Spec Is Stable: A Practical Guide to DTCG, <https://uiarchives.com/blog/design-tokens-w3c-spec-guide>
99. Design tokens and the DTCG 2025.10 format, in plain words, <https://opendesigner.dev/docs/design-tokens/>
100. Design token naming conventions: a 3-tier system that scales, <https://adamarant.com/en/blog/design-token-naming-conventions-a-3-tier-system-that-scales>
101. Figma to Tailwind CSS: map variables to your v4 theme - Modeinspect, <https://modeinspect.com/blog/figma-to-tailwind>
102. Ux Ui Agent Skills for Claude Code (26), skills-hub.ai, <https://skills-hub.ai/sources/ux-ui-agent-skills>
103. Figma to Tailwind: The CI Loop That Stops Drift - DotpingDesign, <https://dotpingdesign.com/figma-design-tokens-tailwind-ci-pipeline/>
104. Material 3 Expressive Explained for App Owners - VS Tech Builders, <https://vstechbuilders.com/blog/material-3-expressive-design/>
105. Liquid Glass accessibility: transparency and contrast, <https://liquidglassdesign.com/blog/liquid-glass-accessibility>
106. iOS 26 Liquid Glass: Comprehensive Reference | Medium, <https://medium.com/@madebyluddy/overview-37b3685227aa>
107. Liquid Glass: using Apple's new iOS 26 design language well, <https://ashvara.io/blog/liquid-glass-ios-26>
108. Android Material 3 Expressive theme - wieslawsoltes/FerroUI - GitHub, <https://github.com/wieslawsoltes/FerroUI/blob/main/docs/porting/material-theme.md>
109. Color - Material Design 3 - Create personal color schemes, <https://m3.material.io/styles/color/system/overview>
110. Introducing Material 3 Expressive for Wear OS, <https://android-developers.googleblog.com/2025/08/introducing-material-3-expressive-for-wear-os.html>
111. Material 3 Expressive design language | Wear - Android Developers, <https://developer.android.com/design/ui/wear/guides/get-started/apply>
112. Exploring Liquid Glass tab bars on iOS 26 - YouTube, <https://www.youtube.com/watch?v=B537hClLTAI>
113. Colors - Vercel, <https://vercel.com/geist/colors>
114. App Store Screenshot Size Guide (2026): Every Required Dimension, <https://butterkit.app/guides/app-store-screenshot-sizes/>
115. App Store Screenshot Sizes 2026: Apple and Google Play, <https://bigideasdb.com/app-store-screenshot-sizes>
116. CRO Strategies to Reduce Cart Abandonment | Get Conversion Boost, <https://getconversionboost.com/reduce-cart-abandonment-cro-strategies>
117. Attention and visual memory in visualization and computer graphics, <https://pubmed.ncbi.nlm.nih.gov/21788672/>
118. What the Eye Sees Before We Look - Consumer psychology, <https://www.thewhyweproject.com/articles/what-are-preattentive-attributes>
119. Good dashboard design: what 2,108 dashboards do differently, <https://mobbin.com/blog/what-good-dashboard-design-looks-like>
120. Material Design 3 in Compose - Android Developers, <https://developer.android.com/develop/ui/compose/designsystems/material3>
121. App Store and Google Play screenshot sizes in 2026 - ODEL, <https://www.odel.dev/blog/app-store-and-google-play-screenshot-sizes>
122. App Store and Google Play Screenshot Sizes (2026 Cheat Sheet), <https://froxi.ai/blog/app-store-screenshot-sizes>
123. App Store screenshot sizes for 2026 (iPhone, iPad, Play) - Spreadcast, <https://spreadcast.app/resources/app-store-screenshot-sizes>
124. App Store Screenshot Sizes: The 2026 Guide | SmoothCapture Blog, <https://www.smoothcapture.app/blog/app-store-screenshot-sizes>
125. Vibe Coding Frontend Design 2026: How to Avoid AI Slop - SaaSCity, <https://saascity.io/blog/stunning-frontend-designs-vibe-coding-avoid-ai-slop>
126. AI Design Slop: 16 Patterns That Mark a Site as Vibe-Coded, <https://www.developersdigest.tech/blog/ai-design-slop-and-how-to-spot-it>
127. 7 Signs a UI Has Been Vibe Coded (And How to Avoid Them), <https://www.thefountaininstitute.com/blog/signs-vibe-coded-ui>
128. Avoid AI Slop: Frontend UI Design Rules & Prompts - StyleKit, <https://www.stylekit.top/en/avoid-ai-slop>
129. What Vibe-Coded Design Looks Like in 2026: Purple Gradients, <https://launchbuddy.com/blog/what-vibe-coded-design-looks-like>
130. 3 UI Slop Patterns in AI UI Generators: Purple Gradients, Inter Fonts, <https://dev.to/kenimo49/3-ui-slop-patterns-in-ai-ui-generators-purple-gradients-inter-fonts-uniform-cards-11l6>
131. anti slop design frontend - Agensi, <https://www.agensi.io/skills/anti-slop-design-frontend>
132. Anti Slop Design (Grade A) - Claude Skill - Skills Directory, <https://www.skillsdirectory.com/skills/jantoniofc-anti-slop-design>
133. Vibe Coding UI Design: Stop the Generic AI Look (2026), <https://elmamoune.dev/blog/vibe-coding-ui-design>
134. lnksoul1/prism-ui-design · GitHub - GitHub, <https://github.com/lnksoul1/prism-ui-design>
135. UI Layout & Composition Explorer - Visual design - AI UX Playground, <https://aiuxplayground.com/prompts/ui-layout-composition-explorer>
136. FFitts Law: Modeling Finger Touch with Fitts' Law - Google Research, <https://research.google/pubs/ffitts-law-modeling-finger-touch-with-fitts-law/>
137. Computing Touch-Point Ambiguity on Mobile Touchscreens ... - arXiv, <https://arxiv.org/pdf/2101.05244>
138. Target Size Study for One-Handed Thumb Use on Small, <https://www.microsoft.com/en-us/research/publication/target-size-study-for-one-handed-thumb-use-on-small-touchscreen-devices/>
139. How to Hold Your Phone When Tapping: A Comparative Study of, <http://michaelkipp.de/publication/LehmannKipp18.pdf>
140. Does print size matter for reading? A review of findings from vision, <https://pubmed.ncbi.nlm.nih.gov/21828237/>
141. Attention and visual memory in visualization and computer graphics, <https://healey.csc.ncsu.edu/publications/15783-attention-and-visual-memory-in-visualization-and-computer-graphics>
142. Attention and Visual Memory in Visualization and Computer Graphics, <https://www.researchgate.net/publication/51520726_Attention_and_Visual_Memory_in_Visualization_and_Computer_Graphics>
143. How Do Users Really Hold Mobile Devices? - UXmatters, <https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php>
144. OKLCH Color Picker & Converter at Evil Martians, <https://evilmartians.com/opensource/oklch-color-picker>
145. Designing accessible color systems - Stripe, <https://stripe.com/blog/accessible-color-systems>
146. How we redesigned the Linear UI (part Ⅱ), <https://linear.app/now/how-we-redesigned-the-linear-ui>
147. Issue 22 - Prototyping.news, <https://prototyping.news/archive/issue-22>
148. Font Sizes in UI Design: The Complete Guide, <https://www.learnui.design/blog/ultimate-guide-font-sizes-ui-design.html>
149. How to generate color palettes for design systems - Matt Ström-Awn, <https://mattstromawn.com/writing/generating-color-palettes/>
150. UI Engineering 101 for Designers by Mariana Castilho and ... - Maven, <https://maven.com/pixeljanitor/uiengineering-101-for-designers>
151. How to pick the least wrong colors | Matt Ström-Awn, designer, <https://mattstromawn.com/writing/how-to-pick-the-least-wrong-colors/>
152. Contrast tools, <https://contrast.t