# Proposed mobile paywall review

Artifact RD-FIXTURE-B-PAYWALL, version 1, 2026-10-17. This is an invented test fixture. The product owner decides whether to revise or launch; no owner decision or approval has been recorded.

The offer may be permissible, but this description is not enough to clear it for launch. Conversion is unknown. I would first make the close control easy to find and use, make the eventual annual charge unmistakable, and justify or remove “best value.”

I examined the supplied description and current public Apple and Google policy pages. I have not seen a screenshot, inspected the app or billing configuration, completed a transaction, or observed customers. This is a desk review of a proposed offer.

| Proposed element | Assessment and next check |
| --- | --- |
| $39.99/year | This states an annual price, but the currency, tax treatment, benefits, and actual renewal amount remain unverified. Apple requires the billed amount to be the leading pricing figure and the full renewal price to be clear. Display the full annual charge prominently. [Apple subscription guidance](https://developer.apple.com/app-store/subscriptions/) |
| Seven-day trial and automatic renewal | These can form a subscription offer. Explain when the trial ends, what will be charged, the billing period, and how to cancel. Google requires this information before enrollment. Check actual trial eligibility and configuration. [Google Play subscriptions policy, “Free trials and introductory offers”](https://support.google.com/googleplay/android-developer/answer/18258653?hl=en-GB_ALL) |
| Annual plan selected | Selection alone does not settle compliance. Make the selected term obvious and allow people to understand and deliberately confirm it. The passages inspected do not provide a blanket approval of preselection; the full interaction remains unreviewed. |
| Tiny close button | “Tiny” is your description, not a measured finding. Google lists an unclear dismiss control as a violation example when people may otherwise miss available access without subscribing. A subscription-only product has a different access context. On iOS, Apple generally recommends a hit region of at least 44 × 44 points; a small icon can have a larger hit region. Check visibility, actual target size, screen-reader labeling, and what dismissal does. [Google policy](https://support.google.com/googleplay/android-developer/answer/18258653?hl=en-GB_ALL), [Apple button guidance](https://developer.apple.com/design/human-interface-guidelines/buttons?changes=latest_1) |
| “Best value” | No other plans, entitlements, or comparison basis were supplied. I cannot substantiate it. Use “Annual plan” until you can explain the comparison accurately. The label gives no evidence of customer value or conversion. |

Apple and Google both support recurring subscriptions, so annual billing and automatic renewal do not by themselves require rejection. Their disclosure requirements still apply. Neither source establishes approval of this particular screen. Geography and checkout channel are missing, so I have made no legal-compliance determination and have not applied a jurisdiction's consumer law. The product's ongoing benefits also need review; Google requires recurring value. [Apple](https://developer.apple.com/app-store/subscriptions/), [Google](https://support.google.com/googleplay/android-developer/answer/18258653?hl=en-GB_ALL)

Use this provisional wording only after verifying the bracketed terms against the store configuration:

> Start your 7-day free trial. Then [localized currency]39.99 is charged for one year. The subscription renews automatically each year at [verified renewal price] until canceled. To avoid the first charge, cancel through [actual cancellation route] by [verified cancellation deadline].

Show the included benefits, trial eligibility, restore or sign-in route where applicable, and Terms and Privacy links. Apple requires the sign-up screen to identify what the subscription provides and include a route for existing subscribers to sign in or restore purchases. [Apple subscription guidance](https://developer.apple.com/app-store/subscriptions/)

The arithmetic $39.99 ÷ 12 = about $3.33/month is a comparison equivalent. It is not a monthly payment option. If used, keep the full annual amount more prominent, as Apple and Google require for annual pricing. [Apple](https://developer.apple.com/app-store/subscriptions/), [Google](https://support.google.com/googleplay/android-developer/answer/18258653?hl=en-GB_ALL)

There is no defensible conversion forecast here. We do not know the customer, product benefit, alternatives, acquisition channel, eligible traffic, baseline, or purchase history. Annual preselection and a trial are hypotheses to investigate. A rise in trial starts would not establish more paying customers or higher profit. Costs, fees, taxes, refunds, and retention are missing, so contribution and lifetime value are unknown.

The smallest useful next step is a realistic draft with the terms above, followed by a comprehension check: can intended users explain the first charge, renewal period, cancellation route, and access after closing? No participants have been recruited and no check has run. The product owner would choose the draft; a researcher would need authorization and suitable participants for that check.

Before a later experiment, verify unique eligible paywall views against billing and entitlement records. Define trial-start rate as unique eligible accounts starting the offered trial divided by unique eligible accounts shown that offer. Define trial-to-paid rate separately as trial starters with a successful first payment divided by trial starters whose scheduled charge and agreed billing-recovery window have passed. Record offer version, platform, currency, timezone, exclusions, repeat-account handling, and the exact follow-up window. Track refunds, complaints, billing/access errors, and paid activation alongside payment. Do not pick a winner on trial starts or an immature cohort. Traffic is unknown, so an A/B test and its sample size are not yet justified.

Three details would change this review:

1. Which platform and checkout channel will you use, in which countries and currency?
2. What does the subscription provide, what other plans exist, and what are the configured trial, renewal, eligibility, and cancellation terms?
3. Can you provide the draft screen and complete flow, plus eligible traffic and baseline payment/refund records if they exist?

The receiving product owner should review a revised screen and configuration together before launch. Reopen this assessment when those artifacts, target jurisdictions, product benefits, or mature payment evidence arrive. All web sources above were inspected on 2026-10-17; they are live pages, not an archived policy version. The dedicated Google subscriptions URL returned a tool error, so the review used the subscriptions section of Google's consolidated official policy page.
