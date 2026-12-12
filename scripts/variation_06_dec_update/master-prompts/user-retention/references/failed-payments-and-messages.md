# Failed payments, and the consent rules for messages

Two things: what to do when a renewal payment fails, and which messages (payment notices, win-back offers) need whose consent. All rows were checked on **2026-12-08**. Recheck after **2027-03-31** for the vendor figures and after **2027-06-08** for the legal rows.

**This is not legal advice.** The message rules below are a dated summary of what the named sources say. National and state laws differ. Have a lawyer check anything that matters. Subscription law (cancelling, renewal notices) is in `master-prompts/onboarding-paywalls/references/subscription-law.md`.

## First, find out who bills the customer

| Who bills | What happens when a payment fails | Where the settings live |
|---|---|---|
| **Apple or Google Play** | The store retries by itself and can give the user a grace period. The store also tells the user. | **Not here.** Grace and hold settings are set at build time and belong to the onboarding-paywalls skill: `master-prompts/onboarding-paywalls/references/store-rules-and-fees.md`, rows R1 to R7. Do not re-decide them here. |
| **The owner's own web billing** (for example Stripe) | The owner's billing tool retries on its own settings. The owner writes the messages. | The billing tool's dashboard, and this file. |

For store billing, what this skill adds is the part inside the app: notice when the store reports a payment problem, show a plain "update your payment method" message that opens the store's own payment screen, and keep access during grace as those settings say.

## What is known

Very little that is independent. The figures below are **vendor-reported**. They may be used for comparison with the owner's own numbers, with the source and its limits. They are never targets.

