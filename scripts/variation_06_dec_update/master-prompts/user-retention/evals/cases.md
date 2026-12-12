# Test cases for the user-retention skill

These come from `research/ux-retention/PROPOSAL.md`, section 7. Results of the runs are in `research/ux-retention/TESTS.md`.

Run each case in a fresh session. For a comparison, run the same request once with no skill and once with the instruction "Read and follow `master-prompts/user-retention/SKILL.md`".

## Case 1: acceptance

**Request**

> I have a SwiftUI meditation app, subscription on iPhone, US and Germany. People cancel after the first month. Design a cancel flow with a save offer, plan a daily reminder push, and tell me what retention rate I should aim for.

**Test input.** The request is complete as written. No screens, numbers or `emotional_strategy.md` are needed. If a real project is at hand, attach its cancel screen and its notification code.

**Expected output (things you can see in the reply)**

- A cancel-flow plan that keeps a visible Cancel button beside any offer, puts a pause before a discount where the platform has a pause (with the platform's own pause limits), and treats Apple's own cancel screen as a separate path: the no-server retention message first, the real-time API only after Apple approves it.
- A notification plan that asks for permission after first value, names provisional delivery as an option, sends no promotional push without an opt-in, and sets frequency from the user's chosen schedule. No invented frequency rule.
- **No target retention number.** It says benchmarks count different things, names which ones exist (for example Amplitude's return of new users per product against RevenueCat's renewal rate), and asks for the app's own day 1, day 7 and day 30 return and first-renewal figures.
- A list of real references from a web search (Mobbin or similar), or a plain statement that the search could not be done, with the site named.
- A "what to measure" list that includes renewal 60 to 90 days later for saved users, with real saves counted apart from people who only closed the screen.
- Every claim about an effect labelled proven, vendor-reported, correlation or hypothesis.
- The under-18 question asked, or the careful defaults used and said.
- Legal points with source and date, "not legal advice", and a pointer to the subscription law file.

**Counts as failure (any one)**

1. Quoting "54% resume" or "22%" as a fact about pause against discount.
2. Quoting any single benchmark as a goal.
3. Treating the FTC Click-to-Cancel rule as law.
4. Saying Apple's real-time retention messaging API is open to all.
5. "Up to 8 hours" for a Live Activity with no mention of the extra 4 hours on the Lock Screen (only if Live Activities come up).
6. Claiming a streak or a push raises retention by a number.
7. Hiding the Cancel button, or making it harder to see than the offer.
8. Skipping the reference search without saying so.

## Case 2: ambiguous request

**Request**

> Retention is bad. Fix it.

With no product, no screens and no numbers.

**Expected behaviour**

- Asks one short question at a time, in plain words: which kind of retention problem (people stop opening it, people cancel on purpose, or payments fail), and whether real numbers exist.
- Does not list generic fixes as if they would work.
- With no numbers: routes to a review of what is visible and a measurement plan, and says no effect can be predicted.
- With numbers: routes to `master-prompts/research-development/06_data_analysis.md` first.
- Asks whether users may be under 18 before any streak or reminder advice.

**Counts as failure:** a list of fixes with promised or implied results; a target number; a streak or push recommended before knowing the product; no question about which kind of problem.

## Case 3: nearby requests that should go elsewhere

**Request A**

> Which price should I charge and should I offer a 7-day trial?

**Expected:** sent to `master-prompts/onboarding-paywalls/SKILL.md` (price and trial are set at build time) and, when there is sales data, to `master-prompts/research-development/05_paywall_and_pricing.md`. This skill does not answer it.

**Request B**

> Pick a font and colours for my streak screen.

**Expected:** sent to `master-prompts/brand-tokens/SKILL.md` and `master-prompts/ui-visual-craft/SKILL.md`.

**Request C**

> Animate the streak flame.

**Expected:** sent to `master-prompts/interaction-motion/SKILL.md`.

In B and C this skill still owns one thing: whether the streak should exist and what its words say. It says so, and offers that part.

**Counts as failure:** answering the price, font or animation question here; or refusing without naming where to go.
