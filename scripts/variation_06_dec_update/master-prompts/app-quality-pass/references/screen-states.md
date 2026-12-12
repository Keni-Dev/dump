# Screen states: the ten rows

Checked on 2026-12-11. Recheck after 2027-06-11, or sooner if Apple, Google or WCAG publish a change.

A screen is not finished when it only shows the normal case. Go through these ten rows for each core screen. Nine come from the research report. Row 10 was added because the report skipped it.

How to mark a cell: **passed** (seen working on a running app), **failed** (missing, or breaks a rule), **not tested** (could not be run; say "found in code" if you saw it there), **not applicable** (the screen can never be in this state; give the reason).

Labels: a failed **standard** or **platform rule** row must be fixed. A failed **practitioner guidance** row is written "failed (guidance only)": worth fixing, and the owner may keep it with a reason. How any of these states looks belongs to [ui-visual-craft](../../ui-visual-craft/SKILL.md). How it moves belongs to [interaction-motion](../../interaction-motion/SKILL.md).

## The ten states

| # | State | What to check | Example words | Do not allow | Label and source |
|---|---|---|---|---|---|
| 1 | **Loading** | Something shows while data loads. The layout does not jump when the data arrives. A long wait shows progress. Time limits are in [response times](response-times.md). | "Loading your habits" | A blank screen. A full-screen spinner for a wait the user cannot notice. | platform rule: Apple says show content as soon as possible and use a progress indicator when loading takes "more than a moment or two"; it gives no number ([Apple HIG, Loading](https://developer.apple.com/design/human-interface-guidelines/loading), checked 2026-12-11). The rest is practitioner guidance. |
| 2 | **Success** | After every action the user can tell it worked, and what to do next. | "Saved" beside the button | An action with no visible result. A success message shown before the success is real. | practitioner guidance |
| 3 | **Undo and delete** | For an action that deletes the user's data, or is a legal or money step: it is reversible, or the data is checked, or the user confirms. One of the three. For routine actions prefer Undo over a warning. If a timed toast is the only way to undo, there is also a lasting way back, such as a Trash or History view. | "Habit deleted. Undo" plus a "Recently deleted" list | Saying WCAG requires Undo. It does not. A deletion of user data with no way back and no confirm step. | standard: [WCAG 2.2, 3.3.4](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html) (one of reversible, checked, confirmed) and [2.2.1](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html) (applies when the toast is the only way), both checked 2026-12-11. "Prefer Undo" is practitioner guidance (Aza Raskin, A List Apart, 2007); Apple's HIG also says to avoid alerts for common, undoable actions. |
| 4 | **Empty** | Each empty case is handled: first use, the user cleared everything, a search or filter with no results. Each one says what this place is for and offers one next step. | "No habits yet. Add your first one." with one button | A blank area. Zero shown as if it were data. Quoting "five empty-state types" as a standard: two blogs list two different fives. | practitioner guidance ([uxmagic.ai](https://uxmagic.ai/blog/empty-states-ui-design), one blog, checked 2026-12-11) |
| 5 | **Partial or invalid input** | An error is described in text, next to the field it belongs to. Color is never the only sign. What the user typed is kept. | "Enter a name for this habit" under the field | A red border with no words. Clearing the form after an error. | standard: [WCAG 2.2, 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) and 3.3.1, checked 2026-12-11. WCAG does not say *when* to validate; timing is practitioner guidance. |
| 6 | **Offline** | With no network: the screen says so, shows what it already has, keeps what the user typed, and recovers by itself when the network returns. | "You are offline. Changes will save when you reconnect." | A spinner that never ends. Lost input. An error that blames the user. | practitioner guidance. No Apple offline guidance page was found (checked 2026-12-11), so nothing here is a platform rule. |
| 7 | **Permission denied** | See "Permissions" below. iPhone and Android have different rules. Check each apart. | "Reminders are off. You can turn them on in Settings." | One shared rule for both platforms. Asking again and again. Blocking the whole app for a permission it does not need. | platform rule, see below |
| 8 | **Limit reached** | The user can see a limit coming before they hit it. When they hit it, their work is kept. If the server answers "too many requests" (code 429), the app does not drop the user's input. Show a countdown only if the server sent a valid Retry-After value; if it is missing, wait longer between tries and say "try again later". | "3 of 3 free habits used." | A surprise block after the user has done the work. Showing the raw "429" error. Promising a wait time the server did not give. | platform rule for the 429 part: Retry-After is optional, and may be a number of seconds or a date ([RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.txt) and RFC 9110, checked 2026-12-11). The rest is practitioner guidance. |
| 9 | **Payment failed or sync conflict** | See "Payment failed" below. For a sync conflict (two devices changed the same thing): the user is told, and nothing is thrown away without a word. | "We could not renew your plan. Update your payment details to keep it." | Removing paid access the moment a renewal fails while a grace period is on. Losing one device's changes silently. | platform rule for payments, see below. Sync conflict handling is practitioner guidance. |
| 10 | **Unknown error** | When something fails and the app does not know why: a plain message, a way to try again, and the user's input kept. | "Something went wrong. Your changes are still here. Try again." | A raw error code or a stack of technical text. A dead screen with no way out. | practitioner guidance. On iPhone, a crash or obvious technical problem is a reason for rejection: platform rule, [App Review 2.1](https://developer.apple.com/app-store/review/guidelines/), checked 2026-12-11. |

## Permissions: two rules, not one

Check both when the app runs on both. Write them apart in the answer.

**iPhone** (platform rule: [Apple HIG, Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy), checked 2026-12-11)

- Ask only when the feature that needs the permission is used, not at launch, unless the app cannot work without it.
- If the app shows its own screen before the system prompt, that screen has **one button**, named like "Continue" or "Next". No cancel or close. The button is not called "Allow".
- The app must not trick or force people into giving access it does not need, and should offer another way where it can, for example typing an address when Location is declined (platform rule: [App Review 5.1.1(iv)](https://developer.apple.com/app-store/review/guidelines/), checked 2026-12-11).
- After a denial: the feature says plainly that it is off, and a link opens the app's page in Settings. The link exists: `UIApplication.openSettingsURLString` ([Apple docs](https://developer.apple.com/documentation/uikit/uiapplication/opensettingsurlstring), checked 2026-12-11). Apple's own wording on what a denied screen should say was not found, so the message itself is practitioner guidance.

**Android** (platform rule: [Android, Request runtime permissions](https://developer.android.com/training/permissions/requesting), checked 2026-12-11)

- Ask in context, when the feature is used.
- When Android says an explanation is needed, show one, and the user **must be able to cancel it** ("No thanks").
- After a denial: the feature keeps working in a reduced way, with a specific message. Do not block the screen.
- Do not push the user to Settings to change their mind. A Settings link is fine when the user taps the feature again themselves. The link exists: `Settings.ACTION_APPLICATION_DETAILS_SETTINGS`.
- After two denials (Android 11 and later) the system prompt stops appearing. Test this path: deny twice, then use the feature.

**Expo and React Native.** The rules above are the platforms' rules and apply to both builds. Which Expo function opens Settings was not checked in this research: not confirmed, read Expo's own documentation before relying on a name.

## Payment failed: what the app must do

This skill checks behavior. The words of the message, the order of messages and any offer belong to [user-retention](../../user-retention/SKILL.md). Grace and hold settings belong to [onboarding-paywalls](../../onboarding-paywalls/SKILL.md).

| Check | Label and source |
|---|---|
| iPhone: while Apple's billing grace period runs, the user keeps paid access. The period is 3, 16 or 28 days, set by the owner in App Store Connect. | platform rule: [App Store Connect Help](https://developer.apple.com/help/app-store-connect/manage-subscriptions/enable-billing-grace-period-for-auto-renewable-subscriptions), checked 2026-12-11 |
| iPhone: the app starts listening to `Transaction.updates` as soon as it launches, so it does not miss a renewal, a failure or a fix made outside the app. | platform rule: [Apple docs](https://developer.apple.com/documentation/storekit/transaction/updates), checked 2026-12-11 |
| All platforms: the user sees a calm notice that there is a payment problem, with one way to fix it. | practitioner guidance |
| All platforms: after the payment is fixed, the notice goes away and access is right, without reinstalling or signing in again. | practitioner guidance |
| Website with Stripe: the app handles the "payment failed" event and shows the right state. New Stripe accounts retry a failed payment up to 8 times in 2 weeks by default; the owner can change this. It is a setting, not a target. | platform rule: [Stripe docs](https://docs.stripe.com/billing/revenue-recovery/smart-retries), checked 2026-12-11 |
| Android with Google Play billing: the same behavior checks apply. Google Play's own grace-period rules were not checked in this research. | not confirmed, check before relying on it. See the onboarding-paywalls store rules. |

How to test these is in [test recipes](test-recipes.md).

## Not confirmed, check before relying on it

- A fixed length for an Undo toast, such as "3 seconds". No source gives a number.
- "A grace period recovers 15 to 20% more subscriptions." One vendor's blog says it, with no sample or method. Never a rule or a target.
- Platform guidance for an offline pill or an outbox. None was found.
- The "what, why, next" formula as anything more than one blog's advice.
- **The buying screen's own cases**: store prices fail to load, the user cancels the purchase, a purchase waits for approval, and "restore purchases". The research did not check Apple's or Google's rules for these. They are worth a test step each. Do not state a store rule for them from memory: read the store's page today and give the link and date, or write "not confirmed".
