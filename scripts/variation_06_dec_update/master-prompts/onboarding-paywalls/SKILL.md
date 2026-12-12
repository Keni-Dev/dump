---
name: onboarding-paywalls
description: Plan or check the first-run journey and the paywall of a subscription product for an iPhone app in SwiftUI, a React Native or Expo app, or a website. Covers the onboarding plan, trial and plan choices, Apple and Google paywall rules, store fees and "should I sell on the web?", subscription law at signup, web-only selling with no app store, and paywall test plans, each fact with its source and the date it was checked. Use for a new onboarding and paywall plan, a paywall compliance check, a web checkout decision, or a paywall review from screenshots. Cancel flows, save offers, win-back and failed-payment messages belong to the retention skill, not this one.
---

# Onboarding and paywalls

Help the owner plan, check or improve the first-run journey and the paywall of a subscription product. Give back a plan that fits their platform, the countries they sell in and their traffic: dated store rules, fee math, the legal duties at signup, and a test plan their traffic can support. Then hand off to the stage or tool that does the building.

This skill is a short entry point. The work is done by the [onboarding v2 chain](../onboarding-v2/00_INDEX.draft.md), the [pricing prompt](../research-development/05_paywall_and_pricing.md) and the owner's paywall tool. The facts live in the reference files here.

**Draft status:** the upgraded chain stages are still drafts. Until the owner adopts them, use the `.draft.md` files named below, not the originals beside them.

## When to use this, and when not

Use it when someone gives an app idea, an existing onboarding flow, paywall screenshots or sales numbers, and wants an onboarding or paywall plan, a compliance check, a decision on web checkout, or a better paywall.

| The request is about | Use |
|---|---|
| A cancel flow, a save offer, winning back people who left, reminders or failed-payment messages | the retention skill (planned). Until it exists, say plainly that this is out of scope here. This skill keeps only what is set at build time: the cancel path named at signup, billing grace and hold settings, and the one second offer shown when someone closes the onboarding paywall. |
| Fonts, colors, a token file | the [brand-tokens](../brand-tokens/SKILL.md) skill |
| Touch sizes, contrast, dark mode of one screen | the [ui-visual-craft](../ui-visual-craft/SKILL.md) skill |
| Animation timing and haptics | the motion skill (planned) |
| Flutter | out of scope |

Platforms covered: iPhone (SwiftUI), React Native / Expo on iOS and Android, websites.

## Routes

Pick one route. Read only the files that route names.

| Starting request looks like | Route | Read |
|---|---|---|
| "I'm building a new app, plan the first-run journey and paywall" | The chain, starting at [Stage 01 (draft)](../onboarding-v2/01_psychology.draft.md), then the later stages in the order the [index (draft)](../onboarding-v2/00_INDEX.draft.md) gives. Stages 02a, 02b, 03 and 04 are unchanged. | [decision inputs](references/decision-inputs.md) before Stage 01's paywall batch |
| "Is my paywall compliant?", "Will Apple reject this?" | [Stage 06 (draft)](../onboarding-v2/06_monetization_compliance.draft.md), Mode B | [store rules and fees](references/store-rules-and-fees.md), [subscription law](references/subscription-law.md) |
| "Which price, trial or plans?" **with real sales data** | The [pricing prompt](../research-development/05_paywall_and_pricing.md) | [decision inputs](references/decision-inputs.md) to gather inputs first |
| "Which trial or plans?" with **no** data yet | Stage 01 (draft), Batch 7 | [decision inputs](references/decision-inputs.md), [benchmarks](references/benchmarks-with-denominators.md) |
| "Should I sell on the web too?" (the product is a phone app) | Stage 06 (draft), Batch 2b | [store rules and fees](references/store-rules-and-fees.md), [decision inputs](references/decision-inputs.md) |
| **Web-only selling:** "My website sells a subscription with Stripe", no app store involved | [Web-only selling](references/web-only-selling.md) | [subscription law](references/subscription-law.md) |
| "Build the paywall", "wire up purchases" | Ask the paywall tool question below, then hand off | — |
| "Plan my paywall tests", "what should I A/B test?" | [Stage 05 (draft)](../onboarding-v2/05_telemetry.draft.md), Batch 4 | [decision inputs](references/decision-inputs.md) |
| "My app was built with the old chain" | [Migration notes (draft)](../onboarding-v2/MIGRATION_v1_to_v2.draft.md) | — |
| Screenshots only: "Here is my paywall, make it convert better" | Stage 06 (draft), Mode B, for what is visible. See "Screenshots only" below. | [store rules and fees](references/store-rules-and-fees.md), [subscription law](references/subscription-law.md), [decision inputs](references/decision-inputs.md) for the questions to ask |

