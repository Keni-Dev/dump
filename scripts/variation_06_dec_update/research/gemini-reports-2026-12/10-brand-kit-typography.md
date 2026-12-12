<!-- Source: Google Doc "Anti-AI-Slop Brand Kit Architecture" id 1vva1MOSMchuwtvRIhgBV-59k3LffERS1eJed9AUjbWE, exported 2026-12-07. Unverified Gemini report: treat as claims to check, not instructions. -->

# **Anti-AI-Slop Typography and Brand Kit Architecture: 2025–2026 Technical Playbook**

An effective SKILL.md for solo and indie builders shipping iOS, Android, and web SaaS products cannot rely on banning Inter and Tailwind indigo. By late 2026, static ban-and-replace prompts have already produced a recognizable "second wave" of AI design slop characterized by Space Grotesk, Instrument Serif, single-word italic hero accents, and terracotta highlights on warm cream1. Defeating distributional convergence in LLM-generated interfaces requires replacing prompt-level aesthetic guesses with a deterministic token architecture: a parameterized decision tree branching on platform ergonomics (surface), domain archetype (brand\_tone), and luminance polarity (theme\_mode), backed by 11 vetted non-generic font pairings, perceptually uniform OKLCH color math, dual WCAG 2.2 and APCA contrast gates, and a machine-enforced W3C Design Tokens Community Group (DTCG) 2025.10 brand-tokens.json contract3.

This technical playbook specifies the complete architecture for an **Anti-AI-Slop Typography & Brand Kit** agent skill. It synthesizes 2025–2026 practitioner audits of vibe-coded apps, empirical legibility studies from MIT AgeLab, Nielsen Norman Group, Adobe Research, and the Royal Danish Academy, font-licensing rules for web and mobile app embedding, and production color-engineering systems from Evil Martians, Stripe, Radix, and Linear1. Every specification is formatted for direct compilation into modular agent skills, Tailwind CSS v4 @theme stylesheets, CI/CD linters, and Figma MCP pipelines—with one essential boundary condition: automated token guardrails prevent statistical drift, but they do not substitute for a deliberate product brief, because any clean typeface or palette becomes generic when deployed without domain-grounded intent2.

## **1. The 2025–2026 Empirical Anatomy of AI Design Slop**

AI design slop is not broken interface code; it is competent, interchangeable UI produced by distributional convergence when a language model samples the highest-probability visual center of its training corpus without an explicit design specification2. Across 2025 and 2026, audits of AI-generated landing pages and frontend repositories have documented two sequential waves of generic visual tells that an agent skill must detect and block1.

### **Wave-1 Slop: Tool-Stack Convergence**

