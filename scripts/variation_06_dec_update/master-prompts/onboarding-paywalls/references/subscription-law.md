# Subscription law

**This is not legal advice.** It is a dated summary of what the named sources say, written to help plan screens. Laws change, and how they apply to one business depends on facts this file cannot know. Before launch, have a lawyer check anything that matters. Say this in plain words whenever you use this file in an answer.

How to use this file:

- Copy the source and the "checked" date next to any legal point you state.
- If today is later than a row's "recheck after" date, open the source again first.
- Never present a proposal, a draft or a struck-down rule as law in force.
- A row marked **good practice** is not required by the laws read. Say so.

Full quotes and limits are in `research/onboarding-paywalls/results/US_auto_renewal_law_2026.json` and `EU_and_UK_subscription_law_2026.json`.

## One open question that affects every app-store sale

When a subscription is sold through Apple's or Google's own billing, the store is the seller of record. **Who must meet the duties below in that case (the store or the app developer) was not settled by any source read.** For store-billed sales: meet Apple's and Google's own screen rules ([store-rules-and-fees.md](store-rules-and-fees.md)), show the disclosures next to the button anyway, and tell the owner this point needs a lawyer. For sales through your own checkout (web checkout, or a link out to the web), you are clearly the seller and the duties below are yours.

## United States

### Federal

