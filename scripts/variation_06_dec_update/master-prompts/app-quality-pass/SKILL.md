---
name: app-quality-pass
description: Check whether an app that works on the normal path is finished, for an iPhone app in SwiftUI, a React Native or Expo app on iOS and Android, or a website. Covers the states every screen needs (loading, success, undo, empty, invalid input, offline, permission denied, limit reached, payment failed or sync conflict, unknown error), response-time limits with their sources, a one-hour "break it on purpose" hand test with a record sheet, and a check that screens use the same words everywhere. Every check is marked passed, failed, not tested or not applicable, and nothing that was not run can pass. Use for "is it ready to ship?", "what states are missing?", "make it feel finished", "what happens when the network drops?" or "test failed payments". How a state looks belongs to ui-visual-craft, how it moves and haptics to interaction-motion, failed-payment messages and cancel flows to user-retention, price and paywalls to onboarding-paywalls.
---

# App quality pass

Help the owner of an app that works when everything goes right find out what happens when things go wrong. Give back three things: a table of the states each screen needs, with the missing ones named; the response-time limits for the platform, each with its source; and a one-hour hand test with a filled-in record sheet. The skill finds gaps. It does not rebuild the app.

This file is a short entry point. The rules live in the reference files. Read only the files the chosen route names.

Platforms covered: iPhone (SwiftUI), React Native / Expo on iOS and Android, websites. Flutter is out of scope.

## The main rules

- **A check that was not run cannot pass.** Every check in the answer carries one of four marks: **passed**, **failed**, **not tested**, or **not applicable** with a reason. Reading code is not running the app. A state that is found in the code but was not seen on a running app is "not tested (found in code)".
- **Never say "ready to ship" while any check is failed or not tested.** Say how many passed, failed and were not tested, and list what is left.
- **No claim about money.** This skill never says that polish, speed or "feeling premium" raises price, sales or retention. See [what not to claim](references/what-not-to-claim.md).
- **No number becomes a pass mark unless a platform or a standard publishes it as one.** A company's own goal (for example "under 100 ms") and a vendor's percentage are never targets.
- Every dated or platform fact carries its source and "checked on" date, copied from the reference file. If today is past the file's "recheck after" date, open the source again or write "not confirmed, check before relying on it".
- Nothing from a "Not confirmed" list is stated as a rule.

## When to use this, and when not

Use it when someone gives code, a build, screenshots or a list of screens and asks whether the app is finished, which states are missing, what to hold for response times, or how to break it before launch.

| The request is about | Use |
|---|---|
| A haptic, a spring, how a loading animation moves | [interaction-motion](../interaction-motion/SKILL.md). This skill gives no haptic values. |
| Spacing, touch sizes, dark mode, how an error or empty screen looks | [ui-visual-craft](../ui-visual-craft/SKILL.md) |
| Fonts and colors | [brand-tokens](../brand-tokens/SKILL.md) |
| The failed-payment email or message, the cancel flow, win-back, streaks | [user-retention](../user-retention/SKILL.md). This skill writes no email copy and no offers. |
| Paywall, trial, price | [onboarding-paywalls](../onboarding-paywalls/SKILL.md) |
| Dropped frames, slow scrolling, battery | `master-prompts/performance-audit-prompt.md` |
| The spec of a feature not built yet | `master-prompts/feature-spec-prompt.md` |
| Sound | out of scope. Do not suggest sound. |

**What this skill owns at each border.** Whether a state exists, what it says and what it does. Not how it looks or moves. For payments: whether the app behaves correctly when a payment fails (access kept, a notice shown, the card update works) and how to test that. Not the message order, the grace-period policy or any offer.

## Full pass or short form

| Release | Run |
|---|---|
| The first public launch | The full pass: all screens' states and the whole one-hour test |
| Any release that changes login, payments or sync | The full pass |
| Any other release | The 20-minute short form in [the break-it test](references/break-it-test.md) |

Say at the top of the answer which one you ran and why. A first build for outside testers (TestFlight or a Play test track) is not yet public. If it is the first time other people use the app, or you cannot tell which row applies, run the full pass and say so.

## Ask only what is missing

Work out what you can from what you were given. Ask the rest one short question at a time, in plain words, saying why you ask.

