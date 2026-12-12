# Haptics (touch feedback)

Scope decided by the owner: iPhone in full; Android at the basic level (the standard click and tick feedback, plus a fallback). Richer Android patterns need a real-device test and are not designed here. Rows are **checked 2026-12-08** unless marked otherwise.

The brand's haptic posture (rich, minimal or off) and its signature haptic moments are chosen in the v2 chain (`master-prompts/v2/02_emotional_spec.md`, section "5. Haptic"). Read the project's `emotional_spec.md` if it exists and follow it.

## Rules that hold on every platform

| Rule | Source |
|---|---|
| A haptic never carries meaning alone. Pair it with something visible. | Apple HIG, "Playing haptics": haptics complement visual and audio feedback |
| Use each system pattern for the meaning it was given. Do not pick one because it feels stronger. | Apple HIG |
| Match the strength and sharpness of the haptic to the animation it goes with. | Apple HIG |
| Let people turn haptics off and still use the app. Offer an in-app setting. | Apple HIG |
| Reduce Motion does not mean "turn haptics off". Apple suggests haptics and sound as alternatives to motion. Gate haptics on the haptics setting and the app's own switch. | Apple HIG Motion; Android haptics docs |
| Never assume a haptic played. Some devices have no haptic hardware, and settings can silence it. | Apple Core Haptics docs; Expo docs; Android docs |

(Limit: Apple's haptics page was read through Apple's data endpoint, not in a browser. Open the page before quoting it word for word.)

## Choose by meaning, not by strength

| Moment | iPhone pattern |
|---|---|
| A value changes as the user moves through options (picker, segmented control, toggle) | selection |
| Something lands, snaps or collides (a sheet reaching a stop, a drag snapping into place) | impact, with a weight (light, medium, heavy) that matches how big the visual movement is |
| A task finished, or failed, or needs care | notification: success, warning or error |
| A value steps up or down | increase / decrease |

"Notification" is a kind of outcome, not a strength level. The older mapping "light = selection, medium = impact, heavy = notification" is wrong and must not be used.

## iPhone, SwiftUI

- iOS 17 and later: `.sensoryFeedback(.success, trigger: value)`. Documented kinds: success, warning, error, selection, impact (with weight or flexibility), increase, decrease, start, stop, alignment, levelChange, pathComplete.
- Touch-down and touch-up feedback (`SensoryFeedback.press`, `release`) need iOS 26.
- Below iOS 17: `UIImpactFeedbackGenerator`, `UISelectionFeedbackGenerator`, `UINotificationFeedbackGenerator` (iOS 10 and later). Call `prepare()` shortly before the haptic is needed.
- Custom patterns: Core Haptics (iOS 13), with short "transient" taps and sustained "continuous" events, each with intensity and sharpness. Check `CHHapticEngine.capabilitiesForHardware().supportsHaptics` first, and handle the engine's reset and stopped handlers. Custom patterns are a signature-moment tool; the choice to have one belongs to the v2 chain.
- **Devices with no haptics:** Apple names iPad, iPod touch and Apple Vision Pro. The visible change must be enough by itself there.

## React Native / Expo: `expo-haptics`

| Call | What it is |
|---|---|
| `Haptics.selectionAsync()` | selection |
| `Haptics.impactAsync(style)` | Light, Medium (default), Heavy, Rigid, Soft |
| `Haptics.notificationAsync(type)` | Success (default), Warning, Error |
| `Haptics.performAndroidHapticsAsync(AndroidHaptics.X)` | Android only: Confirm, Reject, Toggle_On and others. Expo's docs prefer it on Android over the impact and notification calls, which are imitated with the vibration motor there. It needs no vibrate permission. |

Presets only; no custom patterns.

**On iPhone nothing plays when:** Low Power Mode is on, the user has turned off the Taptic Engine, the camera is active, or dictation is active (Expo docs). So the answer always includes the visible change, and a review never says "the haptic confirms it".

Typical use:

```ts
if (Platform.OS === 'android') {
  Haptics.performAndroidHapticsAsync(Haptics.AndroidHaptics.Toggle_On);
} else {
  Haptics.selectionAsync();
}
```

## Android, basic level

- Use the system's ready-made feedback: `View.performHapticFeedback` with `HapticFeedbackConstants` such as `CONFIRM` (short and light) and `REJECT` (stronger). It needs no vibrate permission, follows the user's system "Touch feedback" setting, and needs no fallback code. The only concern is which Android version added each constant (Android developers, haptics guides).
- **Fallback:** if a constant is not available on the device's Android version, or the device has no motor, nothing plays. The visible state change is the fallback. Do not add a raw vibration as a stand-in.
- Android has no setting called "reduce motion" that affects haptics. Haptics follow the Touch feedback setting.
- **Android haptics differ a lot between phones.** Any Android haptic in an answer is marked **not tested** until it has been felt on at least one real device, and the answer says so.

### Richer Android patterns: not designed here

`VibrationEffect.Composition` (Android 11, API 30) builds patterns from primitives (CLICK, TICK, LOW_TICK, THUD, SPIN, QUICK_RISE, SLOW_RISE, QUICK_FALL). It has **no fallback: if one primitive is not supported, the whole effect plays nothing.** Checking support per primitive is only reliable from Android 12 (API 31). It also needs the vibrate permission. Android 16 adds a newer builder with automatic fallback. If the owner wants a rich pattern, say plainly that it needs a real-device test on the phones that matter, and list it as not tested.

## Not confirmed, check before relying on it

- That iPhone app haptics follow the "System Haptics" switch in Settings. No Apple page says so. Needs a device test.
- That the first haptic lags about 150 ms without `prepare()`. Not on Apple's page.
- The Android version that added each `HapticFeedbackConstants` value and each composition primitive. The pages did not show it. Read the API reference before choosing one.
- A Material 3 `Modifier.haptic`. No source found.
- Which iOS version added each `sensoryFeedback` kind. Apple lists the type as iOS 17 and gives no per-kind version (except press and release, iOS 26).
