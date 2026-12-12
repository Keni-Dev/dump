# React Native and Expo (iPhone and Android)

Ask for the Expo SDK, or the versions of `react-native-reanimated` and `react-native-gesture-handler`, before using this page. All rows were read from Software Mansion's, Expo's or React Native's own pages and are **checked 2026-12-08** unless marked otherwise.

## Which versions a project has

Read from each Expo SDK's bundled module list. Patch releases can change these; `npx expo install` picks the right ones.

| Expo SDK | React Native | Reanimated | Gesture Handler |
|---|---|---|---|
| 53 | 0.79 | 3.17 | 2.x |
| 54 | 0.81 | 4.1, with `react-native-worklets` 0.5 | 2.x (exact version not recorded) |
| 55 | 0.83 | 4.2 | 2.30 |
| 56 | 0.85 | 4.3 | 2.31 |
| 57 | 0.86 | 4.5 | 2.32 |
| 58 | 0.88 | 4.7 | 3.3 |

So **Reanimated 4 and Gesture Handler 3 do not arrive together.** A project on SDK 54 to 57 normally has Reanimated 4 with Gesture Handler 2. Check both before writing code. SDK 55 and later require the New Architecture.

## Reanimated 4 (the default to write for)

- Works only on the New Architecture and needs the separate `react-native-worklets` package. The Babel plugin is now `react-native-worklets/plugin` (Expo's preset sets it up).
- Springs: the default is mass 4, stiffness 900, damping 120. Set `mass: 1` when using numbers written for mass 1. `duration` is perceptual; real time is 1.5 times the value. The old rest thresholds are replaced by `energyThreshold`. Details and conversion: [springs and conversion](springs-and-conversion.md).
- `useAnimatedGestureHandler` was removed. Use the Gesture Handler gesture API.
- CSS-style transitions and animations exist on `Animated` components (`transitionProperty`, `transitionDuration`, `animationName` as a keyframes object). **A transition fires when a re-render changes a style value. It does not fire when only a shared value changes.** So:
  - a simple state change (pressed, selected, shown): a CSS-style transition is enough;
  - anything driven by a gesture, by scrolling or by a shared value: `useSharedValue` + `useAnimatedStyle` + `withSpring`.
- Shared element transitions are on by default from 4.8, behind a flag in 4.2 to 4.7, need `react-native-screens` 4.28 or later on Android, and do not work on the web.

> **If your project is older (Expo SDK 53, Reanimated 3, or the old architecture):** stay on the latest Reanimated 3. It will not work with `react-native-worklets` installed. The default spring is mass 1 / stiffness 100 / damping 10, the rest thresholds still exist, `duration` is not multiplied, and there are no CSS-style transitions.

## Gesture Handler 3 (current)

- Stable; New Architecture only. Version 3.5.1 was current on 2026-12-01.
- Hooks API: `usePanGesture` and the like. Callbacks are renamed: `onStart` → `onActivate`, `onEnd` → `onDeactivate`, and `onChange` is merged into `onUpdate`.
- Combining gestures: `useCompetingGestures`, `useSimultaneousGestures`, `useExclusiveGestures`.
- Relations between gestures in different components: `simultaneousWith`, `requireToFail`, `block`, given the gesture objects directly.
- The older builder API still works in version 3, but hook gestures and builder gestures cannot be mixed in one relation.

> **If your project is older (Gesture Handler 2, which is what Expo SDK 53 to 57 ship):** use `Gesture.Pan()` and the builder API with `onStart` / `onUpdate` / `onEnd`. Combine with `Gesture.Race`, `Gesture.Simultaneous`, `Gesture.Exclusive`. Cross-component relations are `.simultaneousWithExternalGesture()`, `.requireExternalGestureToFail()`, `.blocksExternalGesture()`. The names `waitFor` and `simultaneousHandlers` belong to an even older component API; do not use them. The version 2 docs are no longer actively maintained.

Callbacks run on the UI thread when they are worklets. Inline callbacks are made into worklets by the Babel plugin; a callback defined elsewhere or wrapped in `useCallback` needs the `'worklet'` mark.

## A draggable sheet, in outline

1. A shared value holds the sheet's position. A pan gesture adds the finger's movement to it directly, with no animation, so the sheet follows the finger.
2. On release, read the gesture's speed. Decide open or closed from where that speed would carry the sheet (**practitioner guidance**, this library), then `withSpring` to that point, passing the speed as `velocity`.
3. A new touch while the spring runs simply takes over the shared value. That is the interruption check.
4. With reduced motion on, opening and closing by a button, and the settle after release, become an opacity change (see below). Dragging still moves the sheet with the finger, so keep the position tied to the shared value in both modes.

If the project uses a sheet library, read that library's notes for Reanimated 4 first. Not confirmed, check before relying on it: the claim that the removed spring options break `@gorhom/bottom-sheet`. No source was found either way.

## Reduced motion

- Every Reanimated animation defaults to `ReduceMotion.System`. When the phone's setting is on, `withTiming` and `withSpring` **jump straight to the end value**, entering and layout animations finish at once, and exiting animations and shared transitions are skipped.
- That default removes motion; it does not add a fade. For a designed replacement, set `reduceMotion: ReduceMotion.Never` on that one animation and run a short opacity change yourself when reduced motion is on. `ReduceMotion.Always` turns an animation off for everyone.
- `useReducedMotion()` (Reanimated) returns the setting as it was when the app started. It does not update.
- For a live value use React Native's `AccessibilityInfo.isReduceMotionEnabled()` (returns a promise) and `AccessibilityInfo.addEventListener('reduceMotionChanged', handler)`; remove the subscription on unmount. On Android the handler also reports true when the developer option "Transition animation scale" is set to off.
- `AccessibilityInfo.prefersCrossFadeTransitions()` is iPhone only.
- The replacement is a color or opacity change, never a blur. See [reduced motion](reduced-motion.md).

## Haptics

`expo-haptics`. See [haptics](haptics.md) for which call to use, the Android call, and when nothing plays.

## Lottie and Rive

Only the choice belongs here; the files themselves belong to the asset-creation research (`research/asset-creation/results/`). `@rive-app/react-native` is Rive's recommended runtime, needs Expo SDK 53 or later, and needs a development build; it does not run in Expo Go. Neither Rive nor Lottie follows the reduced-motion setting by itself, so check the setting and show a still frame for decoration (practitioner guidance, Yokaify).

## Not confirmed, check before relying on it

- That a Reanimated spring taken over mid-flight keeps its speed the way SwiftUI's does. Checked for SwiftUI only. Record the interruption to find out.
- The full list of `AndroidHaptics` names in `expo-haptics` (for example the toggle-off one). Read Expo's page before using a name.
- That `useAnimatedScrollHandler` needs `scrollEventThrottle={16}`. No official statement. It is a common habit.
- How `ReanimatedSwipeable` settles a swipe against vertical scrolling. Its docs page could not be opened. Test on a device.
- Whether Reanimated 4.9 is released (the docs table and the release feed disagreed). Treat 4.8 as the newest safe version.
