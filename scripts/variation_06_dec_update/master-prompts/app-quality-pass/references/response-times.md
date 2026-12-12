# Response times: three groups, kept apart

Checked on 2026-12-11. Recheck after 2027-06-11, or sooner when a new iOS or Android version ships. Google and Apple change these numbers.

Give the owner three groups and name the kind of each number. Give only the platforms in the request. Do not mix the groups into one list of "targets".

If the problem is dropped frames or slow scrolling, stop and use `master-prompts/performance-audit-prompt.md`. This file is about what the user sees while waiting.

## Group 1: Nielsen's three limits (expert guidance)

About 0.1 second feels instant. About 1 second keeps the user's train of thought. About 10 seconds is the limit of attention. Source: [Nielsen Norman Group](https://www.nngroup.com/articles/response-times-3-important-limits/), checked 2026-12-11. They were written for desktop software and are rules of thumb, not an experiment.

The full table, with how to use each limit, is in the motion skill: [perceived speed](../../interaction-motion/references/perceived-speed.md). Link to it. Do not copy it here or into the answer.

The question to ask for each screen that loads data: **what does the user see at 0.1 second, at 1 second and at 10 seconds?**

## Group 2: the platform's own numbers (platform rule)

These are published by the platform. Name the platform each time. A number for one platform says nothing about another.

**Android** ([Android vitals](https://developer.android.com/google/play/vitals/launch-time), checked 2026-12-11)

| What | Android calls it a problem when |
|---|---|
| App start | Cold start takes 5 s or more, warm start 2 s or more, hot start 1.5 s or more ("excessive") |
| No response | The app does not answer a tap within 5 s (an "ANR") |
| Frames | A frame takes longer than 16 ms (slow) or longer than 700 ms (frozen) |

The frame numbers are for the performance audit, not for this skill's checks. They are listed so nobody mistakes 16 ms for a response-time rule.

**iPhone**

| What | Apple says | Source |
|---|---|---|
| Hangs | Apple's tools start reporting a hang when the app does not respond for more than 250 ms | [Apple docs](https://developer.apple.com/documentation/xcode/understanding-hangs-in-your-app), checked 2026-12-11 |
| Loading | Show content as soon as possible. Use a progress indicator when loading takes "more than a moment or two". No number is given. | [Apple HIG, Loading](https://developer.apple.com/design/human-interface-guidelines/loading), checked 2026-12-11 |
| Launch | No advert on the launch screen. Bring the user back to where they were. | same |

**Website** ([web.dev](https://web.dev/articles/vitals), checked 2026-12-11)

| What | "Good" means |
|---|---|
| Main content appears (LCP) | within 2.5 s |
| Response to a tap or click (INP) | 200 ms or less |
| Layout jumping (CLS) | 0.1 or less |

These are measured on real visits, at the 75th percentile: three visits in four are this good or better. Web only. They do not apply to a phone app.

## Group 3: starting defaults (practitioner guidance)

These come from Jakob Nielsen's own site ([UX Tigers](https://www.uxtigers.com/post/progress-indicators), checked 2026-12-11). They are one expert's advice, not a rule. If the app does something else for a reason, keep it.

- Show no loading indicator until about 1 second has passed.
- A spinner suits waits of about 2 to 10 seconds.
- A skeleton (a grey outline of the content) suits short loads of about 3 seconds or less. Nielsen Norman Group's own article says under 10 seconds, so the two sources differ.
- A wait over 10 seconds needs a percent-done indicator. It should never move backward.
- After about a minute, assume the user has left the screen.

## Marking a response-time check

A time is **passed** or **failed** only when someone measured it on a running app or a real page, and only against a Group 2 number. Say what device and network were used. A time read from code or guessed from watching is "not tested". Group 1 and Group 3 are not pass marks. Report them as "meets the guidance" or "slower than the guidance, here is what the user sees".

## Not confirmed, check before relying on it

- **"Under 100 ms" as a pass mark.** It is Superhuman's own goal for its own product, from the company's blog. It is not a standard and not a measurement.
- **"Under 16 ms" for Linear.** No source was found for it.
- **Apple "first frame within 400 ms".** It was said in a 2019 Apple talk. It is not in Apple's documentation pages.
- **"After 60 seconds, notify the user by push or email."** Not in the source it was credited to.
- **"The 1 second spinner delay is the Miller/Nielsen limit."** The 1 second limit is about train of thought. The spinner advice is separate, and is in Group 3.