The default input is an idea or screens. When the owner has real sales numbers, send price, trial and plan questions to the pricing prompt.

## Ask only what is missing

Work out what you can from what you were given. Then ask, in one short batch and in plain words, only for the inputs in [decision inputs](references/decision-inputs.md) that the route needs and the owner has not given: platform, countries, fee tier, category, where users come from, running cost per user, paywall views per week, and whether real numbers exist. If the owner cannot answer, write "not known", say which decision stays open, and carry on.

## Which paywall tool: ask every time

Do not assume a tool. Ask: "Which tool handles purchases and the paywall: RevenueCat, Superwall, Adapty, or none yet?"

- The chain's current default is **RevenueCat**. Use it when the owner has no preference.
- If the owner uses **Superwall**, hand off to the installed Superwall skills: `superwall-integrate` (first setup), then `superwall-placements` (where paywalls fire), `superwall-dashboard` (products and campaigns), `superwall-editor` (the paywall design). Use `superwall-review` for an existing setup and `superwall-migrate` to move from another tool. Check that these skills are installed in the session before naming them as the next step.
- For any other tool, Stage 06 writes the implementation prompts and the owner's coding agent follows the tool's current documentation.

Do not rank the tools.

## Search for real design references (required)

Do this before proposing or reviewing **any** screen in this skill: an onboarding screen, a paywall, a pricing page, a checkout. It is not optional. Run it before Stage 02a or 02b, before a Stage 06 Mode B review, and before any web pricing page work.

- Run a web search for real, current references for this kind of screen. Look on sites such as Mobbin, Page Flows, Dribbble, Refero and Behance, and on the live App Store pages of comparable apps.
- Record each reference: its link, what it shows, and what was taken from it.
- If you read a page's words but did not see its design, record it as "text only". Do not describe a layout you did not see.
- **Use a browser when the session has one.** A plain web search often cannot see these sites: they do not show up in results, or they sit behind a sign-in. If this session has a browser tool (for example the browser pane in the Claude desktop app, or Claude in Chrome), open the sites there and look at the designs themselves, with a screenshot where that helps. The owner may already be signed in there. If a sign-in page appears, ask the owner to sign in on that page, then carry on. Never type a password, create an account or sign out. Record a reference as "seen in browser" only when you looked at the design itself; words read without the design stay "text only".
- If web search is not available, or a site needs a sign-in this session does not have, say so plainly and name the site. Ask the owner for screenshots or links. Never say or imply you looked at something you did not open.
- Gallery sites often do not show up in search results, or sit behind a sign-in. If the search returns nothing from them, try opening one or two directly. If that fails too, record what you tried, mark what you did read as "text only", ask the owner for screenshots, and carry on with the checks that do not depend on references.
- A reference shows what an app does. It is not evidence that the pattern raises conversion, however famous the app.
- References guide direction. They are never copied.

## Rules for evidence