1. **Platform**: iPhone in SwiftUI, React Native or Expo, or a website.
2. **What you can look at**: code, a running build, screenshots, or only a list of screens. This decides what can be tested and what stays "not tested".
3. **Who takes the money**, if there are payments: Apple, Google Play, or the owner's own web billing such as Stripe.
4. **Which release this is**, to choose the full pass or the short form.

If the owner cannot answer, write "not known", state the assumption you made, and carry on with what does not depend on it.

**A vague request** such as "make my app feel more premium" has no route yet. Reply with one question only and stop: "Do you mean how it looks, how it moves, or how it behaves when things go wrong?" Looks goes to ui-visual-craft. Moves goes to interaction-motion. Behaves when things go wrong is this skill. If the owner cannot say, ask them to name one screen. Then scan the states of that one screen, say that the other two kinds exist and which skill handles each, and stop there. Do not run all three skills. Do not start a rebuild. Make no claim about price or "premium". A reply that only asks a question needs no reference search.

## Routes

| Starting request looks like | Read |
|---|---|
| "Check this screen has all its states" | [reference search](references/reference-search.md), then [screen states](references/screen-states.md) |
| "Is it fast enough? Add loading states" | [response times](references/response-times.md), then row 1 of [screen states](references/screen-states.md) |
| "Break it before launch", "is it ready to ship?" | all of the steps below: [screen states](references/screen-states.md), [response times](references/response-times.md), [the break-it test](references/break-it-test.md), [test recipes](references/test-recipes.md) for the platform, [the record sheet](record-sheet.md) |
| "Test failed payments and the grace period" | block 3 of [the break-it test](references/break-it-test.md) and the billing part of [test recipes](references/test-recipes.md). Messages go to user-retention. |
| "Do my screens say the same thing everywhere?" | [consistency audit](references/consistency-audit.md) |
| "Will polish let me charge more?" | [what not to claim](references/what-not-to-claim.md). Pricing goes to onboarding-paywalls. |

A small request stays small. A review does not turn into a rebuild.

## Steps

### 1. Search for real examples of these states (required)

Do this before proposing or reviewing any state screen. It is not optional. The searches to run and the record format are in [reference search](references/reference-search.md).

- Run a web search for how real, current apps handle the states in question: empty screens, error screens, offline banners, permission-denied screens, limit and quota screens, billing-problem banners. Look on sites such as Mobbin, Page Flows, Dribbble and Refero, on the live App Store pages of comparable apps, and in live apps themselves.
- Record each reference: its link, what it shows, and what was taken from it.
- If you read a page's words but did not see its design, record it as "text only". Do not describe a layout, color or wording you did not see.
- References guide direction. They are never copied.
- **Use a browser when the session has one.** A plain web search often cannot see these sites: they do not show up in results, or they sit behind a sign-in. If this session has a browser tool (for example the browser pane in the Claude desktop app, or Claude in Chrome), open the sites there and look at the designs themselves, with a screenshot where that helps. The owner may already be signed in there. If a sign-in page appears, ask the owner to sign in on that page, then carry on. Never type a password, create an account or sign out. Record a reference as "seen in browser" only when you looked at the design itself; words read without the design stay "text only".
- If web search is not available, or a site needs a sign-in this session does not have, say so plainly and name the site. Ask the owner for screenshots or links. Never say or imply you looked at something you did not open.
- If a search returns nothing from these sites, try opening one or two of them directly. If that fails as well, record what you tried, write "no references seen" at the top of the answer, and carry on with the checks that do not depend on references.
- A reference shows what an app does. It is not evidence that the pattern works.

### 2. List the screens and scan their states

List every screen you were given. Pick the core screens: the ones the user sees every time, and any that take money or delete data. For each core screen, go through the ten rows of [screen states](references/screen-states.md). Give one table: screens down the side, states across, one mark in each cell. A state the screen can never be in is "not applicable", with the reason. A state missing from the code is "failed". A state you could not look for is "not tested". With only a list of screens, every cell is "not tested" or "not applicable": say so once, then name for each screen the two or three states to look at first, and why.

One React Native codebase is two platforms. Where the rule differs (permissions, billing, response-time numbers), list iPhone and Android apart.

### 3. Give the response-time limits for this platform

