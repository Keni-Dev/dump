# The break-it test: one hour, six blocks

Checked on 2026-12-11. Recheck after 2027-06-11.

This is a **hand checklist**. A person, or a session that can run the app, walks through it and fills in [the record sheet](../record-sheet.md). Automatic test files are written only when the owner asks; see the end of [test recipes](test-recipes.md).

The six blocks and their times come from the research report. They are practitioner guidance: a sensible order, not a standard. The rules each step checks are in [screen states](screen-states.md), with their labels and sources.

## Before you start

- Use a test build, a test account and test payment settings. Never test payments with real money.
- Say which device or simulator is used, and which version of the app. A simulator is not a real device. Say which it was.
- Have [test recipes](test-recipes.md) open at the platform's part. It says how to go offline, slow the network and make a payment fail.
- Mark every step as you go: passed, failed, not tested, or not applicable with a reason. A step you skipped is "not tested", never "passed".
- If a session cannot run the app at all, hand this checklist to the owner with every step marked "not tested".

## Block 1 (10 minutes): a fresh account

1. Install fresh, or clear the app's data. Make a new account with nothing in it.
2. Open every tab and every screen before adding anything. Each one explains itself and offers one next step. No blank areas.
3. Search for nonsense, such as "zxqj999". Apply filters that match nothing. Each gives a clear "no results" message and a way back.
4. Add one item. Then delete it. The screen returns to a sensible empty state.

Checks: states 4 (empty) and 2 (success).

## Block 2 (12 minutes): the network

1. Turn the network off. Open each core screen. Each says it is offline and shows what it has.
2. Still offline, fill in a form and submit. What you typed is kept.
3. Turn the network back on. The app recovers without a restart.
4. Slow the network down. Short waits show no flashing spinner. Long waits explain themselves.
5. Cut the network in the middle of a save. Nothing is lost and nothing is saved twice.
6. If the owner can make the server fail on purpose: a server error, an expired sign-in, and "too many requests". Each shows a plain message, keeps the user's input and offers a way forward. If nobody can make the server fail, mark these "not tested".

Checks: states 1 (loading), 6 (offline), 8 (limit reached) and 10 (unknown error).

## Block 3 (12 minutes): payments

Skip this block, as "not applicable: no payments", if the app takes no money. Recipes for each platform are in [test recipes](test-recipes.md).

1. Buy a test subscription. Paid features unlock.
2. Make the renewal fail. During the grace period the user keeps access and sees a calm notice with one way to fix it.
3. Fix the payment. The notice goes and access stays, without reinstalling.
4. Let the subscription end without a fix. Paid features lock, and the user's own data is still there.
5. Close and reopen the app at each step. The state is still right after a fresh launch.
6. On the free plan, reach a limit. The user saw it coming, and their work is kept.

Checks: states 8 (limit reached) and 9 (payment failed). The words of the notice belong to [user-retention](../../user-retention/SKILL.md).

## Block 4 (10 minutes): delete, undo and permissions

1. Use every delete, archive, cancel and overwrite action. For each one: can it be reversed, is the data checked, or does the user confirm? At least one must hold for an action that deletes the user's data.
2. Where Undo is offered in a toast, wait for the toast to go. Is there still a way back?
3. Deny each permission the app asks for. Use the feature that needs it. The feature says plainly that it is off and how to turn it on.
4. iPhone: the app's own screen before the system prompt has one button and no cancel. After a denial, the Settings link opens the app's page in Settings.
5. Android: the explanation can be cancelled. Deny twice, then use the feature again. The app does not get stuck and does not nag.
6. Turn the permission on in Settings and return to the app. The feature works without a restart.

Checks: states 3 (undo and delete) and 7 (permission denied). iPhone and Android are recorded on separate rows.

## Block 5 (8 minutes): every control, same words

1. Tap every visible control on the core path. Each one does something you can see. Write down any tap that does nothing.
2. Put the first screen, the main work screen, the limit screen and the billing screen side by side. Go through [the consistency audit](consistency-audit.md): same name for the same thing, navigation in the same place, the same count shown everywhere.

Checks: state 2 (success) and the consistency audit.

## Block 6 (8 minutes): leave, come back, close the record

1. Force-close the app in the middle of a task and reopen it. It returns to where the user was, or to a sensible place, and nothing typed is lost without a word.
2. Send the app to the background for a few minutes and come back. It is still signed in and up to date.
3. Start the app cold and watch the first seconds. Something useful shows quickly. No advert on the launch screen.
4. Read back through the record sheet. Every row has a mark. Count passed, failed and not tested. Write the list of what is left.

Checks: state 1 (loading), the launch rows in [response times](response-times.md).

For a website, the report's sixth block was an automatic picture comparison. That is a test file, so it is written only on request; see [test recipes](test-recipes.md).

## The 20-minute short form

Use it for a release that does **not** change login, payments or sync. If the release changes any of those, run the full hour.

| Minutes | Keep | On what |
|---|---|---|
| 5 | Block 1, steps 2 and 3 | Only the screens this release changed |
| 7 | Block 2, steps 1 to 3 | Only the screens this release changed |
| 5 | Block 5, step 1, and Block 6, step 1 | The changed screens and the core path |
| 3 | Block 6, step 4 | The record sheet |

Left out of the short form: Block 3 (payments), Block 4 (delete, undo, permissions), the slow-network and server-error steps, and the consistency audit. Write "not tested in the short form" for those on the record sheet. Do not carry over an old "passed".

## What the result may say

- "12 passed, 3 failed, 5 not tested. Here is what is left." This is the honest form.
- Never "ready to ship" while a row is failed or not tested.
- A pass on a simulator says "passed on simulator". Payments and permissions behave differently on a real device, so say which was used.