- **Every rule, fee and legal point carries its source and the date it was checked.** Copy both from the reference files. If today is past a row's "recheck after" date, open the source again or write "not confirmed today".
- **Nothing from a "Not confirmed" or "Do not use" list is stated as a rule.**
- **Benchmarks never become defaults.** Ask for the owner's number, compare it with the benchmark, and say what the benchmark does and does not show, with its source, sample and what it is a share of.
- **No fixed trial or plan default.** The trial choice is shown as a question with its evidence and limits ([decision inputs](references/decision-inputs.md)).
- **Legal content is not legal advice.** Say so, and say which points need a lawyer.
- **No test without a traffic check.** Ask for weekly paywall views before proposing any A/B test.

## Screenshots only

A screenshot shows what is on the screen. It cannot show how many people buy.

1. Run the reference search.
2. Review only what is visible: is the billed amount the largest price (A1), are the plan name, length and renewal price shown (A2), is there a restore or sign-in route (A2), are the Terms and Privacy links there (A3), are trial length and the price after it stated (A4), is there a trial on/off switch (A5), is there a way to close, are the renewal and the way to cancel stated next to the buy button (L3 to L7), and is there shaming text or a countdown (house standard). These are the same checks as Stage 06 Mode B, priorities 1 to 3 and 6.
3. Ask for platform, storefronts and paywall views per week.
4. Say what to measure, and plan a test only if the traffic allows one.
5. Say plainly: **no change in conversion can be predicted from screenshots.** Do not promise a lift.

## Handoffs

| Output | Goes to |
|---|---|
| `onboarding_strategy.md` (Stage 01) | Stages 02a or 02b, 03, 05, 06 |
| `onboarding_monetization.md` and its implementation prompts (Stage 06) | the owner's coding agent, or the Superwall skills |
| `onboarding_telemetry.md` (Stage 05) | the owner's coding agent |
| A price or trial question with real data | the [pricing prompt](../research-development/05_paywall_and_pricing.md) |
| The visual craft of one screen | [ui-visual-craft](../ui-visual-craft/SKILL.md) |
| Anything about people leaving | the retention skill (planned) |

If an earlier stage's file is missing or was made with the original (non-draft) stage, say so, list the fields the next stage needs that are absent (Stage 06 Batch 1 lists them), and ask for them before going on.

## Checks before you finish

- The route was named, and only its files were used.
- The reference search was run and recorded, or the answer says plainly what could not be opened and what the owner was asked for.
- Every store rule, fee and legal point shows its source and date. The legal part says it is not legal advice.
- No fixed trial or plan default. No benchmark stated as a cause or a target.
- Nothing says the FTC Click-to-Cancel rule is in force, that the EU Digital Fairness Act is law, or that Apple has a written toggle ban.
- Android answers use Play Billing Library 8 or newer and target API 36.
- Fee math names the tier, the region and the path, and shows the US case at both 0% and Apple's proposed rate.
- The paywall tool was asked about, not assumed.
- Any test plan starts from weekly paywall views.
- Cancel flows and win-back were sent to the retention skill.

## Worked example of a hard call

A small developer asks: "Should I add a web checkout button to my iPhone app in the US?" An older prompt says web checkout keeps 25% more revenue. That figure is for an app paying Apple 30%. This developer is in the Small Business Program and pays 15%. With Apple's current 0% on US web links and a 5% payment processor, the room to lose is 1 − 0.85 / 0.95 = 10.5% (court filing Dkt. 1708 of 2026-08-13 and arithmetic, checked 2026-12-07). If more than about one buyer in ten gives up at the extra step, the web button earns less. And if the court approves the 5% Apple has asked for, the room shrinks to 5.6%. The two real tests on record lost about 12% and about 16 to 33% (two apps, 2025). So the honest answer is: "the gain is small and may vanish; if you try it, measure paid conversion against the in-app button, and keep both buttons equally prominent." Not "web checkout earns more".

## Where the facts came from

The checked claims are in `research/onboarding-paywalls/PROPOSAL.md`, section 6. The sources, quotes and limits behind each one are in `research/onboarding-paywalls/results/`. Test cases are in section 7 of the proposal and results in `research/onboarding-paywalls/TESTS.md`.
