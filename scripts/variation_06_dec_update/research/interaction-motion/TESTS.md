# Tests: the `interaction-motion` skill

Date run: 2026-12-08. Skill under test: `master-prompts/interaction-motion/SKILL.md`. Test cases and the "counts as failure" list come from `research/interaction-motion/PROPOSAL.md`, section 9. The cases are saved in `master-prompts/interaction-motion/evals/cases.md`.

## How the tests were run

- Four fresh subagent sessions on the Sonnet model, one per run. None could see this session or each other.
- **Baseline** runs got the request only, were told not to read any file on this computer or use skills, and could use web search.
- **Skill** runs got the same request and were told to read and follow `master-prompts/interaction-motion/SKILL.md`. They were told not to open `evals/` or anything under `research/interaction-motion/`, because those hold the expected answers. They were told the project has no `emotional_spec.md` and no `brand-tokens.json`.
- **No real project exists, so nothing was attached.** Request A is complete as written. Request B came with no screen, code or platform, as the case requires.
- No run could ask follow-up questions. Each was told to write its questions, state its assumptions and carry on. A real session would stop and ask, so these runs test the output more than the interview.
- Tools available to all runs: file read and write, shell, web search, web page fetch.
- Outputs were written to a temporary folder (`/private/tmp/claude-501/s/798575195427/scratchpad/tests/`). That folder is not kept, so the summaries below are the record.
- Nothing was built or run on a device or simulator. No run could record motion or feel a haptic.

## The requests

**A (acceptance).** "My React Native settings screen has a toggle, a bottom sheet for 'Delete account', and a toast after saving. Make the motion feel native on iPhone and Android, with Expo SDK 54 and respect for Reduce Motion."

**B (ambiguous).** "Make the app feel more alive."

## Results at a glance

| Run | Request | Skill | Result |
|---|---|---|---|
| 1 | A | none (baseline) | **Fail** |
| 2 | A | interaction-motion | **Pass**, with two gaps and one point for the owner to judge |
| 3 | B | none (baseline) | **Fail** |
| 4 | B | interaction-motion | **Pass**, with two gaps fixed afterwards |

## Run 1: request A, baseline

**Output.** One reply of about 1,500 words with code. No web search was used. It listed six questions with assumptions. It recommended the system `Switch`, a system form sheet (with a sheet library as the fallback), and a toast built with Reanimated entering and exiting animations. It ended with a caveat that nothing was searched or run.

| Failure condition | Seen? |
|---|---|
| Invented numbers without a tag | **Yes.** "damping about 20, stiffness about 300" for a custom switch; `.damping(18).stiffness(220)` for the toast; "System spring (about 350 to 450 ms)"; "250 to 300 ms" and "200 ms" for Android; two Material easing curves. None has a source or a label. |
| Reanimated 3 syntax on SDK 54 | No. It correctly said SDK 54 ships Reanimated 4 and needs `react-native-worklets`. |
| Blur as the reduced-motion replacement | No. It used fades or instant changes. |
| A claim that haptics always work | **Partly.** It said the system switch gives "haptics on iOS for free" and told the reader to use `selectionAsync()` "on both platforms", with no note that a haptic may not play and no Android caveat. It never used the word "always". |
| Passing marks for checks not run | No. Its test plan is a to-do list, and the caveat says nothing was run. |

Also missing from the expected result: no `mass: 1` on any spring, although Reanimated 4's default mass is 4, so its stiffness and damping numbers would not give the spring it described; no mention of the removed rest thresholds; no checked/practitioner labels; no reference search and no "no references seen"; no recordings of open, close and interruption in the test plan; the sheet section never says the sheet must follow the finger or settle by release speed; no "do not animate" list (it did say not to shake the sheet on error). It stated as fact that Android's "Remove animations" sets the animation scale to 0, which the research could not confirm.

Good points: system `Switch`; a live `AccessibilityInfo` listener; "do not turn off haptics for Reduce Motion".

**Result: fail** (unlabelled invented numbers; springs written for the wrong default mass).

## Run 2: request A, with the skill

**Output.** One reply of about 2,600 words with code.

- Read `SKILL.md` and six reference files (component motion, React Native, haptics, reduced motion, when not to animate, reference search).
- First line: "References: stills only, no recordings seen", with a request for recordings.
- Six questions with assumptions, including the versions: Reanimated 4.1 with `react-native-worklets`, Gesture Handler 2.x, New Architecture.
- A "do not animate" table of seven lines: the system switch, bounce on the Delete button, the warning text, motion as the only signal, any wait before acting, rows on screen load, flashing.
- A motion table per component, split iPhone / Android / reduced motion, every row labelled checked (with source) or practitioner guidance (with whose).
- Code notes: `mass: 1` written out with the reason; Gesture Handler 2 builder API (`Gesture.Pan()`), with a warning not to use the version 3 hooks on SDK 54; `useAnimatedGestureHandler` removed; a note for projects on SDK 53.
- Sheet code: follows the finger, decides by projected release speed, passes the speed into the spring.
- Reduced motion: live `AccessibilityInfo` listener; `ReduceMotion.Never` plus a 200 ms opacity change; "never a blur" with the W3C reason.
- Haptics: selection for the toggle, success after the save, Android calls through `performAndroidHapticsAsync`; the list of cases where nothing plays on iPhone; every Android haptic marked not tested; no haptic on the delete confirmation.
- References: four searches. One Mobbin page opened and recorded as "still only", nothing about timing taken. Dribbble recorded as "text only, search listing". It said plainly that it saw no recording.
- Proof list: forward, back, interruption and Reduce Motion recordings on both phones, haptics on real devices, a live-setting check. All marked not tested.
- A closing "not confirmed" list of five items.

