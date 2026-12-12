# Push notifications, widgets and Live Activities: platform facts

What Apple's, Google's and Expo's own pages say. All rows were checked on **2026-12-08**. Recheck after **2027-03-08**: platform pages change with each release, and Apple's yearly changes are announced in June.

These rows are **platform rules**, not claims about retention. Nothing here says a notification keeps users. Any plan built from them is a **hypothesis** until measured (see [evidence-ladder.md](evidence-ladder.md)).

## Apple: rules

| # | Rule | Source | Limits |
|---|---|---|---|
| PN1 | Push must not be required for the app to work. Push must not carry sensitive personal information. **Push must not be used for promotions or direct marketing unless the user has explicitly opted in**, through consent wording shown in the app, and the app gives a way to opt out. | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), 4.5.4 | A discount, a win-back offer or "upgrade now" is promotion. A reminder the user set up is not. |
| PN2 | Widgets, extensions and notifications must relate to the app's content and function. Ads must not appear in extensions, widgets or notifications. | Same page, 2.5.16 and 2.5.18 | |
| PN3 | **iOS shows the permission prompt once.** The answer is recorded; asking again shows nothing. Apple advises asking in context (for example after the person schedules a first task), not automatically at first launch. | [Asking permission to use notifications](https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications) | The page gives no recovery flow after "Don't Allow". Sending the user to the app's page in Settings is common practice, not stated there. |
| PN4 | **Provisional delivery.** Requesting `.provisional` shows no prompt. Notifications then arrive quietly: only in Notification Center, with no sound, banner or Lock Screen alert, and with Keep and Turn Off buttons. | Same page | Quiet means few people see them. No data here on how many tap Keep. |
| PN5 | Interruption levels: passive (added to the list, screen stays dark), active (lights the screen, may play a sound), time-sensitive (breaks through system notification controls), critical (also ignores the mute switch). | [UNNotificationInterruptionLevel](https://developer.apple.com/documentation/usernotifications/unnotificationinterruptionlevel) | How Scheduled Summary treats each level was **not confirmed** from Apple's text. A daily reminder is not time-sensitive; use active or passive. |
| PN6 | **A Live Activity can be active for up to 8 hours. After that the system ends it and removes it from the Dynamic Island, but it can stay on the Lock Screen for up to 4 more hours. So it can be visible for up to 12 hours.** | [ActivityKit: displaying live data](https://developer.apple.com/documentation/activitykit/displaying-live-data-with-live-activities) | Always state both parts. "At most 8 hours" alone is wrong. |
| PN7 | **Live Activities must not show ads or promotions**, should avoid sensitive information (others can see the Lock Screen), should update only when there is new content, and should not be doubled by a push for the same update. They suit activities with a clear start and end. | [Human Interface Guidelines, Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities) | Design guidance. PN2 is the review rule that bars ads in widgets and notifications. A streak reminder or an offer is not a Live Activity. A meditation session in progress is. |

## Android: rules

| # | Rule | Source | Limits |
|---|---|---|---|
| PN8 | **On Android 13 and later, notifications are off by default for a newly installed app.** The app must ask for the `POST_NOTIFICATIONS` permission. An app that targets API 33 or later chooses when the prompt appears. Google recommends asking in context, after the user has seen the app. | [Notification runtime permission](https://developer.android.com/develop/ui/views/notifications/notification-permission) | No separate change for Android 14 to 16 was found on that page (not confirmed beyond PN11). |
| PN9 | An app that targets API 32 or lower gets the prompt automatically when it first creates a notification channel (usually at startup). **If the user taps "Don't allow" even once, they are not asked again** until they reinstall or the app targets API 33 or later. | Same page | |
| PN10 | **Channels.** Every notification must belong to a channel. After a channel is created, the app cannot change its importance or sound; only its name and description. The user controls each channel in system settings. | [Notification channels](https://developer.android.com/develop/ui/views/notifications/channels) | Practical effect: make separate channels for reminders, account and billing notices, and offers, so a user can mute one kind without blocking all. Decide importance before release. |
| PN11 | **Android 16 Live Updates** (promoted ongoing notifications) are for ongoing, user-started, time-sensitive activities such as navigation, calls and deliveries. Google lists as not appropriate: ads, promotions, chat messages, alerts, upcoming calendar events. | [Live Updates](https://developer.android.com/develop/ui/views/notifications/live-update) | A habit or streak reminder does not qualify. Phone makers may add their own conditions. |
| PN12 | An Android app can ask the launcher to pin its widget (`requestPinAppWidget`). The launcher decides, and the user usually confirms. Check `isRequestPinAppWidgetSupported()` first. | [AppWidgetManager](https://developer.android.com/reference/android/appwidget/AppWidgetManager) | |

## Expo (React Native)

| # | Fact | Source | Limits |
|---|---|---|---|
| PN13 | `expo-notifications`: `requestPermissionsAsync()` asks for permission. On iPhone, pass `ios.allowProvisional` for provisional delivery (PN4). On Android, **the permission prompt does not appear until at least one notification channel exists**, so call `setNotificationChannelAsync` first. Remote push does not work in Expo Go on Android from SDK 53; it needs a development build. | [Expo notifications docs](https://docs.expo.dev/versions/latest/sdk/notifications/) | Check the project's SDK version against the page before writing code. |

## How to plan a reminder (method, built on the rows above)

1. **Is the reminder something the user chose?** A reminder at a time the user picked passes fairness test 3. A push the app decides to send does not, by default.
2. **Ask for permission after first value**, in context, with the app's own short screen first that says what will be sent and how often (PN3, PN8). On iPhone the system prompt can be shown only once, so do not spend it at first launch.
3. **Provisional delivery is an option on iPhone** (PN4) for an app that wants to show what its notifications look like before asking. It is quiet. It is a hypothesis that it helps.
4. **Frequency comes from the user's own schedule and the product's natural use.** A journal used three times a week does not need a daily push. No source checked here supports a "right number per week".
5. **Reminders and promotions are kept apart.** Promotion needs its own explicit opt-in (PN1) and, on Android, its own channel (PN10). Message consent law for marketing is in [failed-payments-and-messages.md](failed-payments-and-messages.md).
6. **Every kind of notification can be switched off in the app** without losing the product (PN1, fairness test 4).
7. **If users may be under 18:** reminders off by default and never during sleep hours ([persuasion-vs-dark-patterns.md](persuasion-vs-dark-patterns.md), K2).
8. **Skip the reminder when the user has already done the thing today.** Hypothesis, and plain courtesy.
9. **Measure** what the [evidence ladder](evidence-ladder.md) lists for push: who returned that day, and who turned notifications off or uninstalled, out of everyone who got the reminder.

For a locally scheduled reminder on iPhone or in Expo, no server is needed. That is an engineering choice, not a rule.

## Widgets

- A widget may show the user's own progress or next session. It may not show ads (PN2).
- **Hypothesis, not verified:** that a widget raises retention. Duolingo wrote (blog, 2023-08-29) that half of the learners who have its widget have a streak of six months or more, and noted itself that people who add the widget are more committed to begin with. That is a **correlation** at one company. Nothing in it says widgets work better than push.
- No Apple page was found that lets an app prompt the user to add its Home Screen widget. Treat this as "no documented way", not as proven impossible. On Android see PN12.

## Do not use

Each of these was looked for at its claimed source and not found. Do not state them as facts or as rules of thumb.

- "71% of uninstalls are triggered by a push notification."
- "6 or more pushes a week means 3.4 times the uninstall risk", or any fixed weekly limit.
- "Messages of 7 words or fewer get 94% more engagement", "1 or 2 emojis lift opens 91%".
- Exact push opt-in rates for iPhone and Android (for example 48.85% and 53.3%). The Airship report behind them is closed to readers without a sign-up. If the owner asks: "roughly half of an app's audience, in one vendor's customer base, not confirmed at the source" and ask for their own opt-in rate.
- "A Live Activity lasts at most 8 hours." See PN6.
- Any claim about how often a Live Activity may be updated. The Apple page with that limit was not read.
- Stories that Duolingo used Live Activities for ads. An unverified forum rumor.
- "Widgets beat push."
