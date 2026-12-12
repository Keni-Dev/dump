# Paid ads basics (Apple Ads, Meta, TikTok)

What the ad platforms themselves document, for an owner with a small budget. Paid ads are in scope. This file gives no cost to expect and no result to expect.

**Read the paid ads guard in `SKILL.md` first.** No ad plan until the owner can see which installs came from which ad and has set a daily limit, or has passed the guard in their own words. This skill never spends money, never creates an ad account and never signs up for anything.

**All rows were checked on 2026-12-11. Recheck after 2027-06-11**, and always before the owner spends money. Ad platforms change often. To recheck, open the source link. If you cannot, write "not confirmed today".

Where other parts of an ad live:

- The words and hooks of an ad video: [app-story-scripts](../../app-story-scripts/SKILL.md).
- The video file, its size, length and sound limits for Meta and TikTok: [marketing-video](../../marketing-video/SKILL.md), file [short-form posts and paid ads](../../marketing-video/references/short-form-and-ads.md).
- How to see which installs came from which ad: [measuring what worked](measuring-what-worked.md).

## Before any ad runs

1. The guard is passed.
2. The store page is ready ([store and search facts](store-and-search-facts.md)). An ad only sends people to that page.
3. The owner has written the stop rule and their own guess ([channel choice](channel-choice.md)).
4. The owner has read the platform's current help page for the ad type. This file is a starting point, not a manual.

## Apple Ads (ads inside App Store search)

