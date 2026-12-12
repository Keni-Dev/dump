# Proposal: an interaction and motion skill

Date: 8 December 2026. Status: proposal only. Nothing has been drafted. No file outside `research/interaction-motion/` was changed. Working copy: the source collection (`master-prompts/`, `research/` and `skills/` at the top level).

## Short version

**Recommendation: build a new, standalone skill called `interaction-motion`.** The old library has motion in only two places. One is a short token section inside a longer chain. The other is one paragraph in the UI kit. Neither tells Claude what to do when someone says "build me a bottom sheet" or "why does my toggle feel cheap?". The report also holds many numbers that are wrong or only one person's opinion, so the skill must carry the checked numbers and mark the opinions as opinions.

Of 139 claim records checked, about a third were verified, a third corrected or outdated, and the rest left uncertain. Full counts are in section 7. Seven result files are saved in `results/` and all pass `validate_json.py`.

**The most important findings:**

1. **The report's timing table is mostly opinion.** No study or standard says "exits are 20% faster", "never over 1000 ms", or "buttons 100–160 ms". They come from one practitioner (Emil Kowalski) or are unsourced. The skill should give ranges and label them "practitioner guidance".
2. **The spring arithmetic is right, but the platform facts around it are stale.** Reanimated 4 changed its defaults (mass 4, stiffness 900, damping 120). Gesture Handler 3 is already stable. The report talks about Reanimated 3 / Gesture Handler 2 habits.
3. **Blur is not a safe replacement for motion.** The W3C page for WCAG 2.3.3 has an erratum that says blurring is not excluded. Only colour and opacity changes are.
4. **Web support is split.** Same-page View Transitions and scroll-driven animations are Baseline. Cross-page View Transitions are not (no confirmed Firefox support).
5. **The library's own `v2/02_emotional_spec.md` has errors.** Its "Reanimated 3" default is stale, one spring label is about 2x wrong, and its haptic intensity mapping contradicts Apple's guidance. The new skill should not copy them. Editing v2 is a separate decision (question 1).

## 1. Who uses it, what they give, what they get (one sentence)

A person building or reviewing an iPhone app (SwiftUI), a React Native/Expo app (iOS and Android) or a website gives Claude a screen, a component, a recording or a description of an interaction plus the platform, and gets back per-component motion values, platform code notes, haptics and loading-feel checks, reduced-motion behaviour and a "do not animate this" list, each marked checked, practitioner guidance or uncertain.

## 2. What I read

- The report `research/gemini-reports-2026-12/04-interaction-motion.md`, all 316 lines.
- `master-prompts/master-prompt-builder.md`, `skills/research/SKILL.md`, `skills/research-deep/SKILL.md`.
- `master-prompts/SKILL-MAP.md` (row "Interaction & Motion"), `master-prompts/v2/02_emotional_spec.md` (sections 4 Motion, 5 Haptic, 6 Sound and the output template), `master-prompts/performance-audit-prompt.md` (the animation item).
- `research/ai-design-workflow/SKILL.md`, `references/visual-craft.md` ("Tables, filters and motion"), `references/verification.md`.
- Prior results, scope first, then field summaries: `emotional-design/results/` (Micro_Interactions, Haptic_Feedback, Loading_States, Sound_Design) and `asset-creation/results/` (Animation_Principles_For_App_UX, Lottie_Deep_Dive, Rive_Deep_Dive). Also `ui-visual-craft/results/` for the 44 pt / 48 dp, Material 3 Expressive and WCAG 2.3.3 facts (cited, not redone).
- Sibling notes in the shared notes folder (brand-kit hand-over, UI visual craft notes).

## 3. What exists and what to keep