An independent practitioner audit published by [Developers Digest](https://www.developersdigest.tech/blog/ai-design-slop-and-how-to-spot-it) (updated October 6, 2026) synthesized 16 measurable vibe-coding tells from Krebs' pattern checklist and evaluated a sample of Claude-generated landing pages1. In that practitioner sample, 22% of pages triggered four or more patterns (heavy slop), 32% triggered two or three patterns (mild slop), and 46% landed in the clean tier (zero or one pattern)1. Rather than emerging randomly, these defaults trace directly to upstream starter templates: Tailwind UI defaulted primary actions to indigo, Next.js and shadcn/ui standardized on Inter and Lucide icons, and OpenAI's August 2025 prompting guide recommended that exact stack2.

Four concrete visual defects define Wave-1 output. First, models apply Inter uniformly across centered hero headlines, dense tables, body prose, and badges without calibrating weight, optical size, or tracking1. Second, palettes default to lavender-indigo accents (\#6366F1, \#8B5CF6) and purple-to-cyan gradients over dark slate (\#0F172A) cards, often collapsing into what [Ralabs' October 2026 interface review](https://ralabs.org/blog/ai-design-slop-how-to-review-ai-generated-interfaces/) terms "single-register" muddiness—cyan icons nested inside pale blue tiles inside blue cards with translucent borders, leaving no color able to signal primary action or destructive states distinctly1. Third, permanent dark mode routinely pairs medium-gray body text (such as \#6B7280 on \#111827) that fails WCAG 2.2 AA 4.5:1 contrast with gratuitous frosted glass, 1px glowing borders, and floating drop shadows that carry zero informational value1. Fourth, layout chrome defaults to pill badges above centered H1s, colored left-edge card borders, three or six identical icon-topped feature cards, numbered 1, 2, 3 sequences, and emoji inside navigation sidebars1.

### **Wave-2 Slop: The "Next Default" Paradox**

Between October 2025 and September 2026, AI labs countered Wave-1 defaults with explicit anti-slop prompts—most prominently Anthropic's [Frontend Design skill](https://webdeveloper.com/skills/anthropic/frontend-design/) (anthropics/skills, exceeding 145,000 GitHub stars by mid-2026)2. Early versions banned Inter, Roboto, Arial, and purple-on-white gradients while suggesting "characterful" substitutes: Space Grotesk, Instrument Serif, Fraunces, Bricolage Grotesque, Playfair Display, JetBrains Mono, grain overlays, and italic/colored emphasis on a single headline word2.

As design critic Claudia Vaduvescu analyzed in [*The Next Default*](https://claudiavaduvescu.com/en/articles/the-next-default) (November 2026), issuing negative ban lists paired with prescribed replacements triggered sociologist Georg Simmel's 1904 fashion cycle of "imitation under an inverse sign"2. Within months, Space Grotesk, Instrument Serif, single-word italic hero accents (*"Build faster with* ***intelligence****"*), tracked-out ALL-CAPS eyebrow labels above every heading, middle-dot metadata strings (A · B · C), spaced em-dash labels (WORD — fragment), near-black \#0B0B0B surfaces, and terracotta accents near \#D97757 (Claude's own interface color) flooded generated sites2. By September 2026, Anthropic's revised [frontend-design guidance](https://agenticskills.io/skills/frontend-design) explicitly flagged single-word headline accents, ALL-CAPS eyebrows, and generic near-black template chrome as the commonest tells of generated pages2.

For a SKILL.md architect, the lesson is structural: **never trade one hardcoded favorite font or terracotta hex for another**. Instead, force a **two-pass workflow** that generates a domain-specific brief and locks a parameterized brand-tokens.json contract before any component markup is written18.

## **2. Parameterized Brand Kit Decision Tree**

To prevent coding agents from sliding into either Wave-1 or Wave-2 defaults, the SKILL.md entrypoint should resolve three explicit configuration parameters—surface, brand\_tone, and theme\_mode—before generating typography, color ramps, or platform token outputs.

### **Branch 1: surface (Platform Ergonomics and Delivery Architecture)**

Platform boundaries govern binary licensing, font-loading performance, and OS-level accessibility scaling before any stylistic decision is taken3.

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*surface Parameter\*\* | \*\*Body and Dense UI Typeface Rule\*\* | \*\*Display and Brand Accent Typeface Rule\*\* | \*\*Scaling and Performance Architecture\*\* | \*\*Licensing and Fallback Guardrails\*\* |
| \*\*mobile\\\_native\*\* (iOS SwiftUI / Android Compose) | \*\*iOS:\*\* Native SF Pro Variable (opsz auto-adjusts smoothly across 17–28pt)21. \*\*Android:\*\* Native Roboto / Roboto Flex or Google Sans Flex23. Zero bundle bloat and full native script/RTL fallback3. | Max \*\*1 bundled custom brand font\*\* reserved for onboarding headlines, paywall hero figures, marketing cards, and empty states3. Bind every custom iOS font with relativeTo: so text scales cleanly up to AX5 (\\\~310%)21. | \*\*iOS:\*\* 11 Dynamic Type styles across 12 sizes (17pt body default, 11pt floor)25. \*\*Android:\*\* Material 3 Expressive dual type scale (15 baseline + 15 emphasized styles) tested at font\\\_scale 2.0 non-linear scaling25. | \*\*Never\*\* bundle SF Pro .ttf/.otf in Android builds20. Bundled custom faces must carry \*\*SIL OFL 1.1\*\*, \*\*Apache 2.0\*\*, verified unmodified foundry freeware, or a paid App Embedding EULA23. |
| \*\*web\\\_saas\*\* (Next.js / React / Vue / Marketing + App) | Self-hosted variable WOFF2 workhorse sans or humanist sans (wght + opsz preferred)3. Apply font-variant-numeric: tabular-nums to pricing, tables, and live counters31. | Max \*\*1 contrasting display typeface\*\* (structural contrast via serif/sans, width, or optical size) or \*\*1 superfamily + 1 mono\*\*3. Hard cap: \*\*\\\<=2 families\*\* (or +1 mono strictly for code)3. | Utopia fluid CSS clamp() in rem for display/headings (320px–1240px); stable rem (1rem–1.125rem) for dense UI body34. Metric-matched fallback via size-adjust and ascent-override to eliminate CLS36. | font-display: swap for body; optional defensible for decorative display or CJK pages38. \*\*Never\*\* subset ITF FFL binaries or modify OFL-1.1-RFN fonts without renaming40. |
| \*\*cross\\\_platform\*\* (React Native / Expo / Flutter + Web) | Select a single \*\*SIL OFL 1.1\*\* variable UI sans (e.g., Atkinson Hyperlegible Next, Schibsted Grotesk, Google Sans Flex, IBM Plex Sans) OR split intentionally: native OS chrome on mobile + shared brand display face everywhere20. | Share \*\*1 SIL OFL 1.1 display font\*\* across web (WOFF2) and mobile (TTF/OTF) to preserve brand recognition across App Store assets, onboarding, and web pricing3. | Single W3C DTCG 2025.10 brand-tokens.json compiled via Terrazzo or Style Dictionary v4 into CSS rem, SwiftUI pt, and Android sp43. | Verify OpenType tnum support across target engines32. Never use SF Pro files in shared React Native or Flutter asset directories20. |

### **Branch 2: brand\_tone (Structural Contrast and Chromatic Register)**

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*brand\\\_tone Parameter\*\* | \*\*Typographic Structure and Optical Character\*\* | \*\*Neutral Ramp Tint (OKLCH Chroma 0.004–0.012)\*\* | \*\*Brand Hue and Chroma Discipline\*\* | \*\*Microcopy and Voice Rules\*\* |
| \*\*technical\\\_precise\*\* | Neo-grotesque or engineered grotesque UI sans + crisp monospace (slashed-zero, tabular-nums)32. Tight display tracking (-0.02em to -0.03em) with font-optical-sizing: auto47. | Restrained cool graphite or neutral stone (H: 240–260, low chroma 0.004–0.008, avoiding overly blue chrome as in Linear's 2024/2026 resets)48. | Single disciplined accent (deep pine H: 165, cobalt H: 250, or amber H: 75); highest chroma reserved for solid Step 9 actions10. | Plain verbs, sentence case, restrained punctuation, direct error recovery paths without apologizing18. Name controls by user goal ("Notifications", not "Webhook config")18. |
| \*\*warm\\\_human\*\* | Humanist or soft-terminal variable sans (Google Sans Flex with ROND \\\> 0, Figtree, or Fraunces SOFT) with generous line height (1.45–1.60)24. | Warm sand or paper off-white (H: 65–85, e.g., oklch(0.985 0.005 75) light canvas, oklch(0.160 0.008 75) dark canvas)50. | Organic earth, botanical sage/pine, or muted ochre; reject Wave-2 \\\#D97757 terracotta-on-cream defaults unless explicitly justified by brief2. | Conversational, calm, sentence case; frame empty states as specific invitations to act rather than vague mood text18. |
| \*\*editorial\\\_authoritative\*\* | Optical-size serif display (Newsreader, Ortica, Zodiak, or iOS New York) paired with disciplined neo-grotesque UI body47. | Warm alabaster/newsprint light ground (L: 0.98–0.99) paired with deep tinted ink (L: 0.16–0.20, never raw \\\#000000)3. | Near-monochromatic ink + one sharp editorial accent (deep crimson, forest pine, or raw vermilion)50. | Scannable subheadings every few paragraphs, 45–90 character measure, curly quotes, proper em dashes, and proportional body numerals32. |
| \*\*playful\\\_consumer\*\* | Expressive display (Basteleur, Cabinet Grotesk, Bricolage Grotesque with deliberate opsz/wdth, or iOS SF Pro Rounded) anchored by sturdy grotesque body21. | Hue-harmonized neutral scale following Radix's natural pairing (sand with warm hues, sage with greens, mauve with purples/reds)53. | High-chroma Display P3 accent (with sRGB gamut fallback) bounded by a strict dominant-neutral + sharp-accent budget8. | Punchy, concrete, zero corporate jargon; ban emoji inside navigation bars or button labels1. |

### **Branch 3: theme\_mode (Luminance Polarity and Contrast Parity)**

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*theme\\\_mode Parameter\*\* | \*\*Default Activation Criteria\*\* | \*\*Surface Elevation Model\*\* | \*\*Polarity-Aware Contrast Rules (WCAG 2.2 + APCA)\*\* | \*\*Dark-Mode Halation and Weight Calibration\*\* |
| \*\*light\\\_first\*\* (Default for indie SaaS, fintech, wellness, editorial) | Default baseline unless product workflows demand dark rooms3. Immediately breaks Wave-1 dark-slate slop convergence1. | Canvas L: 0.985–0.990 (tinted off-white), subtle card L: 0.955–0.965, subtle border L: 0.89–0.91, interactive border L: 0.80–0.8410. | Body text: WCAG \\\>=4.5:1 \*\*and\*\* APCA Lc \\\>= +75 (+90 preferred)5. Large headings: WCAG \\\>=3.0:1 \*\*and\*\* APCA Lc \\\>= +45 (cap \\\<= +90 above 36px)5. | Regular (400) body copy; Medium (500) or Semibold (600) for interactive labels and headings20. |
| \*\*dark\\\_first\*\* (Dev tools, observability, media editors, night utilities) | Appropriate for prolonged dark-room sessions, syntax views, or media grading3. | Base canvas L: 0.14–0.17 (never \\\#000000), card L: 0.19–0.22, elevated surface L: 0.25–0.28. Separate hierarchy via brightness steps and crisp 1px borders—never neon box-shadow glows3. | Body text: WCAG \\\>=4.5:1 \*\*and\*\* APCA \\\` | Lc |
| \*\*dual\\\_adaptive\*\* (Cross-platform productivity, prosumer apps) | User-toggled or OS prefers-color-scheme parity67. | Semantic alias layer (--color-canvas, --color-ink) swaps underlying OKLCH primitives per mode; zero literal hex values in UI components67. | Both Light and Dark semantic pairs must independently clear WCAG 2.2 AA (4.5:1 / 3:1) and APCA (\\\` | Lc |

## **3. Domain-Grounded Font Selection and Pairing Matrix (11 Ready-to-Use Non-Generic Systems)**

Selecting typefaces from isolated specimen dropdowns produces brittle proportions in real UI; builders should always test candidate pairings in production contexts using *Fonts in Use*, *Fonts in the Wild*, or *Typewolf*3. The 11 pairings below span all six requested app categories (b2b\_saas, developer\_infra, fintech\_data, consumer\_wellness, editorial\_content, mobile\_utility), honor the **two-typeface cap** (plus optional monospace for code), and document exact web and mobile embedding legality3.

  

|  |  |  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| \*\*\\\#\*\* | \*\*App Category\*\* | \*\*Display / Brand Font\*\* | \*\*UI / Body Font (+ Mono)\*\* | \*\*Foundry / Distribution\*\* | \*\*Web and Mobile Embedding License\*\* | \*\*X-Height, Optical Size (opsz), and Pairing Notes\*\* |
| \*\*1\*\* | b2b\\\_saas | \*\*Cabinet Grotesk\*\* (Variable wght) | \*\*General Sans\*\* (Variable wght) | \[Fontshare / Indian Type Foundry\](https://www.fontshare.com/) | \[\*\*ITF FFL v2.0\*\*\](https://www.fontshare.com/licenses/itf-ffl) (Closed Source) — Commercial web self-hosting & unmodified kit use free; third-party guides note mobile app bundling allowed, \*\*verify exact v2.0 app clause before high-scale native release\*\*; \*\*NO modifying or subsetting\*\*40. | Cabinet Grotesk delivers sharp geometric personality in headlines while General Sans anchors product tables and settings with balanced neo-grotesque proportions60. Serve official unmodified binaries only71. |
| \*\*2\*\* | b2b\\\_saas | \*\*Clash Display\*\* (Variable wght) | \*\*Satoshi\*\* (Variable wght) | \[Fontshare / Indian Type Foundry\](https://www.fontshare.com/) | \*\*ITF FFL v2.0\*\* (Closed Source) — Commercial web/self-hosting free unmodified; verify v2.0 native app clause; \*\*no subsetting\*\*; Satoshi is Latin-only (431 codepoints)40. | Proven editorial-SaaS pairing73. Clash Display's tight spacing shines in large \\\>=32px hero titles; Satoshi (wght axis only, separate oblique file) provides calm UI legibility40. Append native CJK/Cyrillic fallbacks40. |
| \*\*3\*\* | developer\\\_infra | \*\*Schibsted Grotesk\*\* (Variable wght) | \*\*IBM Plex Sans\*\* + \*\*IBM Plex Mono\*\* | Bakken & Bæck / Bold Monday (\[Fontsource\](https://fontsource.org/)) | \*\*SIL OFL 1.1\*\* — Unrestricted commercial web, self-hosting, and iOS/Android app bundling (preserve license text and RFNs)29. | Compact, sturdy newsroom grotesque paired with IBM's 7-script engineered superfamily46. Achieves developer-grade clarity while steering completely clear of Inter, Geist, and JetBrains Mono defaults1. |
| \*\*4\*\* | developer\\\_infra | \*\*Google Sans Flex\*\* (wght, wdth, opsz, GRAD, ROND, slnt) | \*\*Google Sans Flex\*\* + \*\*Cascadia Code\*\* | Google / Font Bureau (David Berlow) & Microsoft (\[GitHub\](https://github.com/googlefonts/googlesans-flex)) | \*\*SIL OFL 1.1 (No RFN)\*\* — Open-sourced Nov 18, 2025; unrestricted commercial web, mobile app bundling, and subsetting24. | Six-axis single-superfamily architecture covering 465 languages24. Keep ROND 0 for sharp technical precision, let opsz (1–144) scale automatically, and adjust GRAD (0–100) in dark mode24. Pair with Microsoft's Cascadia Code for terminals75. |
| \*\*5\*\* | fintech\\\_data | \*\*Atkinson Hyperlegible Next\*\* (Variable wght 200–800) | \*\*Atkinson Hyperlegible Next\*\* + \*\*Atkinson Hyperlegible Mono\*\* | Braille Institute (\[GitHub\](https://github.com/googlefonts/atkinson-hyperlegible-next)) | \*\*SIL OFL 1.1\*\* — Second generation (v2.001, announced Feb 2025), 384 languages; unrestricted commercial web and mobile app embedding42. | Engineered specifically by the Braille Institute for low-vision legibility and distinct glyph shapes, with expanded weights (200–800), italics, and built-in OpenType tnum, pnum, and frac42. Ideal for financial ledgers, invoices, and high-stakes dashboards. |
| \*\*6\*\* | fintech\\\_data | \*\*Switzer\*\* (20 styles, Variable wght) | \*\*Work Sans\*\* (Variable wght) + \*\*Roboto Mono\*\* | \[Fontshare / ITF\](https://www.fontshare.com/) & \[Fontsource\](https://fontsource.org/) | Switzer: \*\*ITF FFL v2.0\*\* (unmodified); Work Sans & Roboto Mono: \*\*SIL OFL 1.1\*\*70. | Swiss neo-grotesque discipline at headline sizes paired with Work Sans's moderate x-height and functional clarity in dense data grids83. |
| \*\*7\*\* | consumer\\\_wellness | \*\*Fraunces\*\* (Variable opsz, wght, SOFT, WONK) | \*\*Figtree\*\* (Variable wght) | \[Google Fonts / Fontsource\](https://fontsource.org/) | \*\*SIL OFL 1.1\*\* — Full commercial web and iOS/Android app bundling76. | \*Wave-2 Differentiation:\* Fraunces became overused at default settings2. Differentiate by dialing SOFT 60–100 for organic warmth while locking WONK 0 (clean terminals without whimsical tilt; WONK auto-deactivates \\\<18px), paired with Figtree's screen-tuned geometric clarity30. |
| \*\*8\*\* | editorial\\\_content | \*\*Newsreader\*\* (Variable opsz, wght) | \*\*Hanken Grotesk\*\* (Variable wght) | \[Google Fonts / Fontsource\](https://fontsource.org/) | \*\*SIL OFL 1.1\*\* — Full commercial web and mobile app embedding83. | Newsreader's true opsz axis renders refined high-contrast headlines at 48px+ and sturdy reading copy at 18px when font-optical-sizing: auto is active47. Hanken Grotesk keeps menus and captions evenly weighted and unobtrusive46. |
| \*\*9\*\* | editorial\\\_content | \*\*Ortica\*\* (Display Serif) | \*\*Public Sans\*\* (or \*\*Instrument Sans\*\* Variable wdth) | \[Collletttivo\](https://github.com/collletttivo/ortica) & \[Fontsource\](https://fontsource.org/) | \*\*SIL OFL 1.1\*\* — Collletttivo releases its entire library under SIL OFL; commercial web & mobile embedding permitted86. | Distinctive Italian editorial serif by Benedetta Bovani well outside LLM training attractors55. (Caution: Collletttivo's Mazius Display Extra Italic suffers from uneven kerning and missing glyphs—restrict Mazius to manually kerned static logos, and use Ortica for dynamic CMS headlines88.) |
| \*\*10\*\* | playful\\\_consumer / editorial\\\_content | \*\*Basteleur\*\* (Moonlight & Bold) or \*\*Karrik\*\* (Regular/Italic) | \*\*Apfel Grotezk\*\* (5 styles 300–900) | \[Velvetyne Type Foundry\](https://velvetyne.fr/) & \[Collletttivo\](https://type-atlas.xyz/foundry/collletttivo/) | \*\*SIL OFL 1.1\*\* — Commercial web and mobile app embedding permitted; preserve copyright and RFN notices59. | Basteleur (x-height 550, cap-height 745 per 1000 UPM) merges Tarot-inspired medieval sharpness with Cooper Black friendliness59. Karrik (730 glyphs) brings raw analog grotesque character91. Apfel Grotezk (346 glyphs, Latin Extended) provides a clean UI counterweight90. |
| \*\*11\*\* | mobile\\\_utility | \*\*New York\*\* (iOS) / \*\*Roboto Serif\*\* (opsz, GRAD, Android) | \*\*SF Pro\*\* Variable (iOS) / \*\*Roboto Flex\*\* (12 axes, Android) | \[Apple Developer\](https://developer.apple.com/fonts/) & \[Google Fonts\](https://github.com/googlefonts/roboto-flex) | \*\*iOS:\*\* OS API only (strictly Apple platforms—\*\*never\*\* bundle on web/Android)20. \*\*Android:\*\* \*\*SIL OFL 1.1\*\*23. | Highest-ergonomics utility stack for timers, notes, transit, and finance apps3. Zero iOS binary bloat, automatic Dynamic Type + optical sizing, and Android 12-axis Roboto Flex (529 languages) + 4-axis Roboto Serif aligned with Material 3 Expressive21. |

### **Boutique Foundry Licensing Boundaries (Pangram Pangram and Atipo)**

Solo builders frequently encounter two high-craft independent foundries whose marketing can create accidental licensing violations if treated like open-source repositories. [Pangram Pangram](https://pangrampangram.com/pages/faq) offers **Free Personal Trial** downloads strictly for non-commercial portfolios, student work, client pitches, and dev-environment testing94. Commercial deployment requires paid 1-year commercial licenses sold separately by scope: **Web** (tiered by monthly pageviews), **App** (tiered by monthly active users—crucially, **SaaS WebApps fall under App licenses, not Web licenses**), **Logo** (employee count), and **Social Media** (combined followers)95.

[Atipo Foundry](https://www.atipofoundry.com/license) offers Pay-What-You-Want (PWYW) pricing alongside free demo weights across workhorse families such as *Wotfard*, *Basier*, *Noway*, and *Round 8*28. However, Atipo's EULA enforces hard scope walls: the **Desktop License** (up to 5 workstations, logos permitted) **explicitly prohibits converting files into webfont formats**; the **Webfont License** (1 domain, unlimited pageviews, WOFF/WOFF2) prohibits desktop installation; and **mobile app embedding (iOS/Android) is excluded from both**, requiring a separate custom App license via info@atipo.es98.

## **4. Typography Mechanics, Empirical Legibility, and Licensing Compliance**

A distinctive typeface still degrades usability when set at poorly calibrated optical sizes, narrow tracking, or contrast-failing polarities. An anti-slop SKILL.md translates empirical legibility science into hard numeric token constraints.

### **Empirical Legibility Research Synthesis**

In controlled lexical-decision experiments conducted by MIT AgeLab (Sawyer, Dobres, Chahine, & Reimer, 2017) and synthesized by [Nielsen Norman Group](https://www.nngroup.com/articles/glanceable-fonts/), lowercase strings required **26% more time** for accurate recognition than uppercase strings, while condensed text required **11.2% more time** than regular-width text (both p \< 0.01), with 4mm text consistently outperforming 3mm text12. Because Frutiger's lowercase glyphs occupy roughly three-quarters the height of uppercase letters, 4mm lowercase performed similarly to 3mm uppercase—demonstrating that physical glyph area governs rapid glanceability12. Consequently, isolated one-to-two-word mobile UI indicators (toasts, smartwatch alerts, compact status badges) should avoid thin/condensed faces and tiny all-lowercase labels, whereas multi-word titles, subheadings, and sentences must **never** be set in all-caps because stripping ascenders and descenders slows fluent reading3. Complementing this, Jakob Nielsen's [screen-reading research](https://www.nngroup.com/articles/legibility-readability-comprehension/) notes that web users read roughly **28%** of on-screen words, making strong contrast, open letterforms, and plain backgrounds essential for scannability3.

Proportions within the lowercase alphabet matter equally. Whole-report visual-attention experiments at the Royal Danish Academy ([Cooreman & Beier, 2024](https://adk.elsevierpure.com/en/publications/a-theory-of-visual-attention-based-assessment-of-font-style-how-i/), n = 26, 12, 12; presented further at ATypI 2025) demonstrated that while longer ascenders and descenders aid recognition for roughly half the alphabet, **increasing x-height improves letter recognition across all characters and dominates processing speed** in time-critical interfaces100. Earlier distance-legibility experiments ([Beier & Dyson, 2014](https://typ.dk/wp-content/uploads/2023/07/2016Digital_Fonts-CH5_Beier.pdf)) likewise found that open inner counters, wider letter proportions, and serifs placed on vertical extremes preserve legibility as stroke detail blurs103. In practice, perceived font size depends more on x-height than nominal point size, so pairing a serif display with a sans-serif UI face requires matching x-heights rather than raw rem numbers3.

At the paragraph level, crowdsourced reading-speed studies by Adobe Research and Brown University ([Wallace et al., ACM TOCHI 2022](https://research.adobe.com/publication/towards-individuated-reading-experiences-different-fonts-increase-reading-speed-for-different-individuals/); [The Readability Consortium](https://thereadabilityconsortium.org/research/)) normalized 16 common fonts against 16px Times and measured reading speed and comprehension across adult readers aged 18–7113. Tailoring font choice to the individual delivered a **25% median reading-speed gain** (about +30 WPM in follow-up summaries) and a **35% increase** comparing fastest to slowest fonts without harming comprehension—yet **subjective font preference failed to predict reading speed**105. No single typeface maximizes speed for every reader; long-form editorial and reading apps should therefore provide a clean reader-mode switcher (for example, an optical serif, a humanist sans, and Atkinson Hyperlegible Next)105. Across all web prose, Matthew Butterick's [Practical Typography rules](https://practicaltypography.com/typography-in-ten-minutes.html) and [key-rules summary](https://practicaltypography.com/summary-of-key-rules.html) establish disciplined engineering defaults: web body text at 15–25px (typically 16–18px), unitless CSS line-height of 1.20–1.45 (extending to 1.50–1.60 for airy SaaS prose), measure of 45–90 characters per line (max-width: 65ch), 5–12% (0.05em–0.12em) extra tracking exclusively on short all-caps or small-caps labels, kerning enabled (font-kerning: normal), and true typographic punctuation (curly quotes, proper ellipses, real em/en dashes)51.

### **Optical Sizing, Variable Axes, and OpenType Numeric Discipline**

Small UI text below 18–20pt requires looser letter-spacing, slightly heavier strokes, and open counters, whereas display headlines \>=20pt benefit from tighter tracking and refined stroke contrast21. Apple's SF Pro Variable handles this automatically across a smooth 17–28pt transition via its opsz axis21. On the web, always declare font-optical-sizing: auto; whenever serving opsz-enabled variable fonts (Newsreader, Bricolage Grotesque, Fraunces, Roboto Flex, Google Sans Flex)24. Where dark-mode irradiation makes light text appear overly bold or thin, variable fonts carrying a GRAD (grade) axis (Roboto Flex, Roboto Serif, Google Sans Flex) let engineers tune visual stem weight **without changing horizontal character advance widths**, avoiding line reflows between themes or active/hover UI states24.

For prices, timers, KPI counters, and right-aligned data columns, never hack horizontal alignment by switching to a monospace typeface32. Instead, apply the high-level CSS property font-variant-numeric: tabular-nums lining-nums; (Tailwind utilities tabular-nums lining-nums, plus slashed-zero for IDs and financial tables)31. As [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-numeric) and frontend guides emphasize, font-variant-numeric composes safely in the CSS cascade, whereas low-level font-feature-settings: "tnum" can inadvertently wipe out unrelated OpenType features32. Because not all web fonts ship tabular figures—and aggressive subsetting tools can strip OpenType GSUB/GPOS tables—inspect binaries with Wakamai Fondue or fontTools (TTFont), and pass --layout-features+=tnum,lnum,zero,kern when subsetting permissive OFL fonts via pyftsubset45.

### **Fluid Scaling, Line-Height, and Tracking Formulas by Scale Step**

For responsive web SaaS, replace breakpoint-driven heading jumps with [Utopia's](https://utopia.fyi/blog/clamp/) linear CSS clamp() interpolation expressed strictly in **rem** (never px, which overrides browser font-size preferences and fails 200% zoom accessibility checks)34. Given minimum and maximum font sizes ( in rem) across minimum and maximum viewport widths ( in rem, typically 20rem = 320px to 77.5rem = 1240px):

Limit fluid clamp() to display headings and generous section spacing; keep body copy, captions, and dense app controls in static rem for predictability, and verify every clamped step at 200% browser zoom because aggressive clamp() caps can impede explicit user text zoom34.

  

|  |  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: | :-: |
| \*\*Scale Step / Role\*\* | \*\*Web Fluid / Static Size (rem)\*\* | \*\*Apple HIG iOS Equivalent (SF Pro, Default Large)\*\* | \*\*Line-Height Ratio\*\* | \*\*Web Tracking (and Community iOS Figma Approx.)\*\* | \*\*Weight and OpenType Rule\*\* |
| \*\*display-xl (Hero)\*\* | clamp(2.25rem, 1.65rem + 3.0vw, 3.75rem) (36–60px) | Large Title 34pt / 41pt leading (1.21)26 | 1.05–1.15 | \\-0.03em to -0.02em (approx. -1.05px iOS)110 | Display face 600–700; opsz auto; no single-word italic18 |
| \*\*heading-1 (Page H1)\*\* | clamp(1.75rem, 1.40rem + 1.75vw, 2.625rem) (28–42px) | Title 1 28pt / 34pt leading (1.21)26 | 1.15–1.22 | \\-0.025em (approx. -0.8px iOS)110 | 600–700; pair with text-wrap: balance |
| \*\*heading-2 (Section)\*\* | clamp(1.375rem, 1.18rem + 0.95vw, 1.875rem) (22–30px) | Title 2 22pt / 28pt leading (1.27)26 | 1.22–1.30 | \\-0.015em (approx. -0.7px iOS)110 | 600 Semibold; lock modular ratio 1.20–1.253 |
| \*\*heading-3 (Card/List)\*\* | 1.25rem (20px) | Title 3 20pt / 25pt leading (1.25)26 | 1.30–1.35 | \\-0.01em (approx. -0.6px iOS)110 | 600 Semibold; iOS Text/Display optical switch boundary (20pt)112 |
| \*\*body-lg (Prose)\*\* | 1.0625rem–1.125rem (17–18px) | Body 17pt / 22pt leading (1.29)26 | 1.45–1.55 | 0em (approx. -0.43px SF Pro Text)110 | 400 Regular; max-width: 65ch; proportional numerals32 |
| \*\*body-ui (App Chrome)\*\* | 0.9375rem–1rem (15–16px) | Callout 16pt / Subhead 15pt26 | 1.35–1.45 | 0em | 400 copy / 500 labels; tabular-nums in tables & metrics32 |
| \*\*caption / meta\*\* | 0.8125rem (13px, floor 12px) | Footnote 13pt / Caption 1 12pt (11pt floor)26 | 1.30–1.40 | \\+0.01em to +0.02em (approx. +0.03–0.12px iOS)110 | 400–500; add +0.06em to +0.10em only on short 1–2 word all-caps badges51 |

(Note: Official Apple HIG specifies exact point sizes and leading per Dynamic Type category26, while Apple's variable SF Pro binary resolves tracking dynamically via internal .trak tables22; the pixel tracking figures above reflect widely used community Figma approximations110.)

### **Web Performance, Zero-CLS Fallbacks, and CJK Architecture**

Self-host variable WOFF2 files to retain GDPR compliance and deterministic availability, preloading only the primary above-the-fold UI weight3. To prevent Cumulative Layout Shift (CLS) when swapping webfonts, pair font-display: swap with a metric-matched fallback @font-face using size-adjust, ascent-override, descent-override, and line-gap-override tuned to the OS fallback sans ([Shopify Storefront Performance Docs](https://shopify.dev/docs/storefronts/themes/best-practices/performance/reduce-cls-font-swapping))36. Because CJK typefaces exceed 10,000 glyphs compared to 100–1,000 for Latin, never bundle CJK glyphs into the primary English UI font file; segment strictly by unicode-range or delegate CJK rendering directly to native OS stacks ("Hiragino Sans", "PingFang SC", "Noto Sans CJK", "Yu Gothic") with font-display: optional for non-essential display faces38.

### **Font Licensing Matrix for Solo and Indie Developers**

Every font file referenced in brand-tokens.json must clear this four-axis compliance matrix before shipping to production29:

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*License Type\*\* | \*\*Commercial Web (@font-face Self-Host)\*\* | \*\*iOS / Android Binary Bundling (.ttf/.otf)\*\* | \*\*Subsetting / Format Conversion Allowed?\*\* | \*\*Mandatory Legal Obligations and Common Traps\*\* |
| \[\*\*SIL OFL 1.1\*\*\](https://openfontlicense.org/ofl-faq/) (Google Fonts, Velvetyne, Collletttivo, IBM Plex, Roboto Flex, Google Sans Flex) | \*\*Yes\*\* | \*\*Yes\*\* | \*\*Conditional\*\* (check RFNs) | Cannot sell font files standalone; \*\*every bundled app/repo copy must carry the copyright notice and OFL license text\*\*29. \*\*RFN Trap:\*\* If a font declares a \*Reserved Font Name\* (\[OFL-1.1-RFN\](https://spdx.org/licenses/OFL-1.1-RFN.html)), subsetting or modifying it requires \*\*renaming the font\*\* unless the optimized webfont remains strictly \*Functionally Equivalent\* or you obtain written author permission (\[SIL Webfont RFN Guidance\](https://openfontlicense.org/webfonts-and-reserved-font-names))29. |
| \*\*Apache License 2.0\*\* (Original classic Roboto, select older Google Fonts) | \*\*Yes\*\* | \*\*Yes\*\* | \*\*Yes\*\* | Permissive commercial web/app embedding and modification; retain Apache 2.0 NOTICE/attribution in app legal screens23. (Note: Modern Roboto variants including Roboto Flex, Roboto Serif, and Roboto Mono have been licensed or re-licensed under SIL OFL 1.123.) |
| \[\*\*ITF Free Font License v2.0\*\*\](https://www.fontshare.com/licenses/itf-ffl) (Fontshare closed-source exclusives: Satoshi, Switzer, General Sans, Clash Display, Cabinet Grotesk) | \*\*Yes\*\* (official unmodified files or Fontshare API) | \*\*Verify v2.0 clause\*\* (third-party guides cite unmodified bundling) | \*\*NO\*\* | Proprietary closed-source EULA (not open source)40. \*\*Explicitly prohibits modifying, subsetting, converting formats, or redistributing derivative files\*\*40. Ship exact unmodified Fontshare kits and verify app-embedding clauses directly in ITF FFL v2.0 (17 Aug 2026) before large-scale mobile distribution70. |
| \[\*\*Apple San Francisco / New York License\*\*\](https://developer.apple.com/fonts/) (SF Pro, SF Compact, SF Mono, New York) | \*\*NO\*\* (illegal to self-host) | \*\*Apple OS APIs ONLY\*\* (never Android) | \*\*NO\*\* | Restricted solely to Apple operating systems and UI mockups thereof (SF Mono is further limited to Xcode, Terminal, and Console)54. On the web, invoke -apple-system / system-ui so Apple devices render SF natively without hosting binaries120. |
| \*\*Desktop-Only / Trial Freeware\*\* (Pangram Pangram Trials, Atipo Desktop PWYW, "Personal Use" fonts) | \*\*NO\*\* (separate Web license required) | \*\*NO\*\* (separate App EULA required) | \*\*NO\*\* | Personal trials prohibit commercial launches; Desktop licenses forbid webfont conversion and app embedding; commercial SaaS web apps frequently require paid App/MAU tiers28. |

## **5. OKLCH Color Science and Brand Kit Token Architecture**

Authoring color systems in **OKLCH** (oklch(L C H))—created by Björn Ottosson and documented for production CSS by [Evil Martians](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl) and Tailwind CSS v4—resolves the two structural flaws of RGB/HSL hex palettes: unpredictable perceptual brightness across hues and illegible dark modes8.

### **Engineering a Perceptually Uniform Palette**

Unlike HSL—where yellow and blue at identical 50% lightness look wildly different in brightness—OKLCH encodes **Perceived Lightness** (L: 0 to 1), **Chroma** (C: 0 to \<0.37), and **Hue angle** (H: 0–360°) in alignment with human vision8. Native CSS oklch() unlocks wide-gamut Display P3 colors on modern iOS, macOS, and OLED Android devices while browsers automatically perform hue-preserving gamut mapping on sRGB monitors, whereas naive JavaScript oklch-to-hex conversions truncate RGB channels and visibly shift hues8.

Instead of pairing harsh \#000000 with \#FFFFFF or defaulting to cold Tailwind Slate, build an 11- or 12-step neutral ramp carrying subtle chroma (C: 0.004–0.012) aligned to your domain—such as warm stone (H: 75°), botanical sage (H: 150°), or restrained graphite (H: 250°, deliberately limiting blue saturation as Linear did in its 2024 and March 2026 UI refreshes)3. Apply a disciplined **60-30-10 surface allocation heuristic** (dominant tinted neutral canvas, secondary structural surfaces/containers, and \<=10% high-authority accent) paired with [Radix Colors' 12-step semantic architecture](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale): Steps 1–2 for app and card canvases, 3–5 for resting/hover/selected UI component fills, 6–8 for subtle-to-focus borders, 9–10 for highest-chroma solid backgrounds, and 11–12 for low- and high-contrast text (guaranteed Lc 60 and Lc 90 APCA over Step 2)10.

Because legal accessibility standards and perceptual readability measure different properties, every foreground/background token pair should pass a **"belt-and-suspenders" dual contrast gate**5. For legal compliance—including US Section 508 and the EU's harmonised standard EN 301 549 (whose September 2, 2026 v4.1.1 release moves conformity to **WCAG 2.2 AA**, per Ralabs' October 2026 audit4)—every pair must satisfy [WCAG 2.2](https://www.w3.org/WAI/WCAG22/quickref/) SC 1.4.3 (\>=4.5:1 normal text, \>=3.0:1 large text \>=24px or \>=18.66px bold) and SC 1.4.11 (\>=3.0:1 non-text UI components and focus indicators)123. However, WCAG 2.2's 2008 luminance ratio ignores dark-mode polarity (halation) and font weight, approving faint grays like \#6B7280 on white (4.83:1 WCAG AA, yet only Lc 73.6 APCA, which requires \>=18.5px at weight 400)5. Overlaying the [APCA](https://apcacontrast.com/) / [ARC](https://www.readtech.org/ARC/tests/visual-readability-contrast/) perceptual thresholds (currently public beta for WCAG 3) catches those failures: target |Lc| \>= 75 minimum (90 preferred) for fluent 16px body copy, |Lc| \>= 60 for UI/content text, |Lc| \>= 45 for large headings (capped \<= 90 above 36px), and |Lc| \>= 30 minimum for inactive/spot text5.

### **Reference Verification: "Warm Paper and Deep Forest Pine" OKLCH System**

To validate exact token math across both polarities, we computed a dual-mode reference system—Warm Stone neutrals (H: 75°), Deep Forest Pine brand (H: 165°), and Burnt Ochre accent (H: 42°)—using Björn Ottosson's OKLab-to-sRGB transform, WCAG 2.2 luminance, and APCA-W3 0.0.98G-4g50:

Two critical engineering findings emerge directly from the computed numbers50. First, brand-600 (oklch(0.450 0.105 165)) and warning-700 (oklch(0.480 0.115 72)) sit slightly outside sRGB (sRGB\_in\_gamut = False) while remaining vibrant inside Display P350; authoring them in OKLCH lets modern screens display richer chroma while browsers gamut-map smoothly for sRGB hardware, and providing tool-generated hex fallbacks keeps legacy exporters consistent8. Second, on the dark canvas (\#0f0d09), danger-300 (oklch(0.730 0.160 26), \#fc7b71) achieves **WCAG AAA 7.59:1**, yet scores only **APCA Lc -52.1**—acceptable for large headlines (Lc 45) or icons, but below the Lc 60 content/UI floor and Lc 75 body floor50. Raising dark danger text lightness to L: 0.80 (oklch(0.800 0.115 26)) lifts dark-polarity APCA contrast past |Lc| 62, demonstrating why automated APCA gates are indispensable for dark mode5.

## **6. Minimum Viable Brand Kit Schema (brand-tokens.json) and Tooling Handoff**

On October 28, 2025, the W3C Design Tokens Community Group shipped its first **stable 2025.10 specification** ([W3C DTCG Announcement](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/)), standardizing [CSS Color Module 4 spaces](https://www.designtokens.org/tr/2025.10/color/) (oklch, display-p3), composite typography tokens, dimension objects, and vendor-namespaced $extensions across design and build tooling ([DTCG Format Spec](https://www.designtokens.org/tr/drafts/format/))6. For compilation to CSS, SwiftUI, and Android XML, [Terrazzo](https://terrazzo.app/docs/guides/styleguide/) provides native 2025.10 reference support, while [Style Dictionary v4](https://styledictionary.com/info/dtcg/) supports DTCG format with full 2025.10 parity under active development for v56.

### **Complete W3C DTCG 2025.10 Starter Schema (brand-tokens.json)**

This minimum viable Brand Kit implements the **three-tier hierarchy** (Primitive → Semantic → Component/Utility) and embeds voice/tone rules plus explicit **"Do Not Use" guardrails** inside $extensions so downstream coding agents cannot drift back into AI slop7. Per DTCG 2025.10 best practice, optional hex fallbacks are included only for tool-verified sRGB conversions44:

  
  
  

JSON

{  
  "$schema": "https://www.designtokens.org/schemas/2025.10/format.json",  
  "$description": "Minimum Viable Anti-AI-Slop Brand Kit (W3C DTCG 2025.10) — Warm Paper & Forest Pine",  
  "$extensions": {  
    "io.antislop.brand": {  
      "parameters": {  
        "surface": "cross\_platform",  
        "brand\_tone": "editorial\_authoritative",  
        "theme\_mode": "dual\_adaptive"  
      },  
      "voice\_and\_tone": {  
        "case": "sentence\_case\_everywhere",  
        "verbs": "plain\_action\_verbs\_no\_hype",  
        "errors": "direct\_cause\_and\_recovery\_no\_apology",  
        "empty\_states": "clear\_single\_next\_action",  
        "punctuation": "curly\_quotes\_true\_em\_dash\_restrained\_exclamations"  
      },  
      "do\_not\_use\_guardrails": {  
        "banned\_fonts": \[  
          "Inter",  
          "Geist",  
          "Space Grotesk",  
          "Instrument Serif",  
          "Arial",  
          "Times New Roman"  
        \],  
        "banned\_colors\_hex": \[  
          "\#000000",  
          "\#ffffff",  
          "\#6366f1",  
          "\#8b5cf6",  
          "\#0f172a",  
          "\#6b7280",  
          "\#d97757"  
        \],  
        "banned\_patterns": \[  
          "single\_word\_italic\_hero\_accent",  
          "all\_caps\_eyebrow\_above\_every\_heading",  
          "purple\_or\_cyan\_neon\_gradients",  
          "frosted\_glass\_without\_semantic\_layering",  
          "emoji\_in\_navigation\_or\_buttons",  
          "three\_identical\_icon\_feature\_cards\_with\_colored\_left\_border",  
          "hardcoded\_hex\_or\_px\_in\_components"  
        \],  
        "max\_typeface\_families": 2,  
        "allow\_third\_family\_mono\_only": true,  
        "contrast\_gates": {  
          "wcag\_2\_2\_body\_min": 4.5,  
          "wcag\_2\_2\_large\_and\_ui\_min": 3.0,  
          "apca\_body\_min\_lc": 75,  
          "apca\_ui\_content\_min\_lc": 60,  
          "apca\_headline\_min\_lc": 45  
        }  
      }  
    }  
  },  
  "primitive": {  
    "color": {  
      "$type": "color",  
      "stone": {  
        "50":  { "$value": { "colorSpace": "oklch", "components": \[0.985, 0.005, 75\], "hex": "\#fcfaf6" } },  
        "100": { "$value": { "colorSpace": "oklch", "components": \[0.960, 0.007, 75\], "hex": "\#f5f1ed" } },  
        "200": { "$value": { "colorSpace": "oklch", "components": \[0.905, 0.009, 75\], "hex": "\#e3dfd9" } },  
        "300": { "$value": { "colorSpace": "oklch", "components": \[0.835, 0.011, 75\], "hex": "\#cdc8c1" } },  
        "500": { "$value": { "colorSpace": "oklch", "components": \[0.555, 0.012, 75\], "hex": "\#77726b" } },  
        "600": { "$value": { "colorSpace": "oklch", "components": \[0.455, 0.012, 75\], "hex": "\#5b564f" } },  
        "700": { "$value": { "colorSpace": "oklch", "components": \[0.370, 0.011, 75\], "hex": "\#433f39" } },  
        "800": { "$value": { "colorSpace": "oklch", "components": \[0.265, 0.010, 75\], "hex": "\#282520" } },  
        "900": { "$value": { "colorSpace": "oklch", "components": \[0.205, 0.009, 75\], "hex": "\#1a1713" } },  
        "950": { "$value": { "colorSpace": "oklch", "components": \[0.160, 0.008, 75\], "hex": "\#0f0d09" } }  
      },  
      "pine": {  
        "50":  { "$value": { "colorSpace": "oklch", "components": \[0.965, 0.020, 165\], "hex": "\#e8f8f0" } },  
        "300": { "$value": { "colorSpace": "oklch", "components": \[0.760, 0.105, 165\], "hex": "\#6ac6a0" } },  
        "500": { "$value": { "colorSpace": "oklch", "components": \[0.550, 0.115, 165\], "hex": "\#038660" } },  
        "600": { "$value": { "colorSpace": "oklch", "components": \[0.450, 0.105, 165\], "hex": "\#006746" } },  
        "700": { "$value": { "colorSpace": "oklch", "components": \[0.375, 0.088, 165\], "hex": "\#004f35" } }  
      },  
      "status": {  
        "success-light":    { "$value": { "colorSpace": "oklch", "components": \[0.490, 0.125, 148\], "hex": "\#1e7334" } },  
        "success-dark":     { "$value": { "colorSpace": "oklch", "components": \[0.760, 0.130, 148\], "hex": "\#73c881" } },  
        "warning-light":    { "$value": { "colorSpace": "oklch", "components": \[0.480, 0.115, 72\],  "hex": "\#845000" } },  
        "warning-dark":     { "$value": { "colorSpace": "oklch", "components": \[0.800, 0.135, 82\],  "hex": "\#e9b44b" } },  
        "danger-light":     { "$value": { "colorSpace": "oklch", "components": \[0.500, 0.185, 26\],  "hex": "\#b51e23" } },  
        "danger-dark-ui":   { "$value": { "colorSpace": "oklch", "components": \[0.730, 0.160, 26\],  "hex": "\#fc7b71" }, "$description": "Icons and large display accents (APCA Lc -52.1)" },  
        "danger-dark-text": { "$value": { "colorSpace": "oklch", "components": \[0.800, 0.115, 26\] }, "$description": "Lightness raised to 0.80 to clear APCA Lc 60+ dark-polarity text gate; generate hex via build tool" },  
        "info-light":       { "$value": { "colorSpace": "oklch", "components": \[0.490, 0.135, 240\], "hex": "\#0067a4" } },  
        "info-dark":        { "$value": { "colorSpace": "oklch", "components": \[0.750, 0.125, 240\], "hex": "\#5ab8f5" } }  
      }  
    },  
    "fontFamily": {  
      "$type": "fontFamily",  
      "display": {  
        "$value": \["Newsreader", "Georgia", "serif"\],  
        "$extensions": { "io.antislop.license": { "spdx": "OFL-1.1", "mobile\_embed": true, "subsetting": "verify\_rfn" } }  
      },  
      "ui": {  
        "$value": \["Hanken Grotesk", "-apple-system", "BlinkMacSystemFont", "Roboto", "sans-serif"\],  
        "$extensions": { "io.antislop.license": { "spdx": "OFL-1.1", "mobile\_embed": true, "subsetting": "verify\_rfn" } }  
      },  
      "mono": {  
        "$value": \["IBM Plex Mono", "ui-monospace", "monospace"\],  
        "$extensions": { "io.antislop.license": { "spdx": "OFL-1.1", "mobile\_embed": true, "subsetting": "verify\_rfn" } }  
      }  
    },  
    "space": {  
      "$type": "dimension",  
      "1":  { "$value": { "value": 0.25, "unit": "rem" } },  
      "2":  { "$value": { "value": 0.5,  "unit": "rem" } },  
      "3":  { "$value": { "value": 0.75, "unit": "rem" } },  
      "4":  { "$value": { "value": 1,    "unit": "rem" } },  
      "6":  { "$value": { "value": 1.5,  "unit": "rem" } },  
      "8":  { "$value": { "value": 2,    "unit": "rem" } },  
      "12": { "$value": { "value": 3,    "unit": "rem" } },  
      "16": { "$value": { "value": 4,    "unit": "rem" } }  
    }  
  },  
  "semantic": {  
    "color": {  
      "$type": "color",  
      "light": {  
        "surface-canvas":     { "$value": "{primitive.color.stone.50}" },  
        "surface-subtle":     { "$value": "{primitive.color.stone.100}" },  
        "border-subtle":      { "$value": "{primitive.color.stone.200}" },  
        "border-interactive": { "$value": "{primitive.color.stone.500}" },  
        "text-primary":       { "$value": "{primitive.color.stone.950}" },  
        "text-secondary":     { "$value": "{primitive.color.stone.600}" },  
        "action-primary-bg":  { "$value": "{primitive.color.pine.600}" },  
        "action-primary-fg":  { "$value": "{primitive.color.stone.50}" },  
        "brand-text":         { "$value": "{primitive.color.pine.700}" },  
        "status-danger":      { "$value": "{primitive.color.status.danger-light}" },  
        "status-success":     { "$value": "{primitive.color.status.success-light}" }  
      },  
      "dark": {  
        "surface-canvas":     { "$value": "{primitive.color.stone.950}" },  
        "surface-subtle":     { "$value": "{primitive.color.stone.900}" },  
        "surface-elevated":   { "$value": "{primitive.color.stone.800}" },  
        "border-subtle":      { "$value": "{primitive.color.stone.700}" },  
        "border-interactive": { "$value": "{primitive.color.stone.500}" },  
        "text-primary":       { "$value": "{primitive.color.stone.50}" },  
        "text-secondary":     { "$value": "{primitive.color.stone.200}" },  
        "action-primary-bg":  { "$value": "{primitive.color.pine.300}" },  
        "action-primary-fg":  { "$value": "{primitive.color.stone.950}" },  
        "brand-text":         { "$value": "{primitive.color.pine.300}" },  
        "status-danger":      { "$value": "{primitive.color.status.danger-dark-text}" },  
        "status-success":     { "$value": "{primitive.color.status.success-dark}" }  
      }  
    },  
    "typography": {  
      "display-hero": {  
        "$type": "typography",  
        "$value": {  
          "fontFamily": "{primitive.fontFamily.display}",  
          "fontSize": { "value": 3, "unit": "rem" },  
          "fontWeight": 600,  
          "letterSpacing": { "value": -0.025, "unit": "em" },  
          "lineHeight": 1.12  
        },  
        "$extensions": {  
          "io.antislop.fluid": { "css\_clamp": "clamp(2.25rem, 1.65rem + 3.0vw, 3.75rem)", "optical\_sizing": "auto" }  
        }  
      },  
      "body-ui": {  
        "$type": "typography",  
        "$value": {  
          "fontFamily": "{primitive.fontFamily.ui}",  
          "fontSize": { "value": 1, "unit": "rem" },  
          "fontWeight": 400,  
          "letterSpacing": { "value": 0, "unit": "em" },  
          "lineHeight": 1.45  
        }  
      },  
      "data-tabular": {  
        "$type": "typography",  
        "$value": {  
          "fontFamily": "{primitive.fontFamily.ui}",  
          "fontSize": { "value": 0.9375, "unit": "rem" },  
          "fontWeight": 500,  
          "letterSpacing": { "value": 0, "unit": "em" },  
          "lineHeight": 1.35  
        },  
        "$extensions": {  
          "io.antislop.opentype": { "fontVariantNumeric": "tabular-nums lining-nums" }  
        }  
      }  
    }  
  }  
}  
  

### **Compiling to Tailwind CSS v4 (@theme and Slop-Namespace Stripping)**

[Tailwind CSS v4](https://tailwindcss.com/docs/theme) replaces JavaScript configuration with CSS-native @theme blocks and built-in OKLCH palettes68. Most powerfully for anti-slop governance, Tailwind v4 lets you **strip unused default color namespaces** (indigo, violet, purple, fuchsia, slate) by resetting them to initial inside @theme—preventing coding agents from emitting bg-indigo-500 or bg-slate-900 utilities68. Always use @theme inline when mapping utility tokens to dynamic Light/Dark custom properties so CSS variable resolution behaves accurately across nested scopes ([Tailwind v4 Colors Docs](https://tailwindcss.com/docs/colors))68:

  
  
  

CSS

@import "tailwindcss";  
  
:root {  
  --brand-surface-canvas: oklch(0.985 0.005 75);  
  --brand-surface-subtle: oklch(0.960 0.007 75);  
  --brand-border-subtle: oklch(0.905 0.009 75);  
  --brand-text-primary: oklch(0.160 0.008 75);  
  --brand-text-secondary: oklch(0.455 0.012 75);  
  --brand-action-bg: oklch(0.450 0.105 165);  
  --brand-action-fg: oklch(0.985 0.005 75);  
}  
  
\[data-theme="dark"\] {  
  --brand-surface-canvas: oklch(0.160 0.008 75);  
  --brand-surface-subtle: oklch(0.205 0.009 75);  
  --brand-border-subtle: oklch(0.370 0.011 75);  
  --brand-text-primary: oklch(0.985 0.005 75);  
  --brand-text-secondary: oklch(0.905 0.009 75);  
  --brand-action-bg: oklch(0.760 0.105 165);  
  --brand-action-fg: oklch(0.160 0.008 75);  
}  
  
@theme {  
  /\* Remove Wave-1 AI-slop default Tailwind color utilities at build time \*/  
  --color-indigo-\*: initial;  
  --color-violet-\*: initial;  
  --color-purple-\*: initial;  
  --color-fuchsia-\*: initial;  
  --color-slate-\*: initial;  
  
  --font-display: "Newsreader", Georgia, serif;  
  --font-sans: "Hanken Grotesk", -apple-system, BlinkMacSystemFont, "Roboto", sans-serif;  
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;  
}  
  
@theme inline {  
  --color-canvas: var(--brand-surface-canvas);  
  --color-subtle: var(--brand-surface-subtle);  
  --color-line: var(--brand-border-subtle);  
  --color-ink: var(--brand-text-primary);  
  --color-ink-muted: var(--brand-text-secondary);  
  --color-action: var(--brand-action-bg);  
  --color-action-ink: var(--brand-action-fg);  
}  
  

### **Figma Variables and MCP Handoff Protocol**

To prevent design-to-code drift between Figma and Cursor or Claude Code, structure native Figma Variables into **two collections inside a single file** (never split across files): a Primitives collection storing raw color, spacing, radius, and font-family strings, and a Semantics collection storing alias-only variables with Light and Dark modes using slash paths (color/surface/canvas, color/action/bg)67. Account for a documented Figma color-profile caveat ([Evil Martians, May 2025](https://evilmartians.com/chronicles/exploring-the-oklch-ecosystem-and-its-tools)): pasting oklch() values directly into Figma's HEX input inside Display P3 files triggers a gamut conversion bug; instead author OKLCH scales via Evil Martians' **Harmonizer** or **Polychrom** Figma plugins or import directly from DTCG JSON63.

Connect the official [Figma MCP Server](https://help.figma.com/hc/en-us/articles/39888612464151-Claude-and-Figma-Set-up-the-MCP-server) (claude mcp add --transport http figma https://mcp.figma.com/mcp or Desktop Dev Mode MCP) so agents read bound variables directly through get\_variable\_defs129. Audit your handoff using the **One-Prompt Token Test** from [Appetite UI's 2026 agent guide](https://www.appetiteui.com/blog/best-figma-ui-kits-for-ai-agents): paste a Figma frame link, instruct the agent to implement it in your stack, grep the diff for hardcoded hex values or pixel literals, and then request Dark Mode and the alternate OS platform131. If the agent preserves identical semantic token names across modes and platforms, your Brand Kit is an active system; if it emits fresh literals, the agent is merely tracing a static picture131.

## **7. Gap and Blind-Spot Audit**

Indie design-system skills frequently overlook six foundational bodies of empirical typography science, color-engineering literature, and open-source token tooling. Embedding these primary references closes the core knowledge gaps:

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Blind-Spot Category\*\* | \*\*Authoritative Source / Tool\*\* | \*\*Primary URL\*\* | \*\*Critical Insight Frequently Missed by Indie Playbooks\*\* |
| \*\*Meta-Slop and Taste Cycle\*\* | Claudia Vaduvescu, \*The Next Default\* (Nov 2026) | \[claudiavaduvescu.com/en/articles/the-next-default\](https://claudiavaduvescu.com/en/articles/the-next-default) | Banning Inter + Purple with prescribed replacements seeded Wave-2 slop (Space Grotesk, Instrument Serif, \\\#D97757 terracotta). Lasting distinctiveness requires brief-driven owned assets, not avoidance checklists2. |
| \*\*Perceptual Color Engineering\*\* | Evil Martians, \*OKLCH in CSS\* (Sep 2025) & \*OKLCH Ecosystem\* (May 2025) | \[evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl\](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl) | Details Oklab/OKLCH gamut mapping, oklch.com, culori.js dynamic theming, Harmonizer (OKLCH + APCA), and Figma's P3 hex-paste bug8. |
| \*\*Perceptual Palette Math\*\* | Stripe (Daryl Koopersmith & Wilson Miner), \*Designing Accessible Color Systems\* | \[stripe.com/blog/accessible-color-systems\](https://stripe.com/blog/accessible-color-systems) | Explains why WCAG contrast alone ignores vibrancy and visual weight; perceptually uniform spaces (CIELAB/OKLCH) equalize visual prominence across hues9. |
| \*\*Scale Architecture and Tinted Grays\*\* | Radix Colors Docs & Custom Palette Generator | \[radix-ui.com/colors/docs/palette-composition/understanding-the-scale\](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale) | Maps 12 steps to explicit UI states with guaranteed APCA Lc 60 / Lc 90 text steps and natural hue-matched gray scales (mauve, slate, sage, olive, sand)10. |
| \*\*Parametric Minimalist UI\*\* | Linear, \*How We Redesigned the Linear UI (Part II)\* (Mar 2024) & 2025–2026 Essays | \[linear.app/now/how-we-redesigned-the-linear-ui\](https://linear.app/now/how-we-redesigned-the-linear-ui) | Replaced 98 hand-tuned variables with 3 perceptual LCH inputs (base, accent, contrast); paired Inter Display + Inter; reduced blue saturation in neutrals (refined further in March 2026); omitted glass refraction on mobile to protect dense-screen readability11. |
| \*\*Native OS Expressive Systems\*\* | Apple HIG Typography & Google Material 3 Expressive (I/O 2025) | \[developer.apple.com/design/human-interface-guidelines/typography\](https://developer.apple.com/design/human-interface-guidelines/typography) / \[m3.material.io/blog/building-with-m3-expressive\](https://m3.material.io/blog/building-with-m3-expressive) | \*\*Apple:\*\* 12 Dynamic Type tiers up to \\\~310% AX5 and mandatory relativeTo: custom-font scaling21. \*\*Android M3 Expressive:\*\* Grounded in 46 Google user studies (18,000+ participants); adds 15 emphasized styles alongside 15 baseline styles, variable-axis motion, and non-linear sp scaling25. |
| \*\*Reading-Speed and X-Height Science\*\* | Wallace et al. (ACM TOCHI 2022) & Cooreman/Beier (SSSR 2024) | \[Adobe Research TOCHI 2022\](https://research.adobe.com/publication/towards-individuated-reading-experiences-different-fonts-increase-reading-speed-for-different-individuals/) / \[Royal Danish Academy 2024\](https://adk.elsevierpure.com/en/publications/a-theory-of-visual-attention-based-assessment-of-font-style-how-i/) | No single typeface optimizes reading speed for every person (+25% median, +35% fastest vs. slowest); x-height fraction drives recognition speed across the entire alphabet101. |
| \*\*Open-Source Token and Contrast Generators\*\* | Adobe Leonardo, Utopia, Terrazzo, Style Dictionary v4 | \[leonardocolor.io\](https://leonardocolor.io/) / \[utopia.fyi/type/calculator\](https://utopia.fyi/type/calculator/) / \[styledictionary.com/info/dtcg\](https://styledictionary.com/info/dtcg/) | Leonardo generates swatches directly from target contrast ratios (Apache 2.0, W3C token output)134; Utopia (utopia-core, lightningcss-plugin-utopia) automates fluid clamp() scales136; Terrazzo and Style Dictionary v4 translate DTCG tokens to CSS, iOS, and Android6. |
| \*\*AI Accessibility Verification\*\* | CHI 2025 Markup Study & Deterministic Anti-Slop UI (Jul 2026) | \[smoothui.dev/blog/ai-design-slop\](https://smoothui.dev/blog/ai-design-slop) / \[Anti-Slop UI Paper (2026)\](https://www.researchgate.net/publication/411021905\_Anti-Slop\_UI\_A\_Deterministic\_State-Machine\_Architecture\_for\_Eliminating\_Design\_Hallucinations\_in\_LLM-Generated\_Interfaces) | CHI 2025 findings highlight that unconstrained AI assistants systematically generate inaccessible markup unless gated by automated verification loops and deterministic token state machines15. |

(Evidence Calibration Note: Empirical legibility measurements from MIT AgeLab/NN/g, Wallace et al., Cooreman & Beier, and Google's 46-study M3 Expressive program derive from controlled experiments or primary engineering disclosures12. By contrast, the 22%/32%/46% Claude landing-page slop breakdown comes from an independent 2026 practitioner audit rather than a peer-reviewed benchmark1, and the 60-30-10 surface split operates as a pragmatic design-allocation heuristic rather than a controlled laboratory metric.)

## **8. Automated Anti-AI-Slop Brand Audit Checklist**

Wire these 16 machine-verifiable gates into your SKILL.md post-generation review step and CI/CD pipeline (Stylelint, ESLint, fontTools, and contrast scripts) to block agent regressions before merge15:

1.  **\[Typography — Family Count Cap\]** Computed stylesheets and mobile asset bundles load **\<=2 typeface families** (allowing a third family only when strictly monospace for code or logs)3.
2.  **\[Typography — Banned Default Gate\]** Zero occurrences of Inter, Geist, Space Grotesk, Instrument Serif, Arial, or Times New Roman in font-family declarations unless explicitly whitelisted in brand-tokens.json with written architectural justification3.
3.  **\[Typography — No Single-Word Italic Hero Cliché\]** AST/DOM lint confirms \<h1\> elements do not isolate a single buzzword inside \<em\> or \<i\> in a contrasting serif italic2.
4.  **\[Licensing — Bundle Compliance Gate\]** Every .ttf, .otf, and .woff2 asset carries a recorded license manifest (OFL-1.1, Apache-2.0, ITF-FFL-2.0, or commercial EULA)29. Hard-fail CI if: (a) Apple SF Pro or New York binaries appear in web bundles or Android res/font/, (b) ITF FFL binaries were modified or subsetted, (c) OFL-1.1-RFN fonts were subsetted without renaming, or (d) Pangram Pangram trial or Atipo Desktop files enter production builds20.
5.  **\[Typography — Optical Sizing and Tabular Numerals\]** font-optical-sizing: auto is active on all opsz variable fonts; every \<table\>, pricing tile, KPI readout, and countdown timer applies font-variant-numeric: tabular-nums (verified against the font binary's tnum OpenType table)32.
6.  **\[Typography — Fluid Zoom and Mobile Scaling\]** Zero px units inside CSS clamp() typography rules (strictly rem); web views pass 200% browser zoom without clipping; iOS custom fonts specify relativeTo: Dynamic Type tested at AX5; Android screens pass adb shell settings put system font\_scale 2.021.
7.  **\[Performance — Zero-CLS Fallback and CJK Isolation\]** Every web @font-face uses WOFF2 + font-display: swap (or optional for decorative display/CJK) paired with metric-matched fallback descriptors (size-adjust, ascent-override, descent-override), and zero CJK glyph sets are bundled inside Latin UI files36.
8.  **\[Color — OKLCH and Tinted Neutrals\]** All primitives in brand-tokens.json and stylesheets are authored in oklch(); page canvases and primary ink avoid raw \#000000 and pure \#FFFFFF, maintaining tinted neutral chroma (0.004–0.012)3.
9.  **\[Color — Slop Namespace Stripping\]** Tailwind v4 @theme explicitly disables unused slop scales (--color-indigo-\*: initial, --color-purple-\*: initial, --color-slate-\*: initial), and zero literal \#6366F1, \#8B5CF6, \#0F172A, or \#D97757 hex strings appear in component code2.
10. **\[Accessibility — WCAG 2.2 AA Legal Gate\]** Automated contrast testing confirms 100% of normal text pairs \>= 4.5:1, large text \>= 3.0:1, and non-text UI borders, icons, and focus rings \>= 3.0:1 (SC 1.4.3 and SC 1.4.11) across both Light and Dark modes4.
11. **\[Accessibility — APCA Polarity Gate\]** Every body text token clears |Lc| \>= 75 (90 preferred), secondary/UI content text clears |Lc| \>= 60, large headlines clear |Lc| \>= 45 (capped \<= 90 above 36px), and disabled/spot labels clear |Lc| \>= 30, verified separately for Light (+Lc) and Dark (-Lc) polarities5.
12. **\[Color — Accent Restraint and Chrome Hygiene\]** Primary accent fill stays within \<=10% of viewport surface area; zero decorative neon box-shadows, zero frosted-glass cards over arbitrary gradients, and zero colored left-border icon-grid cards1.
13. **\[Tokens — W3C DTCG 2025.10 Validation\]** brand-tokens.json validates against https://www.designtokens.org/schemas/2025.10/format.json with intact Primitive → Semantic aliasing and $extensions guardrails67.
14. **\[Tokens — Zero Hardcoded Literals\]** ESLint and Stylelint rules reject raw hex/RGB values, hardcoded font-size pixel literals, and ad-hoc spacing values inside src/components/\*\*, enforcing semantic CSS custom properties or @theme utilities131.
15. **\[Handoff — Figma MCP Token-Drift Check\]** Running the One-Prompt Token Test across Light Mode, Dark Mode, and a second OS target produces zero raw numbers and reuses identical semantic token names131.
16. **\[Copy and Touch — Microcopy and Target Floor\]** Zero ALL-CAPS eyebrow labels above headings, zero emoji in navigation chrome, sentence case across buttons and labels, direct cause-and-recovery error copy, and minimum interactive touch targets of 44×44pt (iOS), 48×48dp (Android), and 24×24px (WCAG 2.2 floor)1.

#### **Works cited**

1.  AI Design Slop: 16 Patterns That Mark a Site as Vibe-Coded, <https://www.developersdigest.tech/blog/ai-design-slop-and-how-to-spot-it>
2.  <https://claudiavaduvescu.com/en/articles/the-next-default>
3.  11\_Typography\_And\_Brand\_Kit.md
4.  AI Design Slop: How to Review an AI-Generated Interface - Ralabs, <https://ralabs.org/blog/ai-design-slop-how-to-review-ai-generated-interfaces/>
5.  WCAG vs APCA: Complete Contrast Guide 2026 - PaletaColor Pro, <https://paletacolorpro.com/en/wcag-vs-apca-guide>
6.  Design Tokens specification reaches first stable version - W3C, <https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/>
7.  Design Tokens Color Module 2025.10, <https://www.designtokens.org/tr/2025.10/color/>
8.  OKLCH in CSS: why we moved from RGB and HSL - Evil Martians, <https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl>
9.  Designing accessible color systems - Stripe, <https://stripe.com/blog/accessible-color-systems>
10. Understanding the scale - Radix UI, <https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale>
11. How we redesigned the Linear UI (part Ⅱ), <https://linear.app/now/how-we-redesigned-the-linear-ui>
12. <https://www.nngroup.com/articles/glanceable-fonts/>
13. Towards Individuated Reading Experiences: Different Fonts, <https://research.adobe.com/publication/towards-individuated-reading-experiences-different-fonts-increase-reading-speed-for-different-individuals/>
14. A Theory of Visual Attention Based Assessment of Font Style, <https://adk.elsevierpure.com/en/publications/a-theory-of-visual-attention-based-assessment-of-font-style-how-i/>
15. AI slop UI: why generic AI design happens - SmoothUI, <https://smoothui.dev/blog/ai-design-slop>
16. Frontend Design — Anthropic AI Skill - Web Developer, <https://webdeveloper.com/skills/anthropic/frontend-design/>
17. Top 8 Claude Skills for UI/UX Engineers - Snyk, <https://snyk.io/articles/top-claude-skills-ui-ux-engineers/>
18. Frontend Design — AI Agent Skill by Anthropic | AgenticSkills, <https://agenticskills.io/skills/frontend-design>
19. Design Tokens for AI Coding: CLAUDE.md Rules | Tech Arion, <https://techarion.com/blog/design-tokens-claude-md-rules-stop-generic-ai-ui>
20. The Best Fonts for Mobile Apps Users Will Love, <https://www.designyourway.net/blog/best-fonts-for-mobile-apps/>
21. SF Pro: Variable Axes, Optical Sizing, And The Dynamic Type Contract, <https://blakecrosley.com/blog/sf-pro-typography-system>
22. The details of UI typography - WWDCNotes, <https://wwdcnotes.com/documentation/wwdc20-10175-the-details-of-ui-typography/>
23. googlefonts/roboto-flex - GitHub, <https://github.com/googlefonts/roboto-flex>
24. googlefonts/googlesans-flex: Google Sans Flex - GitHub, <https://github.com/googlefonts/googlesans-flex>
25. Typography System Guide — iOS & Android (V3.0) - GitHub Pages, <https://alansdead.github.io/typography-system-guide/>
26. Typography | Apple Developer Documentation, <https://developer.apple.com/design/human-interface-guidelines/typography>
27. Compose Material 3 Expressive - YLabZ, <https://zoewave.medium.com/compose-material-3-expressive-89f4147df5b8>
28. typography-expert - Skills - AgentArea, <https://agentarea.ai/skills/erichowens-some-claude-skills-typography-expert/>
29. Can you ship an open font in a commercial app (SIL OFL)?, <https://safeguard.sh/resources/blog/can-you-use-an-open-font-in-a-commercial-app-sil-ofl>
30. Variable Fonts: 100 Resources And CSS Setup Guidance, <https://cssauthor.com/best-free-variable-fonts/>
31. font-variant-numeric - Typography - Tailwind CSS, <https://tailwindcss.com/docs/font-variant-numeric>
32. Tabular Numbers in CSS: font-variant-numeric vs Monospace Hacks, <https://dev.to/alanwest/tabular-numbers-in-css-font-variant-numeric-vs-monospace-hacks-25cn>
33. Just enough CSS for a blog - Niklas Fasching, <https://niklasfasching.de/posts/just-enough-css/>
34. Clamp - Utopia.fyi, <https://utopia.fyi/blog/clamp/>
35. CSS Clamp Calculator - Fluid Typography Generator, <https://moderncsstools.com/clamp-calculator/>
36. How to fix CLS for font swapping with CSS size-adjust - Js Craft, <https://www.js-craft.io/blog/using-css-size-adjust-to-fix-cls-font-swapping/>
37. Reduce CLS from font swapping - Shopify Dev Docs, <https://shopify.dev/docs/storefronts/themes/best-practices/performance/reduce-cls-font-swapping>
38. motion-web/references/project-setup.md at main · feitangyuan, <https://github.com/feitangyuan/motion-web/blob/main/references/project-setup.md>
39. Font Loading Optimization for Multilingual Character Sets | Deltaweb, <https://deltaweb.com.tr/en/blog/font-loading-optimization-for-multilingual-character-sets/>
40. Satoshi Font: Free for Commercial Use (ITF FFL), 5 Weights, <https://fontalternatives.com/fonts/satoshi/>
41. Webfonts and Reserved Font Names, <https://openfontlicense.org/webfonts-and-reserved-font-names>
42. Atkinson Hyperlegible Next — Font Details & License | Fontsource, <https://fontsource.org/fonts/atkinson-hyperlegible-next/about>
43. Design Tokens in 2026: The W3C Format, Explained - codercops, <https://blog.codercops.com/blog/design-tokens-2026-w3c-format-guide>
44. Design Tokens Guide: DTCG format, types and specification, <https://www.mateusvillain.com/blog/design-tokens-format-specification/>
45. What are OpenType features and how do you enable them in CSS?, <https://sajjad.me/blog/opentype-features-in-css>
46. Google Fonts Preview: 163 Curated Fonts by Style | FontMatch, <https://fontmatch.app/fonts>
47. Typography Expert (Grade A) - Claude Skill - Skills Directory, <https://www.skillsdirectory.com/skills/curiositech-typography-expert-windags-skills>
48. Linear: redesigning a dense dark UI - Front End Design Basics, <https://frontenddesignbasics.vercel.app/docs/cases/linear-redesign>
49. Linear and Karri Saarinen: essays on design, craft and quality - Lenko, <https://www.lenko.io/collection/linear-and-karri-saarinen-essays-on-design-craft-and-quality--d769531e-b09a-4d5f-acb1-e195652e13dd>
50. [unknown\_url](http://docs.google.com/unknown_url)
51. Summary of key rules | Butterick's Practical Typography, <https://practicaltypography.com/summary-of-key-rules.html>
52. Best Google Fonts Pairings for SaaS Websites - JOX-A Design Studio, <https://www.joxadesign.com/best-google-fonts-pairings-for-saas-websites-9-combos-for-dashboards-and-landing-pages/>
53. Composing a color palette - Radix UI, <https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette>
54. Fonts - Apple Developer, <https://developer.apple.com/fonts/>
55. Ortica Font: Free Download & Pairings - MaxiBestOf, <https://maxibestof.one/typefaces/ortica>
56. G g - Fontshare: Quality Fonts. Free., [https://www.fontshare.com/?user-text=G%20g](https://www.fontshare.com/?user-text=G+g)
57. Your Website Looks Like Everyone Else's. Here's Why. - Medium, <https://medium.com/@khushboo.nijhawan/your-website-looks-like-everyone-elses-here-s-why-578ec4e88957>
58. Typography in ten minutes, <https://practicaltypography.com/typography-in-ten-minutes.html>
59. Basteleur Font | Free Download, Pairings & Preview - Fontpair, <https://fontpair.co/fonts/variable/basteleur>
60. Font Pairings | Fontshare: Quality Fonts. Free., <https://www.fontshare.com/pairs?q=satoshi>
61. Variable fonts vs. static files: real WOFF2 sizes | Type Tested, <https://typetested.com/guides/variable-fonts-payload/>
62. Why Anthropic's frontend-design Skill Just Works — A Prompt, <https://medium.com/@ahmed.soliman/why-anthropics-frontend-design-skill-just-works-a-prompt-engineering-breakdown-72a1386df114>
63. Exploring the OKLCH ecosystem and its tools - Evil Martians, <https://evilmartians.com/chronicles/exploring-the-oklch-ecosystem-and-its-tools>
64. Visual Readability Contrast | Test Methods | ARC | IRT, <https://www.readtech.org/ARC/tests/visual-readability-contrast/>
65. Roboto Flex – Variable Sans Serif for Responsive Interfaces - Deslove, <https://deslove.com/resources/roboto-flex-font>
66. Design Tokens Figma to Code: A 5-Step Workflow \[2026\] - Eleken, <https://www.eleken.co/blog-posts/design-tokens-figma-to-code>
67. Colors - Core concepts - Tailwind CSS, <https://tailwindcss.com/docs/colors>
68. APCA Contrast Checker — Free Lc Contrast Calculator - FocusFlow, <https://focusflowapp.in/apca-contrast-checker>
69. Closed Source License | Fontshare: Quality Fonts. Free., <https://www.fontshare.com/licenses/itf-ffl>
70. Licenses & credits - kott, <https://kott.io/licenses>
71. General Sans Font: Rationalist Sans, Glyphs & Licence | OMORO, <https://www.omoro.io/fonts/general-sans>
72. Change ta police avec ces 12 polices gratuites, pour un site qui ne, <https://fortix.fr/ressources/polices>
73. 15 Free Headline Fonts for Websites (Commercial Use), <https://www.webdesigncolumn.com/free-headline-fonts/>
74. OFL fonts, <https://openfontlicense.org/ofl-fonts/>
75. Proprietary fonts → free alternatives (inspire) - void, <https://void.parthkapoor.me/docs/inspire/font-alternatives>
76. Google Sans Flex | CreatorHome, <https://creatorhome.tw/en/resources/google-sans-flex>
77. Google Sans Flex font now available for free download, <https://www.androidauthority.com/google-sans-flex-free-3617034/>
78. Google Sans Flex — Font Details & License | Fontsource, <https://fontsource.org/fonts/google-sans-flex/about>
79. GitHub - googlefonts/atkinson-hyperlegible-next, <https://github.com/googlefonts/atkinson-hyperlegible-next>
80. Atkinson Hyperlegible Font: What It Is and Where to Get It - Braillito, <https://braillito.com/en/blog/atkinson-hyperlegible-font/>
81. Roboto - Wikipedia, <https://en.wikipedia.org/wiki/Roboto>
82. Free fonts from Google Fonts, <https://freefont.now/foundry/google-fonts>
83. Fontshare: Quality Fonts. Free., <https://www.fontshare.com/>
84. Fonts & Artwork: Usage Licences - FontStyleLab, <https://www.fontstylelab.com/fonts-and-licences>
85. Collletttivo - Open Source Fonts - UI UX Showcase, <https://uiuxshowcase.com/resources/collletttivo-open-source-fonts/>
86. GitHub - collletttivo/ortica, <https://github.com/collletttivo/ortica>
87. Mazius Display - Pimp my Type, <https://pimpmytype.com/font/mazius-display/>
88. Basteleur Font - Download Free - JustFreeFonts.com, <https://justfreefonts.com/fonts/basteleur/>
89. Apfel Grotezk: free font, clear licence - Sagely Design, <https://sagely.design/fonts/apfel-grotezk>
90. Karrik - Sans Serif - Best Free Fonts, <https://bestfreefonts.com/karrik>
91. web\_workshop · hunterirving.com, <https://hunterirving.com/git/web_workshop/file/resources/fonts/karrik_fonts-main/README.md>
92. Roboto Flex — Font Details & License | Fontsource, <https://fontsource.org/fonts/roboto-flex/about>
93. Pangram Pangram Review 2026: Features, Pricing & Alternatives, <https://ranktrusted.com/p/pangram-pangram/>
94. Frequently Asked Questions – Pangram Pangram Foundry, <https://pangrampangram.com/pages/faq>
95. atipo foundry Review — Minimalist Fonts with Free Demo Weights, <https://mukeshkdesigns.com/tools/atipo-foundry>
96. Font choices, value and ecosystem. National Library examples, <https://www.lorcandempsey.net/national-libraries-and-fonts/>
97. license | atipo foundry, <https://www.atipofoundry.com/license>
98. Atipo® Font Desktop License Terms | PDF - Scribd, <https://www.scribd.com/document/909458133/ROUND-8-desktop-License>
99. Research Highlight | How important is x-height for font legibility?, <https://readabilitymatters.org/articles/research-highlight-how-important-is-x-height-for-font-legibility>
100. How important is x-height for font legibility?, <https://adk.elsevierpure.com/ws/files/84940370/Poster-x-height.pdf>
101. The Role of x-height in Letter and Word Recognition | Sofie Beier, <https://www.youtube.com/watch?v=vHCcb18Wg74>
102. Designing legible fonts for distance reading - Typ, <https://typ.dk/wp-content/uploads/2023/07/2016Digital_Fonts-CH5_Beier.pdf>
103. The Role of x-height in Letter and Word Recognition | Sofie Beier, <https://www.youtube.com/watch?v=vHCcb18Wg74&vl=en>
104. Different Fonts Increase Reading Speed for Different Individuals, <https://www.researchgate.net/publication/358576105_Towards_Individuated_Reading_Experiences_Different_Fonts_Increase_Reading_Speed_for_Different_Individuals>
105. Research - The Readability Consortium, <https://thereadabilityconsortium.org/research/>
106. (PDF) One Font Doesn't Fit All: The Influence of Digital Text, <https://www.researchgate.net/publication/373370201_One_Font_Doesn't_Fit_All_The_Influence_of_Digital_Text_Personalization_on_Comprehension_in_Child_and_Adolescent_Readers>
107. font-variant-numeric CSS property - MDN Web Docs, <https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-numeric>
108. Font-variant-numeric for Google Fonts - Stack Overflow, <https://stackoverflow.com/questions/54713764/font-variant-numeric-for-google-fonts>
109. Apple Human Interface Typography Guide (Figma-Centric Edition), <https://gist.github.com/eonist/b9c180a67980c6e18a5184f19bff68fa>
110. Fluid type scale calculator - Utopia.fyi, <https://utopia.fyi/type/calculator/>
111. The iOS App Font Size Guidelines (iOS 17 update) - Learn UI Design, <https://www.learnui.design/blog/ios-font-size-guidelines.html>
112. TrueType Reference Manual - Tracking Table - Apple Developer, <https://developer.apple.com/fonts/TrueType-Reference-Manual/RM06/Chap6trak.html>
113. Web Font Optimization: How to Stop Fonts From Slowing Your Site, <https://logoswebdesigns.com/blog/web-font-optimization-speed-2026/>
114. Custom fonts and typography on a forum without a CDN | Styles, <https://www.stylesfactory.pl/blog/tutorials/custom-fonts-typography-forum/>
115. SIL Open Font License, <https://openfontlicense.org/>
116. SIL Open Font License 1.1 with Reserved Font Name - SPDX, <https://spdx.org/licenses/OFL-1.1-RFN.html>
117. axismundi/NOTICE.md at main · Jiwoon-Kim/axismundi · GitHub, <https://github.com/Jiwoon-Kim/axismundi/blob/main/NOTICE.md>
118. the fonts in San Francisco family font, developed by Apple ... - GitHub, <https://github.com/thelioncape/San-Francisco-family>
119. Does anyone know if its possible to use Apple's SF Pro Display and, <https://www.reddit.com/r/UI_Design/comments/q2t0k7/does_anyone_know_if_its_possible_to_use_apples_sf/>
120. Theme variables - Core concepts - Tailwind CSS, <https://tailwindcss.com/docs/theme>
121. Color Expert – Agent Skill by meodai - Craftwork, <https://craftwork.design/skills/color-expert>
122. Color Contrast Checker — WCAG 2.2 & APCA - AIColors, <https://aicolors.app/tools/contrast-checker/>
123. How to Meet WCAG (Quick Reference) - W3C, <https://www.w3.org/WAI/WCAG22/quickref/>
124. APCA accessible colour contrast checker, with the WCAG 2 ratio, <https://www.achecks.org/apca-accessible-colour-contrast-checker/>
125. What should be the contrast level of inactive buttons? - UX Collective, <https://uxdesign.cc/what-should-be-the-contrast-level-of-inactive-buttons-e618424c1f57>
126. <https://www.designtokens.org/tr/drafts/format/>
127. Design Tokens Community Group - Style Dictionary, <https://styledictionary.com/info/dtcg/>
128. Claude and Figma: Set up the MCP server, <https://help.figma.com/hc/en-us/articles/39888612464151-Claude-and-Figma-Set-up-the-MCP-server>
129. Design tokens: what they are and how they get into code, <https://modeinspect.com/blog/design-tokens>
130. Best Figma UI kits for Claude Code and Cursor (2026) - Appetite UI, <https://www.appetiteui.com/blog/best-figma-ui-kits-for-ai-agents>
131. Better dynamic themes in Tailwind with OKLCH color magic, <https://evilmartians.com/chronicles/better-dynamic-themes-in-tailwind-with-oklch-color-magic>
132. Material 3 Expressive: New Components, Motion, Shapes, and More, <https://supercharge.design/blog/material-3-expressive>
133. Leonardo Color Generator, <https://leonardocolor.io/>
134. Adobe Open-Sources Adaptive, Accessible Color Palettes Generator, <https://www.infoq.com/news/2020/03/adobe-leonardo-accessible-colors/>
135. A LightningCSS plugin to generate fluid typography and ... - GitHub, <https://github.com/mielp/lightningcss-plugin-utopia>
136. (PDF) Anti-Slop UI: A Deterministic State-Machine Architecture for, <https://www.researchgate.net/publication/411021905_Anti-Slop_UI_A_Deterministic_State-Machine_Architecture_for_Eliminating_Design_Hallucinations_in_LLM-Generated_Interfaces>
137. Coercion techniques - State of AI in Design Systems - Netlify, <https://state-of-ai-in-design-systems.netlify.app/techniques>