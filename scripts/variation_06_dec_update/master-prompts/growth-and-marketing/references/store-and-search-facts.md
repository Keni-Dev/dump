# Store and search facts

Dated facts about the App Store and Google Play that matter when someone is trying to be found and chosen. Writing the listing itself is the job of the launch kit's store listing file ([corrected draft](../../launch/02_store_listing.draft.md), [original](../../launch/02_store_listing.md)). Screenshot sizes are in [ui-visual-craft](../../ui-visual-craft/references/store-screenshots.md). Store fees belong to [onboarding-paywalls](../../onboarding-paywalls/SKILL.md) and are not repeated here.

**All rows were checked on 2026-12-11. Recheck after 2027-06-11**, and before the owner submits or spends money. To recheck, open the source link and read the page again. If you cannot, write "not confirmed today".

Before using any row to give advice on a listing, do the "Look at real examples first" step in `SKILL.md`: open three real listings in the owner's category.

## Apple App Store

| ID | Fact | Source |
|---|---|---|
| S1 | **Text limits.** App name: 2 to 30 characters. Subtitle: up to 30 characters. Keyword field: up to **100 bytes, not 100 characters**. Plain English letters use one byte each; accented letters and non-Latin scripts use more, so they fit fewer. Each keyword must be longer than 2 characters. Do not repeat the app or company name in the keyword field and do not use other apps' names. Description: up to 4,000 characters. Promotional text: 170 characters, and Apple says it does not affect search ranking. | [Apple, App information](https://developer.apple.com/help/app-store-connect/reference/app-information/app-information) |
| S2 | **Custom product pages** (extra versions of the store page, each with its own link): up to **70 per app**. Keywords from the latest approved app version can be assigned to a custom page, so people who search those words land on that page. This is set per language. A page shows in search only after it is approved and set visible. Apple advises a different keyword set for each page. | [Apple, custom product pages](https://developer.apple.com/help/app-store-connect/create-custom-product-pages/configure-multiple-product-page-versions) |
| S3 | **Product page tests** (Apple calls this Product Page Optimization): up to 3 other versions tested against the original; a test runs up to 90 days or until stopped; one test at a time; it tests icons, screenshots and preview videos; the owner sets the share of visitors; other icons must be inside the shipped app; a test cannot be edited after it starts. Apple recommends waiting for at least 90% confidence before using a winner. | [Apple, product page optimization](https://developer.apple.com/app-store/product-page-optimization/) |
| S6 | **The rating prompt.** Use the system prompt (in Swift, `AppStore.requestReview(in:)`; in SwiftUI, the `requestReview` environment action). The system shows it at most 3 times in 365 days to a person who has not yet rated on that device. The system may decide to show nothing, so never call it from a button. It never appears in TestFlight builds. | [Apple, StoreKit documentation](https://developer.apple.com/tutorials/data/documentation/storekit/skstorereviewcontroller/requestreview(in:).json) |
| S7 | **Review rules.** Apple: trying to manipulate reviews or rankings with "paid, incentivized, filtered, or fake feedback" can get a developer removed from the program. Rule 5.6.1: use the provided prompt; custom review prompts are not allowed. Rule 5.6.3: no manipulating charts, search, reviews or referrals. Apps must not force a rating to unlock a feature. Google Play: no rewards for ratings or reviews, no deceptive pop-ups, no forcing a rating. | [Apple, App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/); [Google Play policy](https://support.google.com/googleplay/android-developer/answer/9898684) |
| S9 | **App Review time.** Apple says it typically reviews at least 50% of submissions in under 24 hours and 90% in under 48 hours, and that incomplete submissions can take longer. "Typically" is not a promise. Plan a buffer for one rejection and a second review. Apple publishes no "7 to 30 days" figure. | [Apple, App Review](https://developer.apple.com/distribute/app-review/) |
| S10 | **TestFlight.** The App Review Guidelines (last updated 2026-10-16) mention TestFlight only in rule 2.2: beta builds belong on TestFlight, and testers cannot be given the app in exchange for payment of any kind. The guidelines contain **no sentence that bans TestFlight links in paid ads**. A ban may exist in another Apple document that was not found. So: "not confirmed". The safe route is still to send paid traffic to the App Store page. | [Apple, App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) |
| S11 | **Text inside screenshots and search ranking: not confirmed.** Apple has not said that the words in screenshots affect ranking, and has not denied it. Apple's 2025 session describes store "tags" made from an app's metadata and checked by people; it does not name screenshots as an input and does not say tags change ranking. Write screenshot captions for the person reading them. Do not plan on them moving search rank. | [Apple, WWDC25 session 328](https://developer.apple.com/videos/play/wwdc2025/328/) |

The 3-per-365-days limit in S6 applies to people who have not yet rated. The section number for "must not force a rating" was not confirmed; cite the guidelines page, not a number.

"Filtered feedback" in S7 is Apple's wording. Reading it to cover a "Do you like the app?" screen that sends only happy people to the store is this skill's reading, and the ban on custom review prompts points the same way. Do not build such a screen.

## Google Play

| ID | Fact | Source |
|---|---|---|
| S4 | **Text limits and wording.** Title: 30 characters. Short description: 80. Full description: 4,000. Google gives **no keyword density figure**. Its guidance says to avoid repeating words and lists of keywords, to use everyday language, and not to copy the short description into the full one. Its policy says repetition can be a violation. | [Google Play, store listing guidance](https://support.google.com/googleplay/android-developer/answer/13393723) |
| S5 | **Custom store listings**: up to 50, not counting the main one. A listing can be aimed at a country, search keywords, ad traffic, pre-registration, or people by buying history. Each country can be aimed at by only one listing at a time. There is no automatic translation. | [Google Play Console Help](https://support.google.com/googleplay/android-developer/answer/9867158) |
| S8 | **Testing before release.** A personal developer account created after 2023-11-13 must run a closed test with at least 12 testers who stay opted in for at least 14 days in a row before it can apply for production. A tester who leaves early does not count, and joining again restarts their count. Do not fill this with fake or idle accounts. | [Google Play Console Help](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en) |
| S12 | **Battery use and being shown.** From 2026-03-01, an Android app that holds the device awake too much in the background (more than 2 hours in 24 for more than 5% of user sessions over 28 days) may be left out of places such as recommendations, and may get a warning on its listing. The wording is "may". | [Android Developers blog](https://android-developers.googleblog.com/2025/11/raising-bar-on-battery-performance.html) |

Not confirmed on Google's page: that the tester number was cut from 20 to 12 in December 2024, and that company accounts are exempt. Leave both out or say "not confirmed".

## Vendor numbers people quote (never targets)

These come from companies that sell store tools. They describe other people's apps. Show one only if the owner asks what others see, with every label below, and never as a goal.

| What is quoted | What the source really says | Label |
|---|---|---|
| "The average App Store conversion rate is 8.56%" (or "25%") | AppTweak's page (2026-05-18) gives 8.56% for the US App Store in 2025, counted as first-time downloads out of product page views, with no sample size. The same page also says "25%" with no period or definition. The two do not agree. Categories differ very widely. | vendor; US; 2025; not a target |
| "You need 4.0 stars, and 4.6 to be featured" | AppTweak's 2026 report says about 95% of featured US App Store apps were rated 4.0 or more and 65% were 4.6 or more (top 1,000 US apps, 2025). That is what featured apps looked like. Neither Apple nor Google publishes a rating needed for featuring. | vendor; what was seen, not a rule |
| "Almost 65% of downloads happen directly after a search" | Apple's own advertising page says this, with no sample or year. It is a marketing line. | Apple marketing; no method given |

A rating goal the owner sets for themselves is fine. A promise that a rating will bring featuring is not.

## What this means for the plan

- Count the keyword field in bytes when the app is sold in a language with accents or a non-Latin script.
- If the owner sends people from different places (a post, a creator, an ad), a separate custom page or listing per place (S2, S5) is one way to tell them apart. See [measuring what worked](measuring-what-worked.md).
- Place the rating prompt after a moment where the person just got what they came for. Never behind a button, never after a "do you like it?" question, never with a reward.
- Use Apple's typical review times for planning, plus room for one rejection.
- Do not state anything from [what people say, unchecked](what-people-say-unchecked.md) as a store rule.
