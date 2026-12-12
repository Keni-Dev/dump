---
name: user-retention
description: Plan or review how a live subscription product keeps its users, for an iPhone app in SwiftUI, a React Native or Expo app, or a website. Covers cancel flows and save offers (Apple's and Google's own cancel screens and the owner's web billing), failed payments, win-back messages, push notifications, widgets and Live Activities, streaks, points and leagues, and "why is retention low?". Every claim is labelled proven, vendor-reported, correlation or hypothesis, every platform rule and legal point carries its source and the date it was checked, and no target retention number is given. Use when people cancel, stop paying, stop opening the app, or when the owner wants a reminder, a streak or a win-back plan. Price, trial, the onboarding paywall and what is disclosed at signup belong to the onboarding-paywalls skill, not this one.
---

# User retention

Help the owner of a live subscription product with a leak: people cancel, a card fails, people stop coming back. Give back a plan or a review that fits their platform and countries, with store rules and legal points dated, each claim labelled by how strong its evidence is, and a list of what to measure to find out whether the change worked.

This skill is a short entry point. The facts live in the reference files. Read only the files the chosen route names.

Platforms covered: iPhone (SwiftUI), React Native / Expo on iOS and Android, websites with the owner's own billing. Flutter is out of scope.

## The main rule

**Psychology forms a hypothesis. It does not prove an effect.** A claim that something changes retention needs the owner's own cohort or cancellation data, or a study of a comparable product.

- Label every claim in the answer with one of four words: **proven**, **vendor-reported**, **correlation**, **hypothesis**. [The evidence ladder](references/evidence-ladder.md) says what each word means and how to write it.
- **Never give a target retention number.** Ask for the owner's own figures. Compare them with a benchmark only with its source, sample, year and what it is a share of, and say what the benchmark does not show. Never combine numbers from different sources. See [benchmarks](references/benchmarks-with-denominators.md).
- **Never promise a lift.** Not for a streak, a push, a save offer or anything else.
- A pattern seen in a famous app shows what that app does. It does not show that the pattern raises retention.
- Every platform rule and legal point carries its source and "checked" date, copied from the reference file. If today is past the row's "recheck after" date, open the source again or write "not confirmed today".
- Nothing from a "Do not use" or "Not verified" list is stated as a rule. If one is useful as an idea, call it "hypothesis, not verified".
- **Legal content is not legal advice.** Say so. Subscription law (cancel duties, save-offer rules, renewal notices) lives in [the onboarding skill's law file](../onboarding-paywalls/references/subscription-law.md). Point to it. Do not restate it from memory.

## When to use this, and when not

| The request is about | Use |
|---|---|
| Price, trial length, plans, the onboarding paywall, web checkout | [onboarding-paywalls](../onboarding-paywalls/SKILL.md), and the [pricing prompt](../research-development/05_paywall_and_pricing.md) when there is sales data |
| Fonts, colors, a token file | [brand-tokens](../brand-tokens/SKILL.md) |
| The visual craft of one screen (sizes, contrast, dark mode) | [ui-visual-craft](../ui-visual-craft/SKILL.md) |
| Animation and haptics, for example the streak flame | [interaction-motion](../interaction-motion/SKILL.md) |

**The boundary with onboarding-paywalls.** That skill owns what is set at build time: the cancel path disclosed at signup, the billing grace and hold settings (its rows R1 to R7), the one second offer shown when someone closes the onboarding paywall, and price and trial. Do not change or re-decide those here. This skill starts after the first session: someone is leaving, a payment failed, or someone has already gone. This skill decides whether a streak exists and what its words say; the other skills decide how it looks and moves.

## Ask before you plan

Work out what you can from the request. Then ask only what is missing, one short question at a time, in plain words, saying why you ask.

1. **Which kind of retention problem?** People stop opening the product, people cancel on purpose, payments fail, or people have already left. Each has a different route.
2. **Do real numbers exist?** For example how many new users return, how many cancel, how many payments fail. If no: the route is "Screens or ideas only". This is the default.
3. **May any users be under 18?** Ask this for each app, every time. Until the owner says "adults only", stay on the careful side: streaks, reminders and loss-framed words start off or mild, and suggest a legal check before launch. See [persuasion and dark patterns](references/persuasion-vs-dark-patterns.md).
4. As the route needs: platform, countries, and who bills the customer (Apple, Google Play, or the owner's own web billing such as Stripe).

**Ethical posture.** If the project has an `emotional_strategy.md` (made by [the emotional discovery prompt](../v2/01_emotional_discovery.md)), read its ethical posture (Calm, Adaptive or Engagement) and follow it. Do not ask again. Do not rename the choices. If there is no such file, use the five fairness tests below as they stand.

If the owner cannot answer, write "not known", say which decision stays open, and carry on with what does not depend on it.

**A bare request** such as "Retention is bad. Fix it." has no route yet. Reply with question 1 only, say why you ask, and stop. Do not list fixes. A reply that only asks a question needs no reference search. If the owner answers "not sure", do not guess which problem is most common: go to "Screens or ideas only" and start with a measurement plan that would show which of the four it is.

## Routes

| Starting request looks like | Read |
|---|---|
| "Design or review my cancel flow / save offer" | [cancel, save and win-back](references/cancel-save-winback.md), [subscription law](../onboarding-paywalls/references/subscription-law.md), [reference search](references/reference-search.md) |
| "Card payments fail and people vanish" | [failed payments and messages](references/failed-payments-and-messages.md). Grace and hold settings stay with onboarding-paywalls ([store rules](../onboarding-paywalls/references/store-rules-and-fees.md), rows R1 to R7). |
| "Win back people who left" | [cancel, save and win-back](references/cancel-save-winback.md) (win-back part), [failed payments and messages](references/failed-payments-and-messages.md) (consent rules for messages), [reference search](references/reference-search.md) |
| "Plan my push notifications / widget / Live Activity" | [platform notifications](references/platform-notifications.md), [reference search](references/reference-search.md) |
| "Should I add a streak / points / a league?" | [streaks and habits evidence](references/streaks-and-habits-evidence.md), [persuasion and dark patterns](references/persuasion-vs-dark-patterns.md), [reference search](references/reference-search.md) |
| "Why is retention low? Here are my numbers" | First the [data analysis prompt](../research-development/06_data_analysis.md). Then this skill's references for what to try, and [benchmarks](references/benchmarks-with-denominators.md) for comparison. Tests go to the [experiments prompt](../research-development/08_prototyping_and_experiments.md). |
| "What retention should I aim for?" | [benchmarks](references/benchmarks-with-denominators.md). Give no target. |
| Screens or ideas only, no numbers | "Screens or ideas only" below |

A request can need two routes (for example a cancel flow and a reminder). Run each one and keep their answers apart.

## The five fairness tests

A mechanic is fair only when all five hold. If one fails, say "not recommended" and say which test failed. Worked examples are in [persuasion and dark patterns](references/persuasion-vs-dark-patterns.md).

1. **Honest.** What the screen says is true. No fake urgency, fake counters or invented progress.
2. **Equal exit.** Leaving is as easy as joining, in the same place. **A save offer may sit beside a visible Cancel button. It never replaces or hides it.**
3. **Chosen by the user.** A reminder of something the user built on purpose (a streak, saved history) is fine. Loss-framed words about things the user never chose are out.
4. **Ignorable.** The user can mute or pause the mechanic and keep the core product. A streak can be paused.
5. **Not aimed at weakness.** No targeting of loneliness, compulsive use or children. No shaming words.

These five are this skill's own standard. Most persuasion is legal. Only the rows marked as law in the reference files are legal rules.

## Search for real examples (required)

Do this before proposing or reviewing **any** screen, flow or message. It is not optional. The full steps and the record format are in [reference search](references/reference-search.md).

- Run a web search for real examples: cancel and pause screens, save offers, win-back emails, streak and recap screens, real push wording. Look on sites such as Mobbin, Page Flows, Refero and Dribbble, and on the live App Store pages of comparable apps.
- Record each one: link, what it shows, what was taken from it.
- A page whose words you read but whose design you did not see is "text only".
- If the search returns nothing from these sites, try opening one or two directly.
- **Use a browser when the session has one.** A plain web search often cannot see these sites: they do not show up in results, or they sit behind a sign-in. If this session has a browser tool (for example the browser pane in the Claude desktop app, or Claude in Chrome), open the sites there and look at the designs themselves, with a screenshot where that helps. The owner may already be signed in there. If a sign-in page appears, ask the owner to sign in on that page, then carry on. Never type a password, create an account or sign out. Record a reference as "seen in browser" only when you looked at the design itself; words read without the design stay "text only".
- If web search is not available, or a site needs a sign-in, say so plainly, name the site, and ask the owner for screenshots or links. Never say or imply you looked at something you did not open.
- A reference shows what an app does. It is not evidence that the pattern raises retention.

## Screens or ideas only

This is the default input. A screen shows what is on it. It cannot show how many people stay.

1. Run the reference search.
2. Review what is visible against the five fairness tests and the route's reference file.
3. Ask the questions above that are still open.
4. Write a "what to measure" list, each item with what is counted and out of what (see [the evidence ladder](references/evidence-ladder.md)).
5. Say plainly: **no change in retention can be predicted from screens or ideas.**

## Hand-offs

| What | Goes to |
|---|---|
| Real numbers to analyse (cohorts, cancellations, failed payments) | [data analysis prompt](../research-development/06_data_analysis.md) |
| A test or experiment, and whether the traffic can support one | [experiments prompt](../research-development/08_prototyping_and_experiments.md) |
| The look of a cancel, streak or recap screen | [ui-visual-craft](../ui-visual-craft/SKILL.md) |
| Animation and haptics | [interaction-motion](../interaction-motion/SKILL.md) |
| Fonts and colors | [brand-tokens](../brand-tokens/SKILL.md) |
| Price, trial, onboarding paywall, grace settings, what is disclosed at signup | [onboarding-paywalls](../onboarding-paywalls/SKILL.md) |

If the owner adds tracked events for cancel or retention, use the event names already in the project's telemetry file from the onboarding chain. Do not invent a second set of names.

## Checks before you finish

- The route was named and only its files were used.
- The reference search was run and recorded, or the answer says plainly what could not be opened and what the owner was asked for.
- Every claim about an effect carries one of the four labels. No lift is promised. No target retention number is given.
- Any benchmark shows its source, sample, year and what it is a share of, and what it does not show. No numbers from two sources were combined.
- Every platform rule and legal point shows its source and date. The legal part says it is not legal advice and points to the subscription law file.
- A Cancel button stays visible beside every save offer.
- The under-18 question was asked for this app, or the careful defaults were used and said.
- Nothing says the FTC Click-to-Cancel rule is in force, that the EU Digital Fairness Act is law, or that Apple's real-time retention messaging API is open to everyone.
- A Live Activity limit is given as "up to 8 hours active, then up to 4 more hours on the Lock Screen", never as "8 hours" alone.
- A "what to measure" list is included.

## Worked example of a hard call

The owner asks: "Should I show a pause offer or a discount when someone cancels? I read that paused users come back 54% of the time and discounts keep only 22%."

Those two numbers are on a page by Churnkey, a company that sells cancel-flow software (page updated 2026-06-09, checked 2026-12-08). The page gives no sample size, no time window and no control group. The 54% is the share of paused people who start paying again. The 22% is a share of people who took a discount. They are shares of different groups, so they cannot be set side by side. Label: **vendor-reported**. No independent study comparing a pause with a discount was found.

So the honest answer is: "Offering a pause first is a reasonable hypothesis, because it costs you no price cut. It is not proven to keep more people. On Google Play the pause is the store's own feature (1 week to 3 months). On your own web billing you build it. Keep the Cancel button visible beside either offer. Then measure: of the people who took each offer, how many are still paying 60 to 90 days later, counted apart from people who simply closed the screen." Not "pause retains twice as many".

## Where the facts came from

The checked claims are in `research/ux-retention/PROPOSAL.md`, section 6. The sources, quotes and limits behind each one are in `research/ux-retention/results/`. Test cases are in [evals/cases.md](evals/cases.md) and results in `research/ux-retention/TESTS.md`.
