# Springs and conversion between platforms

Use this when a spring has to feel the same in SwiftUI, Material / Compose, React Native (Reanimated) or on the web. All rows are **checked 2026-12-08** unless marked otherwise.

## The three numbers behind every spring

- **mass** (m), **stiffness** (k), **damping** (c).
- **Damping ratio** = c / (2 × √(k × m)). 1.0 means no overshoot (critically damped). Below 1.0 it overshoots. 0 never stops.
- **Natural period** = 2π × √(m / k). This is a pace, not the time to stop.

Two springs feel the same when mass, stiffness and damping are the same. Copying stiffness and damping while the mass differs gives a different spring.

## SwiftUI: duration and bounce

Source: Apple docs for `Spring`, WWDC23 session 10158, and a run of the `Spring` type on the Swift toolchain.

- Mass is 1. Stiffness = (2π / duration)².
- Damping ratio = 1 − bounce, for bounce from 0 to 1. Bounce 0 is critically damped. Bounce 1 never stops. Negative bounce is overdamped: damping ratio = 1 / (1 + bounce).
- Damping c = 4π × (1 − bounce) / duration, for bounce ≥ 0.
- The older call `.spring(response:dampingFraction:)`: response equals duration, and dampingFraction is the damping ratio, so bounce = 1 − dampingFraction. Defaults 0.5 and 0.825. (Limit: Apple's text is thin; the match was confirmed by running the type.)

| Preset | duration | bounce | damping ratio | stiffness | damping (mass 1) |
|---|---|---|---|---|---|
| `.smooth` | 0.5 s | 0 | 1.00 | 157.9 | 25.13 |
| `.snappy` | 0.5 s | 0.15 | 0.85 | 157.9 | 21.36 |
| `.bouncy` | 0.5 s | 0.30 | 0.70 | 157.9 | 17.59 |

`.snappy` is not zero-bounce. For no overshoot use `.smooth` or `.snappy(extraBounce: -0.15)`. (Limit: the 0.5 s default was read from the runtime, not a documentation sentence.)

**"Duration" is not the time it takes.** Apple calls it a perceptual duration. Measured settling times at duration 0.5 s: `.smooth` about 0.80 s, `.snappy` about 0.88 s, `.bouncy` about 1.04 s. (Limit: uses Apple's default stopping threshold; another threshold moves the number.) So do not compare a spring's duration with a millisecond budget.

## Material 3 / Compose tokens

Source: Google's AndroidX source (`StandardMotionTokens`, `ExpressiveMotionTokens`). Compose springs take stiffness and damping ratio and have no mass setting, so treat them as mass 1.

| Token | stiffness | damping ratio |
|---|---|---|
| Standard spatial, default | 700 | 0.9 |
| Standard spatial, fast | 1400 | 0.9 |
| Standard spatial, slow | 300 | 0.9 |
| Expressive spatial, default | 380 | 0.8 |
| Expressive spatial, fast | 800 | 0.6 |
| Expressive spatial, slow | 200 | 0.8 |
| Effects (color, opacity), default / fast / slow, both schemes | 1600 / 3800 / 800 | 1.0 |

"Spatial" is for position and size. "Effects" is for color and opacity and never overshoots. Damping ratio 0.2 is Compose's "very bouncy" preset; it is not a minimum and not Material guidance.

## Reanimated 4 (React Native)

Source: Software Mansion docs (`withSpring`, migration guide) and the package source.

- **The default spring is mass 4, stiffness 900, damping 120** (damping ratio 1.0). Any stiffness and damping written for mass 1 **must set `mass: 1`**, or the result is a different spring.
- `withSpring` has two modes that cannot be mixed: physical (`mass`, `stiffness`, `damping`) or `duration` with `dampingRatio`.
- In duration mode the value is perceptual. **The real time is 1.5 times the `duration` value.** Default: 550 ms, damping ratio 1.
- The old stop settings `restDisplacementThreshold` and `restSpeedThreshold` are gone. One `energyThreshold` replaces them. Remove the old ones; do not carry them over.
- Built-in presets exist: Gentle, Snappy (overshoot clamped) and Wiggly.

> **If your project is older (Reanimated 3, Expo SDK 53 or the old architecture):** the default spring is mass 1, stiffness 100, damping 10 (damping ratio 0.5, visibly bouncy). Duration mode default was 1333 ms with damping ratio 0.5, and duration was not multiplied by 1.5. The rest thresholds still exist. When moving from 3 to 4, divide old `duration` values by 1.5 to keep the timing. The old defaults can be imported in version 4 as `Reanimated3DefaultSpringConfig`.

## Web

- CSS `linear()` can draw a spring curve, but it has a fixed length and cannot take the speed of a finger or pointer. For dragging and release-with-speed, use a JavaScript spring (for example the Motion library), which takes stiffness, damping and mass. **practitioner guidance** (no standard says it; Motion's docs describe the physical options).
- See [platform web](platform-web.md) for support.

## How to convert

1. Write the source spring as mass 1, stiffness, damping ratio.
2. SwiftUI: duration = 2π / √stiffness; bounce = 1 − damping ratio.
3. Compose: stiffness and damping ratio as they are.
4. Reanimated 4 and JavaScript springs: `mass: 1`, `stiffness`, `damping` = 2 × damping ratio × √stiffness.
5. If the source has a mass other than 1, pass that mass where the platform allows it (Reanimated, Motion). SwiftUI's duration and bounce form and Compose cannot take it; divide stiffness and damping by the mass first, which gives the same motion at mass 1.
6. Compare by recording both, not by reading numbers.

Not confirmed, check before relying on it: that Reanimated's `duration` + `dampingRatio` mode gives the same curve as SwiftUI's `duration` + `bounce` for equal numbers. Convert through the physical values instead.

## Worked example

Material 3 Expressive spatial default: stiffness 380, damping ratio 0.8.

- SwiftUI: duration = 2π / √380 = 0.322 s; bounce = 0.2. `Spring(duration: 0.32, bounce: 0.2)`.
- Reanimated 4: damping = 2 × 0.8 × √380 = 31.19. `withSpring(to, { mass: 1, stiffness: 380, damping: 31.19 })`.
- The mistake to avoid: `{ stiffness: 380, damping: 31.19 }` with no mass. Reanimated 4 then uses mass 4, and the damping ratio becomes 31.19 / (2 × √(380 × 4)) = 0.4, which is very bouncy.

## Known wrong labels in the older brand-feel file

`master-prompts/v2/02_emotional_spec.md` labels its spring profiles with times. Checked by calculation (time to come within 2% of the target; the 2% is this research's choice):

| Profile | Label there | Calculated |
|---|---|---|
| Snappy 220 / 25 / mass 1 | about 250 ms | about 280 ms to settle; holds |
| Soft 140 / 18 / mass 1 | about 400 ms | about 475 ms |
| Bold 120 / 22 / mass 1.2 | about 500 ms | about 490 ms; holds |
| Subtle 380 / 38 / mass 1 | about 150 ms | about 285 to 320 ms; the label is about twice too short. It is also not a published Apple value. |

The draft `02_emotional_spec.draft.md` corrects the last one. If a project's `emotional_spec.md` carries these profiles, use its stiffness and damping as given, with the mass written out, and report the label.

Not confirmed, check before relying on it: the "Learn UI snappy 420 / 30 / mass 0.6" spring. Its source page could not be found.
