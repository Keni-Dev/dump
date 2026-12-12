# Reduced motion

Some people get dizzy or sick from movement on screen, and turn on a setting that asks apps to calm down. This page says what the rules are, how each platform tells you, and what to show in place of the movement. Rows are **checked 2026-12-08** against W3C, Apple, Android or MDN pages unless marked otherwise.

## The one rule to remember

**The replacement for movement is a change of color or opacity. Never a blur.**

WCAG defines "motion animation" as added steps that create the illusion of movement or a smooth transition. Changes of color and opacity are left out of that definition, because they do not change the size, shape or position of anything. Blurring is not left out: W3C's page for 2.3.3 carries a correction saying the definition was changed "to not exclude blurring". Apple's own criteria also list animated blur among the effects to turn off. So a blur-in, a blur cross-fade or an animated background blur is still motion.

## The standards

| Rule | Level | What it says |
|---|---|---|
| WCAG 2.3.3 Animation from Interactions | AAA | Motion animation started by an interaction can be turned off, unless it is essential. Following the system setting counts (techniques C39 and SCR40). So does an in-page or in-app control. |
| WCAG 2.2.2 Pause, Stop, Hide | A | Anything that moves, blinks or scrolls, **starts by itself, lasts more than five seconds and sits beside other content** needs a way to pause, stop or hide it, unless it is essential. |
| WCAG 2.3.1 Three Flashes or Below Threshold | A | Nothing flashes more than three times in any one second, unless the flash is below the general and red flash thresholds. |
| WCAG 2.3.2 Three Flashes | AAA | No more than three flashes in one second, with no threshold exception. |

What follows from them:

- 2.3.3 is Level AAA. It is good practice and this skill treats it as a required check, but do not write that the law or "WCAG AA" demands it.
- "Essential" means removing the motion would change the information or what the thing does, and there is no other way to do it. (That decoration is never essential is a fair reading, not W3C's sentence.)
- **Following the system setting does not satisfy 2.2.2.** That rule needs a control the user can reach on the page. An autoplaying carousel, a looping background or a long loader beside content needs a pause, stop or hide control as well. (W3C does not say this in one sentence; it follows from the rule asking for a mechanism and from none of its techniques being a media query.)
- The reduced-motion setting does not make flashing safe. Flash limits apply always.
- The test for one component (from technique C39): turn the setting on, trigger the interaction, and check that the motion is either essential or gone.

## How each platform tells you

| Platform | Signal | Note |
|---|---|---|
| Web | `@media (prefers-reduced-motion: reduce)`; in JavaScript `matchMedia(...)` with a `change` listener | Baseline Widely available since January 2020. |
| SwiftUI | `@Environment(\.accessibilityReduceMotion)` | iOS 13. The app must branch on it. |
| React Native | `AccessibilityInfo.isReduceMotionEnabled()` and the `reduceMotionChanged` event | Live. Reanimated's `useReducedMotion()` is read once at app start. |
| Reanimated | every animation defaults to `ReduceMotion.System` | With the setting on, animations jump to the end. See [platform React Native](platform-react-native.md). |
| Android | the animator duration scale: `ValueAnimator.areAnimatorsEnabled()`, `getDurationScale()`; in Compose, `MotionDurationScale` | Android has no API named "reduce motion". The scale is the signal. `areAnimatorsEnabled()` is also false when Battery Saver is on. At scale 0 animations end at once and looping ones may freeze, so check loaders. |

## What to show instead

Apple's evaluation criteria for the App Store's Reduced Motion label are the clearest list (Apple, App Store Connect help):

- **Turn off or change:** fake depth (parallax, animated blur, depth-of-field), movement on several axes at once, layers moving at different speeds, spinning and vortex effects.
- **Keep, in a calmer form:** motion that tells the user something, such as a status change or where an item went. Replace it with a dissolve, a highlight fade or a color shift.
- **Do not strip everything.** Apple's words: "don't remove or modify all animations prematurely".
- Purely decorative motion may simply stop.

| Normal motion | With reduced motion on |
|---|---|
| Sheet, drawer or modal slides or scales in | Appears with a short opacity change |
| Screen pushes sideways or zooms | Cross-fade (the system does this itself on iPhone) |
| Toast slides in | Opacity change in place |
| Item flies to a new place | Fades out there, fades in here; or a brief highlight where it landed |
| Bounce, wobble, shake to signal an error | A color change and the error text |
| Parallax, moving backgrounds | Still |
| Decorative Lottie or Rive | A still frame |
| Loading spinner or progress | May stay, in a calm form. It carries status. |
| Dragging a sheet with the finger | Stays. The user is moving it directly. Only the release animation changes. |
| Any of the above | **Never a blur** |

A short opacity change is commonly about 0.2 s. That number is **practitioner guidance**; no source sets it.

A shorter slide is still a slide. Cutting the distance but keeping the movement probably does not count as turning it off under 2.3.3 (this is a reading of the definition; W3C does not address it): not confirmed, check before relying on it. Prefer the opacity change.

## An in-app switch

- Allowed and sensible, not required. WCAG 2.3.3 accepts a user control. Apple accepts an in-app setting that gives the same or finer control, and recommends but does not require reading the system setting.
- Combine the two so that motion is reduced when **either** the system setting **or** the app's switch is on. The app's switch can add calm; it can never cancel the system setting. (**practitioner guidance**; a design choice, not a standard.)

## Lottie, Rive and other players

Neither follows the setting by itself (practitioner source: Yokaify). Check the setting, listen for changes, and show a still frame for decoration. A meaningful animation such as a loader can stay in a calm form.

## Haptics are separate

Reduced motion is not a reason to turn haptics off. See [haptics](haptics.md).

## Audit steps (the reduced-motion route)

1. List every moving thing on the screen, including loaders and anything that plays by itself.
2. For each: is it essential, meaningful or decorative?
3. Check the code reads the platform signal, and reads it live where the platform allows.
4. Turn the setting on in the running app and trigger each one. Record it. Expected: essential stays, meaningful becomes a color or opacity change, decorative stops.
5. Check no replacement uses blur, and nothing autoplaying over five seconds lacks a control.
6. Anything not run on a device or in a browser is **not tested**, with the steps.

Where the setting is: iPhone, Settings → Accessibility → Motion → Reduce Motion. Android, Settings → Accessibility → Remove animations (the exact name varies by maker), or Developer options → animator duration scale off.

## Not confirmed, check before relying on it

- That Android's "Remove animations" setting sets the animator scale to 0. Community sources only.
- That Material 3 Expressive collapses springs to zero under reduced motion. That sentence comes from an unofficial library, not from Google.
- The iPhone "Prefer Cross-Fade Transitions" setting. Apple's page could not be reached.