| # | Point | Source | Checked | Recheck after | Limits |
|---|---|---|---|---|---|
| L1 | **The FTC "Click-to-Cancel" rule is not law.** A federal appeals court struck down the whole rule on 2025-07-08. It never took effect. 2025-07-14 was only a planned compliance date. Never write "effective 2025-07-14" or "the FTC rule requires". | [8th Circuit, No. 24-3137](https://ecf.ca8.uscourts.gov/opndir/25/07/243137P.pdf), 2025-07-08 | 2026-12-07 | 2027-03-01 | The court ruled on procedure only. |
| L2 | The FTC has started again from the beginning. It published an early notice asking for comments on 2026-03-13 (comments closed 2026-04-13). There is no proposed rule yet, and the notice creates no duties. | [Federal Register, 91 FR 12318](https://www.govinfo.gov/content/pkg/FR-2026-03-13/html/2026-04952.htm) | 2026-12-07 | 2027-03-01 | Checked on the FTC rule page as of 2026-12-07. |
| L3 | **ROSCA is in force** (15 U.S.C. 8403). For a subscription sold online it requires three things: (1) clearly disclose all material terms before taking billing details; (2) get the buyer's express informed consent before charging; (3) give a simple way to stop the recurring charges. | [15 U.S.C. 8403, Cornell LII](https://www.law.cornell.edu/uscode/text/15/8403) | 2026-12-07 | 2027-06-07 | Close paraphrase, not a quotation. The law does not define "simple", does not require an email, and does not mention pre-checked boxes. |

### States and New York City

These apply to buyers in that place. A US launch reaches all of them.

| # | Place | What the text requires | Source | Checked | Recheck after | Limits |
|---|---|---|---|---|---|---|
| L4 | **California** (Automatic Renewal Law as changed by AB 2863; contracts made or renewed from 2025-07-01) | Terms shown clearly **next to the request for consent**, with the price after any trial. Express affirmative consent to the renewal terms. A confirmation the buyer can keep, with the terms and how to cancel. If the buyer could sign up online, cancelling must be possible online, at will, through a clear link or button in account or settings. **A save offer may be shown only beside a clearly visible cancel button that works at once.** Notice of a price change 7 to 30 days before. A reminder 3 to 21 days before a free trial longer than 31 days ends; 15 to 45 days before a first term of a year or more renews. A yearly reminder for annual plans. Keep proof of consent for 3 years, or 1 year after the contract ends, whichever is longer. | [AB 2863 bill text](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202320240AB2863) | 2026-12-07 | 2027-06-07 | The bill text was read, not the current code sections. Later changes were not checked. |
| L5 | **New York State** (General Business Law 527-a) | Terms shown clearly before consent and next to the request for consent. A notice the buyer can keep. Cancelling must be as easy as signing up and possible in the same way the buyer signed up. Notice of a price rise at least 5 business days and at most 30 days before. **After a price rise, either get the buyer's consent to the new price, or let them cancel within at least 14 days of the charge with a refund for the unused time.** That refund is tied to price rises only; it is not a general refund right. Trial-end notice 3 to 21 days before, for trials longer than a month. | [NY GBL 527-a](https://www.nysenate.gov/legislation/laws/GBS/527-A) | 2026-12-07 | 2027-06-07 | Some businesses are exempt. The exact start date of the 2025 changes was not confirmed. |
| L6 | **New York City** (6 RCNY 5-110 to 5-110.3, in effect from 2026-10-01) | A city "click to cancel" rule on top of the state law. Penalties: $525 for a first violation, $1,050 for a second, $3,500 after that, plus repayment of money charged after the buyer first tried to cancel. | [NYC notice of adoption](https://rules.cityofnewyork.us/wp-content/uploads/2026/07/DCWP-NOA-Cancellation-of-Subscriptions.pdf) | 2026-12-07 | 2027-06-07 | |
| L7 | **Massachusetts** (940 CMR 38.00, in effect from 2025-09-02) | Before purchase, disclose the charge, any increase after a trial, that charges repeat until cancelled, and how to cancel. For a trial, give the calendar date to cancel by and the charge date. Cancelling must be as easy as signing up (signed up on a website, cancel on that website). | [Massachusetts Attorney General, 2025-09-02](https://www.mass.gov/news/ag-campbell-issues-statement-on-effective-date-of-new-junk-fee-consumer-protection-regulations) | 2026-12-07 | 2027-06-07 | Taken from the Attorney General's own summaries. The regulation text could not be read, so section numbers and notice timing are not confirmed. |

Other states have their own laws (the research names Colorado, Connecticut and Virginia). They were not checked here.

### What to build, and how firmly the law backs each item

| Control | Status | Backed by |
|---|---|---|
| Price, billing period, renewal, the price after a trial, and how to cancel, shown **next to the buy button**, before billing details are taken | **Required** | L3, L4, L5, L7 |
| A clear action by the buyer that means "yes" to the renewing plan | **Required** (express consent) | L3, L4, L5 |
| A **separate** checkbox for the renewal terms; no pre-checked boxes | **Good practice.** Not in the wording of the laws read. It came from the struck-down FTC rule. | none |
| A confirmation the buyer can keep (terms, price, how often, how to cancel) | **Required** in California and New York. Email is one way to do it. | L4, L5 |
| Cancel online, in the same place and way the buyer signed up, through a clear link in account or settings | **Required** | L3, L4, L5, L7 |
| "Cancel in 2 or 3 steps" | **Not in any law read.** California says no steps that obstruct or delay. New York says as easy as signing up. Do not quote a step count as law. | none |
| A cancel button visible beside any save offer | **Required** in California | L4 |
| Price-change notices and trial-end reminders | **Required**, with the timing in L4 and L5 | L4, L5 |
| Proof of consent kept for 3 years | **Required** in California | L4 |

Save offers and the cancel screens themselves are designed in the planned retention skill. This skill makes sure the cancel path exists and is disclosed at signup.

## European Union

| # | Point | Source | Checked | Recheck after | Limits |
|---|---|---|---|---|---|
| L8 | **Withdrawal button (Article 11a of the Consumer Rights Directive), applied from 2026-06-19.** Where a contract is made on a website or in an app, and the buyer has the 14-day right to withdraw, the seller must offer a function labelled "withdraw from contract here" (or words that clearly mean the same). It must be easy to find and available for the whole withdrawal period. It leads to a short form (name, which contract, where to send the confirmation) and a button labelled "confirm withdrawal". The seller then sends an acknowledgement, with the content and the date and time, in a form the buyer can keep. | [Directive (EU) 2023/2673](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023L2673) | 2026-12-07 | 2027-06-07 | **It is not a general cancel button.** It covers only the 14-day withdrawal period. If the right to withdraw has been lost (for example, digital content where the buyer agreed to immediate supply and accepted losing the right), there is nothing for the button to do; keep proof of that agreement. This is a directive, so the binding wording is in each country's own law, which was not checked. |
| L9 | **The Digital Fairness Act is a proposal, not law.** The European Commission proposed it on 2026-11-11. Parliament and Council are still to discuss it. It has no enforcement date. The Commission says it would ban some dark patterns, make subscriptions easier to cancel and end free-trial traps. | [European Commission press release IP/26/2407](https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2407) | 2026-12-07 | 2027-03-01 | The proposal text itself was not read, so do not say which exact practices it names. Never write "Q4 2026 draft, enforced mid-2027". The EU rules in force today remain the existing consumer directives. |

## United Kingdom

| # | Point | Source | Checked | Recheck after | Limits |
|---|---|---|---|---|---|
| L10 | **The UK subscription rules are not in force yet.** They sit in the Digital Markets, Competition and Consumers Act 2024 (Part 4, Chapter 2). Draft regulations give 2027-01-01 as the start date. There is no "Subscription Contracts Act 2024". | [Draft regulations, legislation.gov.uk](https://www.legislation.gov.uk/ukdsi/2026/9780348287912/regulation/1); gov.uk news, 2026-08-09 | 2026-12-07 | **2027-01-01** | Whether the draft has been approved and made was not confirmed. The duties themselves (reminders, easy exit, cooling-off) were not reviewed. Check legislation.gov.uk before calling them in force. |

## Dark patterns: a house standard, not a statute list

The chain refuses confirm-shaming, fake countdown timers, pre-checked consent boxes and hidden cancel paths. Keep refusing them. The reason to give is honest: they mislead buyers, they conflict with the disclosure and cancel duties above, and they are the kind of practice the EU proposal (L9) aims at. Do not say a named law bans a named pattern unless a row above says so.
