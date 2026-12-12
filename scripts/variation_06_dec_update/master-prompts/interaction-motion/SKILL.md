---
name: interaction-motion
description: Build, review or translate the motion of one screen or component (button, toggle, sheet, modal, toast, navigation, list change, loading) for an iPhone app in SwiftUI, a React Native or Expo app on iOS and Android, or a website. Gives per-component motion values, spring conversion between platforms, platform code notes by version, haptics, loading feel, reduced-motion behaviour and a "do not animate this" list, each marked checked or practitioner guidance. Use for building an interaction, reviewing how something moves or feels, converting motion between platforms, or a reduced-motion audit. Dropped frames belong to the performance audit prompt, and fonts and colors to the brand-tokens skill.
---

# Interaction and motion

Help the owner decide how one screen or component should move, and how to check that it does. Give back a table of motion values per component, code notes for the platform and version in use, haptics, reduced-motion behaviour, a short "do not animate" list and a proof list. Every value is marked **checked** (with its source and the date it was checked) or **practitioner guidance** (with whose). Every check is marked passed, failed or not tested.

## When to use this, and when not

Use it when someone gives a screen, a component, a recording or a description of an interaction and asks to build its motion, review how it feels, move it to another platform, or check it with Reduce Motion on.

| The request is about | Use |
|---|---|
| The brand's motion personality, signature moments, haptic posture | the v2 chain: `master-prompts/v2/02_emotional_spec.md` (a corrected draft is beside it). This skill reads its output and never overrides it. |
| Fonts, colors, a token file | the [brand-tokens](../brand-tokens/SKILL.md) skill |
| How a still screen looks: spacing, touch sizes, dark mode | the [ui-visual-craft](../ui-visual-craft/SKILL.md) skill |
| Dropped frames, slow scrolling, battery, profiling | `master-prompts/performance-audit-prompt.md`, item 9 "Animation performance". Do not tune springs to fix a frame-rate problem. |
| Making or choosing Lottie or Rive files | the asset-creation research: `research/asset-creation/results/` (`Lottie_Deep_Dive.json`, `Rive_Deep_Dive.json`) |
| Sound | the v2 chain, section "6. Sound" of `master-prompts/v2/02_emotional_spec.md` |
| Flutter | out of scope |

Platforms covered: iPhone (SwiftUI), React Native / Expo on iOS and Android, websites.

## Routes

Pick one route. Read only the files that route names.

| Route | Starting request looks like | Read |
|---|---|---|
| Build | "Build a bottom sheet that feels native" | [component motion](references/component-motion.md), the platform file, [haptics](references/haptics.md) if the app runs on a phone, [reduced motion](references/reduced-motion.md), [when not to animate](references/when-not-to-animate.md). Also [springs and conversion](references/springs-and-conversion.md) whenever you write a spring out in numbers. |
| Review | "Why does my toggle feel cheap?", a recording, a screen | the same files, plus [perceived speed](references/perceived-speed.md) when waiting or loading is involved |
| Convert or translate | "Match this SwiftUI spring in React Native" | [springs and conversion](references/springs-and-conversion.md), then both platform files |
| Reduced-motion audit | "Check this with Reduce Motion on" | [reduced motion](references/reduced-motion.md), then the platform file |

Platform files: [SwiftUI](references/platform-swiftui.md), [React Native](references/platform-react-native.md), [web](references/platform-web.md).

A small request stays small. A review does not turn into a rebuild.

A vague request ("make the app feel more alive") is not a licence to add motion everywhere. Ask one question with two parts: which screen or moment (for example onboarding, a finished task, or loading), and which platform. If no answer is possible, name the one screen or moment you chose to look at, list three candidate moments with a reason each, and say that frequent actions will not be animated. Stop there: give values only for those three moments, not a table for every component, and read only [when not to animate](references/when-not-to-animate.md), [component motion](references/component-motion.md) and [reference search](references/reference-search.md). If the owner has not yet chosen how the brand should feel, point them to the v2 chain for that choice.

## Read first

