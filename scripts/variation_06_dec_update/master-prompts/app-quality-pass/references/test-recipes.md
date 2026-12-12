# Test recipes: how to make things go wrong on purpose

Checked on 2026-12-11. Recheck after 2027-06-11, or when Xcode, Stripe's command-line tool, Maestro or Playwright ships a new major version. Tool commands change often.

Every row here was read in the vendor's own documentation. **Nothing here was run during the research.** The first time a command is used, run it once and note what happened.

Use only the part for the platform in the request. Playwright is for websites only. Do not name it for a phone app.

## iPhone (SwiftUI, or the iOS build of an Expo app)

**Network**

| To do this | Do this | Source |
|---|---|---|
| Go offline on a real iPhone | Turn on Airplane Mode | common practice |
| Slow the network on a real iPhone | Settings, then Developer, then Network Link Conditioner | Apple (an archived Apple page), checked 2026-12-11 |
| Slow the network on the iOS Simulator | **Not confirmed.** No official page says the Mac's Network Link Conditioner affects the Simulator. Test slow networks on a real iPhone, or mark the step "not tested". | checked 2026-12-11 |

**Payments.** Both of these work. Use the Xcode file for quick checks and the sandbox for a full check with Apple's servers.

| To do this | Do this | Source |
|---|---|---|
| Test a failed renewal and the grace period quickly | In Xcode, select the StoreKit configuration file. Choose Editor, then "Enable Billing Grace Period". Choose Editor, then "Enable Billing Retry on Renewal". Speed up time with Editor, then "Subscription Renewal Rate". | [Apple: Testing In-App Purchases in Xcode](https://developer.apple.com/documentation/storekit/testing-in-app-purchases-in-xcode), checked 2026-12-11 |
| See and fix the subscription's state | Debug, then StoreKit, then Manage Transactions. The "Resolve Issues" button fixes the billing problem. | same |
| Test the grace period with Apple's servers | Use the sandbox. Apple says the grace period can be tested there, and that failed renewals and the grace period can be tested in both Xcode and the sandbox. | [App Store Connect Help](https://developer.apple.com/help/app-store-connect/manage-subscriptions/enable-billing-grace-period-for-auto-renewable-subscriptions) and Apple's WWDC23 session 10142, checked 2026-12-11 |

Never write that Apple's sandbox cannot test the grace period. That claim is wrong. Some developers report that the sandbox is unreliable for it; those are forum reports, not Apple's statement. If the sandbox misbehaves, record "not tested in sandbox" and what was seen.

Not confirmed: testing "Ask to Buy" and refunds in Xcode's transaction manager. Check Apple's page before relying on it.

## Android (the Android build of an Expo or React Native app)

**Network** ([Android emulator docs](https://developer.android.com/studio/run/emulator-console), checked 2026-12-11)

| To do this | Do this |
|---|---|
| Slow the network when starting the emulator | Start it with `-netspeed` (for example `edge`) and `-netdelay` (for example `umts`, or a number of milliseconds) |
| Change it while the emulator runs | In the emulator console: `network speed` and `network delay`. `network status` shows the current setting. |
| Go offline | In the emulator console: `gsm data off`. On a real phone: Airplane Mode. |

These settings apply to the emulator's Ethernet and cellular connections, not Wi-Fi.

**Payments.** How to test a failed renewal and grace period with Google Play billing was **not checked** in this research. Not confirmed: read Google's Play Billing testing page today, give the link and today's date, or mark the Android payment steps "not tested".

## Website

**Network.** By hand: the browser's developer tools can switch the page offline and slow it down. This is common practice and was not checked in the research.

**Payments with Stripe** (checked 2026-12-11)

| To do this | Do this | Source |
|---|---|---|
| Send Stripe's events to a local copy of the site | `stripe listen --events invoice.payment_failed,invoice.paid --forward-to localhost:3000/api/webhooks/stripe` | [Stripe CLI: listen](https://docs.stripe.com/cli/listen) |
| A card that is accepted, then fails when charged | Test card 4000 0000 0000 0341 | [Stripe testing](https://docs.stripe.com/testing) |
| A card that always asks for extra bank approval (3D Secure) | Test card 4000 0027 6000 3184 | same |
| Make a "payment failed" event | `stripe trigger invoice.payment_failed` | [Stripe CLI: trigger](https://docs.stripe.com/cli/trigger) |

- `stripe listen` with `--forward-to` **must** also say which events to send: `--events`, `--all-snapshot` or `--all-thin`. Without one of them the command stops with an error. Never give the short form without it.
- Change the address after `--forward-to` to the project's own.
- The command prints a signing secret. The site must use it, or it will reject the events.
- Not confirmed: how `--override` and `--add` behave when the trigger's built-in example already sets a value. Stripe's page does not say that `--add` skips values. Run it once and record the result.

## Automatic test files: only when the owner asks

The owner's decision: the test is a hand checklist. Write the files below only on request. When writing them, say that someone must keep them working as screens change.

**Phone apps: Maestro** ([Maestro docs](https://docs.maestro.dev/get-started/maestro-mcp), checked 2026-12-11)

- Maestro works with React Native and Expo on iPhone and Android, and with SwiftUI. It finds things by `testID` in React Native and `accessibilityIdentifier` in SwiftUI. Ask for these stable names before writing a flow.
- `launchApp` with `clearState: true` gives a fresh start. `inputText` types into the field that has focus, so tap a text field first.
- `maestro mcp` is real and has a tool to look at the current screen. It does **not** save flow files by itself. The flow file has to be written out.
- Not confirmed: how Android Compose `testTag` maps to a Maestro id. For Compose screens prefer finding things by their text.

**Websites: Playwright** ([Playwright docs](https://playwright.dev/docs/api/class-pageassertions), checked 2026-12-11)

- `context.setOffline(true)` switches the page offline. `page.route` can return an error or a made-up answer for a request.
- Playwright has **no** slow-network setting. A delay has to be written inside the route handler. Do not imply a built-in one.
- `toHaveScreenshot` compares pictures of a page. Its `animations` setting is "disabled" by default and `caret` is "hide" by default. Keep them.
- Pictures differ between operating systems. Make and compare them in the same environment. If Docker is used, use the image tag that **matches the installed Playwright version** ([Playwright Docker](https://playwright.dev/docs/docker), checked 2026-12-11). Never write a fixed version number such as 1.64.0 into a recipe: read the installed version from the project.