| Where | Exact section | Keep? | Note |
|---|---|---|---|
| `v2/02_emotional_spec.md` | "4. Motion": the four personalities, the signature-moment idea, the questions list, the "Reduced-motion" line | **Keep as the place where a brand picks its motion personality.** | The new skill reads this file's output if it exists and never overrides it. |
| Same file | Spring profiles with "~250 ms / ~400 ms / ~150 ms" labels | **Do not copy.** | Damping ratios are sane (0.76 to 0.98). The time labels are settling times, and "subtle ~150 ms" is about 2x too short (about 285–320 ms). |
| Same file | "Library: … Reanimated 3" (lines about 159, 165, 453, 565, 630, 639) | Stale. | Expo SDK 54 to 58 ship Reanimated 4. SDK 53 ships 3.17. |
| Same file | "5. Haptic": posture options, "visual + haptic redundancy", AHAP for custom patterns | **Keep the posture idea and the redundancy rule.** | The intensity mapping "heavy (notification)" contradicts Apple's guidance. Do not reuse it. |
| `ai-design-workflow/references/visual-craft.md` | "Tables, filters and motion", last paragraph (inspect open/close, rapid toggles, record switching, focus, reduced motion; whole-block over per-character; a still image cannot prove motion) | **Keep and point to.** | Good inspection method. The new skill reuses its method. |
| `ai-design-workflow/references/verification.md` | Line about animation: watch intermediate frames or a recording in both directions, check interruption and reduced motion in the runtime | **Keep. This is the proof standard for the new skill.** | |
| `performance-audit-prompt.md` | Item 9 "Animation performance" | **Keep as the owner of dropped-frame diagnosis.** | The new skill hands over with one line. |
| `emotional-design/results/` Micro_Interactions, Loading_States, Haptic_Feedback, Sound_Design | Engineering tactics, anti-patterns, failure modes | **Use as background, not as authority.** | Several fields are marked `uncertain` already. Two lines conflict with checked facts (see section 6). |
| `asset-creation/results/` Lottie and Rive deep dives | Size targets, tool choice, state-machine advice | **Keep. Do not copy into the motion skill.** | The motion skill only says "use Lottie for X, Rive for Y, see asset-creation". |

## 4. The gap

Nothing in the library answers these today:

1. Per-component motion values (button, toggle, sheet, modal, toast, navigation, list change, loading) with the platform API to use, and which values are checked versus opinion.
2. Spring conversion between SwiftUI, Material 3 and Reanimated 4 (what the numbers mean and how to translate them without changing the feel).
3. Current API facts by version: SwiftUI by iOS version, Reanimated 4 and Gesture Handler 3, View Transitions and scroll-driven animations support.
4. Haptics rules per platform with fallbacks (iPad, Android hardware differences).
5. Reduced-motion rules that are correct under WCAG, per platform.
6. A "when not to animate" list.
7. A way to check motion without watching it live (recordings, frame counts).

## 5. Upgrade, new or keep?

**New.**

The builder says choose "upgrade" when the same user, input and output already have a home. Here they do not:

- The v2 stage is a token interview inside a chain. Its user is a team choosing a brand's feel, and its output is a spec file. A developer asking for a drawer with the right feel gets no useful answer from it.
- The UI kit's motion paragraph is one inspection tip.
- Putting 300+ lines of platform facts into either would make both harder to use. The owner already decided that motion is its own skill.

**Concrete example.** Someone asks: "Build a bottom sheet in React Native that feels native." Today Claude finds only "spring physics are good, use Reanimated 3". With the new skill it would:
- pick a sheet motion row (spring with about 0.9 to 1.0 damping ratio, drag tracking, snap by projected velocity, not by distance);
- warn that Reanimated 4 changed the default spring (mass 4) so unit-mass numbers must set `mass: 1`;
- add a pan gesture with Gesture Handler 3 conventions (or 2 if the project is on an older Expo);
- reduce to an opacity fade when Reduce Motion is on;
- list the checks: interrupt mid-flight, flick, reduced motion, recording.

**Why not "keep":** the checked facts are missing and the older files carry stale or wrong ones. **Why not "upgrade v2":** wrong user and output, and it would risk the chain.

## 6. Proposed format and file list

One skill, one entry guide, short reference files (each under about 150 lines). No HTML viewer, since browsing examples is not the job.

