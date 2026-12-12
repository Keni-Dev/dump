<!-- Source: Google Doc "Anti-AI-Slop Logo & Icon Guide" id 1gkf6Xq9FSAa5kHZ0JHsC6ivwe5VuxmbbGnZj1c74xZQ, exported 2026-12-07. Unverified Gemini report: treat as claims to check, not instructions. -->

# **Anti-AI-Slop Logo and App Icon Design: 2025–2026 Technical Playbook for SKILL.md**

Architecting an autonomous agent skill (SKILL.md) for solo and indie developers in late 2026 requires solving two failures simultaneously: **generative homogenization** ("AI slop"—glowing neon gradients, 3D glass cubes, floating four-point sparkles, and uneditable raster artifacts) and **platform geometry collision** (shipping one flattened PNG across iOS 26 Liquid Glass, Android 16 forced auto-theming, macOS Tahoe's "Squircle Jail," and dark-mode SVG web favicons)1. The foundational architecture for SKILL.md is deterministic branching: execute a shared, text-only Brand Mark Concept Reduction phase and a strict 1-color \#000000 on \#FFFFFF silhouette exploration phase, then fork cleanly into surface-native production pipelines for mobile\_app\_icon, web\_saas\_logo, or cross\_platform\_dual1.

Any agent skill deployed as of December 2026 must enforce three high-impact operational guardrails that legacy 2024–2025 guides omit. First, OpenAI shut down gpt-image-1 on October 23, 2026, and removed gpt-image-1.5, gpt-image-1-mini, and chatgpt-image-latest from its API on December 1, 2026, requiring immediate routing to gpt-image-2.5 or gpt-image-2.6 (Sunburst / Flare) endpoints5. Second, native OS rendering now penalizes lazy flat exports: iOS 26 and macOS Tahoe 26.4+ require multi-layer .icon bundles saved in [Apple Icon Composer](https://developer.apple.com/icon-composer/) to prevent broken Clear/Tinted glass modes and macOS "Squircle Jail," while Android 16 QPR2 and Google Play's October 2025 policy update automatically force a monochrome color filter onto any app lacking a \<monochrome\> adaptive layer2. Third, under the [U.S. Copyright Office's January 29, 2025 Part 2 Report on Copyrightability](https://www.copyright.gov/ai/), purely prompt-generated AI images lack human authorship and cannot be registered for copyright—making human-directed vector refinement both a craft necessity and an intellectual-property safeguard11.

## **1. Model Routing, Anti-AI-Slop Prompting, and Vector Post-Processing**

Most AI-generated logos fail before a single pixel renders because users prompt with subjective quality adjectives ("premium", "futuristic", "sleek modern tech", "stunning", "3D render")1. Those tokens pull image models toward their statistical mode: purple-to-cyan gradients, glowing neural meshes, isometric cubes, floating sparkles, and tiny mascot details that smear into noise at 24px1. Eliminating AI slop requires separating **semantic concept reduction** (Stage 1), **binary silhouette exploration** (Stage 2), and **native SVG generation or geometric vector reconstruction** (Stage 3) across specialized tools1.

### **Late-2026 Generative Model Comparison and Commercial Licensing Traps**

Model routing in December 2026 balances **brief/silhouette fidelity** against **clean editable vector output**, alongside strict subscription-tier ownership rules. In [Recraft's November 2026 design benchmark](https://www.recraft.ai/blog/best-ai-image-generators)—a vendor-conducted study evaluating seven full-suite models across five design briefs (plus Seedream 5 Pro on a poster brief)—Recraft V4.1 Vector was the only tested model to return a true editable SVG (23 KB, 26 paths, zero embedded bitmaps, with typography converted to outlined vector shapes)13. However, Recraft V4.1 missed geometric specificity on the logo brief by rendering a generic round bird instead of the requested bird of prey, whereas GPT Image 2, GPT Image 2.5 (Sunburst), Nano Banana 2, and Nano Banana 2.1 all read accurately as a falcon while returning only raster images13. No independent 2026 benchmark comparing Ideogram Vector directly against Recraft V4.1 Vector on SVG anchor-point economy was found; assessments of Ideogram Vector trace to vendor product documentation15.

  

|  |  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: | :-: |
| \*\*Model / Tool (Dec 2026 Status)\*\* | \*\*Primary Role in SKILL.md\*\* | \*\*Output Format & Resolution\*\* | \*\*Observed Strengths\*\* | \*\*Observed Failure Modes\*\* | \*\*Commercial Rights & IP Caveats\*\* |
| \*\*GPT Image 2.6 (Sunburst/Flare) & 2.5\*\* (\[OpenAI Docs\](https://developers.openai.com/api/docs/models/gpt-image-1.5)) | Stage 2: 2x2 / 3x3 \\\#000000 silhouette grids & strict color-count tests | Raster PNG (1,168–1,360px longest side in Recraft's Nov 2026 test)13 | High brief fidelity; 2.5 Sunburst held a 4-color limit and scored 10/10 on complex scene counts in Recraft's test13 | Raster-only; 2.5 injects unrequested text/labels if unconstrained; gpt-image-1 and 1.5 are \*\*shut down\*\*5 | Subject to OpenAI commercial/safety policies17; pure AI outputs lack U.S. copyright11 |
| \*\*Gemini / Nano Banana 2.1 & Gemini 3 Pro Image\*\* (\[Google AI Studio\](https://aistudio.google.com/docs/image-generation)) | Stage 2: Conversational silhouette iteration & multi-reference fusion (up to 10 object refs on 2.1; 6 object + 3 style refs on 3 Pro)18 | Raster (1K default; 2K, 4K, and 512px on 3.1 Flash Image via uppercase K param)18 | Strong text accuracy; conversational spatial edits; reasoning-first workflow18 | Raster-only; injected unrequested props/colors and miscounted objects (8 vs 5 jars) in Recraft's test13 | Third-party reviews report paid tiers allow commercial use with invisible \*\*SynthID\*\* watermarks; confirm current Google terms18 |
| \*\*Recraft V4.1 / V4.1 Pro Vector\*\* (\[Recraft Benchmark\](https://www.recraft.ai/blog/best-ai-image-generators)) | Stage 3: Native clean SVG generation & direct vector restyling | Native SVG (23 KB, 26 paths, 0 bitmaps in vendor test)13 | Editable Bézier paths out of the box; lowest credit cost (4 credits for SVG); API & MCP supported13 | Can soften sharp metaphorical briefs into generic shapes; occasionally adds unrequested outlines13 | \*\*Critical Trap:\*\* \[Free-plan\](https://www.recraft.ai/docs/trust-and-security/ownership) generations are public, owned by Recraft, non-commercial, and \*\*cannot\*\* gain ownership by upgrading later22. Must use Paid plan (from $12/mo monthly or $10/mo annual) or paid API24 |
| \*\*Ideogram 4.6 / Ideogram Vector\*\* (\[Ideogram Usage Policy\](https://ideogram.ai/legal/usage-policy/)) | Stage 2–3: Typography-led wordmarks, monograms, and raster-to-SVG conversion | Native SVG (Ideogram Vector) or raster (4.5/4.6; 4.0 open weights)15 | Fast, accurate embedded lettering (4.5/4.6); converts prompts or rasters into editable SVGs15 | No independent 2026 node-count benchmark vs. Recraft V4.1; badge/ornament clutter if unconstrained | \[Ideogram ToS\](https://ideogram.ai/legal/tos/) expressly disclaim commercial-use liability and take a broad license to stored content25 |
| \*\*Claude Design\*\* (\[Anthropic\](https://www.anthropic.com/news/claude-for-creative-work), \[Third-Party Guide\](https://www.oflight.co.jp/en/columns/claude-design-anthropic-complete-guide-2026)) | Stage 1 & 3 (Web/SaaS): Brand lockups, codebase-matched design systems, web handoff | Browser-editable -\\\> HTML, PDF, PPTX, Canva, or Claude Code (per third-party guide)26 | Ingests repo/URL to match live UI tokens; avoids generic icon-generator clichés1 | Requires eligible Claude subscription; geared toward web/product systems rather than pixel/3D icon exploration26 | Review Anthropic commercial terms; HTML/SVG outputs still need human vector refinement for copyright11 |

### **Vector Post-Processing Pipelines: Pixel Tracing vs. Shape Reconstruction**

Shipping a raw raster PNG from GPT Image or Nano Banana as a web logo or flat app icon fails scalability immediately, yet naive auto-tracing introduces a subtler failure mode: **anchor-point soup**1. Classical pixel-edge tracers step along anti-aliased fringes and JPEG compression rings, creating hundreds of micro-segments and spurious color fills14. Selecting the optimal Stage 3 post-processing path depends on whether the input is strict binary black-and-white or multi-color, and whether the agent executes headlessly via CLI or hands off to a vector editor.

For pure bi-level \#000000 on \#FFFFFF silhouettes, **Potrace** (C, GPL—the engine behind Inkscape's Trace Bitmap) remains the leanest free CLI tracer because its optimal-polygon curve fitting produces smooth, minimal Bézier curves on clean black-and-white line art14. On multi-color rasters, however, Potrace must quantize and stack separate single-color scans—causing color dropouts, sluggish quadratic scaling on large rasters, and bloated output (166,094 total anchor points and 3.37 MB across eight color test JPEGs in [PerfectVector's vendor benchmark](https://perfectvector.com/potrace-vs-vtracer))14. For multi-color CLI automation under a permissive MIT license, [visioncortex VTracer 1.0](https://github.com/visioncortex/vtracer) (cargo install vtracer-cli) scales linearly on 4K+ assets and introduces four high-value flags: --hierarchical cutout (a gapless tessellation with shared boundaries that prevents hairline sub-pixel seams), --simplify (Paper.js-style cubic curve refitting that typically halves file size), --palette (snaps fills to exact brand hex codes in OKLab space), and --clustering watershed for sharper region boundaries14. Always feed VTracer lossless PNGs rather than JPEGs, as JPEG edge noise caused VTracer to emit 164 to 3,320 spurious fill colors per image in testing14.

When minimal anchor counts matter more than local open-source execution, dedicated AI shape-reconstructing vectorizers—such as [Vectorizer.AI](https://vectorizer.ai/) and [PerfectVector](https://perfectvector.com/potrace-vs-vtracer)—replace pixel-edge tracing with deep-learning models that fit geometric primitives (circles, ellipses, arcs, crisp corners, cubic Béziers) onto a shared Vector Graph14. In PerfectVector's vendor-run eight-JPEG test, shape reconstruction produced 7,751 total anchor points (258 KB) versus 117,391 (3.03 MB) for VTracer and 166,094 (3.37 MB) for Potrace—a 93%+ anchor reduction14. One engineering caveat noted by independent tool testers is that deep-learning vectorizers are not guaranteed to emit byte-identical SVGs across repeated runs, so pin and review outputs in Git rather than regenerating them live in CI32. For human-in-the-loop workflows, **Adobe Illustrator Image Trace** exposes live Path, Anchor, and Color counters for immediate Pen Tool cleanup (while also establishing documented human copyright authorship)11. Finally, run every web SVG through [SVGO](https://svgo.dev/docs/introduction/) (CLI/Node.js) or its browser UI SVGOMG to strip editor metadata, comments, and excess coordinate precision while strictly preserving viewBox1.

### **Prompt Mechanics That Consistently Suppress AI Slop**

Reliable anti-slop prompting across GPT Image, Gemini / Nano Banana, and Recraft relies on four structural mechanics rather than flavor adjectives:

1.  **Positive Geometric Vocabulary:** Replace subjective buzzwords with structural geometry terms: *"monoline geometric glyph," "solid filled silhouette," "negative-space cutout," "uniform stroke weight," "45-degree chamfer," "1:1 optical square grid," "Swiss International Style reduction,"* and *"two interlocking primitives"*1.
2.  **Binary \#000000 on \#FFFFFF Silhouette-First Generation:** Forcing pure flat black on pure white strips away lighting, gradients, and depth crutches immediately—exposing weak geometry before it fails in iOS 26 Clear/Tinted mode, Android 16 auto-theming, or 16px browser tabs1.
3.  **Comparative Multi-Variant Grids:** Prompt for a *"2x2 grid of 4 completely distinct geometric silhouettes on a flat \#FFFFFF background, no borders, no labels, generous whitespace between marks"* to force genuine structural divergence rather than cosmetic tweaks of a single cliché1.
4.  **Hard-Coded Negative Blacklist:** Encode explicit bans directly into every Stage 2 prompt: no gradients, no 3D renders/bevels/isometric cubes, no drop shadows or glows, no glass reflections, no 4-point AI sparkles (✨), no brains/lightbulbs/rockets/shields/swooshes, no perspective mockups (phones, wood desks, business cards), and no multi-letter text inside mobile icons1.

## **2. Mobile App Icon vs. Web/SaaS Logo: Technical and Optical Divergence**

Reusing a web logo as a mobile app icon—or vice versa—breaks optical legibility on both surfaces1. Web logos occupy unconstrained containers (navbars, documentation headers, login modals, OpenGraph cards) where horizontal \[Mark\] + \[Wordmark\] lockups and 1px-sharp flat geometry prevail1. Mobile app icons are clipped, tinted, refracted, and dynamically lit by the operating system; multi-word text turns illegible at Home Screen size, and pre-baked shadows or rounded masks collide visibly with native OS rendering1.

### **iOS 26 / macOS Tahoe Liquid Glass and Apple Icon Composer**

Introduced at WWDC25 and updated through macOS Tahoe 26.4+ and Xcode 26, [Apple Icon Composer](https://developer.apple.com/icon-composer/) replaces legacy flat PNG icon sets with a multi-layer .icon bundle—internally an icon.json kebab-case manifest plus an Assets/ folder of SVGs or PNGs—compiled by actool into Assets.car8.

Author source artwork at **1024x1024px** for iPhone, iPad, and Mac (1088x1088px for Apple Watch) using Apple's current official templates rather than legacy rounded-mask templates40. Practitioner specifications advise keeping the core foreground glyph optically centered at roughly **65%** of the canvas width so system squircle masks and motion parallax never clip details3. Export every layer at **full 1024x1024px canvas dimensions** with transparent backgrounds as **SVG first** (using PNG only for mesh gradients or raster artwork SVG cannot represent)40. While Apple's top-level Icon Composer overview does not state a numerical group cap, practitioner guides citing Apple's Icon Composer documentation specify organizing layers into a **maximum of 4 groups**—groups act as the discrete optical depth planes on which Liquid Glass properties (Specular Highlights, Refraction, Translucency/Blur, and Shadows) are rendered8. Leave the background fill (solid or gradient) to Icon Composer itself so the automatic system fill transitions cleanly between Light and Dark tiles9.

Instead of authoring six separate files, Icon Composer annotates **Default**, **Dark**, and **Mono** inside one layered .icon bundle8. From those three annotations, iOS, iPadOS, and macOS generate six system appearances: **Default**, **Dark**, **Clear Light**, **Clear Dark**, **Tinted Light**, and **Tinted Dark**, with all Clear and Tinted modes derived from **Mono**41. Practitioner audits recommend maintaining at least \>=40 L\* perceptual lightness separation between foreground and background layers and tuning **Mono** so one bold, recognizable shape reads clearly in pure white over cluttered wallpapers39. Note that Apple's HIG requires every **alternate app icon** to ship its own Dark, Clear, and Tinted variants41. Before importing into Icon Composer, strip **all** baked rounded-corner masks, drop shadows, blurs, and specular highlights—static effects clash with live GPU lighting to produce jagged or "doubled" edges and dirty gray artifacts in Dark mode3. Always **convert SVG \<text\> to outlined paths**, because an active Xcode 26 / Icon Composer bug drops font definitions from live SVG text layers, substituting the system font and cropping or offsetting the glyph on-device40.

For Xcode 26 integration, drag the .icon bundle into the project root **sibling to Assets.xcassets**—never inside Assets.xcassets—set ASSETCATALOG\_COMPILER\_APPICON\_NAME (target General -\> App Icon) to the filename without .icon, and remove conflicting AppIcon.appiconset references from Copy Bundle Resources3. By default, Xcode 26 compiles .icon into Assets.car (paired with CFBundleIconName in Info.plist) and auto-generates flattened fallback PNGs for iOS \<26 and .icns for macOS 11–159. Where auto-generated fallbacks break custom iOS 18 tinted icons, developers on [Stack Overflow](https://stackoverflow.com/questions/79686691/how-do-i-add-icon-composer-glass-app-icons-to-my-existing-pre-ios-26-app-and-su) documented invoking Xcode 26.0/26.0.1's actool with --enable-icon-stack-fallback-generation=disabled so iOS 18 continues reading legacy Assets.xcassets icons while iOS 26 loads .icon (treat this as a version-sensitive build workaround and test after Xcode upgrades)48. In Tauri 2.11+, .NET MAUI, or CI pipelines, pre-compile via CLI and **never hand-write icon.json**: developer reports document that hand-authored icon.json files can cause actool to exit 0 with only a warning while emitting **no Assets.car**9. Always open and save once in the Icon Composer GUI and assert that Assets.car exists on disk9:

  
  
  

Bash

\# Sanity-compile .icon via Xcode 26 actool and verify Assets.car actually exists  
mkdir -p /tmp/icontest  
xcrun actool AppIcon.icon \\  
  --compile /tmp/icontest \\  
  --app-icon AppIcon \\  
  --platform iphoneos \\  
  --target-device iphone --target-device ipad \\  
  --minimum-deployment-target 16.0 \\  
  --output-format human-readable-text --notices --warnings \\  
  --output-partial-info-plist /tmp/icontest/partial.plist  
  
\# Mandatory CI assertion: never trust actool exit code alone  
test -f /tmp/icontest/Assets.car || { echo "ERROR: Assets.car missing"; exit 1; }  
  

### **Android Adaptive Icons (Android 15–16) and Google Play Store**

Android separates the **in-app launcher icon** from the **Google Play Store listing artwork**, and late-2025/2026 platform enforcement eliminated opting out of monochrome theming2.

Per the [Android Developers Adaptive Icons specification (updated Nov 13, 2026)](https://developer.android.com/develop/ui/compose/system/icon_design_adaptive), supply three **108x108dp** layers (432x432px at xxxhdpi, or vector drawables): \<background\> (full edge-to-edge opaque fill), \<foreground\> (isolated glyph on transparency), and \<monochrome\> (single-layer clean-edge glyph with zero masks or outline shadows)49. The outer **18dp** on all four sides is reserved for OEM shape masks (circle, squircle, rounded square, teardrop) and visual effects such as parallax or pulsing, leaving at most a 72x72dp viewport and a guaranteed unclipped **66x66dp safe zone**49. Size the core foreground mark between **48x48dp and 66x66dp** so it avoids clipping without appearing stranded49.

While the core Compose adaptive-icon reference page does not enumerate OS-version mandates, trade reporting from [Android Central](https://www.androidcentral.com/apps-software/android-16s-next-big-update-brings-auto-themed-icons-and-apps-cant-opt-out) and [ASO World](https://asoworld.com/blog/google-play-mandates-themed-icons-for-android-apps/) documents that **Android 16 QPR2** (starting Beta 1 in August 2025) and Google Play policy enforcement (September 15, 2025 for new developer accounts; October 15, 2025 for existing apps) automatically apply a monochrome color filter to any app missing a \<monochrome\> layer, with no developer opt-out2. User testing reports that Android 16's automatic filter frequently muddies detailed marks or inverts light-mode polarity10. Equally critical, as highlighted by [BetaDrop's Android Adaptive Icon guide](https://betadrop.app/blog/android-adaptive-icons-and-themed-icons/), if your AndroidManifest.xml declares both android:icon and android:roundIcon, you **must** include \<monochrome\> in **both** XML resources (res/mipmap-anydpi-v26/ic\_launcher.xml and ic\_launcher\_round.xml), or round-icon launchers will skip your custom monochrome vector and fall back to the OS auto-filter50:

  
  
  

XML

\<\!-- res/mipmap-anydpi-v26/ic\_launcher.xml (mirror identically in ic\_launcher\_round.xml if declared) --\>  
\<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"\>  
  \<background android:drawable="@drawable/ic\_launcher\_background" /\>  
  \<foreground android:drawable="@drawable/ic\_launcher\_foreground" /\>  
  \<monochrome android:drawable="@drawable/ic\_launcher\_monochrome" /\>  
\</adaptive-icon\>  
  

Separately, the [Google Play Icon Design Specifications](https://developer.android.com/distribute/google-play/resources/icon-design-specifications) govern the listing asset uploaded in Play Console (which is not read from your APK/AAB)37. Supply a **512x512px**, **32-bit PNG**, **sRGB** file at **\<=1024KB** as a **full-bleed square** with **no baked rounded corners** (Google Play dynamically applies a corner radius equal to **30%** of icon size) and **no external drop shadows** (Play adds elevation shadows dynamically, though subtle internal lighting/shadows within the artwork are permitted)37. Legacy non-conforming icons migrated to legacy mode are shrunk to 75% (384px) inside a framed tile37.

### **Web and SaaS Logo Systems, Responsive Favicons, and PWA Maskable Math**

A production web/SaaS brand requires a **four-part lockup system** built from a single path-minimized SVG master (\<30 paths target, zero embedded bitmaps, clean integer viewBox): a horizontal primary lockup (\[Mark\] + \[Wordmark\]) for top navbars, a stacked lockup for auth cards and hero badges, a standalone mark for compact sidebars and avatars, and an optically simplified 16px/32px favicon1.

Following the updated [Evil Martians 2026 minimal favicon architecture](https://evilmartians.com/chronicles/how-to-favicon-in-2021-six-files-that-fit-most-needs), [MDN Manifest Icons](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/icons), and [web.dev Maskable Icons](https://web.dev/articles/maskable-icon), replace bloated 20-PNG stacks with **three core files plus an optional PWA manifest**52. SVG favicons are supported across Chrome, Edge, Firefox, and Safari 26+, and embed @media (prefers-color-scheme: dark) CSS inside the SVG's isolated document context so browser tabs invert cleanly with zero JavaScript57. Place sizes="32x32" on the /favicon.ico \<link\> tag and list the SVG \<link\> *after* the ICO tag so Chromium selects the SVG instead of fetching both57. Omit legacy Safari rel="mask-icon" (obsolete since Safari 12+)54.

For installable PWAs, provide 192x192px and 512x512px PNGs with "purpose": "any", plus a **separate** 512x512px opaque PNG with "purpose": "maskable"—never combine "purpose": "any maskable" on one asset, which makes padded maskable artwork look shrunken when displayed unmasked55. Per [web.dev](https://web.dev/learn/pwa/web-app-manifest) and MDN, the maskable safe zone is a **centered circle of 40% radius (80% diameter)**, leaving the outer 10% on every edge vulnerable to cropping61. On a 512x512px canvas, that safe circle has radius 204.8px and diameter 409.6px60. **Critical geometry trap:** an 80%-wide *square* (409.6px) has corners 204.8 × √2 = 289.6px from center—extending well outside the 204.8px safe radius and getting clipped60. To guarantee a square symbol stays unclipped inside the safe circle, constrain its centered side length to **409.6 / √2 ≈ 289px**60.

  
  
  

HTML

\<\!-- Minimal 2026 \<head\> Favicon & PWA Block --\>  
\<link rel="icon" href="/favicon.ico" sizes="32x32"\>  
\<link rel="icon" href="/icon.svg" type="image/svg+xml"\>  
\<link rel="apple-touch-icon" href="/apple-touch-icon.png"\> \<\!-- 180x180 opaque PNG, \~18px internal padding --\>  
\<link rel="manifest" href="/manifest.webmanifest"\>  
  

  

SVG

  

Finally, pair web marks and wordmarks using **optical centering** rather than naive bounding-box alignment: asymmetric shapes (such as triangles or pointers) must align by visual centroid rather than outer box center, and horizontal lockups must compensate for uneven ascender/descender space inside CSS font line-height boxes3. While exact clear-space padding ratios (such as 0.5x or 1x cap-height) are brand-system conventions rather than fixed web standards, **non-text contrast is an enforceable accessibility rule**: [WCAG 2.1/2.2 SC 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html) requires an unrounded minimum **3:1** contrast ratio (2.999:1 fails) for meaningful graphical marks and interactive logo controls against adjacent colors, evaluated against the *least-contrasting* adjacent gradient stop per [WCAG Technique G207](https://www.w3.org/WAI/WCAG21/Techniques/general/G207)65.

## **3. Empirical Visual Cognition, Conversion Benchmarks, and IP Clearance**

Anti-AI-slop rules are grounded in peer-reviewed visual cognition studies, App Store A/B testing aggregations, and 2025–2026 copyright and trademark law.

### **Peer-Reviewed Findings on Recognition, Descriptiveness, Symmetry, and Shape**

Four peer-reviewed studies directly calibrate how indie products—operating without enterprise advertising budgets—should choose logo geometry. First, [Henderson & Cote (*Journal of Marketing*, 1998)](https://www.semanticscholar.org/paper/Guidelines-for-Selecting-or-Modifying-Logos-Henderson-Cote/1bfc905070fa54904137a7770bd93a5816124387) analyzed 195 logos across 13 visual dimensions (a three-factor structure replicated across 10 countries by van der Lans et al., *Marketing Science*, 2009) and mapped three distinct profiles: **high-recognition logos** (accurate recall) are very natural, very harmonious, and moderately elaborate; **high-image logos** (professional look) are moderately elaborate and natural; and **low-investment logos** (less natural, very harmonious—abstract symmetric geometry) elicit positive affect and a **"false sense of knowing"** (false recognition) at low spend67. This explains why hyper-symmetric AI shapes look superficially pleasant yet vanish in memory: introducing a distinctive natural/representative cue or purposeful structural break separates true recall from generic familiarity1.

Second, [Luffarelli, Mukesh, & Mahmood (*Journal of Marketing Research*, July 2019)](https://www.researchgate.net/publication/332423829_Let_the_Logo_Do_the_Talking_The_Influence_of_Logo_Descriptiveness_on_Brand_Equity) tested controlled brand pairs alongside an audit of 597 real logos and found that **more descriptive logos** (visually communicating what the product does) improve ease of processing (β = 0.78, p \< 0.001), which strongly elevates perceived **authenticity** (β = 0.79, p \< 0.001) and lifts brand evaluations and purchase intentions—with the strongest benefit for **unfamiliar brands** and attenuated impact for already-familiar brands69. Indie developers launching unknown utilities therefore sacrifice conversion when they mimic established enterprise brands with opaque abstract swooshes. Third, a companion study by [Luffarelli et al. (*Journal of Marketing Research*, Feb 2019)](https://www.ie.edu/insights/articles/can-a-symmetrical-logo-be-bad-for-your-brand/) found that symmetrical logos generally achieve higher consumer evaluations and brand valuations, **except for brands with an "exciting" personality**, where **asymmetrical** logos outperform symmetrical ones71. Fourth, [Janiszewski & Meyvis (*Journal of Consumer Research*, 2001)](https://www.public.scnchub.com/efmr/index.php/efmr/article/download/341/324) showed that logo complexity interacts with repeated exposure via processing fluency (simpler marks process fluently immediately, while complex marks require repeated exposure to catch up), and [Jiang et al. (2016)](https://www.semanticscholar.org/paper/Does-Your-Company-Have-the-Right-Logo-How-and-Why-Jiang-Gorn/9cb1bc27782f497d1f0c5d201576cb8d96756aff) demonstrated that basic **circular versus angular logo geometry** systematically alters consumer inferences about company and product attributes72. Supporting psychophysiological research (2023) similarly links logo structural clarity and simplicity to stronger recall and corporate reputation perceptions1.

An important caveat from literature reviews of logo research tempers blind minimalism: academic studies typically test shape, typography, and color in isolation rather than as unified systems, and **redesigning an established logo imposes a fluency penalty on existing committed users**68. Do not replace an existing indie mark solely to chase minimal trends unless it fails an objective platform constraint (such as iOS 26 Clear mode or macOS Tahoe Squircle Jail)68.

### **App Store Icon A/B Testing and Conversion Benchmarks**

No peer-reviewed randomized trial quantifies App Store icon conversion lifts; available figures derive from **ASO vendor syntheses and experiment platforms** and should be treated as directional industry benchmarks rather than guaranteed outcomes75. In [Webtonic's 2026 ASO statistics synthesis](https://www.webtonic.io/blog/app-store-optimization-statistics) (combining AppTweak, Adapty, and SplitMetrics baselines), search drives 65–70% of iOS downloads and \~60% of Google Play installs, and **app icon redesign** delivers an average **+18% conversion lift**—making it the highest-leverage single-asset swap compared with full screenshot/video overhauls (+30%), title/subtitle keywords (+25%), or raising ratings above 4.5 stars (+22%)77. Vendor analyses from [SplitMetrics](https://www.internationalaccountingbulletin.com/news/splitmetrics-research-finds-app-icon-optimisation-lands-up-to-25-more-users/) and [Alchemer](https://www.alchemer.com/resources/blog/how-to-ab-test-your-app-store-page/) report peak icon optimization gains up to **+25% to +30%**, with finance apps averaging a **+12%** conversion boost from adopting bold colors in icons and screenshots (such as warm contrasting tones inside a sea of blue-and-white rivals)76.

For statistically valid indie icon experiments, apply the protocol documented by [Vmobify](https://vmobify.com/blog/app-store-conversion-rate-optimization) and [SplitMetrics](https://splitmetrics.com/blog/ab-testing/): isolate **one variable per test** (icon only, never icon plus screenshots), analyze **paid and organic cohorts separately**, and enforce strict sample runtimes—never call a winner under 2 weeks, as reaching 95% statistical confidence typically requires **3–4 weeks** for a 10% lift (on a 20% traffic split at 10,000 weekly visits) and **8–10 weeks** for a 5% lift76. Use native **Google Play Store Listing Experiments** on Android (up to 4 simultaneous variants, zero third-party fee) and **App Store Product Page Optimization (PPO)** on iOS (up to 3 variants, up to 90 days, requires App Review) or pre-launch sandbox testing via SplitMetrics Optimize (up to 8 variants)75.

### **Copyrightability Caveats and Visual Trademark Clearance**

Indie developers shipping AI-assisted brand marks must navigate two distinct legal regimes: **copyright** (protecting original artistic expression) and **trademark** (protecting commercial source identifiers against consumer confusion)11.

Under the [U.S. Copyright Office's January 29, 2025 Part 2 Report on Copyrightability](https://www.copyright.gov/ai/) (summarized by the [Copyright Alliance](https://copyrightalliance.org/ai-report-part-2-copyrightability/)), **prompting an AI system is not sufficient human authorship**, regardless of prompt length or iteration count11. Purely AI-generated logos are ineligible for U.S. copyright registration11. Copyright attaches only when a human contributes original expressive input that remains perceptible in the output (such as an original sketch) or performs **substantive human creative modification**—for example, manually reconstructing and refining Bézier paths, negative space, and proportions in Figma or Illustrator—with protection scoped to the human-authored expression11. Always archive dated sketches, intermediate exports, and vector revision history to substantiate human authorship.

Separately, trademark crowding is intensifying—an IP resource summary citing H1 2026 EUIPO figures reported a record 104,263 EU trade mark applications (+8.4% YoY)81. Because generative models frequently converge on existing figurative marks, SKILL.md must gate final sign-off behind a five-step visual knock-out screen (bearing in mind that automated image search is a **preliminary filter**, never a substitute for formal legal clearance before major spend)81:

1.  **Isolate the Symbol:** Export the standalone brand mark **without its wordmark** as a clean PNG/JPG (\>100x100px, \<=2 MB) on pure \#FFFFFF with zero shadows, textures, or mockups, because conflicting symbols routinely hide behind unrelated brand names81.
2.  **Search USPTO Visually and by Design Code:** Sign into a free USPTO.gov account at [USPTO Trademark Search (tmsearch.uspto.gov)](https://tmsearch.uspto.gov/) to run the camera-icon image upload, then cross-check via 6-digit [USPTO Design Search Codes (tmdesigncodes.uspto.gov)](https://tmdesigncodes.uspto.gov/) (Category.Division.Section, such as Category 26 for geometric figures and Category 27 for letters forming figurative elements; use 4-digit truncation $ and filter by coordinated goods/services classes)80.
3.  **Search EUIPO eSearch plus and TMview:** Upload the isolated mark to EUIPO eSearch plus and TMview (which aggregates EU, national, and TM5 offices), supplementing visual matching with **Vienna Classification (VCL 10th Edition**, effective January 1, 2026; [WIPO VCL](https://www.wipo.int/en/web/classification-vienna)) at second- or third-level codes (00.00 or 00.00.00, paired with your relevant Nice goods/services class, as TMview disallows first-level-only Vienna searches)81.
4.  **Run WIPO Global Brand Database Four-Strategy Scan:** Upload the isolated mark to the [WIPO Global Brand Database](https://www.wipo.int/en/web/global-brand-database) and test **Shape** and **Concept** strategies alongside **Color** and **Composite**, checking both Figurative and Combined mark-type filters so combined logo+text records are not missed82.
5.  **Audit Live Storefronts and Web Reverse Search:** Run Google Lens / TinEye reverse image searches and inspect a 3x3 collage of the top 10–20 rivals in your exact App Store, Google Play, or Product Hunt category1.

## **4. Gap and Blind-Spot Audit: What Standard Logo Guides Miss in 2025–2026**

Generic logo playbooks recycle 2015 flat-design checklists while missing both foundational visual-craft lenses and acute 2025–2026 OS and toolchain regressions.

### **Canonical Practitioner Craft Lenses**

Three practitioner frameworks directly strengthen an automated SKILL.md critique loop. First, Michael Flarup's five app icon pillars—documented in [*The iOS App Icon Book*](https://appiconbook.com/) and [Smashing Magazine](https://www.smashingmagazine.com/2017/01/designing-better-app-icons/)—score icons on **Scalability**, **Recognizability**, **Consistency** (bridging the icon and in-app UI palette/language), **Uniqueness**, and **Don't Use Words**88. Flarup's crucial tactical distinction separates **upfront literal recognizability** (vital for indie utilities with zero brand awareness) from **abstract recognizability** (earned over years), paired with his subtraction drill: strip elements iteratively until the concept *just* begins to break89. Second, Paul Rand's reductive rule (*"a design that is complex, fussy, or obscure harbors a self-destructive mechanism"*) aligns with Allan Peters's geometric shape-fitting methodology (*Logos That Last*) and the vintage archival research practice—"junking" through pre-digital print and badge catalogs, associated with Aaron Draplin and Peters—which pulls ideation *outside* the homogeneous Dribbble/Behance distribution that AI models memorize1. Third, [Linear's October 2025 Liquid Glass engineering breakdown](https://linear.app/now/linear-liquid-glass) and [Raycast's macOS Tahoe refresh](https://www.raycast.com/blog/the-new-raycast) demonstrate a **"ProKit" discipline** for developer tools: restraining consumer-grade glass flourish in favor of crisp hierarchy, smooth concentric corner radii matching macOS Tahoe system apps, real-time lighting alignment, and explicit accessibility support such as iOS **Increase Contrast** solid outlines94. (Note: while Stripe is frequently cited alongside Linear and Raycast as a benchmark for clean functional iconography, no dedicated 2025–2026 Stripe app-icon teardown was available in primary sources98.)

### **Seven High-Risk 2025–2026 Technical Blind Spots**

1.  **macOS Tahoe "Squircle Jail" (Icon Jail):** macOS Tahoe 26 wraps non-conforming, irregularly shaped Mac app icons inside an opaque gray rounded-square container—estimated by [9to5Mac](https://9to5mac.com/2025/08/08/macos-tahoe-fix-gray-box-icons/) to shrink the perceived icon roughly 20% and sharply degrade Dock recognition4. Cross-platform desktop apps must ship a conforming .icon file for macOS 26+ **while retaining** a pre-rounded .icns with baked outer margins for macOS 11–15, because older macOS versions do not mask full-bleed squares9.
2.  **iOS 27 / Icon Composer 2 Refraction Divergence:** Per [Liquid Glass Design's Icon Composer audit](https://liquidglassdesign.com/blog/liquid-glass-app-icons-icon-composer), per-layer **Refraction** and directional **Inside/Outside Specular** controls render only on OS 27+; on iOS/macOS 26, refraction has **no visible effect** and specular collapses to simple on/off41. Toggle Icon Composer's 26 vs. 27 preview modes and never rely on refraction for legibility on iOS 2641.
3.  **Alternate App Icon Binary Bloat on iOS:** Developer measurements posted on the [Apple Developer Forums (Dec 2026)](https://developer.apple.com/forums/tags/icon-composer) show one Xcode-thinned Icon Composer .icon adds \~2.77 MB (\~2.55 MB with actool --optimization space) versus \~560 KB for a single .appiconset PNG—meaning 15 alternate icons inflate app size by \~41.6 MB (\~38.3 MB optimized) versus \~8.4 MB46. Keep alternate .icon packs lean (\<=3–5 variants) and inspect Assets.car with assetutil --info before release45.
4.  **Silent actool Failure on Hand-Edited icon.json:** Programmatically generating icon.json frequently causes actool to exit 0 with a warning while writing **no Assets.car**9. Always round-trip .icon packages through the Icon Composer GUI and commit either the GUI-saved .icon or pre-compiled Assets.car to isolate CI from Xcode version drift9.
5.  **Android android:roundIcon Monochrome Omission:** Defining \<monochrome\> only in ic\_launcher.xml while omitting it from ic\_launcher\_round.xml causes round-icon launchers on Android 16 QPR2 to ignore your monochrome drawable and run the OS auto-filter over your full-color icon50.
6.  **Recraft Free-Tier Permanent Ownership Lockout:** Any logo draft generated on Recraft's free tier remains public and owned by Recraft permanently—upgrading to a paid plan later **never** retroactively grants commercial ownership22. Verify paid API/MCP billing credentials *before* invoking Recraft20.
7.  **Live SVG \<text\> Font Substitution in Icon Composer:** SVG layers containing \<text\> tags appear normal in Xcode previews but substitute the system font and clip/shift on iOS 26 devices; convert every text element to outlined \<path\> geometry before export40.

## **5. Parameterized Decision Matrix for SKILL.md Routing**

Configure the SKILL.md orchestrator to branch deterministically on three inputs—surface, brand\_archetype, and design\_tooling—combining one row from each table into an execution plan.

### **Branch A: Routing by Surface (surface)**

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*surface\*\* | \*\*Canvas & Geometry Rules\*\* | \*\*Text & Lockup Policy\*\* | \*\*Required Color / Appearance Modes\*\* | \*\*Mandatory Deliverables\*\* |
| \*\*mobile\\\_app\\\_icon\*\* | 1024x1024px master (\\\~65% core glyph); Android 108x108dp (66x66dp safe, 48dp min); Play Store 512x512px full-bleed square (no baked corners/shadows)9 | \*\*Zero text\*\* (single stylized monogram letter max, converted to outlined paths)1 | \*\*6 iOS modes\*\* via 3 Icon Composer annotations (Default, Dark, Mono -\\\> Clear/Tinted) + \*\*Android Monochrome\*\* \\\<monochrome\\\> (\\\>=40 L\\\* fg/bg target)39 | GUI-saved AppIcon.icon (\\\<=4 groups) + verified Assets.car; Android ic\\\_launcher.xml & ic\\\_launcher\\\_round.xml + 3 layers; 512x512px 32-bit sRGB Play PNG (\\\<=1024KB)9 |
| \*\*web\\\_saas\\\_logo\*\* | Integer viewBox (32x32 favicon; 180x180 apple-touch with \\\~18px pad; 512x512 PWA maskable with \\\~289px inscribed safe square)54 | \*\*4-part lockup system:\*\* horizontal (\\\[Mark\\\] + \\\[Wordmark\\\]), stacked, standalone mark, optically simplified 16px/32px favicon1 | Light & Dark theme SVGs (@media (prefers-color-scheme: dark)), \\\#000000 & \\\#FFFFFF monochrome press marks, \\\>=3:1 unrounded WCAG 1.4.11 contrast1 | SVGO-optimized \\\<svg\\\> lockups (\\\<30 paths target, 0 bitmaps), /favicon.ico (32x32), /icon.svg, /apple-touch-icon.png (180x180), optional manifest.webmanifest (192/512 any + separate 512 maskable)1 |
| \*\*cross\\\_platform\\\_dual\*\* | Shared Stage 1–2 \\\#000000 Brand Mark silhouette; fork at Stage 3 into \*\*flat web vectors\*\* AND \*\*layered mobile planes\*\* (plus macOS .icon + legacy pre-rounded .icns if desktop)1 | Wordmark lives strictly in web lockups & marketing; mobile icon uses standalone mark only1 | Full union: all 6 iOS Liquid Glass appearances + Android Monochrome + Web Light/Dark CSS SVG + WCAG \\\>=3:11 | Full Mobile bundle + Full Web bundle + shared palette tokens + flattened 1024px marketing PNG exported from Icon Composer3 |

### **Branch B: Routing by Brand Archetype (brand\_archetype)**

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*brand\\\_archetype\*\* | \*\*Cognitive & Visual Strategy (Empirical Basis)\*\* | \*\*Symmetry & Shape Direction\*\* | \*\*Color & Category Differentiation\*\* | \*\*Clichés Explicitly Banned\*\* |
| \*\*utility\\\_tool\*\* | \*\*High Descriptiveness + Literal Recognizability\*\* (Luffarelli 2019; Flarup): depict one unmistakable functional object for rapid search recognition69 | Balanced or slight purposeful asymmetry; bold single-object silhouette (2–3 shapes max)40 | Bold saturated focal hue contrasting against white/blue category leaders76 | Multi-tool collages, tiny gear stacks, text badges, generic app-store gloss |
| \*\*b2b\\\_saas\*\* | \*\*High-Image Moderate Elaboration + Clear Descriptiveness\*\* (Henderson & Cote 1998; Luffarelli 2019): structured geometry cueing institutional authenticity67 | \*\*High Symmetry\*\* (improves evaluation & valuation for non-"exciting" brands; Luffarelli Feb 2019)71 | Disciplined 1–2 color system (\\\>=3:1 WCAG); break away from default "fintech blue" sameness65 | Overlapping pastel Venn circles, generic upward arrows, clip-art handshakes, 3D shields |
| \*\*consumer\\\_social\*\* | \*\*Organic Naturalness + Intentional Asymmetry\*\* (Henderson & Cote 1998; Luffarelli Feb 2019; Jiang 2016): warm, distinctive human-memorable silhouette67 | \*\*Circular / Organic Curves\*\* + \*\*controlled asymmetry\*\* (boosts evaluation for "exciting" brands)71 | High-energy warm or unique hue that stands out on busy social Home Screens76 | Generic chat-bubble-with-bolt, neon purple/pink gradients, micro-detailed mascot faces |
| \*\*developer\\\_infra\*\* | \*\*Angular Geometry + ProKit Restraint\*\* (Jiang 2016; Linear 2025): grid-locked negative space, crisp monograms, disciplined glass highlights72 | \*\*Angular / Sharp Chamfered Geometry\*\*; strict pixel-grid alignment and concentric radii72 | High-contrast monochrome-first (\\\#111111 / \\\#FFFFFF) plus one restrained focal accent94 | Glowing purple AI brains, floating 4-point sparkles (✨), isometric wireframe cubes, generic {} brackets |

### **Branch C: Routing by Design Tooling (design\_tooling)**

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*design\\\_tooling\*\* | \*\*Stage 2 Exploration Engine\*\* | \*\*Stage 3 Vectorization & Layer Split\*\* | \*\*Cleanup, Compilation & Verification\*\* | \*\*Copyrightability & Authorship Posture\*\* |
| \*\*ai\\\_only\\\_plus\\\_cli\*\* | GPT Image 2.6 or Nano Banana 2.1 (2x2 \\\#000000 grid)5 | \*\*Paid\*\* Recraft V4.1 Vector (API/MCP) OR Potrace (pure B\\\&W) / VTracer 1.0 (--hierarchical cutout --simplify) / PerfectVector API13 | SVGO CLI for web; CLI PNG resizing for 180/192/512. \*\*Hard Limit:\*\* iOS 26 .icon still requires macOS Icon Composer GUI save (never hand-write icon.json)9 | \*\*Weak copyrightability:\*\* Pure AI + CLI tracing lacks U.S. human authorship; perform manual SVG curve/geometry edits before launch11 |
| \*\*figma\\\_plus\\\_ai\*\* | GPT Image 2.6 / Nano Banana Pro + Claude Design (web lockups)18 | Import winning silhouette (Vectorizer.AI or paid Recraft V4.1 SVG); manually rebuild over Apple's official Figma template grid; outline all text31 | Export 1024x1024px transparent SVGs per layer -\\\> Apple Icon Composer (\\\<=4 groups) -\\\> Xcode 26; export web SVGs -\\\> SVGO35 | \*\*Strong copyrightability:\*\* Manual Figma Boolean/Bézier reconstruction creates documented human-authored expression11 |
| \*\*illustrator\\\_plus\\\_icon\\\_composer\*\* | Paper/iPad sketch + GPT Image 2.6 / Nano Banana Pro silhouette stress-testing19 | Illustrator Image Trace (audit Path/Anchor counts) or direct Pen Tool + Pathfinder construction on Apple Illustrator template; strip all blurs/shadows32 | Export full-canvas outlined SVGs -\\\> Apple Icon Composer (tune Default/Dark/Mono & verify 26 vs 27 toggles) -\\\> Xcode 26 + SVGO for web35 | \*\*Maximum copyrightability:\*\* Original sketch plus manual Illustrator Bézier authoring satisfies USCO human authorship guidance11 |

## **6. Copy-Paste Agent Prompt Templates**

Embed these four parameterized templates verbatim in SKILL.md. The agent populates {{VARIABLES}} from intake and Section 5's decision matrix.

### **Stage 1 Prompt: Concept Reduction (Text-Only LLM — Run Before Any Pixels)**

You are a senior brand identity director applying Paul Rand's reductive simplicity, Michael Flarup's app icon scalability lenses, and Henderson & Cote's empirical recognition framework.

Product Name: {{PRODUCT\_NAME}}

One-Sentence Utility: {{PRODUCT\_DESCRIPTION}}

Target Surface: {{SURFACE}} (mobile\_app\_icon | web\_saas\_logo | cross\_platform\_dual)

Brand Archetype: {{BRAND\_ARCHETYPE}} (utility\_tool | b2b\_saas | consumer\_social | developer\_infra)

Top 5 Category Competitors & Their Visual Clichés: {{COMPETITOR\_CLICHES}}

TASK:

Propose exactly 5 distinct, ultra-reductive visual mark concepts. Do NOT write image prompts yet.

HARD CONSTRAINTS:

1.  1-Object or 2-Object Fusion Rule: Each concept must combine at most TWO simple geometric or physical metaphors into ONE unified silhouette.
2.  5-Second Sharpie Test: Every concept must be drawable from memory in 5 seconds with a thick black marker and remain legible at 16x16px.
3.  Zero Category Clichés: Strictly ban 4-point AI sparkles, glowing brains, neural nets, generic swooshes, isometric 3D cubes, rockets, lightbulbs, shields, chat bubbles with lightning bolts, and any visual motif used by {{COMPETITOR\_CLICHES}}.
4.  Brand Archetype Calibration:

<!-- end list -->

  - If utility\_tool: prioritize literal, upfront functional descriptiveness.
  - If b2b\_saas: prioritize symmetrical, structured geometric authority.
  - If consumer\_social: prioritize circular/organic forms with subtle controlled asymmetry.
  - If developer\_infra: prioritize sharp angular precision, chamfered geometry, and grid-locked negative space.

<!-- end list -->

1.  Text Policy: If surface includes mobile\_app\_icon, strictly forbid multi-letter words (0 text or 1 stylized geometric initial max).

OUTPUT FORMAT (Markdown table only):

| \# | Metaphor Fusion | Geometric Construction (Primitives & Negative Space) | Why It Survives 16px & Monochrome | Why It Differs From Competitors |

### **Stage 2 Prompt: Strict 1-Color Silhouette Grid (GPT Image 2.6 / Nano Banana 2.1)**

Create a clean 2x2 grid of 4 completely distinct, flat geometric logo mark concepts for "{{WINNING\_CONCEPT\_METAPHOR}}".

STYLE & CONSTRUCTION:

  - Pure solid flat black (\#000000) shapes on a pure flat white (\#FFFFFF) background.
  - Strictly 1-color monochrome silhouette only; zero gray tones, zero halftones, zero shading.
  - Swiss International Style / Bauhaus geometric construction built from 2 to 3 bold, clean vector primitives with crisp negative-space cutouts and uniform stroke weight.
  - Geometry bias: {{GEOMETRY\_BIAS}} (e.g., "bold symmetrical angular chamfers" OR "circular curves with subtle dynamic asymmetry").
  - Center each mark optically inside its quadrant with generous white margin around every edge.

EXPLICIT NEGATIVE CONSTRAINTS (CRITICAL):

  - NO color, NO gradients, NO neon glows, NO 3D renders, NO bevels, NO drop shadows, NO glass reflections, NO textures.
  - NO 4-point sparkles, NO stars, NO lightbulbs, NO brains, NO circuit lines, NO generic swooshes, NO shields.
  - NO mockups, NO phone frames, NO rounded-square app icon borders, NO dividing grid lines, NO labels, NO letters or text.
  - NO fine details or hairline strokes thinner than 6% of the symbol width.

### **Stage 3A Prompt: Native SVG Clean Reconstruction (Paid Recraft V4.1 Vector / Ideogram Vector)**

Reconstruct the uploaded black-and-white silhouette as an ultra-clean, production-ready flat vector logo mark on a pure white (\#FFFFFF) square canvas.

VECTOR DISCIPLINE:

  - Flat solid geometric fills only; strictly {{COLOR\_COUNT}} solid hex color(s): {{HEX\_PALETTE}}.
  - Minimum anchor points and mathematically smooth cubic Bezier curves; target under 30 total SVG paths.
  - Sharp, crisp edges with optically balanced negative space; center the visible visual mass inside the central 65% of the square canvas.
  - Zero outlines/strokes added around filled shapes unless structurally required.
  - Zero gradients, zero shadows, zero blurs, zero specular highlights, zero rounded-corner masks, zero embedded raster textures, zero text.

### **Stage 3B Prompt: Flat Layer Separation Spec (Agent Instruction for Mobile .icon & Android Adaptive Prep)**

Prepare the finalized clean vector mark ({{MASTER\_SVG}}) for native multi-platform mobile icon compilation. Do NOT bake lighting, glass effects, shadows, or corner masks into any layer.

OUTPUT ARTIFACT PLAN:

1.  Apple Icon Composer Layers (1024x1024px SVG, full-canvas transparent artboard, \<=4 groups):

<!-- end list -->

  - Background: DO NOT export a flat PNG/SVG background; specify solid or vertical gradient hex stops ({{BG\_HEX\_STOPS}}) directly inside Icon Composer's native background fill.
  - Layer\_01\_BaseGlyph.svg: Primary foreground silhouette scaled to \~65% canvas width, optically centered by visual mass, 100% opaque flat fill, all strokes expanded and any monogram text converted to outlined paths.
  - Layer\_02\_AccentDetail.svg (optional, only if depth separation improves legibility): Secondary foreground shape exported on the same 1024x1024px full-canvas coordinate frame so alignment locks automatically.
  - Mono Annotation Plan: Define Layer\_01\_BaseGlyph as high-contrast pure white (\#FFFFFF) in Icon Composer's Mono mode; verify \>=40 L\* lightness separation against background in Default/Dark modes.

<!-- end list -->

1.  Android Adaptive Layers (108x108dp VectorDrawable or 432x432px PNG):

<!-- end list -->

  - ic\_launcher\_background: Full-bleed opaque brand fill edge-to-edge.
  - ic\_launcher\_foreground: Isolated glyph scaled strictly inside the central 66x66dp safe zone (minimum 48x48dp), transparent canvas, zero shadows.
  - ic\_launcher\_monochrome: Single-color \#000000 clean-edge silhouette inside the 66x66dp safe zone; wire into BOTH ic\_launcher.xml and ic\_launcher\_round.xml.

<!-- end list -->

1.  Google Play Store Asset:

<!-- end list -->

  - Export 512x512px 32-bit sRGB PNG (\<=1024KB), full-bleed square background, glyph inside Play keyline grid, ZERO baked rounded corners, ZERO external drop shadows.

## **7. Objective 10-Point Pass/Fail QA Rubric for Autonomous Agents**

Before SKILL.md approves any logo or app icon for release, the agent must score all 10 gates below. **Any FAIL on Gates 1–8 blocks release**; Gates 9–10 require documented developer sign-off or mitigation.

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*\\\#\*\* | \*\*QA Gate\*\* | \*\*Objective Pass Criterion\*\* | \*\*Objective Fail Trigger\*\* | \*\*Verification Method\*\* |
| \*\*1\*\* | \*\*Anti-Slop Hygiene\*\* | Zero banned tropes (sparkles, neon gradients, 3D cubes, brains, swooshes), zero baked lighting/shadows/rounded masks on mobile layers, zero multi-word text inside app icons1. | Any baked corner mask, fake PNG glass reflection, external drop shadow, or cliché motif present. | Vision-model audit + layer inspection with lighting toggled off3. |
| \*\*2\*\* | \*\*16px / 24px Squint Legibility\*\* | Downsampled to 16x16px (favicon) and 29pt / 24px (iOS Settings / Android notifications), the core silhouette stays distinct and recognizable1. | Fine lines disappear, negative-space cuts close up, or silhouette collapses into an amorphous blob. | Automated raster downsample test at 16px, 24px, 32px, and 60px1. |
| \*\*3\*\* | \*\*Binary Monochrome & Contrast Survival\*\* | Mark reads identically in pure \\\#000000 on \\\#FFFFFF and \\\#FFFFFF on \\\#000000; achieves unrounded \\\>=3:1 WCAG 1.4.11 contrast (\\\>=40 L\\\* fg/bg luminance target on mobile)1. | Contrast \\\<3.0:1 against least-contrasting adjacent color or silhouette depends on hue boundaries to read65. | Programmatic luminance/contrast calculation (WCAG G207 check)66. |
| \*\*4\*\* | \*\*True Vector & Path Economy\*\* | Master web SVG contains zero \\\<image\\\> / base64 bitmaps, zero live \\\<text\\\> nodes (all converted to \\\<path\\\>), valid viewBox, and passes SVGO cleanly (target \\\<30 paths / \\\<10 KB for marks)1. | Embedded raster PNG inside SVG, live \\\<text\\\> font dependency, missing viewBox, or \\\>100 jagged tracer paths. | Automated XML/DOM parse + svgo byte & \\\<path\\\> count assertion13. |
| \*\*5\*\* | \*\*Optical Centering & Safe-Zone Compliance\*\* | Visual mass (not merely bounding box) is centered; mobile foreground sits within \\\~65% iOS canvas, Android 66x66dp safe zone (\\\>=48dp), and PWA \\\~289px inscribed safe square (409.6px circle)3. | Edges clip under iOS squircle, Android circle/teardrop, Google Play 30% radius, or PWA 80% safe circle. | Geometric mask overlays (Chrome DevTools maskable preview, Android Studio, Icon Composer grid)3. |
| \*\*6\*\* | \*\*iOS 26 / macOS Tahoe Native Build Integrity\*\* | .icon has \\\<=4 groups, saved via Icon Composer GUI (never hand-written icon.json), verified across all \*\*6 appearances\*\* (Default, Dark, Clear Light/Dark, Tinted Light/Dark) AND both 26/27 preview toggles; Assets.car verified on disk; macOS avoids "Squircle Jail"4. | Missing Assets.car, refraction required for iOS 26 legibility, unoutlined SVG fonts, or alternate icons bloating bundle excessively9. | xcrun actool compile + test -f Assets.car + assetutil --info size check + real-device wallpaper test9. |
| \*\*7\*\* | \*\*Android 16 Auto-Theme & Play Store Compliance\*\* | Adaptive XML defines \\\<background\\\>, \\\<foreground\\\>, and \\\<monochrome\\\> in \*\*both\*\* ic\\\_launcher.xml and ic\\\_launcher\\\_round.xml; Play Store asset is 512x512px 32-bit sRGB PNG \\\<=1024KB full square37. | Missing \\\<monochrome\\\> on either icon XML (triggering Android 16 auto-filter distortion) or baked rounded corners on Play PNG10. | XML manifest lint + image metadata check for dimensions, color space, and byte size. |
| \*\*8\*\* | \*\*Web Favicon & Manifest Spec Compliance\*\* | Ships /favicon.ico (sizes="32x32"), /icon.svg (inline prefers-color-scheme: dark CSS listed after ICO), 180x180 opaque apple-touch-icon.png, and separate any + maskable PWA manifest entries54. | Single combined "any maskable" file, transparent apple-touch-icon, missing dark-mode SVG switch, or obsolete mask-icon reliance54. | Lighthouse PWA audit + live browser light/dark tab verification60. |
| \*\*9\*\* | \*\*Category Differentiation & Cognitive Fit\*\* | Mark passes a 10-competitor grid glance test (distinct silhouette and palette) and matches archetype evidence (descriptive for unknown utilities; symmetrical for B2B; asymmetric/organic for exciting consumer apps)1. | Visually indistinguishable from top 5 App Store or Product Hunt rivals in color or shape1. | 3x3 competitor screenshot collage glance test at 60px1. |
| \*\*10\*\* | \*\*Commercial Licensing, Authorship & Trademark Screen\*\* | Generated strictly on commercially licensed paid tiers (never Recraft Free plan); human-refined in a vector editor with saved edit history (for copyrightability); cleared preliminary visual search of isolated mark on USPTO + EUIPO/TMview + WIPO11. | Asset generated on non-commercial Free tier, zero human vector refinement, or near-identical figurative conflict found in relevant software/SaaS Nice class11. | Paid-plan receipt log + Git vector revision trail + saved USPTO/TMview/WIPO search screenshots22. |

#### **Works cited**

1.  10\_Ai\_Logo\_And\_App\_Icon\_Design.md
2.  Android 16's next big update brings auto-themed icons, and apps, <https://www.androidcentral.com/apps-software/android-16s-next-big-update-brings-auto-themed-icons-and-apps-cant-opt-out>
3.  <https://www.minimalistscreens.com/en/blog/liquid-glass-app-icons>
4.  macOS Tahoe put your apps in icon jail? Here's the fix - 9to5Mac, <https://9to5mac.com/2025/08/08/macos-tahoe-fix-gray-box-icons/>
5.  GPT Image 1.5 Model | OpenAI API, <https://developers.openai.com/api/docs/models/gpt-image-1.5>
6.  OpenAI GPT Image Models: Versions, Dates and Pricing, <https://nhimg.org/openai-gpt-image-models-explained>
7.  GPT Image 2.6 and 2.5 Sunburst and Flare, Every Way ... - GenMagic, <https://genmagic.co/blog/gpt-image-api>
8.  <https://developer.apple.com/icon-composer/>
9.  Three small fixes that make your macOS app look native, <https://lifetimelabs.dev/native-macos-app-polish>
10. Google Play Mandates Themed Icons for Android Apps - ASO World, <https://asoworld.com/blog/google-play-mandates-themed-icons-for-android-apps/>
11. USCO Copyright and AI Report; Part 2 - Copyright Alliance, <https://copyrightalliance.org/ai-report-part-2-copyrightability/>
12. Copyright and Artificial Intelligence | U.S. Copyright Office, <https://www.copyright.gov/ai/>
13. <https://www.recraft.ai/blog/best-ai-image-generators>
14. Potrace vs VTracer: Which Is Better? A PerfectVector Test, <https://perfectvector.com/potrace-vs-vtracer>
15. Introducing Ideogram Vector: Text to SVG and Image to ... - YouTube, <https://www.youtube.com/watch?v=jmQk4oa5EnM>
16. Ideogram Usage Policies, <https://ideogram.ai/legal/usage-policy/>
17. GPT Image 1.5: Complete Specifications, Pricing, API Access & Use, <https://gate.ai/blog/gpt-image-1-5-openai-specs-pricing-api-access-use-cases>
18. Nano Banana image generation - Gemini API | Google AI Studio, <https://aistudio.google.com/docs/image-generation>
19. Nano Banana Pro Review: 30+ Prompts Tested (2026) | Arahi AI, <https://arahi.ai/blog/how-good-is-nano-banana-pro-google-ai-image-generator-2025>
20. Pricing and plans - Recraft, <https://www.recraft.ai/pricing>
21. Midjourney Alternative for Commercial Use and Vector Work - Recraft, <https://www.recraft.ai/blog/when-the-brief-says-commercial-not-just-beautiful>
22. Ownership - Recraft, <https://www.recraft.ai/docs/trust-and-security/ownership>
23. Ownership and Commercial Use FAQ for Recraft Users, <https://www.recraft.ai/blog/ownership-and-commercial-use-faq>
24. Paid plans - Recraft, <https://www.recraft.ai/docs/plans-and-billing/paid-plans>
25. Terms of Service - Ideogram, <https://ideogram.ai/legal/tos/>
26. Claude Design Complete Guide: Anthropic's AI Design Tool & Pricing, <https://www.oflight.co.jp/en/columns/claude-design-anthropic-complete-guide-2026>
27. Potrace vs VTracer (and Inkscape vs Vector Magic) - SVG Genie, <https://www.svggenie.com/blog/potrace-vs-vtracer>
28. Covecto vs Potrace vs vtracer: SVG Quality - CodeCora Blog, <https://blog.codecora.dev/covecto-vs-potrace-vs-vtracer-svg-quality/>
29. VTracer: The Revolutionary Raster-to-Vector Graphics Converter, <https://www.blog.brightcoding.dev/2026/03/25/vtracer-the-revolutionary-raster-to-vector-graphics-converter>
30. visioncortex/vtracer: Raster to Vector Graphics Converter - GitHub, <https://github.com/visioncortex/vtracer>
31. Vectorizer.AI: Image to Vector Converter | Vectorize PNG, JPG, <https://vectorizer.ai/>
32. Vector Magic vs Illustrator vs CorelDRAW vs Tracepen - 3dshouse, <https://3dshouse.com/image-to-vector-tool-comparison/>
33. Image Trace vs AI Vectorizer: Choose the Right Tool - PerfectVector, <https://perfectvector.com/blog/image-trace-vs-ai-vectorizer>
34. The Complete Guide to SVG Icon Optimization for Web Performance, <https://dev.to/albert_nahas_cdc8469a6ae8/the-complete-guide-to-svg-icon-optimization-for-web-performance-2m43>
35. Introduction | SVGO, <https://svgo.dev/docs/introduction/>
36. Liquid Glass App Icons in iOS 26: A Practical Guide - ASOWin, <https://www.asowin.com/blog/liquid-glass-app-icons-ios-26/>
37. <https://developer.android.com/distribute/google-play/resources/icon-design-specifications>
38. AgentPort/LEARNS.md at main - GitHub, <https://github.com/yiwen65/AgentPort/blob/main/LEARNS.md>
39. App icon: ship the iOS 26 layered .icon (Icon Composer) — flat v1, <https://github.com/valtteriluomapareto/poimi/issues/122>
40. iOS 26 Liquid Glass App Icons: An Icon Composer Layering Tutorial, <https://appshotmaker.com/en/articles/ios-26-liquid-glass-app-icon-icon-composer-guide>
41. Liquid Glass icons: six appearances in Icon Composer, <https://liquidglassdesign.com/blog/liquid-glass-app-icons-icon-composer>
42. App Icon Generator (Grade A) - Claude Skill - Skills Directory, <https://www.skillsdirectory.com/skills/rshankras-app-icon-generator>
43. Icon Composer for Beginners, <https://kruschel.dev/notes/wwdc26-group-labs/wwdc2026-8012>
44. iOS 26 App Icon Sizes: Layered, Dark, Clear & Tinted, <https://www.applaunchflow.com/blog/ios-26-app-icon-sizes-variants>
45. Icon Composer | Apple Developer Forums, <https://developer.apple.com/forums/tags/icon-composer?page=3>
46. Icon Composer | Apple Developer Forums, <https://developer.apple.com/forums/tags/icon-composer>
47. Updating App Icons for iOS and macOS 26, <https://praeclarum.org/2025/09/12/app-icons.html>
48. How do I add Icon Composer glass app icons to my existing pre-iOS, <https://stackoverflow.com/questions/79686691/how-do-i-add-icon-composer-glass-app-icons-to-my-existing-pre-ios-26-app-and-su>
49. <https://developer.android.com/develop/ui/compose/system/icon_design_adaptive>
50. Android Adaptive Icons: Sizes, Safe Zone, Themed Icons - BetaDrop, <https://betadrop.app/blog/android-adaptive-icons-and-themed-icons/>
51. Android 16 QPR2 Beta 1 finally forces apps to used themed icons, <https://www.reddit.com/r/Android/comments/1mvq7s1/android_16_qpr2_beta_1_finally_forces_apps_to/>
52. How to Favicon in 2026: Three files that fit most needs - Evil Martians, <https://evilmartians.com/chronicles/how-to-favicon-in-2021-six-files-that-fit-most-needs>
53. Set up favicons for browsers and home screens - Ronalds Vilciņš, <https://ronaldsvilcins.com/2026/11/22/a-modern-favicon-setup-in-2026/>
54. How to Create the Perfect Favicon: Format and Size Guide, <https://formatvault.com/en/blog/create-perfect-favicon/>
55. Adaptive icon support in PWAs with maskable icons | Articles, <https://web.dev/articles/maskable-icon>
56. icons - Web app manifest | MDN, <https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/icons>
57. SVG Favicon in 2026 — Inline with a Data URI, <https://svgencoder.com/blog/svg-favicon-data-uri>
58. Favicon HTML Code: Link Tags, Sizes and Files (2026) - IconCreator, <https://iconcreator.co/favicon-html>
59. Why Browsers Still Ask for /favicon.ico - Jared Newnam, <https://jarednewnam.com/blog/why-browsers-ask-for-favicon-ico/>
60. PWA Icon Requirements & Safe Areas: Complete 2026 Guide, <https://logofoundry.app/blog/pwa-icon-requirements-safe-areas>
61. PWA Icons: Sizes, Maskable Icons and Manifest Setup, <https://aiiconcreator.com/blog/pwa-icon-guide>
62. PWA and Android Icons in the Web Manifest - Univik, <https://univik.com/blog/pwa-android-icons.html>
63. Web app manifest | web.dev, <https://web.dev/learn/pwa/web-app-manifest>
64. Logical Optical | blog.damato.design, <https://blog.damato.design/posts/logical-optical/>
65. Understanding Success Criterion 1.4.11: Non-text Contrast | WAI, <https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html>
66. G207: Ensuring that a contrast ratio of 3:1 is provided for icons - W3C, <https://www.w3.org/WAI/WCAG21/Techniques/general/G207>
67. Logo Selection and Modification Guidelines | PDF - Scribd, <https://www.scribd.com/document/981087066/Guidelines-for-Selecting-or-Modifying-Logos-Pamela-W-Henderson-and-Joseph-a-Cote-Z-Library>
68. Logo Design: What the Research Actually Establishes - MAstratos, <https://mastratos.com/en/resources/logo-design-what-the-research-shows/>
69. The Influence of Logo Descriptiveness on Brand Equity | Request PDF, <https://www.researchgate.net/publication/332423829_Let_the_Logo_Do_the_Talking_The_Influence_of_Logo_Descriptiveness_on_Brand_Equity>
70. The Influence of Logo Descriptiveness on Brand Equity - SciSpace, <https://scispace.com/pdf/let-the-logo-do-the-talking-the-influence-of-logo-1neqv33ydv.pdf>
71. Can a Symmetrical Logo Be Bad for Your Brand? | IE Insights, <https://www.ie.edu/insights/articles/can-a-symmetrical-logo-be-bad-for-your-brand/>
72. Automotive Logo Recognition, Visual Exposure, and Brand Trust, <https://www.public.scnchub.com/efmr/index.php/efmr/article/download/341/324>
73. Does Your Company Have the Right Logo? How and Why Circular, <https://www.semanticscholar.org/paper/Does-Your-Company-Have-the-Right-Logo-How-and-Why-Jiang-Gorn/9cb1bc27782f497d1f0c5d201576cb8d96756aff>
74. 1 s2.0 S0167811625000345 Main | PDF | Brand | Logos - Scribd, <https://www.scribd.com/document/1009372413/1-s2-0-S0167811625000345-main>
75. A Guide to A/B Testing for ASO on the App Store & Google Play, <https://splitmetrics.com/blog/ab-testing/>
76. App Store CRO: CVR Benchmarks & Tactics 2026 - Vmobify, <https://vmobify.com/blog/app-store-conversion-rate-optimization>
77. App Store Optimization Statistics for 2026 | Web Tonic™, <https://www.webtonic.io/blog/app-store-optimization-statistics>
78. How to A/B Test Your App Store Page - Alchemer, <https://www.alchemer.com/resources/blog/how-to-ab-test-your-app-store-page/>
79. SplitMetrics research finds app icon optimisation lands up to 25, <https://www.internationalaccountingbulletin.com/news/splitmetrics-research-finds-app-icon-optimisation-lands-up-to-25-more-users/>
80. Design search codes - USPTO, <https://www.uspto.gov/trademarks/search/design-search-codes>
81. Logo Trademark Search With AI Image Tools | Leverage Craft, <https://leveragecraft.com/resources/logo-trademark-search-ai-image-tools>
82. Trademark Logo Image Search: EUIPO, TMview and WIPO - Intepat, <https://www.intepat.com/blog/trademark-logo-image-search-euipo-wipo>
83. Trademark Design Search Code Manual: Home, <https://tmdesigncodes.uspto.gov/>
84. Introduction & general guidelines | Trademark Design Search Code, <https://tmdesigncodes.uspto.gov/general-guidelines>
85. 27 Forms of writing | Trademark Design Search Code Manual, <https://tmdesigncodes.uspto.gov/category/27>
86. Vienna Classification - WIPO, <https://www.wipo.int/en/web/classification-vienna>
87. Global Brand Database - WIPO, <https://www.wipo.int/en/web/global-brand-database>
88. Designing better app icons - Medium, <https://medium.com/@flarup/designing-better-app-icons-bac276f89ead>
89. Eye-Catching App Icon Design: How To — Smashing Magazine, <https://www.smashingmagazine.com/2017/01/designing-better-app-icons/>
90. The App Icon Books | iOS and macOS Design History, <https://appiconbook.com/>
91. How to Design a Great App Icon: What You Need to Know - Shopify, <https://www.shopify.com/ca/partners/blog/app-icon>
92. Logos that Last: How to Create Iconic Visual Branding by Allan Peters, <https://www.goodreads.com/en/book/show/103470345-logos-that-last>
93. Book Review: Logos That Last — How to Create Iconic Branding by, <https://www.flourishconsultingservices.com/uncategorized/book-review-logos-that-last-how-to-create-iconic-branding-by-allan-peters/>
94. A Linear spin on Liquid Glass, <https://linear.app/now/linear-liquid-glass>
95. The New Raycast - Raycast Blog, <https://www.raycast.com/blog/the-new-raycast>
96. How to Apply Liquid Glass to Your App | by STRV - Medium, <https://medium.com/@strv/how-to-apply-liquid-glass-to-your-app-09b31545f114>
97. Wonder what's happening with that Liquid Glass update. : r/raycastapp, <https://www.reddit.com/r/raycastapp/comments/1npy909/wonder_whats_happening_with_that_liquid_glass/>
98. Interface design skill | BYQ Supply — Sections crafted, not, <https://app.byq.supply/skills/interface-design>
99. Findability. Usability Principles by Craft Innovations (\#1), <https://craftinnovations.global/findability/>
100. Icon on Tahoe 26.0 Beta has grey border · Issue \#721 - GitHub, <https://github.com/XcodesOrg/XcodesApp/issues/721>