Use [response times](references/response-times.md). Give three groups and keep them apart: Nielsen's three limits (link to the motion skill's file, do not copy its table), the platform's own numbers, and starting defaults. Name the kind of each number. Give only the numbers for the platforms in the request.

### 4. Run or hand over the break-it test

Use [the break-it test](references/break-it-test.md) and the platform's part of [test recipes](references/test-recipes.md). The test is a **hand checklist**. If this session can run the app, walk through it. If it cannot, hand the checklist to the owner and mark every step "not tested". Write automatic test files (Maestro for a phone app, Playwright for a website) **only when the owner asks for them**. Offer once, in one line, and do not write them unasked.

### 5. Fill in the record sheet

Copy [the record sheet](record-sheet.md) into the answer and fill it in. Every row gets a mark. Every "not tested" row gets the exact steps to run it. End with the counts and the list of what is left.

## Three labels for rules

Every rule in the reference files has one of three labels. Copy the label into the answer.

- **standard**: a published standard, here WCAG 2.2. Can fail a check.
- **platform rule**: what Apple, Google or the web platform states in its own documents. A stated requirement or threshold can fail a check. Advice the platform words loosely is reported as a suggestion.
- **practitioner guidance**: a habit from experienced designers with no standard behind it. A good place to start. If the app does something else for a reason, keep it and write the reason down.

The mark says what was seen. The label says how much it weighs. A "failed" row with a **standard** or **platform rule** label must be fixed. A "failed" row with a **practitioner guidance** label is written "failed (guidance only)": a gap worth fixing, which the owner may keep with a reason. Never present a guidance row as a broken rule.

## Why this matters (short note)

Failures cost trust. People judge an app most by its worst moment, so fix the worst moment first: lost input, a dead screen, access taken away during a payment problem. That is the whole argument, and it is enough. The studies sometimes quoted for it are small lab studies. They are **lab only, not proof of revenue**. They are listed, with their limits, in [what not to claim](references/what-not-to-claim.md).

## Checks before you finish

- The answer says whether the full pass or the short form was run, and why.
- The reference search was run and each reference is recorded, or the answer says plainly that none were seen, which site was blocked and what the owner was asked for. Sites and store pages that were not opened are named.
- Every check carries one of the four marks. Nothing that was not run is marked passed. Every "not tested" row has steps to run it.
- No "ready to ship" while anything is failed or not tested. The counts and the list of what is left are there.
- Every platform fact shows its source and date. Every rule shows its label. A failed practitioner guidance row says "failed (guidance only)".
- iPhone and Android permission rules are written apart. They are different rules.
- Nothing says WCAG 3.3.4 requires Undo, that Apple's sandbox cannot test the grace period, or that 100 ms or 16 ms is a pass mark.
- No price, sales or retention effect of polish is claimed. No vendor percentage is given as a target.
- No haptic values, no sound, no email copy, no offers. Each was pointed to its own skill.
- Automatic test files were written only if the owner asked.
- Assumptions and open questions are listed.

## Worked example of a hard call

A habit app deletes a habit, with all its history, on a swipe. A toast with "Undo" shows for a few seconds. An older note says "WCAG 3.3.4 requires Undo, so this passes".

Two things in that note are wrong. WCAG 3.3.4 does not require Undo. For an action that deletes the user's data it asks for **one of three**: the action can be reversed, the data is checked first, or the user confirms before it is final (WCAG 2.2, 3.3.4, checked 2026-12-11). Undo is one way to meet the first. A confirm step would also meet the rule. And the toast is the only way back. WCAG 2.2.1 applies when a timed message is the only way to do something (WCAG 2.2, 2.2.1, checked 2026-12-11). Once the toast is gone, the history is gone.

So the record has two rows, not one. "Delete is reversible, checked or confirmed": **not tested (found in code)** until someone swipes, taps Undo and sees the habit and its history return. "Undo can still be reached after the toast goes": **failed**, with two possible fixes for the owner to choose from: a Trash or "Recently deleted" view, or a confirm step before the delete. The answer does not say the toast must last a certain number of seconds. No source gives one.

## Where the facts came from

The checked claims are in `research/app-quality/PROPOSAL.md`, section 6, and the owner's decisions are at its end. The sources, quotes and limits behind each claim are in `research/app-quality/results/`. Test cases are in [evals/cases.md](evals/cases.md) and test results in `research/app-quality/TESTS.md`.
