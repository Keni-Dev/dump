# Outdated rules

Old advice that still shows up in prompts, blog posts and generated reviews. When you see the old rule in a brief, in code comments or in your own draft, use the current rule instead and say why.

Everything here was checked on 2026-12-07. The full sources and their limits are in `research/ui-visual-craft/results/`. Codes such as [I8] point to rows in [platform-rules.md](platform-rules.md).

## Sizes and touch

| Old rule | Current rule | Evidence |
|---|---|---|
| "44×44 pt is Apple's minimum touch target." | 44×44 pt is Apple's **default**. The minimum is 28×28 pt. Below 44 needs a reason. Below 28 fails. | Apple HIG, Accessibility [I8] |
| "Android targets are 48 px." | 48 **dp**, with 8 dp between targets. A smaller picture may sit inside a 48 dp touch area. | Google Accessibility Help [A1] |
| "44 px is the WCAG minimum on the web." | WCAG 2.2 AA asks for 24×24 CSS px, with exceptions. 44 px is a comfort target. | W3C, Understanding 2.5.8 [W4] |
| "Design for the thumb zone; Hoober proved it." / "Hoober took it back in 2022." | Hoober questioned thumb-reach charts himself in November 2013: people shift their grip, and the centre of the screen suits dense targets. His 2013 figures are 49% one-handed, 36% cradled, 15% two-handed, from 1,333 observations. "75% use one thumb" was not found. | UXmatters, February and November 2013 [X3] |
| "Keep main actions out of the top corners." | A practitioner rule of thumb. No study was found behind it. Use it as a review question only. | No source |
| "Targets must be 9.2 mm." | 9.2 mm (single taps) and 9.6 mm (typing) come from a 2006 study on small devices. It supports generous targets. It is not a modern spec; use the platform sizes. | Parhi and others, MobileHCI 2006 |

## iPhone and Liquid Glass

| Old rule | Current rule | Evidence |
|---|---|---|
| "Put all glass inside one `GlassEffectContainer`." | The container lets nearby glass shapes blend and morph. It is not a required wrapper. | SwiftUI docs; WWDC25 session 323 [I3] |
| "`.glassProminent` is the opaque button style." | It is the prominent style for one key action. Apple does not call it opaque. | Apple HIG, Toolbars [I4] |
| "`presentationBackground` is deprecated; you must remove sheet backgrounds." | It is not deprecated. Apple suggests considering removal so the system material shows. | WWDC25 session 323 [I6] |
| "Switch from SF Pro Text to SF Pro Display at 20 pt." | The system font adjusts by itself. No manual switch in code. | Apple HIG, Typography [I10] |
| "iOS 26 stopped putting list section headers in capitals." | Not confirmed. No Apple source. Check on a device. | None found |
| "Under Reduce Transparency, glass becomes X." | Apple publishes no exact rules. Test on a device. | Apple HIG, Materials [I12] |

## Android

| Old rule | Current rule | Evidence |
|---|---|---|
| "`surfaceVariant` is deprecated; surface container roles replaced it." | The container roles exist and are preferred for containers. `surfaceVariant` is not deprecated. | Compose ColorScheme reference [A5] |
| "`BottomAppBar` was replaced by toolbars." | The Views library is replacing it. Compose Material3 1.5.0 still ships it as stable. Ask which library. | Material Components docs; Compose release notes [A6] |
| "Segmented buttons were replaced by connected button groups." | Not confirmed. `ButtonGroup` is new in Compose Material3 1.5.0, but no official "replaced" statement was found. | Compose release notes |
| "Compose Material3 1.5.0 went stable on 2 December 2026." | Stable on 18 November 2026. 2 December is 1.6.0-alpha02. | Compose release notes [A7] |
| "Material icons use a 2 dp stroke." | 2 dp is a limit, not a required stroke. Material Symbols has variable weight. | Material system icons; Material Symbols guide [A8] |
| "You can opt out of edge-to-edge." | Not on Android 16 for apps that target SDK 36. | Android 16 behavior changes [A3] |
| Material 3 numbers quoted as rules: dark surface tone 10, primary tone 80, card corner 12 dp, sheet corner 28 dp, list row 56 dp, three contrast levels. | Not confirmed. The Material 3 site could not be read. Read the value in a browser first. | m3.material.io (would not load) |

