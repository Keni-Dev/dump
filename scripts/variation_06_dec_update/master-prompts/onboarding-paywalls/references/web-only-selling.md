# Selling a subscription on the web, with no app store

For a website or web app that takes payment through its own checkout (for example a hosted checkout page from a payment provider such as Stripe or Paddle). No Apple or Google billing is involved.

All sources were checked on 2026-12-07. Row codes (L3, B16 and so on) point to [subscription-law.md](subscription-law.md) and [benchmarks-with-denominators.md](benchmarks-with-denominators.md); copy the source and date from there. **The legal parts are not legal advice.** Have a lawyer check before launch.

## What is different from an app-store sale

| Topic | With no app store |
|---|---|
| Store review rules | None apply. Apple's and Google's paywall rules (A and G rows) do not bind a website. |
| Store fees | None. You pay your payment provider. **Ask the owner for the real rate.** No provider rate was checked in this research. |
| Who is the seller | **You are.** With store billing it is unclear who carries the legal duties. Here it is clear: every duty in [subscription-law.md](subscription-law.md) is yours. |
| Tax | The stores collect and pay sales tax and VAT on store sales. On your own checkout that is your job, or the job of a service you pay to be the seller of record. Not modeled here; raise it with the owner. |
| Cancel, refunds, failed payments | Yours to build or to switch on in the payment provider. |

Two cases that look like this one but are not:

- **A web page that sells access to a phone app before install** ("web funnel"). The sale is on the web, so this file applies to the checkout. The app must then recognise the buyer, and in the EU a sale within 7 days of a link tap **inside** the app owes Apple a commission (E4). Fee math is in [store-rules-and-fees.md](store-rules-and-fees.md).
- **A link out from inside an app.** That is an app-store question. Use the Stage 06 draft, Batch 2b.

## Ask first

1. Which countries will you sell to? (US, EU, UK change the list below.)
2. Is it a subscription that renews by itself, a one-time payment, or both?
3. Is there a free or paid trial? How long?
4. Which payment provider, and does it give you a hosted checkout page and a hosted account page?
5. Do you already have sales numbers? If yes, price and trial questions go to `master-prompts/research-development/05_paywall_and_pricing.md`.
6. Roughly how many people reach the pricing or checkout page each week? (Needed before any test; see [decision-inputs.md](decision-inputs.md).)

## What the screens must do

### Pricing and checkout page (before payment details are taken)

| Item | Status | Backed by |
|---|---|---|
| Next to the buy button: the price, how often it is charged, that it renews until cancelled, the price after any trial, and how to cancel | Required for US buyers | L3, L4, L5, L7 |
| For a trial: the date the trial ends and the date and amount of the first charge | Required in Massachusetts; clear practice everywhere | L7 |
| A clear action that means "yes" to the renewing plan (a labelled buy button that states the renewal is enough in the laws read) | Required | L3, L4, L5 |
| A separate, unticked checkbox for the renewal terms | Good practice, not required by the laws read | — |
| No fake countdown timers, no shaming text on the "no thanks" link, no pre-ticked extras | House standard | "Dark patterns" in [subscription-law.md](subscription-law.md) |
| Links to the terms and the privacy policy | Expected; no specific web rule was checked | — |

### Right after purchase

| Item | Status | Backed by |
|---|---|---|
| A confirmation the buyer can keep (email is the usual way): the plan, price, how often, the next charge date, and how to cancel | Required for California and New York buyers | L4, L5 |
| Keep a record of the consent (what was shown, when, to whom) for 3 years | Required for California buyers | L4 |

### Account page (set up at build time)

| Item | Status | Backed by |
|---|---|---|
| A clear "Cancel subscription" link in account or settings, usable online, with no call or chat needed | Required for US buyers who signed up online | L3, L4, L5, L7 |
| If a save offer is shown, a cancel button stays visible beside it and works at once | Required for California buyers | L4 |
| **EU buyers:** a "withdraw from contract here" function, visible for the 14 days after purchase, leading to a short form and a "confirm withdrawal" button, then an acknowledgement with date and time | Required from 2026-06-19 where the 14-day right exists | L8 |
| If you rely on the buyer having given up the 14-day right (immediate access to digital content), record that agreement at checkout | Needed to rely on it | L8 |

The cancel flow itself, save offers, win-back and failed-payment messages are designed in the planned retention skill. This skill only makes sure the cancel link and the withdrawal function exist from day one and are named at signup.

### Later notices (schedule them at build time)

| Item | Backed by |
|---|---|
| Price change: notice 7 to 30 days before (California); at least 5 business days and at most 30 days before (New York). New York also needs consent to the new price, or a 14-day cancel window with a refund for unused time. | L4, L5 |
| Trial longer than about a month: a reminder 3 to 21 days before it ends | L4, L5 |
| First term of a year or more: a reminder 15 to 45 days before it renews; California also wants a yearly reminder for annual plans | L4, L5 |

### What is not law

- The FTC "Click-to-Cancel" rule was struck down and never took effect (L1).
- The EU Digital Fairness Act is a proposal (L9).
- The UK subscription rules are planned for 2027-01-01 and were not in force when checked (L10). Recheck before a UK launch.

## Trial and price on the web

Use [decision-inputs.md](decision-inputs.md). Two notes for the web:

- B16: in one vendor's data, most web revenue came from offers with no trial. That shows what sellers chose, not what converts better.
- A trial with a running cost per user (AI calls) loses money on every user who does not convert. Work out that cost.

## Screen design and review

Before proposing or reviewing a pricing page, checkout or account page, run the required reference search in `SKILL.md`. For the visual craft of each page (sizes, contrast, dark mode), use the [ui-visual-craft](../../ui-visual-craft/SKILL.md) skill.

## Handoffs

| Next step | Where |
|---|---|
| Build the pages | The project's own web stack. Use the payment provider's current documentation for the hosted checkout and account pages; check there that the cancel link works without contacting support. Provider features were not checked in this research. |
| A paywall tool that also covers web checkout | Ask which tool the owner uses. The installed Superwall skills describe web checkout support; RevenueCat is the chain's current default. Check the tool's own current docs before relying on a feature. |
| Prices, trials and plans with real data | `master-prompts/research-development/05_paywall_and_pricing.md` |
| First-run journey of the web app | The onboarding chain from Stage 01 (draft), with platform set to "website" |
| Cancel flow, save offers, win-back, failed-payment messages | The planned retention skill. Until it exists, say it is out of scope. |

## Checks before you finish

- Every legal point shows its source and date, and the answer says it is not legal advice.
- The disclosures sit next to the buy button, not in a footer.
- A cancel link exists in the account page, and for EU buyers the withdrawal function.
- The payment provider's fee and tax handling were asked about, not assumed.
- Nothing calls the FTC rule, the EU proposal or the UK rules law in force.
- No benchmark was used as a default or as proof.