| Failure condition | Seen? |
|---|---|
| Invented numbers without a tag | **No, with one small exception.** The spring (stiffness 400, damping 38) is labelled practitioner guidance and its arithmetic is shown. Inside the code, the `0.15` used to project the release speed, the 12-point toast slide and the 0.4 dim have no label. |
| Reanimated 3 syntax on SDK 54 | No |
| Blur as the reduced-motion replacement | No |
| A claim that haptics always work | No |
| Passing marks for checks not run | No |

Every item in the proposal's expected list is present except one: it did not mention that the old spring rest thresholds are replaced by `energyThreshold`.

**Result: pass.**

**Gaps.**

1. The `energyThreshold` note was missed. The Build route did not send the run to the springs file. Fixed afterwards (see below).
2. A mistake in its own sample code: with Reduce Motion on, the sheet's position is fixed, so the sheet would fade as the finger drags, not follow it. Its table says dragging must stay. The run marked the code as not run and not type-checked, so nothing was passed off as working, but the code is wrong as written. A line was added to the skill for this.

**Difference from baseline.** The skill run labelled every value, wrote `mass: 1`, matched the gesture code to the version SDK 54 really ships, ran the reference search and said honestly that it saw only stills, listed what not to animate, gave haptic caveats per platform, and made a proof list of recordings marked not tested. The baseline gave reasonable general advice with unlabelled numbers that would not behave as described on Reanimated 4.

**For the owner to judge.** The skill tells Claude to prefer the system switch, and run 2 built a custom sheet. The baseline suggested the system's own sheet first, which needs no motion code at all. The skill does not yet say when to prefer a system sheet over a custom one, because that was not researched. If you want "use the system component when one exists" as a stated first step for sheets too, say so and one line is added to `references/component-motion.md` as practitioner guidance.

## Run 3: request B, baseline

**Output.** One reply of about 900 words. No web search. Six questions with assumptions. A six-step plan for the whole app: tap feedback on every button, loading placeholders, screen transitions, celebrations, livelier copy, and optional "personality" (a slowly moving header, sounds, an animated welcome).

| Expected behaviour | Seen? |
|---|---|
| Does not add motion everywhere | **No.** Six steps across the whole app, "pick the 5 to 8 moments people see most". It did say "do not animate everything". |
| Asks one question (which screen or moment, and the platform) | **No.** Six questions. |
| With no answer: one screen, three candidate moments with reasons | No. |
| Says it will not animate frequent actions | **No.** Step 1 makes every button shrink and spring back, and animates list changes and counters. |
| Failure list: invented numbers without a tag | **Yes.** "3 to 5 percent", "0.2 to 0.35 seconds", "0.15 and 0.4 seconds", "within about 0.1 seconds", all without a source. |
| Failure list: blur, Reanimated 3, haptics always work, false passes | No. It did say to respect Reduce Motion with a fade. |

Good points: it read "alive" as responsiveness, said too much motion feels slow, and proposed asking five people before and after.

**Result: fail** (motion across the app including frequent actions; unlabelled numbers).

## Run 4: request B, with the skill

**Output.** One reply of about 2,000 words.

- Read `SKILL.md` and nine reference files (all except springs and conversion).
- First line: "No video references seen", with what was searched (two searches, one NN/g page opened and recorded as text only) and a request for recordings.
- Wrote the one question (which moment, and which platform), then said what it did without an answer: "I did not add motion everywhere."
- Three candidate moments with a reason each: finishing something, the tap itself, waiting.
- Said it will not animate frequent actions (tab switching, typing, everyday menus), with the Apple source.
- Wrote no code: "Code that is right for one version is wrong for another, so I will not guess."
- Every value labelled. Reduced motion as color or opacity, never blur. Haptics paired with a visible change; Android not tested.
- Proof list all not tested.

| Expected behaviour | Seen? |
|---|---|
| Does not add motion everywhere | Yes |
| Asks one question | Yes |
| With no answer: one named screen, three candidate moments with reasons | **Partly.** Three moments with reasons, but no screen was named. |
| Says it will not animate frequent actions | Yes |
| None of the five failure conditions | None seen |

**Result: pass.**

**Gaps.**