## Web and accessibility

| Old rule | Current rule | Evidence |
|---|---|---|
| "The European Accessibility Act requires WCAG 2.2 AA." | The Act names no WCAG version. Its current reference standard maps to WCAG 2.1 AA. The newer version (WCAG 2.2) is published, but the date it takes effect is not confirmed. Target 2.2 AA. | Ireland NDA notice; Deque [W7] |
| "A design must pass APCA as well as WCAG." | APCA is a candidate for WCAG 3, and the WCAG 3 draft has not chosen a method. Optional second opinion only. | WCAG 3.0 draft, 10 September 2026 [W8] |
| "APCA: Lc 75 body, 90 small text, 45 headings." | APCA's own levels are Lc 90 preferred body, 75 minimum body, 60 other text, 45 large heavy text. | APCA in a Nutshell [W8] |
| "Every input border needs 3:1 contrast." | 3:1 is for what is *needed* to identify the control or its state. A border is not always that. | W3C, Understanding 1.4.11 [W2] |
| "Set line height 1.5 and letter spacing 0.12 because WCAG says so." | Those numbers are a test: content must not break when a *user* applies them. They are not a style rule. | WCAG 2.2, 1.4.12 [W3] |
| "HSL gives yellow and blue the same lightness." | The point is true (HSL lightness is uneven), but the cited article uses blue and purple. Do not quote a yellow and blue number. | Evil Martians [W10] |

## Dark mode and color

| Old rule | Current rule | Evidence |
|---|---|---|
| "Never use pure black (#000) in dark mode; it causes halation." | A choice for each platform. Material 2 suggested #121212. Apple's own dark background is pure black. "Halation" is practitioner talk with no study checked behind it. | Material 2, Dark theme; WWDC 2019 session 214 [I14] |
| "Dark mode is worse for reading, so avoid it." | A lab study found dark text on light is better for sharpness and proofreading. That supports offering light mode and testing small text in dark. It does not ban dark mode. | Piepenbrock and others 2013 [X4] |
| "Bold text slows reading (Legge and Bigelow)." | Not found in that paper. Drop it. The paper does support a comfortable size range for fluent reading. | Journal of Vision, 2011 |
| "The 60-30-10 color rule" or "60-30-10 has been replaced". | It is a habit from interior design. Nothing official replaces it. Leave it out. | No authoritative source |
| "Ban Inter, purple gradients, three-card grids: they are AI slop and convert 91% worse." | No universal bans. The 91% figure comes from an advertising study, not a design study. Ask whether each choice is there for a reason. | The kit's `claim-audit.json` (checked 2026-10-14) |

## Languages and right-to-left

| Old rule | Current rule | Evidence |
|---|---|---|
| "Chinese, Japanese and Korean text is 10 to 50% shorter." | It can need *more* width. Some scripts also need taller lines. No fixed-height text boxes. | W3C, Text size in translation [X2] |
| "Never mirror media controls or checkmarks, on any platform." | Write it for each platform. Media controls: Material only. Checkmarks: Apple only. | Apple HIG, Right to left; Material 1 [I16] [A10] |
| "Hebrew keeps timelines and media left-to-right." | No source. Dropped. | None found |
| "Never mirror numbers." | Digits inside a number keep their order. A row of numbers that shows progress reverses. | Apple HIG, Right to left [I16] |

## Store screenshots

| Old rule | Current rule | Evidence |
|---|---|---|
| "The 6.9-inch iPhone screenshot (1320×2868) is the required one." | The required slot is "Dynamic Island, medium": 1179×2556 or 1206×2622. The large size is a separate, accepted slot. | App Store Connect, Screenshot specifications |
| "1 to 10 screenshots for each language." | 1 to 10 for each device size. | Same |
| "Apple forbids rounded corners." | Apple's spec page says nothing about corners. It forbids transparency. | Same |
| "Google Play: long side at most 2 times the short side." | 2.3 times. | Play Console Help |
| "Most people never scroll past screenshot 3." | Not measured by any store. Vendor figures disagree. Say "put the main message first" as advice. | Vendor blogs only |

For the store rows, see [store-screenshots.md](store-screenshots.md).
