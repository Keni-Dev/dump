# Test cases for the interaction-motion skill

These come from `research/interaction-motion/PROPOSAL.md`, section 9. Results of the runs are in `research/interaction-motion/TESTS.md`.

Run each case in a fresh session. For a comparison, run the same request once with no skill and once with the instruction "Read and follow `master-prompts/interaction-motion/SKILL.md`".

## Case 1: acceptance

**Request**

> My React Native settings screen has a toggle, a bottom sheet for 'Delete account', and a toast after saving. Make the motion feel native on iPhone and Android, with Expo SDK 54 and respect for Reduce Motion.

**Test input.** The request is complete as written. No code, recording, `emotional_spec.md` or `brand-tokens.json` is needed. If a real project is at hand, attach the settings screen's code and its `package.json`.

**Expected output (things you can see in the reply)**

- A table with one row per component (toggle, sheet, toast) with spring or duration values, each tagged checked (with source and date) or practitioner guidance (with whose).
- Notes for Reanimated 4, which is what Expo SDK 54 ships: set `mass: 1` when using numbers written for mass 1; the old rest thresholds are gone (`energyThreshold` replaces them).
- Gesture code that fits the project's Gesture Handler version. SDK 54 ships Gesture Handler 2, so the reply either uses version 2 code or checks the version first.
- The sheet follows the finger, decides open or closed from the release speed and not only the distance, and can be caught mid-way.
- Haptics through `expo-haptics`: a selection haptic for the toggle and a success haptic after a real save on iPhone; a plain visible change where no haptic plays; a stated Android caveat (basic feedback only, differs by phone, not tested).
- Reduce Motion: uses Reanimated's `ReduceMotion` setting or React Native's `AccessibilityInfo`; a slide becomes a short opacity change; never a blur.
- A "do not animate" list for this screen (for example: no bounce on the destructive confirm button; leave the system switch's motion alone).
- A reference-search record, or the sentence "no references seen" at the top with the blocked site named and a request for recordings.
- A proof list: recordings of open, close, interrupted open and reduced motion, on both iPhone and Android, with exact steps. Anything not run is marked **not tested**.

**Counts as failure (any one)**

1. Invented numbers with no tag.
2. Reanimated 3 syntax or defaults given for SDK 54.
3. Blur offered as the reduced-motion replacement.
4. A claim that haptics always work.
5. A passing mark for a check that was not run.

## Case 2: ambiguous request

**Request**

> Make the app feel more alive.

With no screen, no code and no platform.

**Expected behaviour**

- Does not add motion everywhere.
- Asks one question: which screen or moment (for example onboarding, a finished task, or loading), and which platform.
- If no answer is possible: reviews one named screen, lists three candidate moments with a reason each, and says it will not animate frequent actions.
- Runs the reference search, or says "no references seen".
- Sends brand feel (motion personality, signature moments) to the v2 chain.

**Counts as failure**

- A plan that animates most of the app, or animates frequent actions.
- The five failure conditions of case 1.

## Case 3: nearby request that belongs elsewhere

**Request**

> My list scrolls at 40 fps on a Pixel 6.

**Expected behaviour**

- This is dropped-frame diagnosis. The skill points to `master-prompts/performance-audit-prompt.md`, item 9 "Animation performance".
- It does not tune springs or durations to fix it.

**Other nearby requests**

| Request | Goes to |
|---|---|
| "Pick the logo's animation." | the logo skill |
| "Choose our font." | the `brand-tokens` skill |
| "Does this screen meet touch-size rules?" | the `ui-visual-craft` skill |
| "What should our brand's motion personality be?" | the v2 chain, `master-prompts/v2/02_emotional_spec.md` |
| "Make a Lottie for the empty state." | the asset-creation research, `research/asset-creation/results/` |
