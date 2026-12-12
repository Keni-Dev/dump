# Component motion

One row per component: what the motion is for, a starting value, and what to avoid. Read [when not to animate](when-not-to-animate.md) first. Many components should not move at all.

## How to read the labels

- **checked**: confirmed against the original source on 2026-12-08. The source is named.
- **practitioner guidance**: advice from a named person, company or library. No study or platform standard is behind it. Use it as a starting point. It can never fail a review, and a project value with a reason wins.

**All duration ranges on this page are practitioner guidance.** Apple's Human Interface Guidelines give no millisecond values at all (Apple HIG Motion, checked 2026-12-08). Do not cite Apple for a duration. Material 3's official duration tokens could not be read: not confirmed, check before relying on it.

## General timing (practitioner guidance)

| Guidance | Whose |
|---|---|
| About 100 ms for simple feedback; 100 to 500 ms overall; over 500 ms starts to feel like a drag | Nielsen Norman Group, "Animation duration" (2020) |
| 200 to 300 ms for a large change such as a modal; a popup about 300 ms in and 200 to 250 ms out | Nielsen Norman Group (2020) |
| UI animation should generally stay under 300 ms; a 180 ms dropdown feels more responsive than a 400 ms one. Marketing pages are an exception. | Emil Kowalski, "You don't need animations" |
| 100 to 160 ms for buttons; 200 to 500 ms for modals and drawers | Emil Kowalski's review standards file |
| An exit is usually shorter than its entrance. No source gives a fixed percentage. For motion the user started, fast in and slower out can also be right. | Nielsen Norman Group; web.dev (Paul Lewis) |

Not confirmed, check before relying on it: "exits are 20% faster", "never over 1000 ms", "full-screen changes feel jarring under 300 ms". No source was found for any of them.

A spring's "duration" is a pace label, not the time it takes to stop. See [springs and conversion](springs-and-conversion.md) before comparing a spring to a millisecond budget.

## Damping (how much bounce)

| Guidance | Label |
|---|---|
| Fades and color changes use no overshoot (damping ratio 1.0). Google's Material 3 "effects" springs are all 1.0. | **checked** (AndroidX Material 3 token source, 2026-12-08) |
| Things that change position or size: Material 3 uses damping ratios from 0.6 to 0.9; SwiftUI's `.snappy` is 0.85 and `.smooth` is 1.0. | **checked** (AndroidX source; Apple docs, 2026-12-08) |
| For everyday controls use about 0.85 to 1.0. Keep anything below 0.8 for moments that are meant to be playful. | **practitioner guidance** (this library's research, built on the platform defaults above; no study of perceived feel) |
| Be careful with SwiftUI bounce above about 0.4. | **checked** (Apple WWDC23 session 10158, 2026-12-08) |

A damping ratio is not yet a spring. To write one out, pick a stiffness and work out the damping with the formula in [springs and conversion](springs-and-conversion.md), or start from a platform preset there. Any stiffness you pick yourself is practitioner guidance (yours): label it so, and show the arithmetic.

## Per component

"Spring" below means the damping guidance above. Platform APIs are in the platform files.

| Component | What the motion is for | Starting value | Avoid |
|---|---|---|---|
| Button press | Show the press was received | A small scale or opacity change, about 100 to 160 ms. **practitioner guidance** (Kowalski; NN/g "about 100 ms") | Bounce on a destructive or confirm button. Delaying the action until the animation ends. |
| Toggle / switch | Show the new state | On iPhone and Android use the system switch and leave its motion alone. A custom one: spring, damping ratio 0.85 to 1.0. **practitioner guidance** (this library) | Re-animating a system control. Playing the animation before the state has really changed. |
| Bottom sheet / drawer | Show where it came from and that it can be dragged away | Follows the finger exactly while dragged. On release, a spring with damping ratio about 0.9 to 1.0 that starts from the finger's speed. Commit or dismiss by where the release speed would carry it, not only by distance moved. **practitioner guidance** (this library's proposal). One library's choice for the web: 0.5 s with `cubic-bezier(0.32, 0.72, 0, 1)`, **checked** as Vaul's source value (2026-12-08); it is not a standard. | A fixed-length animation that cannot be caught mid-way. A visible bounce at the top. |
| Modal / dialog | Mark a change of context | 200 to 300 ms in, a little shorter out. **practitioner guidance** (NN/g) | Scaling up from nothing. Long entrances on something the user opens often. |
| Popover / dropdown / menu | Tie the menu to what opened it | Grow from the trigger: set the transform origin to the trigger's position (Radix exposes a CSS variable for it). About 150 to 250 ms. **practitioner guidance** (Kowalski, "Good vs great animations") | Growing from the centre of the screen. |
| Toast | Arrive without stealing attention; leave quietly | Slide a short way plus fade, about 200 to 300 ms in, shorter out. **practitioner guidance** (NN/g popup values). On the web use CSS transitions, not keyframes, so a new toast can redirect one already moving: keyframes restart, transitions retarget. **checked** that this is what the source says (Emil Kowalski, "Building a toast component", 2026-12-08); it is a practitioner source. | Covering the control the user just used. Motion that cannot be interrupted when toasts stack. |
| Screen-to-screen navigation | Show direction and hierarchy | Use the platform's own transition. SwiftUI zoom needs iOS 18. On the web, same-page View Transitions. See the platform files. | Custom transitions that fight the system back gesture. |
| List change (add, remove, reorder) | Show what changed and where it went | Neighbours move with a spring, damping ratio 1.0; the new or removed row fades. **practitioner guidance** (this library) | Animating every row of a long list on first load. |
| Loading | Show that work is happening | See [perceived speed](perceived-speed.md). Nothing for waits under about 0.1 s. | A spinner that flashes for an instant. Linear easing on anything except a progress or looping indicator. |
| Text and numbers | Stay readable | Change in one block. In SwiftUI, a smoother animation on the text inside a bouncy container is a practitioner tip with no Apple source: not confirmed, check before relying on it. | Bouncing text. Animating each character. |

## Interruption

- A spring that replaces another spring on the same property keeps its speed (Apple's `.spring(response:dampingFraction:)` documentation; WWDC23 10158 recommends springs as the default). **checked** 2026-12-08 for SwiftUI only.
- CSS keyframes restart when interrupted; CSS transitions retarget. **checked** as stated by Emil Kowalski (practitioner source), 2026-12-08.
- So anything the user can reverse mid-way (sheets, toggles, toasts, hover) should use a spring or a transition, not a fixed keyframe run.

## Touch-down or touch-up

Committing the action on touch-up inside the control matches Apple's standard event. Showing a pressed state on touch-down is common practice, but no Apple or Android source was found for it, nor for a "100 ms touch delay": not confirmed, check before relying on it.