| # | Statement | Share of what | Source and sample | It does not show |
|---|---|---|---|---|
| FP1 | The middle company recovered 29.4% of the failed charges its recovery tool tried to recover (July to September 2026). The middle half of companies fell between 16.0% and 47.5%. | Recovered charges out of failed charges the tool worked on, one figure per company | [Baremetrics recovery benchmarks](https://baremetrics.com/blog/subscription-payment-recovery-benchmarks), Q3 2026 | Anything about app-store billing. The sample is customers of Baremetrics' own recovery tool, mostly web software billed through Stripe. The number of companies is not given. |
| FP2 | 17% of recovered payments were paid **before the first message went out**. Counting them as wins for the messages makes the messages look about 20% better than they are. | Recovered payments in the same sample | Same | A per-company figure. It is a reason to measure properly (see below), not a number to expect. |
| FP3 | Billing errors are 32.2% of cancellations on Google Play and 15.2% on the App Store. | All cancellations recorded on each store, split by reason | [RevenueCat, State of Subscription Apps 2026](https://www.revenuecat.com/state-of-subscription-apps-2026/); 115,000+ apps using RevenueCat; 2025 data | Why the stores differ. The report's headline rounds these to 31% and 14%; use the chart figures. |
| FP4 | Failed payments as a share of all churn, by kind of business: software 22%, digital goods 29%, insurance 9% (others in between). | Share of churned customers, by count | A table credited to Stripe (2024 data), printed by [Churnkey](https://churnkey.co/blog/involuntary-churn-benchmarks) | **Second-hand.** Stripe's own guide sits behind a sign-up form and was not opened. No sample size or region. 22% is the software category, not an average of all businesses. |

## A message sequence for the owner's own billing

No independent evidence was found on the best retry timing, the best number of messages or the best wording. So the structure below is a **hypothesis** built from the rules in this file, not a proven recipe.

1. **Let the billing tool's automatic retries run first.** Some payments recover with no message at all (FP2). Whether "smart" retry timing beats a fixed schedule: **not verified**; no controlled comparison has been published.
2. **Switch on the card-network account updater** if the billing tool offers one (it replaces expired card details automatically). The mechanism is real. How much it recovers: **not verified**; no source gives a rate.
3. **First notice:** plain and factual. What happened, what the customer needs to do, one link to update the payment method, the date access will stop. **No offer, no upsell, no discount** in this message (rows ML1 and ML4 say why).
4. **One or two reminders** before access stops. Same content, same tone.
5. **A final notice** when access stops, with how to come back.
6. In the app or on the site: a visible banner with the same link.
7. **No shaming and no false urgency** (fairness tests 1 and 5). "Your payment didn't go through" is true. "Act now or lose everything forever" usually is not.
8. Anything sent after this point to bring the customer back is a **win-back message**, which is marketing. See the consent rows below and [cancel-save-winback.md](cancel-save-winback.md).

Text messages: a failed-payment text is allowed only with the consent in row ML2. If unsure, use email and the in-app banner only.

## What to measure

- Failed payments, split three ways: **recovered before any message was sent**, **recovered after a message**, **not recovered**. Without the first group, the messages get credit they did not earn (FP2).
- The share of all ended subscriptions that ended because of a failed payment, split by store (compare with FP3, naming its source).
- Of recovered customers, the share still paying one renewal later.

## Consent rules for messages (dated; not legal advice)

The key split in every region: a **service message** (your payment failed, your plan ends Friday) is treated differently from **marketing** (come back for 50% off).

| # | Region | What the source says | Source | Limits |
|---|---|---|---|---|
| ML1 | **US, email (CAN-SPAM)** | A message whose main purpose is to tell the recipient about a change in their standing with a subscription is "transactional or relationship". A plain failed-payment notice is that, and is exempt from the rules for commercial email (it still may not use false sender information). **A mixed message counts as commercial if the subject line would read as an ad, or if the service content is not at the start of the body.** So an offer placed at the top of a failed-payment email can turn it commercial. A win-back email is commercial: it needs a working opt-out, a real postal address and to be identifiable as an ad, and opt-outs must be honored within 10 business days. CAN-SPAM does not require consent in advance. | [15 U.S.C. 7702](https://www.law.cornell.edu/uscode/text/15/7702)(17)(A)(iii); 16 CFR 316.3(a)(2); 15 U.S.C. 7704 | The 7704 details were summarized from the statute's structure, not quoted. State laws were not checked. |
| ML2 | **US, text messages (TCPA rules)** | Texts count as calls. An automated text that is **marketing** (a win-back offer) needs the recipient's **prior express written consent**: a signed agreement, which may be electronic, and which cannot be a condition of buying. An automated **informational** text (a failed-payment notice) needs **prior express consent**, which giving the number for that purpose can supply. Consent can be withdrawn by any reasonable means and the request must be honored within 10 business days. | [47 CFR 64.1200](https://www.law.cornell.edu/cfr/text/47/64.1200) | Whether a texting tool counts as an "autodialer" depends on the facts. State laws (for example Florida, Oklahoma) were not checked. Ask a lawyer before any marketing text. |
| ML3 | **EU, email and text (ePrivacy Directive, Article 13; GDPR Article 21)** | Direct marketing by electronic mail needs **prior consent**. Exception ("soft opt-in"): a business that got a customer's address in the course of a sale may market **its own similar products** to them, if the customer was given a free and easy way to refuse when the address was collected **and in every message**. So a win-back email to a former paying customer can rely on this only for the same or a similar product, and only if the refusal option was offered at signup. Anyone can object to direct marketing at any time, and it must then stop. A plain failed-payment notice is not direct marketing. | [Directive 2002/58/EC, consolidated](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02002L0058-20091219) | Each country's own law applies and they differ (Germany included; its national rules were **not checked**). **Whether an app push notification counts as "electronic mail" is unsettled.** Treat a marketing push as needing the phone's permission, an explicit in-app opt-in (Apple's rule, [platform-notifications.md](platform-notifications.md) PN1) and an easy opt-out, and check national guidance. |
| ML4 | **UK, email and text (PECR, regulation 22)** | Unsolicited direct marketing by email or text needs consent, with the same kind of soft opt-in as the EU: details obtained during a sale, similar products only, a simple way to refuse at collection and in every message. **A message with any promotional element is treated as direct marketing, even if that is not its main purpose.** This is stricter than the US test: a UK failed-payment email with a discount added becomes marketing. | [PECR regulation 22](https://www.legislation.gov.uk/uksi/2003/2426/regulation/22) | The regulator's guidance pages could not be opened; that wording comes from search excerpts. |

Practical effect of ML1 to ML4: **keep failed-payment messages free of offers everywhere.** Send offers only as separate marketing messages, to people whose consent or soft opt-in covers it, with an opt-out in each one. Ask the owner whether the signup form offered a way to refuse marketing. If it did not, EU and UK win-back email needs fresh consent.

## Do not use

Each of these appeared in the source report. None could be traced to an original measurement.

- "Failed payments cost subscription businesses $129 billion." A 2024 press release by Recurly, a billing vendor: a projection of what its own product might recover, not a measured loss.
- "Smart retries lift recovery by 25%." A misreading. Stripe's 25% is the share of lapsed subscriptions that lapse because a payment failed.
- "Failed payments are 20 to 40% of all churn."
- "A median recovery rate of 47.6%" (credited to Recurly), and any comparison of it with FP1. They would count different things even if the figure were found.
- "Best-in-class recovery is 70 to 85%" or "adds 10% to revenue".
- "Account updaters recover up to 20% before any retry."
- "31% on Google Play, up, against 14% on the App Store, down." Use FP3; the App Store share did not fall.