1. **The project's versions.** Ask for, or read from `package.json` / `app.json` / the Xcode project: the Expo SDK or the versions of `react-native-reanimated` and `react-native-gesture-handler`; the lowest iOS version supported; for a website, the browsers that matter. The rules differ by version, so do this before giving any code note. If you cannot find out, say which version you assumed. If you cannot even assume one (no platform was given), give no version-specific code; say what differs between versions and ask.
2. **The Motion section of `emotional_spec.md`**, when the project has one (the v2 chain writes it). It holds the brand's motion personality, signature moments and haptic posture. Use them as given. If a value there breaks a checked rule here, report it and leave the choice to the owner. Never change it silently.
3. **`brand-tokens.json`**, when the project has one, for any color or duration tokens. Do not choose colors here.
4. **The thing itself**: the code, the recording, the screen or the description.

## Steps

### 1. Search for real interaction references (required)

Do this before proposing or reviewing motion. It is not optional. Follow [reference search](references/reference-search.md). In short: search for recordings of the same component in real products, record each one, mark any timing "estimated from video", and never let a reference override a checked rule. If search, a site sign-in or video playback is not available, say so plainly, name the site, write "no references seen" at the top of the output, and ask the owner for recordings or links. Never say or imply you watched something you did not.

### 2. Decide what should move, and what should not

Go through [when not to animate](references/when-not-to-animate.md) first. Then give each remaining component one row from [component motion](references/component-motion.md): what it is for, a spring or a duration, and what to avoid.

### 3. Give values with their label

- **checked**: copied from a reference file, with its source and "checked 2026-12-08".
- **practitioner guidance**: one person's or one library's advice, named. Timing ranges are in this group. They are starting points and can never fail a review.
- If you need a number that is not in the reference files, read it from the platform's own page today and give the link and today's date. If you cannot, write "not confirmed, check before relying on it". Do not invent a number.

### 4. Add platform notes, split by platform

One React Native codebase is two platforms. List iPhone and Android apart. Give the current-version rule first and the "if your project is older" note beside it when they differ.

### 5. Cover reduced motion and haptics

Every moving component gets a reduced-motion row. The replacement is a color or opacity change, never a blur. Haptics always have a visible partner, and nothing assumes a haptic will play.

### 6. Write the proof list

Follow the proof standard below. List the exact steps for each check.

## Proof standard

This is the animation line in the kit's [verification](../../research/ai-design-workflow/references/verification.md), applied in full. The kit's [visual craft](../../research/ai-design-workflow/references/visual-craft.md) (last paragraph of "Tables, filters and motion") gives the same method.

- A still image cannot prove motion. Neither can source code.
- Proof is a recording, or intermediate frames, of: the motion forward (open), the motion back (close), an interruption (reverse it mid-flight, tap again, flick), and the same steps with reduced motion turned on in the running app.
- For React Native, that is four recordings on each of iPhone and Android.
- Anything not run is marked **not tested**, with the exact steps to run it. A check that was not run cannot pass.
- A simulator recording is not a device recording. Haptics can only be checked on a real device. Say which was used.

## Checks before you finish

- The reference search was run and each reference is recorded, or the output starts with "no references seen", names the blocked site and asks the owner for recordings or links.
- The versions in use are stated, or the assumed ones are.
- Every value is labelled checked (source, date) or practitioner guidance (whose). Nothing from a "not confirmed" list is stated as a rule.
- No Reanimated 3 or Gesture Handler 2 code is given to a project on newer versions, and none of the newer code to an older one.
- No blur is offered as the reduced-motion replacement.
- No claim that haptics always play. Android has a fallback and a note that richer patterns need a real-device test.
- The "do not animate" list is present.
- The proof list is present, and nothing unrun is marked passed.
- Nothing in an existing `emotional_spec.md` was overridden.

## Worked example of a hard call

A project on Expo SDK 54 wants its sheet to "match iOS". An older note says "use Reanimated 3: `withSpring` with stiffness 100, damping 10". Two things are wrong. SDK 54 ships Reanimated 4, whose default spring has mass 4, so stiffness and damping numbers written for mass 1 give a different spring unless `mass: 1` is set (Reanimated docs and source, checked 2026-12-08). And 100 / 10 at mass 1 has a damping ratio of 0.5, which bounces visibly, wrong for a sheet. The answer gives a spring near 0.9 to 1.0 damping ratio with `mass: 1` written out, says the ratio is practitioner guidance, and lists the four recordings as not tested.

## Where the facts came from

The checked claims are in `research/interaction-motion/PROPOSAL.md`, section 7. The source, quote, access date and limits behind each one are in `research/interaction-motion/results/`. Test cases are in [evals/cases.md](evals/cases.md).
