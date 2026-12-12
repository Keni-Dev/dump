# SwiftUI (iPhone)

Ask for the lowest iOS version the app supports before using this page. All rows were read from Apple's documentation and are **checked 2026-12-08** unless marked otherwise. Platform facts go out of date: re-check a row if a new iOS version has shipped since.

## What exists in which iOS version

| API | Needs | Note |
|---|---|---|
| `@Environment(\.accessibilityReduceMotion)` | iOS 13 | The app must branch on the value itself. |
| `UIFeedbackGenerator` (impact, selection, notification) | iOS 10 | The UIKit way to play haptics below iOS 17. `init()` is deprecated; use `init(view:)`. |
| Core Haptics (`CHHapticEngine`) | iOS 13 | For custom patterns. |
| A plain `withAnimation { }` starts a spring | iOS 17 cycle | Apple, WWDC23 session 10158: springs are the default animation. (The session page does not print "iOS 17"; the version is taken from the 2023 release cycle.) |
| `.smooth`, `.snappy`, `.bouncy` with `duration:` and `extraBounce:` | treat as iOS 17 | Apple's pages disagree with each other on availability. Confirm in Xcode. |
| `withAnimation(_:completionCriteria:_:completion:)` | iOS 17 | The completion runs once. |
| `PhaseAnimator`, `.phaseAnimator` | iOS 17 | Steps through a list of phases. |
| `KeyframeAnimator` | iOS 17 | |
| `.sensoryFeedback(_:trigger:)` | iOS 17 | See [haptics](haptics.md). |
| `scrollTransition`, `visualEffect`, `contentMargins` | iOS 17 | |
| `.navigationTransition(.zoom(sourceID:in:))` | iOS 18 | Also needs `.matchedTransitionSource(id:in:)` on the source view, with the same id and namespace. Documented for `NavigationStack` and sheets. |
| `SensoryFeedback.press` (touch-down feedback) | iOS 26 | Below iOS 26, touch-down feedback needs a custom gesture or a UIKit generator. |
| `GlassEffectContainer`, `glassEffectID(_:in:)` | iOS 26 | Morphs Liquid Glass shapes between states with a shared namespace. Where glass may be used is a [ui-visual-craft](../../ui-visual-craft/SKILL.md) question. |
| `NavigationTransition.crossFade` | iOS 27 | A sheet fades in in place of sliding. iOS 27 was a current-cycle API when checked: confirm in Xcode. |

## Springs

- Use the system presets where they fit. Their real values are in [springs and conversion](springs-and-conversion.md): `.smooth` has no bounce, `.snappy` has a little (0.15), `.bouncy` more (0.30).
- A spring that replaces a running spring on the same property keeps its speed, so springs are the right choice for anything the user can reverse mid-way (Apple docs for `.spring(response:dampingFraction:)`).
- The completion handler of `withAnimation` fires at the perceptual duration by default (`.logicallyComplete`), which is earlier than the moment the spring visibly stops. Do not chain work that needs the view to be fully at rest onto it without checking.

## Sequenced motion

`PhaseAnimator`, `KeyframeAnimator` and the `withAnimation` completion are all supported ways to run steps in order. Apple does not rank them. Preferring one is **practitioner guidance** (this library): use a completion for two steps, `PhaseAnimator` for a repeating or multi-step state, `KeyframeAnimator` when several properties need their own timing.

## Reduce Motion

```swift
@Environment(\.accessibilityReduceMotion) private var reduceMotion

.transition(reduceMotion ? .opacity : .move(edge: .bottom))
.animation(reduceMotion ? .easeOut(duration: 0.2) : .snappy, value: isOpen)
```

- Apple's wording: avoid large animations, especially ones that simulate depth. The system itself swaps its zoom and slide transitions for a dissolve when Reduce Motion is on.
- Replacing every spring with a cross-fade is a practitioner extension, not an Apple requirement. Apple's own evaluation criteria say not to strip all animation: keep motion that carries a status or a change of place, in a calmer form such as a dissolve, a highlight fade or a color shift.
- The 0.2 s in the example is **practitioner guidance** (a common default; no source sets it).
- Full rules are in [reduced motion](reduced-motion.md).

## Frame rate

iPhones with ProMotion change their refresh rate as they go (reported 10 to 120 Hz). An app cannot force a rate, so 8.33 ms per frame is a best case and not a budget to design against. (Limit: read through a secondary page; Apple's page was not read directly.) Frame-rate problems go to `master-prompts/performance-audit-prompt.md`.

## Not confirmed, check before relying on it

- That `KeyframeAnimator` "preserves velocity across keyframes". Not on Apple's page.
- A smoother animation scoped to text inside a bouncy container. Practitioner pattern; no Apple source; not run in a simulator.
- The "Prefer Cross-Fade Transitions" setting and its API. Apple's page could not be reached.
- Whether the SwiftUI Reduce Motion value updates live when the setting changes while the app is open.
- That Liquid Glass buttons belong only in the navigation layer (design guidance not found in the API docs read).
