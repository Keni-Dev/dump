# When not to animate

Go through this list before adding any motion. The output of every build or review includes a short "do not animate" list for the screen in hand, with the reason for each line.

Labels: **checked** means the source says it and was read on 2026-12-08. **practitioner guidance** means a named person's advice, or this library's own judgement. Most of this list is guidance, so it produces questions and suggestions, not failures.

## The list

| Do not animate | Why | Label |
|---|---|---|
| Things the user does many times a day (opening a menu they use all the time, typing, switching tabs, moving through a list with the keyboard) | Apple's HIG Motion says to avoid adding motion to interactions that happen often. A delay that is charming once is a tax the hundredth time. | **checked** (Apple HIG Motion) for the principle; which actions count as frequent is a judgement |
| Anything where the motion would be the only sign of something important | Apple's HIG Motion: do not use motion as the only way to convey important information. People with reduced motion on would miss it. | **checked** (Apple HIG Motion) |
| Destructive and confirm buttons ("Delete account", "Pay") with bounce or playful overshoot | Playfulness on a serious action sends the wrong signal. Use a plain press state. | **practitioner guidance** (this library) |
| Text and numbers the user is reading or comparing | Moving text cannot be read. Change it in one block. Whole-block changes are better than per-character ones (the kit's visual-craft file). | **practitioner guidance** (the kit; this library) |
| Live readouts: balances, timers, prices, measurements | A spring on a number shows values that were never true on the way. | **practitioner guidance** (this library; no study was found for it) |
| Error messages, with shake or wobble as the only signal | Pair or replace with color and text. With reduced motion on, the shake goes away entirely. | **practitioner guidance** (follows from the Apple rule above) |
| Motion that makes the user wait before they can act | Apple's HIG Motion: let people cancel motion; aim for brevity. The action should work at once, and the animation should be interruptible. | **checked** (Apple HIG Motion) for the principle |
| A full-screen loader for a wait shorter than about a second | Under about 0.1 s nothing is needed; up to 1 s a full loader only flashes. See [perceived speed](perceived-speed.md). | **practitioner guidance** (a reading of Nielsen's limits) |
| System controls and system transitions (the platform switch, the back swipe, the standard sheet) | They already move the way the platform's users expect. Re-animating them makes the app feel foreign. | **practitioner guidance** (this library) |
| Every row of a long list on first load | It delays the content and repeats on every visit. | **practitioner guidance** (this library) |
| Anything that plays by itself for more than five seconds beside other content, without a pause, stop or hide control | WCAG 2.2.2, Level A. | **checked** (W3C) |
| Anything that flashes more than three times in a second | WCAG 2.3.1, Level A. A real safety limit. | **checked** (W3C) |
| Layout properties on the web (`width`, `height`, `margin`, `top`, `left`) | They make the browser lay the page out again every frame. Use `transform` and `opacity`. | **checked** (web.dev) |
| An interface that is slow for another reason | Motion does not fix dropped frames or a slow server. Send it to `master-prompts/performance-audit-prompt.md`. | **practitioner guidance** (this library) |
| "Everything, a little" | Emil Kowalski's "You don't need animations": motion should have a job. If nobody can say what a given motion tells the user, leave it out. | **practitioner guidance** (Emil Kowalski) |

## The question to ask for each proposed motion

What does it tell the user that they would not know without it?

Good answers: where this came from; where that went; that the press was received; that work is going on; that two things are the same object in two places.

Weak answers: "it feels premium", "it makes the app feel alive", "other apps do it". These are reasons to stop and ask which one moment matters, not reasons to animate.

## When the brand wants more

The brand's motion personality and its two or three signature moments are chosen in the v2 chain and recorded in the project's `emotional_spec.md`. Signature moments are meant to be rare: a finished task, a milestone, the first run. They are the place for bounce and play. This list still applies around them, and a signature moment still needs a reduced-motion version.

## When a reference shows the opposite

A recording of a well-known app animating a frequent action shows that the app does it. It does not show that it helps, and it does not override a checked line above. Record the reference, say what it does, and keep the rule. See [reference search](reference-search.md).
