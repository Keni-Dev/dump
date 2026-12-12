# Perceived speed: waiting and loading

Use this when the question is "why does this feel slow?" and the answer may be feedback, not frame rate. If frames are being dropped, go to `master-prompts/performance-audit-prompt.md`.

Rows are **checked 2026-12-08** against the original source unless marked otherwise. Each study row lists its limits. Small lab studies show a direction. They do not promise a result in your app.

## Response-time limits

| Limit | What it means | Source and limits |
|---|---|---|
| About 0.1 s | Feels instant. No feedback needed beyond showing the result. | Jakob Nielsen, Nielsen Norman Group, 1993 (after Miller 1968 and Card et al. 1991). **checked.** These are limits for how fast the system answers, not animation lengths. Not a controlled experiment; written for desktop software. |
| About 1 s | The user's train of thought holds, but they notice the wait. | same |
| About 10 s | The limit of attention. Past this, show progress with a percent-done indicator. | same |

"Show some feedback once a wait passes about 1 s" is a fair reading of these limits. It is not a sentence in the source, so state it as practitioner guidance.

Practical use (practitioner guidance, this library):

- Under 0.1 s: show nothing extra.
- 0.1 to 1 s: a pressed state or a small inline indicator at most. Do not flash a full-screen loader.
- 1 to 10 s: a visible activity indicator or placeholder content.
- Over 10 s: real progress, and a way to cancel or leave.

## Progress bars

| Finding | Source and limits |
|---|---|
| A bar with stripes ("ribbing") that move backward was preferred over still or forward-moving stripes, and made the wait feel shorter. Backward and slowing down did best. | Harrison, Yeo and Hudson, CHI 2010. **checked.** 16 participants, average age 22; bars of 5 s and 15 s only; compared with one solid Mac-style bar. Needs a visibly striped bar. Flat bars and skeleton screens were not tested. |
| The size of that effect: a 5 s solid bar felt as long as a 5.61 s striped one (about 12%), and a 15 s one as long as 16.75 s (about 11%). | same. It was measured as "feels equal to", not as a general cut in perceived time. Do not write "progress bars feel 11% faster". |
| Bars that move at a constant speed or speed up were judged shorter than bars that slow down or use elastic or curved pacing. | Wang, Kang and Rau, arXiv 2211.13909 (2022). **checked.** A preprint; 20 students; 5 s bars only. Its link between blink rate and perceived time is weak (r = −0.27); do not use blink rate for anything. |

This second finding is often credited to Harrison's work. It is not from the CHI 2010 paper.

Practical use (practitioner guidance, this library): a determinate bar should not slow down toward the end. A striped bar can move its stripes backward. Neither is worth a redesign by itself.

## Optimistic updates

Showing the result at once and confirming with the server afterwards makes an action feel instant (it stays inside the 0.1 s limit). **practitioner guidance** (common practice; no study was checked for it). Use it only when:

- the action nearly always succeeds;
- it can be undone on screen if the server says no, with a clear message;
- it is not destructive, not a payment and not a legal step. For those, wait for the real answer and show honest progress.

A toggle is the usual case: flip it at once, and flip it back with an explanation if saving fails. Never show a success message or play a success haptic before the success is real.

## Loading indicators

- Skeleton screens, shimmer, spinners: no comparative study was checked here. Choosing between them is practitioner guidance. Keep the layout stable so content does not jump when it arrives.
- Under WCAG 2.2.2, a loading animation that starts by itself, runs for more than five seconds and sits beside other content needs a way to pause, stop or hide it, unless it is essential. See [reduced motion](reduced-motion.md).
- With reduced motion on, a loading indicator may keep moving in a calmer form, because it carries status. On Android, looping animations can freeze when the system animation scale is 0, so check loaders there.

## Distance and size

- Time to point at a target grows with the logarithm of distance over size (Fitts' law). Time to steer through a narrow path grows in a straight line with length over width (steering law; Accot and Zhai, CHI 1997). **checked** through a secondary reading of the original.
- Practical use: nested menus and narrow drag tracks are slower than they look. Make the path wide or short. Touch sizes belong to [ui-visual-craft](../../ui-visual-craft/SKILL.md).

## Not confirmed, check before relying on it

- Interactive loading animations beat passive ones (Hohenstein et al., CHI 2016). The paper exists; its text could not be opened, so sample size and effect size are unknown. Direction only.
- Music with fewer elements makes a 5 s wait feel shorter (Harada and Komatsu, 2025). Only an abstract was read. Sound is out of scope here anyway.
- "Fast-then-slow progress keeps people on long tasks" (Conrad et al., 2010) and its "5 to 7 minute" detail. The paper was not opened.
- "Motor performance drops 0.8% per year of age." One uncited sentence in a blog post.
- "Over 300 ms is laggy" credited to Google's RAIL. RAIL says respond within 100 ms, and RAIL has been replaced by Core Web Vitals.
- A "100 ms touch delay" that touch-down feedback is meant to hide.