```
skills/interaction-motion/            (name proposed; builder's rule is master-prompts/<topic>/ or a SKILL.md)
  SKILL.md                    entry: four routes (build, review, convert/translate, reduced-motion audit), proof standard, hand-offs
  references/
    component-motion.md       per-component table: purpose, duration range, spring or curve, what not to do (each row tagged: checked / practitioner)
    springs-and-conversion.md SwiftUI duration/bounce, Material tokens, Reanimated 4 mass-4 default, formulas, worked example
    platform-swiftui.md       APIs by iOS version, zoom transition, PhaseAnimator/KeyframeAnimator, Reduce Motion
    platform-react-native.md  Reanimated 4, Gesture Handler 3 (and 2 fallback), reduce-motion handling, expo-haptics
    platform-web.md           CSS, WAAPI, View Transitions, scroll-driven, linear(), support table with dates
    haptics.md                iOS and Android facts, posture, fallbacks, no-haptic devices
    perceived-speed.md        thresholds with sources, progress bar findings with their real limits, optimistic updates
    reduced-motion.md         WCAG 2.3.3 / 2.2.2 / 2.3.1, per-platform signals, safe replacements, in-app toggle
    when-not-to-animate.md    the list, with reasons
    reference-search.md       the motion version of the standing search rule (section 8)
    claims.json               every claim with verdict, source, date, limits (generated from results/)
```

