# What not to claim about polish

Checked on 2026-12-11. Recheck after 2027-06-11.

Use this when the owner asks "will polish let me charge more?", and whenever an answer is tempted to say why a state matters.

## What the skill may say

**Failures cost trust, so fix the worst moment first.** A user who loses their work, hits a dead screen or loses paid access during a card problem has a reason to leave. That is a plain argument. It needs no number.

The skill may also say: this check found these gaps; this standard or platform rule applies; here is how to test it.

## What the skill must never say

| Never say | Why |
|---|---|
| Polish, speed or "craft" earns a higher price, or any price multiple such as "2x to 5x" | No source was found for it anywhere. |
| A state, a faster screen or a nicer error will raise sales, conversion or retention by some amount | No study checked here measures that in an app. |
| "Under 100 ms" or "under 16 ms" is the mark of a good app | 100 ms is one company's own goal. No source was found for the 16 ms figure. |
| A vendor's percentage is what to aim for | Figures from RevenueCat, Adapty and Stripe count their own customers in their own way. |
| A famous app does it, so it works | A famous app shows what it does. It does not show what that earns. |
| "Ready to ship" with checks failed or not tested | The record does not support it. |

If a vendor figure is useful as background, write it only in this form: "this vendor reported this, on this group of apps. Compare, never aim." Give the source and date.

If the owner asks what to charge, that question belongs to [onboarding-paywalls](../../onboarding-paywalls/SKILL.md). This skill gives no pricing advice.

## The studies: lab only, not proof of revenue

These are sometimes quoted to prove that polish pays. Each is real, and each is small or far from apps. They can help explain *why* a bad moment matters. They cannot say *how much* fixing it is worth. Give no numbers from them in an answer.

| Study | What it found, in plain words | Limits |
|---|---|---|
| Shi, Huo and Hou, 2021 (brain-wave study of design) | People's brains reacted differently to better and worse designs. | 38 people. One fixed price, so it did not test price against design. |
| Tuch and others, 2012 | A site that was hard to use was rated less attractive afterwards. | 80 people, a mock clothing shop. Read from the abstract and an author summary only. |
| Redelmeier, Katz and Kahneman, 2003 (peak-end) | People remembered a painful medical procedure as less bad when its end was gentler. | A medical setting, not software. |
| Service recovery studies (de Matos 2007; McCollough 2000) | Fixing a failure well can lift satisfaction. It does not beat having no failure. | Read from abstracts. Service settings, not apps. |
| Buell and Norton (the "labor illusion") | Showing real work during a wait can make the result feel more valuable. It backfires when the result is poor. | Lab experiments on search sites. Never fake a delay because of it. |

Sources and the corrected details are in `research/app-quality/PROPOSAL.md`, section 6.4, and `research/app-quality/results/Psychology_claims_behind_the_polish_argument.json`.

## Not verified: do not use

Each of these could not be confirmed. None may appear as a fact.

- "2x to 5x pricing power."
- A link between looks and ease of use of "r = 0.63", and the price-and-quality figures "0.341" and "0.286".
- "25% of design reasoning never ships", a 2009 York navigation-bar study, and a crypto-card result of "+60% / +79%".
- Blinkist's "+23% / -55%" and Mojo's "60% to 80%".
- That Superhuman set its price with a survey and rounded it up.
- Linear's "sub-16 ms" updates.
- "A grace period recovers 15 to 20% more subscriptions."

## A worked answer

Owner: "If I polish everything, can I charge more?"

"No research I can point to shows that. I will not promise it. What a quality pass can do is find the moments where your app fails someone: lost input, a dead screen, access removed during a payment problem. Those are worth fixing because they are failures, whatever the price is. What to charge is a separate question. It is answered by testing prices with your own users, and the onboarding-paywalls skill covers that."
