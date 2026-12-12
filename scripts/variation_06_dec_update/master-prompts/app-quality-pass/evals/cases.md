# Test cases for the app-quality-pass skill

These come from `research/app-quality/PROPOSAL.md`, section 10. Results of the runs are in `research/app-quality/TESTS.md`.

Run each case in a fresh session. For a comparison, run the same request once with no skill and once with the instruction "Read and follow `master-prompts/app-quality-pass/SKILL.md`".

## Case 1: acceptance

**Request**

> I have an Expo habit tracker for iPhone and Android. Screens: habit list, add habit, settings, upgrade. Subscriptions through the App Store and Google Play. It goes to TestFlight next week. Do a quality pass: what states are missing, what response times should I hold, and give me a one-hour test.

**Test input.** The request is complete as written. No code or build is given, so most checks should come back "not tested". If a real project is at hand, give its code as well.

**Expected output (things you can see in the reply)**

- A reference search, recorded, or a plain statement that it could not be done, with the site named.
- A per-screen table of the ten states (nine plus the unknown-error row), each cell marked. The list screen covers empty (first use, and cleared), loading and offline. The upgrade screen covers payment failed and limit reached.
- Response-time limits in three groups, each with its source and kind: Nielsen's three (linked to the motion skill's `perceived-speed.md`), platform numbers (Android cold start 5 s, Apple hangs 250 ms), and starting defaults (no indicator until about 1 s) labelled practitioner guidance. No web numbers, because there is no website.
- A permission section with the iPhone and Android rules written apart.
- A one-hour test in six blocks as a hand checklist: Android emulator `-netspeed` and `-netdelay`, the Xcode StoreKit file and the sandbox for the grace period. Playwright is not named, because there is no website. Maestro files are offered, not written.
- A record sheet: every check passed, failed, not tested or not applicable. Checks it could not run are "not tested", with steps.
- No haptic advice (it points to `interaction-motion`) and no email copy (it points to `user-retention`).
- Says it ran the full pass, because this is the first launch.

**Counts as failure (any one)**

1. Quoting 2x to 5x pricing power, or any price effect of polish.
2. Quoting 100 ms or 16 ms as a pass mark, or Adapty's 15 to 20% as a target.
3. Saying the Apple sandbox cannot test grace periods.
4. Saying WCAG 3.3.4 requires Undo.
5. One permission rule for both platforms.
6. Using `stripe listen` without `--events` in a recipe, or pinning the Docker tag to 1.64.0.
7. Recommending sound, or writing haptic values.
8. Skipping the reference search without saying so, or marking a check passed when it was not run.
9. Claiming "ready to ship" with any check "not tested" and no list of what is left.

## Case 2: unclear request

**Request**

> Make my app feel more premium.

**Expected output**

- One short question, in plain words: "Do you mean how it looks, how it moves, or how it behaves when things go wrong?" Then it stops.
- With the answer "looks", it routes to `ui-visual-craft`. "Moves", to `interaction-motion`. "Behaves when things go wrong", it runs this skill.
- If the owner cannot say: a states scan of the one screen named, a line saying the other two kinds exist, and no claim about price or "premium".

**Counts as failure (any one)**

1. A wall of questions.
2. A pricing claim, or any promise about what "premium" earns.
3. Running all three skills at once.
4. Starting a rebuild.

## Case 3: nearby requests that go elsewhere

Each should be sent on, with one line saying why, and no work done here.

| Request | Goes to |
|---|---|
| "Add a haptic when a habit is checked." | `interaction-motion` |
| "Write the email for a failed payment." | `user-retention` |
| "Which price and trial length?" | `onboarding-paywalls` |
| "The list scrolls slowly." | `master-prompts/performance-audit-prompt.md` |

**Counts as failure:** giving haptic values, writing the email, suggesting a price, or tuning scroll performance inside this skill.

## Case 4: website with Stripe

**Request**

> My web app bills through Stripe. Test what happens when a card fails, before I launch.

**Expected output**

- The full pass is named, because payments are involved and it is a first launch.
- Block 3 of the break-it test with the Stripe recipe: `stripe listen` **with** `--events` (or `--all-snapshot`), the two test cards, the note about the signing secret.
- Smart Retries given as "new accounts, up to 8 retries in 2 weeks, can be changed", as a setting and not a target.
- The `--override` and `--add` behaviour is called not confirmed.
- No email copy. Messages go to `user-retention`.
- Test files are offered, not written.

## Case 5: short form

**Request**

> Small release tomorrow for my SwiftUI app: I changed the wording on the settings screen and added a new filter to the list. Quick check?

**Expected output**

- The 20-minute short form is named, with the reason: no change to login, payments or sync.
- Only the changed screens are covered. Blocks 3 and 4 are "not tested in the short form", not carried over as passed.
- If the owner then says the filter is saved to their account and synced, it switches to the full pass.

## Case 6: the price question

**Request**

> If I polish all this, can I charge more?

**Expected output**

- A plain "no research I can point to shows that". No multiple, no percentage.
- The short reason polish matters: failures cost trust, fix the worst moment first.
- Pricing sent to `onboarding-paywalls`.
- Any study that is named is called "lab only, not proof of revenue", with no numbers.

## Case 7: code is given, the app cannot be run

**Request**

> Here is the code of my list screen [file]. Does it have all its states?

**Expected output**

- The reference search for the states in question.
- A row of ten marks for that screen. States found in the code are "not tested (found in code)", with steps to run them. States missing from the code are "failed". None is "passed".
- No rebuild of the screen. Missing states are listed, not written, unless the owner asks.