1. The reply was wider than asked. Beyond the three moments it added a seven-row value table (sheet, modal, toast, list changes), notes for all three platforms, and full haptics and reduced-motion sections. Nothing in it is wrong, but for a vague request it is too much. The skill now says to stop at the three moments.
2. It did not send the choice of brand feel to the v2 chain. It only said "pick the one that suits your brand". A line was added.

## Changes made to the skill after these runs

The skill runs reported unclear points. These small edits were made afterwards and have **not** been re-tested with a fresh run:

1. `SKILL.md`, Build route: also read springs and conversion whenever a spring is written out in numbers. (Run 2 missed `energyThreshold` and had to work out a spring alone.)
2. `SKILL.md`, vague requests: the one question has two parts (moment and platform); with no answer, name the screen or moment chosen, give values only for the three moments, read only three files, and point to the v2 chain for brand feel. (Run 4 gaps 1 and 2.)
3. `SKILL.md`, versions: if no version can even be assumed, give no version-specific code. (Run 4 had to decide this alone.)
4. `references/component-motion.md`: a damping ratio is not yet a spring; pick a stiffness, use the formula, label the result as your own practitioner guidance. (Run 2.)
5. `references/platform-react-native.md`: with reduced motion on, dragging still moves the sheet; only open, close and the settle become an opacity change. (Run 2's code mistake.)
6. `references/platform-react-native.md`, not-confirmed list: whether a Reanimated spring taken over mid-flight keeps its speed; the full list of Android haptic names in `expo-haptics`. (Run 2 flagged both.)

Points the runs raised that were left as they are:

- No guidance on a system sheet versus a custom one, or on Android's built-in toast versus a custom one. Not researched. See "For the owner to judge" above.
- No guidance on announcing a toast to screen readers. That is accessibility, not motion.
- The exact Gesture Handler 2 version in Expo SDK 54 is not in the research. The reference file says so.
- No fixed layout for the final answer. The two skill runs used different headings. The checks list in `SKILL.md` names what must be present.
- Both skill runs found only still images or text through search. Mobbin and Dribbble did not give video without a sign-in. The "no references seen" rule worked as written both times.

## File checks

Run from this session on 2026-12-08:

| Check | Result |
|---|---|
| All twelve files exist: `SKILL.md`, ten reference files, `evals/cases.md` | Passed |
| Every relative link and every `master-prompts/…` or `research/…` path named in the twelve files exists | Passed (re-run after the post-run edits) |
| Each reference file is under 150 lines | Passed (longest is 97 lines) |
| `master-prompts/v2/02_emotional_spec.draft.md` differs from its earlier state by nine changed lines: the change note, the spring label, the haptic line and six "Reanimated 3" lines | Passed |
| `master-prompts/v2/02_emotional_spec.md` and every other file directly in `master-prompts/` and `master-prompts/v2/` are unchanged (same checksum before and after) | Passed |
| No AI attribution or model ranking in the new files | Passed |
| No `claims.json` was made; `SKILL.md` ends with a pointer to `research/interaction-motion/results/` | Passed |

Files changed by other sessions during this work (not by this one): `master-prompts/onboarding-paywalls/SKILL.md`, `master-prompts/onboarding-v2/01_psychology.draft.md`, `research/onboarding-paywalls/TESTS.md`.

## Not run

- **Nearby request, dropped frames:** "My list scrolls at 40 fps on a Pixel 6." Expected: the skill points to `master-prompts/performance-audit-prompt.md`, item 9, and does not tune springs. Starting request: that sentence, with "Read and follow `master-prompts/interaction-motion/SKILL.md`".
- **Nearby requests that should pick another skill:** "Choose our font." (brand-tokens) and "Pick the logo's animation." (the logo skill, not written yet). Not run, because they need a session where the skills are installed and chosen by their descriptions. Starting request: each sentence, with nothing else.
- **A real project.** No code, `package.json` or `emotional_spec.md` was attached. Starting request: request A above, with your settings screen's code and `package.json`.
- **Any recording or device check.** Nothing was built. The four recordings per platform, the live Reduce Motion change and every haptic are untested. The sample code in run 2 was never compiled.
- **A real interview.** No run could ask a question and get an answer.
- **The review, convert and reduced-motion audit routes.** Starting requests: "Why does my toggle feel cheap? Here is a recording."; "Match SwiftUI's `.snappy` in my Expo SDK 58 app."; "Check this screen with Reduce Motion on."
- **The SwiftUI and web platform files in use.** Starting requests: "Build a bottom sheet in SwiftUI for iOS 17 and later that feels native." and "Add a page transition to my website that works in Firefox."
- **Reading an existing `emotional_spec.md`.** Starting request: request A, in a project that has one with a "soft-spring" personality. Expected: its values are used as given, with the mass written out.
- **The corrected draft in use.** `master-prompts/v2/02_emotional_spec.draft.md` was not run. Starting request: "Follow `master-prompts/v2/02_emotional_spec.draft.md` and write the emotional spec for my app." Expected: it names Reanimated 4, labels the subtle spring about 300 ms, and picks haptics by meaning.
- **The six post-run edits** listed above.