| ID | Fact | Source |
|---|---|---|
| P1 | **The name.** Apple Search Ads was renamed **Apple Ads** on 2025-04-14. Older guides use the old name. | [Apple Ads news](https://ads.apple.com/news) |
| P2 | **More ad places in search results.** Apple said ads would be added further down search results from early 2026. As reported from Apple's email to developers, this began on 2026-03-03 in the UK and Japan, with other markets such as the US by the end of March, in phases. Apple's wording is "multiple slots further down". The 3 March date comes from a press report of Apple's email, not from Apple's page. | [Apple Ads news](https://ads.apple.com/news) (2025-12-17 post) |
| P3 | **Two ways to bid.** Manual bidding is the default. "Maximize Conversions" (announced 2026-02-25) is a second choice: the owner gives an average cost goal, and the daily cost may be above or below it. It needs an automated ad group with Search Match turned on, and works in search results only. It is an average goal, not a cap. Manual bidding still exists. | [Apple Ads help, Maximize Conversions](https://ads.apple.com/app-store/help/campaigns/0095-maximize-conversions) |
| P4 | **Age and gender targeting breaks install tracking.** From September 2026, Apple's install-tracking answer (the AdServices "attribution payload") says "not from an ad" for campaigns that use age or gender targeting. Apple gives only the month. | [Apple, AdServices changelog](https://developer.apple.com/documentation/adservices/changelog.md) |
| P5 | **Age and gender targeting also cuts reach.** Apple says 78 percent of App Store search volume on iOS 17 and later came from devices with Personalized Ads turned off (Apple's 2024 financial year), and that age or gender settings leave those people out. This is a share of searches, not of people. | [Apple Ads help, audience settings](https://ads.apple.com/app-store/help/ad-groups/0021-modify-audience-settings) |

**What P4 and P5 mean:** leave age and gender open in Apple Ads unless there is a strong reason. Narrowing them hides most searches from the ad and stops the owner seeing which installs the ad brought.

## Meta (Facebook and Instagram ads)

| ID | Fact | Source |
|---|---|---|
| P6 | **Reporting windows.** Since 2026-01-12, Meta's reporting interface for developers (the Ads Insights API) no longer returns the 7-day-view and 28-day-view windows. Still there: 1-day click, 7-day click, 28-day click, 1-day engaged view, 1-day view. 28-day click was **not** removed. This is a change to reports through that interface. It does not by itself change the default setting in Ads Manager. | [Meta developer blog, 2025-10-16](https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/) |
| P7 | **Counting the same event twice.** If a website sends an event both from the browser (Pixel) and from the server (Conversions API), Meta treats them as one only when the event ID and the event name match on both, and both arrive within 48 hours. If they do not match, the event is counted twice and results look better than they are. | [Meta, deduplicate Pixel and server events](https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events/) |
| P8 | **Value Rules.** Meta lets an advertiser raise or lower bids for groups such as age, gender, device or place: up by 1% to 1000%, down by 1% to 90%. Meta gives no recommended percentages. Any set of percentages seen in a blog is that writer's opinion. | [Meta, Value Rules](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/value-rules.md) |

How many different ads Meta "needs": Meta publishes no number. See [what people say, unchecked](what-people-say-unchecked.md). The only safe statement is that ads should be really different from each other, not small edits of one.

## TikTok ads

No fact about how TikTok ads perform, or about TikTok ad settings, was confirmed from TikTok's own pages in this research. Before planning a TikTok ad, open TikTok's current help pages and read them.

What was confirmed concerns paid posts by creators, in [creators and disclosure](creators-and-disclosure.md) (row C3). Boosting a creator's post as an ad (TikTok calls this Spark Ads) needs the creator's permission for a set length of time. Ask the creator how long the permission lasts and check that it ends after the campaign does. The length options were only partly confirmed; see the unchecked list.

## Vendor numbers (other people's apps, never targets)

These are real published figures. They are here so that a number the owner has seen can be labelled correctly. **Never use one as what the owner should expect. Never divide the owner's budget by one.** Show one only when the owner asks what others report, or brings up a number themselves, with all of its labels, and say it is not a forecast. Do not offer one unasked.

| Figure | Where it comes from | What it does not tell you |
|---|---|---|
| Apple Ads, US, apps that are not games, by campaign type: cost per install $2.84 (brand), $3.10 (discovery), $5.31 (generic) | AppTweak, about 2,800 US advertisers, January to December 2025, middle values across monthly rows, not weighted by spend. Published 2026-08-19. Label: **vendor**. | What this owner's keywords, store page or category will cost. Half of the rows were above the middle. |
| Meta, cost per paying user by what the ad is set to aim for: Subscribe $42.77, Start Trial $57.32, Purchase $82.23 | Adapty, about 5,000 subscription apps that use Adapty, 45 countries, July to September 2026, middle values. Label: **vendor**. | Whether aiming for one event causes a lower cost. Apps that pick each setting differ. Trials that turn into payment after day 7 are left out. |
| "$1,000 on Apple Ads buys 65 payers in Brazil and 15 in the US" | Adapty, apps running Apple Ads through Adapty in 2025. A headline figure; the kind of average is not stated. Label: **vendor**. | Anything about one owner's app. The often-quoted "14 times" gap is about cost per tap, not cost per payer. |
| "Almost 65% of downloads happen directly after a search" | Apple's own advertising page. No sample, no year. Label: **Apple marketing**. | How it was measured. |

Sources: [AppTweak, Apple Ads benchmarks](https://www.apptweak.com/en/aso-blog/apple-ads-benchmarks); [Adapty, Meta ads benchmarks](https://adapty.io/meta-ads-benchmarks/); [Adapty, Apple Ads for subscription apps](https://adapty.io/apple-ads-for-subscription-apps/); [Apple Ads, Advanced](https://ads.apple.com/app-store/advanced). All checked 2026-12-11.

## A small first test, once the guard is passed

This is a shape for the owner's own plan, not a recipe from any platform.

- One platform. One ad group or one small set of ads.
- The daily limit the owner named, set inside the platform as well as written in the plan.
- A fixed number of days, chosen before starting.
- The owner's guess, written down first.
- Count per ad: money spent, installs the owner can tie to that ad, and what those people did next (opened the app again, started a trial). See [measuring what worked](measuring-what-worked.md).
- At the end, compare with the guess and with the stop rule. A handful of installs cannot show that one ad is better than another. Say so. Reading the numbers goes to the [data analysis prompt](../../research-development/06_data_analysis.md).

## Never

- Never state a cost, click rate, conversion rate or return on spend as what the owner will get.
- Never say an ad format "performs better by X%". The well-known Spark Ads "69% more conversions, 30 to 40% lower cost" line has no TikTok source.
- Never put a rating, a user count or a quote in an ad unless it is true today and the owner can show it.
- Never send a paid ad to anything other than the store page or the owner's own site without checking the platform's rule first.
