# Cancel flows, save offers and win-back

Three places where a subscriber can cancel, and what the owner controls in each. All rows were checked on **2026-12-08**. Recheck after **2027-03-08** for Apple and Google rows (Apple's retention messaging is new and still changing) and after **2027-06-08** for the others.

**This is not legal advice.** The law on cancelling (ROSCA, California, New York, New York City, Massachusetts, the EU withdrawal button, the UK rules not yet in force) is in `master-prompts/onboarding-paywalls/references/subscription-law.md`. Read it for any cancel flow and copy its sources and dates. Only Colorado (row CS12) is added here. Have a lawyer check anything that matters.

## The one rule that never bends

**A save offer may sit beside a visible Cancel button. It never replaces or hides it.** The Cancel button is on the same screen as the offer, easy to see, and works at once. This is fairness test 2, and it is the law in California (subscription law file, row L4) and Colorado (CS12).

## First, find out who bills the customer

| Who bills | Where the customer really cancels | What the owner controls |
|---|---|---|
| **Apple** (bought in the iPhone app) | Apple's own subscription screen, in Settings or opened from inside the app | A screen in the app before Apple's screen; Apple's retention message on Apple's screen (CS1 to CS5) |
| **Google Play** | Play's subscription center | A screen in the app before Play's; Play's own pause, retention offer and resubscribe tools (CS6 to CS9) |
| **The owner's own web billing** (for example Stripe) | The owner's website or app account page | The whole flow. And all the legal duties are plainly the owner's. |

A product sold in more than one way needs each path planned separately. An in-app "cancel flow" does nothing for an iPhone user who cancels in Settings.

**Open legal point** (from the subscription law file): when Apple or Google is the seller, who must meet the cancel duties was not settled by any source read. Tell the owner this needs a lawyer.

## Apple

| # | Fact | Source | Limits |
|---|---|---|---|
| CS1 | **Retention messages set up in App Store Connect, with no server, are open to all developers.** Apple shows the message on its own cancel screen. | [Apple news, 2026-11-04](https://developer.apple.com/news?id=fk9ps3gv); WWDC26 session 309 | Whether access has widened since 2026-11-04 was not checked. |
| CS2 | **The real-time Retention Messaging API is by request only.** The developer fills in Apple's interest form and must pass a performance test in the sandbox. Never tell the owner this API is open to everyone. | Same; [Retention Messaging docs](https://developer.apple.com/documentation/retentionmessaging) | Apple's page still carried a "pre-release" notice on the check date. |
| CS3 | Message kinds: text, text with an image, switch plan (`alternateProduct`, same subscription group only), promotional offer (`promotionalOffer`), and `advancedCommerceInfo` for Advanced Commerce subscriptions only. **Messages set up without a server can only be text, with or without an image and bullets. Switch-plan and promotional-offer messages need the real-time API (CS2).** | [Retention Messaging docs](https://developer.apple.com/documentation/retentionmessaging), change log 1.6, 2026-11-04 | |
| CS4 | Limits: header up to **66** characters, body up to **144** characters (image description 150, bullet 66). In App Store Connect, at most 10 messages per app and one per subscription. **The header and body of an App Store Connect message must not mention offers or prices.** Messages need App Review approval. | [Upload message docs](https://developer.apple.com/documentation/retentionmessaging/upload-message) | |
| CS5 | Real-time API: an HTTPS address with TLS 1.2 that answers within **700 ms** in production, or the request fails and Apple falls back to the App Store Connect message, then the default message. Only promotional offers are signed by the developer; the response itself is plain JSON. | [Setting up the endpoint](https://developer.apple.com/documentation/retentionmessaging/setting-up-retention-messaging-endpoint) | |
| CS5a | Apple's own report shows: Cancellation Screen Views, Saves, Cancellations and Save Rate (1 minus cancellations divided by screen views). **Apple counts a save at once, with no check that the user is still subscribed later.** It has no "offer acceptance" metric by that name. | [App Store Connect analytics help](https://developer.apple.com/help/app-store-connect-analytics/monetization/subscriptions/) | Apple said in WWDC26 session 309 that adopters saw higher save rates on average. **Vendor-reported**, results varied, not a controlled test. Do not quote it as an expected lift. |
| CS5b | No App Review rule was found that restricts a screen in the app shown before Apple's cancel screen. | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) | **Not confirmed**: absence of a rule in the text read. The law in the subscription law file still applies. |

**Whether Apple billing has a pause feature was not checked.** Do not promise a pause to an Apple-billed subscriber. Say "not confirmed", and offer what is confirmed: a text message (CS1), or a cheaper plan or promotional offer once the real-time API is approved (CS2, CS3).

**Order of work on iPhone:** (1) the no-server text message in App Store Connect, because it is open now; (2) apply for the real-time API only if the owner wants plan switches or offers on Apple's screen; (3) a screen inside the app, which reaches only the people who start cancelling there, and which must lead straight on to Apple's screen.

## Google Play

| # | Fact | Source | Limits |
|---|---|---|---|
| CS6 | **Pause is on by default** for all subscriptions and can be switched off in Play Console. The user can pause for 1 week to 3 months depending on the billing period (weekly plans: 1 to 4 weeks; monthly and longer: 1 to 3 months). The pause starts when the current period ends; the user loses access and is not charged; it resumes by itself. | [Play subscription lifecycle](https://developer.android.com/google/play/billing/lifecycle/subscriptions) | Google says the lengths may change. The 3-month limit is a platform limit, not a retention finding. A paused subscription cannot get a retention offer. |
| CS7 | **Retention offers** appear only inside Play's own cancel flow, not in the app. One discount, by percentage, for 1 to 52 billing periods; at most one offer shown. Set by rule (how long the user has paid, an optional cooldown) or per user through the API. Not available to paused subscriptions or those in grace or on hold. Needs the app's server to receive Play's real-time notifications. | [Play retention offers](https://developer.android.com/google/play/billing/retention-offers) | Google gives no performance figures. |
| CS8 | **Win-back on Play:** a user who cancelled but still has time left can tap Resubscribe in Play. A user whose subscription ended can resubscribe for up to one year. The developer can make win-back offers limited to past subscribers and decides in the app who gets them. | Same | |
| CS9 | Play policy: the app must clearly say how to manage or cancel, and give an easy online way to cancel or a link to Play's subscription center. A missing manage or cancel link in account settings is listed as a violation. | [Play subscriptions policy](https://support.google.com/googleplay/android-developer/answer/9900533) | The policy text has no rule on save offers. Play also asks cancelling users why; the exact Console report names were not opened (**not confirmed**). |

## The owner's own web billing

The owner builds every screen. Read the subscription law file first; the duties are the owner's.

A flow that passes the five fairness tests:

1. **A "Cancel subscription" link in account settings**, easy to find, online, in the same place the customer signed up.
2. **Optional: one question, "What's the main reason?"** It can be skipped. It must not block.
3. **Optional: one offer that fits the reason**, with the **Cancel button beside it on the same screen**, plain and working at once. At most one offer screen.
4. **Cancel confirmed at once**: the date access ends, a confirmation the customer can keep, and no more charges.
5. No shaming words, no countdowns, no "are you sure?" loops.

For EU customers the withdrawal function (subscription law file, row L8) is a separate thing from this cancel flow.

## What is known about which offer works

Almost nothing independent. No published controlled study was found comparing a pause with a discount at cancellation, or testing win-back timing. Everything below is **vendor-reported** by Churnkey, a company that sells cancel-flow software, about its own customers.

| # | Statement | Source | It does not show |
|---|---|---|---|
| CS10a | "Budget limitations" was the most common reason given for cancelling, 33%. | [Churnkey, State of Retention 2025](https://churnkey.co/reports/state-of-retention-2025); 2024 data; about 3 million cancel sessions, "over a thousand companies" | How companies were chosen. Answers are what people ticked, not what they did. The report itself says budget answers often hide product frustration. |
| CS10b | At the offer screen, discounts were accepted in 53.9% of cases and pauses in 19.2%. | Same report, table | Whether anyone stayed. Acceptance is not retention. No control group. What each is a share of is not defined. The report's text also calls 53% a share of accepted offers, which is a different thing. |
| CS10c | "Paused subscribers resume at 54 percent on average"; "save-discounts retain only 22 percent". | [Churnkey library page](https://churnkey.co/growth/library/pause-offer-at-cancellation), updated 2026-06-09 | No sample, no time window, no control group. The two figures are shares of different groups and **cannot be compared**. The words "propensity-matched" are not on the page. Never write "pause retains twice as many". |
| CS10d | Guidance: cap a pause at 3 months; start a discount at "30% off for 3 months"; set a 3-month cooldown before the same person can get another offer. | Churnkey documentation ([pause](https://docs.churnkey.co/cancel-flows/offers/pause-subscription), [discounts](https://docs.churnkey.co/cancel-flows/offers/discounts)) | Any data. These are a vendor's suggested starting settings. **Hypothesis.** |
| CS10e | Churnkey's "save rate" counts a session as saved when the person simply closes the screen. | [Churnkey save rate docs](https://docs.churnkey.co/cancel-flows/analytics/save-rate) | Lasting retention. Do not compare save rates between tools; each defines it differently. Apple's also counts a save at once (CS5a). |

What follows from this:

- **Which offer to show first is a hypothesis.** Pause first is a reasonable one to start with, because it costs no price cut, and where the platform has its own pause (CS6) it costs nothing to build. Say it is a hypothesis.
- **Match the offer to the reason** (a pause for "taking a break", a cheaper plan for "too expensive", help for "couldn't find what I needed"). Hypothesis.
- **A cooldown** so nobody gets a discount every time they press Cancel. Hypothesis, and plain sense.
- **Measure the real thing:** of the people who took each offer, the share still paying 60 to 90 days later. Count people who only closed the screen separately. A "save rate" on the day is not the result.

## Win-back (people who have already left)

- **Platform tools:** Play's Resubscribe and win-back offers (CS8). For Apple, offers to past subscribers exist as a store feature, but their rules were **not checked** in this research; open Apple's current documentation before planning one.
- **Messages:** a win-back email, text or push is **marketing**. It needs the consent described in [failed-payments-and-messages.md](failed-payments-and-messages.md) (rows ML1 to ML4), and a promotional push needs an explicit opt-in under Apple's rule ([platform-notifications.md](platform-notifications.md), PN1).
- **Timing and expected results: nothing verified.** No independent evidence on when to send or how many return. Plan it as a hypothesis: a small number of messages, an honest subject, one clear offer or one clear reason to return, an easy way to stop the messages. If numbers allow, hold back a group that gets nothing, and compare.

## Colorado

| # | Point | Source | Limits |
|---|---|---|---|
| CS12 | **Colorado SB25-145** (changes C.R.S. 6-1-732). A subscription that could be started online must be cancellable online, with "one-step online cancellation". A business may show a discount, a retention benefit or information about the effects of cancelling **only if it shows, at the same time, a prominent direct link to cancel that stays close by.** Most of the act took effect 2025-08-06. From 2026-02-16 "consumer" includes business buyers. It applies to contracts offered or renewed from those dates. | [Colorado SB25-145](https://leg.colorado.gov/bills/SB25-145), signed 2025-06-03 | Read from the signed bill text. How it applies when Apple or Google is the seller was not checked. Not legal advice. |

## Do not use

- "Pause-first retains twice as many", "54% against 22%", "propensity-matched". See CS10c.
- "A save rate of 54% overall, 36.4% for AI products." No source found.
- "The FTC Click-to-Cancel rule requires...". It was struck down and never took effect (subscription law file, L1).
- "Apple's retention messaging API is open to all." Only the no-server setup is (CS1, CS2).
- "Apple tracks offer acceptance." See CS5a.
- "Mobbin's study of 393 cancel flows found that iPhone users cancel in Settings." The findings could not be opened, and nothing found says this.
- Win-back return rates by how long ago the person left (for example "8 to 10% in the first 30 days, under 1% after a year"). An unsourced table from a company that sells win-back services to gyms and similar businesses.
- "Good win-back is 3 to 8%", and a fixed "14-day quiet period, then four phases". Not found at the named source, which gives several conflicting figures.
- "Cancel in 2 or 3 steps" as a legal rule. No law read gives a step count (subscription law file).