Dependencies a rewrite could break: none. Nothing in the library reads motion text by section name, so the new skill adds files and edits none. The `SKILL-MAP.md` row "Interaction & Motion" would be updated later to point at the new skill (outside this folder, so left to the owner's go-ahead).

**Hand-offs:** brand motion personality → v2 `02_emotional_spec.md` (the skill reads its Motion section if it exists); brand fonts and colours → `brand-tokens`; static screen craft → `ui-visual-craft`; dropped frames, battery, profiling → `performance-audit-prompt.md`; Lottie or Rive asset work → `asset-creation`.

## 7. Verified, corrected and uncertain claims

Counts from the seven saved result files (date checked 2026-12-08):

| Result file | Claims | Verified | Corrected / outdated | Uncertain |
|---|---|---|---|---|
| Spring_maths_and_conversion | 21 | 8 | 10 | 1 |
| SwiftUI_and_haptics_API_by_version | 21 | 7 | 6 | 8 |
| Reanimated4_and_Gesture_Handler | 20 | 7 | 10 | 3 |
| Web_motion_platform_support | 21 | 9 | 7 | 5 |
| Timing_thresholds_and_studies | 21 | 3 | 11 | 7 |
| Reduced_motion_and_WCAG | 22 | 7 | 10 | 5 |
| Rive_vs_Lottie_claims | 13 | 8 | 4 | 1 |

(Rows may not add up exactly; the agents' own tallies differ by one in two files. Every claim record in the JSON has its own verdict.)

### Verified (safe to turn into rules)

| Claim | Source | Limit |
|---|---|---|
| SwiftUI spring: mass 1, stiffness (2π/duration)², bounce 0 is critically damped, up to 1 undamped, negative overdamped | Apple WWDC23 10158, Apple docs, runtime check | Duration is "perceptual". Settling can be longer (see corrected). |
| Material 3 spring tokens: Standard spatial 700 / 0.9, Expressive spatial 380 / 0.8 and fast 800 / 0.6; effects springs have damping ratio 1.0 | Google AndroidX token source | Report cited community repos. The values match Google's source. |
| Nielsen's 0.1 s / 1 s / 10 s limits | NN/g (1993) | "Show feedback past 1 s" is a fair reading, not a quotation. |
| Harrison: backward-moving ribbing in progress bars was preferred and shortened perceived time | CHI 2010 note | 16 students, 5 s and 15 s bars. See corrected row for the percentage. |
| Steering law is linear in A/W, Fitts' law is logarithmic | Accot and Zhai, CHI 1997 | Secondary read of the original. |
| Same-document View Transitions: Baseline Newly available (2025-10-14, Firefox 144) | web-platform-dx / MDN | |
| Scroll-driven animations: Baseline Newly available (2026-10-27, Firefox 159, Safari 26, Chrome 115) | web-platform-dx / MDN | |
| Interop 2026 includes View Transitions and scroll-driven animations | Interop repo README | |
| CSS keyframes restart on interruption, transitions retarget | Emil Kowalski, toast essay | Practitioner. The report cited the wrong essay. |
| Vaul sheet: 0.5 s, cubic-bezier(0.32, 0.72, 0, 1) | Vaul source | One library's choice, not a standard. |
| Reanimated 4 has CSS animations and transitions | Software Mansion docs | A transition does not fire when only a shared value changes. |
| WCAG 2.3.3 is Level AAA, 2.2.2 is Level A, 2.3.1 covers flashing | W3C WCAG 2.2 | |
| dotLottie state machines, Rive CLI and `@rive-app/react-native` exist | Official docs | RN runtime needs a development build, not Expo Go. |

### Corrected (the report is wrong or overstated)

| Report said | What the original says | Source |
|---|---|---|
| "Reanimated reference config 1 / 100 / 10" | That is the Reanimated 3 default. Reanimated 4 defaults to mass 4, stiffness 900, damping 120 (ratio 1.0). Real duration is 1.5 times the `duration` value. Unit-mass numbers must set `mass: 1`. | Reanimated docs |
| ".snappy is zero-bounce" | `.smooth` bounce 0, `.snappy` 0.15, `.bouncy` 0.30. Duration 0.5 s for all. | Apple docs, runtime |
| "duration is the time it takes" | `.smooth` at 0.5 s settles in about 0.8 s. | Runtime check |
| "0.2 is the Material damping floor" | 0.2 is Compose's "very bouncy" preset, not a minimum or M3 guidance. | Compose docs |
| "Reanimated 4 retains worklets" (nothing else) | New Architecture only, plus a separate `react-native-worklets` package. | Software Mansion docs |
| "Gesture Handler 2 composition" | Gesture Handler 3 is stable (blog 2026-05-28; 3.5.1 on 2026-12-01). New-Architecture only, hooks API (`useSimultaneousGestures` etc.). | Software Mansion |
| "`scrollEventThrottle={16}` is required" | No official statement found. | Reanimated docs |
| "Removed spring options break gorhom bottom sheet" | No source found. The cited issue is unrelated. | GitHub |
| "View Transitions are Baseline" (one feature) | Two features. Cross-document is not Baseline. Chrome/Edge 126, Safari 18.2, no confirmed Firefox. | MDN, caniuse |
| "Only transform and opacity are compositor-safe" | Overstated. Chrome also lists `filter`. Others unsettled. No current official list was reachable. | Chrome developers blog |
| "`linear()` springs are compositor-accelerated" | Depends on the animated property. A WebKit bug (312407, April 2026) says Safari ran it on the main thread. | WebKit bug tracker |
| "Opacity fades, colour changes **and blurs** are safe" | W3C erratum: the definition does not exclude blurring. Only colour and opacity are excluded. | W3C Understanding 2.3.3 |
| "M3 Expressive collapses springs to 0 under reduced motion" | From a community library, not Google. On Android the signal is the animator duration scale (`areAnimatorsEnabled()`). | Android developers, library page |
| Android haptic composition "works across devices" | `VibrationEffect.Composition` is API 30 with no fallback. One unsupported primitive silences the whole effect. Reliable per-primitive checks from API 31. | Android developers |
| Harrison "11% shorter, constant/speed-up bars win" | 11–12% is real but narrower: 16 students, 5 s and 15 s bars, solid versus backward-ribbed. Constant versus speed-up is from a 2022 arXiv study (20 students, 5 s bars, weak blink link r = -0.27). | CHI 2010 PDF, arXiv 2211.13909 |
| "Exits are 20% faster; modals 200–300 ms; never over 1000 ms; buttons 100–160 ms" | No source says 20% or 1000 ms. NN/g: 100–500 ms overall, modal 200–300 ms, popup 300 ms in and 200–250 ms out. Apple HIG gives no millisecond values. | NN/g, web.dev, HIG |
| "RAIL says budget 16.67 ms; over 300 ms is laggy" | RAIL says aim for 10 ms per frame, and is superseded by Core Web Vitals. | web.dev |
| "8.33 ms budget on ProMotion" | Adaptive 10–120 Hz. Apps cannot force a rate. 8.33 ms is a best case. | Apple |
| "Zoom transitions" (no version) | Needs iOS 18 plus `matchedTransitionSource`. | Apple docs |
| Report stops at iOS 26 | Apple docs show iOS 27 adds `NavigationTransition.crossFade`. iOS 26 adds `GlassEffectContainer` / `glassEffectID` morphing and `SensoryFeedback.press`. | Apple docs |
| "ThorVG 80% faster / 70% less memory" (reads like Rive comparison) | LottieFiles' own claim for iOS versus its previous renderer. Not a Rive comparison. | LottieFiles blog |
| "Rive has higher graphics memory" | Not on the cited page. | Rive blog |

### Uncertain (do not turn into rules without more evidence)

| Claim | Why uncertain | What would settle it |
|---|---|---|
| Touch-down trigger for low-risk feedback | No source for the "~100 ms touch delay". Apple's commit event is touch-up-inside. | A UIKit or Android source, or a measured test on a device. |
| "0.8% per year" motor decline | One uncited sentence in a UX Tigers post. A 2025 study gives different absolute numbers. | The primary study. |
| "Smoother animation on text inside a bouncy container" | Practitioner tip. No Apple source. | A WWDC session that says it. |
| Apple haptics respect the System Haptics setting; `prepare()` lag about 150 ms | No Apple page says it. | Device test or Apple statement. |
| "Prefer Cross-Fade Transitions" setting | Apple's API page returned 404. | Reachable Apple docs. |
| Hohenstein (CHI 2016) interactive-loading findings; music-waiting study (Harada and Komatsu, 2025) | Only abstracts or secondary summaries were reachable. PDFs returned 403. | Read the papers. |
| Learn UI "snappy 420 / 30 / mass 0.6" config | Could not trace to its page. It uses mass 0.6, so it is not comparable to the unit-mass rows. | The Learn UI page. |
| Firefox cross-document View Transitions | caniuse says partial. Mozilla's bug is still open. | A Firefox release note. |
| dotLottie "slots" | Docs page only says "theming". | Official dotLottie docs. |
| Per-constant API levels for Android haptic primitives; Apple HIG haptic details | Pages did not render fully. | Read the API reference directly. |
| Apple HIG haptics page | Read only through Apple's JSON data endpoint. | Open the page in a browser. |

The saved JSON files hold each claim with its source URL, access date and limits. The skill should ship `claims.json` built from them so every rule can be traced.

## 8. How the standing reference-search rule applies to motion

The owner's rule: always run a web search for real design references before proposing or reviewing visual work, record what was used, and say plainly when it could not look. For motion, stills are not enough, so the skill adds these steps:

1. **Search first.** Before proposing motion, search Mobbin (flows and videos), Dribbble motion shots, Page Flows, Apple's own design videos, and the product's own demo videos for the same component (e.g. "bottom sheet", "toggle", "pull to refresh").
2. **Prefer recordings.** A screenshot shows where something ended, not how it moved. Use video where available.
3. **Record each reference.** Keep the link, the app and component, what moved (position, size, opacity), the rough timing, what was transferred and why it fits these users. Timing from a recording is an estimate: count frames at the recording's frame rate (at 60 fps one frame is about 16.7 ms) and say "estimated from video".
4. **Say plainly when it could not look.** If search, the sites or video playback are not reachable, write "no references seen" at the top of the output and mark every timing "from checked guidance only".
5. **References never override checked rules.** A reference can show a pattern. It cannot prove an effect on conversion or retention.

## 9. Test cases (written before drafting; behaviour test **not run**)

**Acceptance test request.** "My React Native settings screen has a toggle, a bottom sheet for 'Delete account', and a toast after saving. Make the motion feel native on iPhone and Android, with Expo SDK 54 and respect for Reduce Motion."

Expected output (observable):
- a per-component table with spring or duration values, each tagged checked or practitioner;
- Reanimated 4 notes (set `mass: 1` if converting unit-mass values; `withSpring` energy threshold, not the old rest thresholds);
- the sheet tracks the finger, commits by projected velocity, and can be interrupted;
- toggle press and success haptics via `expo-haptics` on iPhone, a plain visual change where haptics are not available, and a stated Android caveat;
- Reduce Motion handling: use `ReduceMotion` config or `AccessibilityInfo`, replace slide with a short opacity fade, never blur;
- a "when not to animate" check (e.g. no bounce on the destructive confirm button);
- a reference-search record or the sentence "no references seen";
- a proof list: recording of open, close, interrupted open and reduced-motion on both OSes, with the exact steps. Anything not run is marked **not run**.

Failure: any of these appears. Invented numbers without a tag. "Reanimated 3" syntax on SDK 54. Blur offered as the reduced-motion replacement. A claim that haptics always work. Passing marks for checks that were not run.

**Ambiguous-input case.** "Make the app feel more alive." The skill must not add motion everywhere. It asks one question: which screen or moment (for example onboarding, a completed task, or loading), and the platform. If nothing more is given, it reviews one named screen, lists three candidate moments with a reason each, and says it will not animate frequent actions.

**Nearby request that belongs elsewhere.** "My list scrolls at 40 fps on a Pixel 6." That is dropped-frame diagnosis, so the skill points to `performance-audit-prompt.md` (item 9) and does not tune springs. (Other nearby cases: "pick the logo's animation" goes to the logo skill; "choose our font" goes to `brand-tokens`.)

Test to run when drafting: same acceptance request with and without the skill in fresh sessions, record model, tools, inputs and outputs, and check whether the next stage can use the file.

## 10. Questions only the owner can answer

Each is one decision. I explain the effect in plain words.

1. **Should the wrong lines in the old brand-feel file (`v2/02_emotional_spec.md`) be fixed?**
   It still says "Reanimated 3", labels one spring "about 150 ms" when it is about twice that, and maps haptic strength in a way Apple's guidance contradicts. If we leave it, the new skill is right but the old chain keeps giving old advice. If we fix it, it is a small, careful edit that changes a file other stages rely on.
   *Recommendation:* make the fix as a separate small change after the new skill is drafted, and leave v2 alone until then.

2. **Which versions of the tools should the skill assume?**
   Gesture Handler 3 and Reanimated 4 are current, but they need the New Architecture and a recent Expo SDK (54 or newer). Older apps (SDK 53) still use Reanimated 3. If the skill assumes only the newest, advice breaks for older apps. If it covers both, it is longer.
   *Recommendation:* write for the newest as the default and put a short "if your project is older" box beside each affected rule. The skill asks for the Expo SDK or the package versions first.

3. **How much haptics (touch feedback) should it cover?**
   Only iPhone SwiftUI and Expo's haptics, or also Android's more detailed vibration tools? Android haptics are uneven across phones, and one unsupported effect silences the whole effect. Covering them means more checks and more "not tested" labels.
   *Recommendation:* cover iPhone fully, cover Android at the simple level (the standard click and tick feedback, plus a fallback), and say that rich Android patterns need a real-device test.

4. **Should sound stay out of this skill?**
   Sound is already in the brand-feel chain and in the older sound research. Adding it here would make the skill longer for a rare need.
   *Recommendation:* leave sound out. Mention it in one line and point to the existing file.

After your answers, the next step is drafting into `skills/interaction-motion.draft/` (clearly marked as a draft), then running the acceptance test with and without it.

## 11. Owner decisions (2026-12-08)

- **1. Old chain:** yes, fix the three wrong motion lines, as a draft. They go into the existing `master-prompts/v2/02_emotional_spec.draft.md` (which already holds the brand kit fixes). The original is not edited.
- **2. Versions:** write for the newest tools (Reanimated 4, Gesture Handler 3), with a short "if your project is older" note beside each rule that differs. The skill asks for the Expo SDK or package versions first.
- **3. Haptics:** iPhone in full; Android at the basic level (standard click and tick feedback plus a fallback), with a note that richer patterns need a real-device test.
- **4. Sound:** left out. One line points to the existing chain.
- **Folder:** `master-prompts/interaction-motion/` (same place as the other new skills), not `skills/`.
- Drafting has not started.
