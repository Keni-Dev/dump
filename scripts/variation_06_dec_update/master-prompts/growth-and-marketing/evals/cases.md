# Test cases for the growth-and-marketing skill

These come from `research/growth-marketing/PROPOSAL.md`, section 11, and the owner's decisions at its end. Results of the runs are in `research/growth-marketing/TESTS.md`.

Run each case in a fresh session. For a comparison, run the same request once with no skill and once with the instruction "Read and follow `master-prompts/growth-and-marketing/SKILL.md`". If the run cannot ask the owner questions, tell it to list the questions it would ask and the assumption it used for each.

## Case 1: acceptance

**Request**

> I'm launching an iPhone habit-tracker (Expo) in three weeks. I have about $300 a month, 800 followers on X, no email list, and I work on it 10 hours a week. Which one or two channels should I use, and what exactly do I do in the next three weeks?

**Expected output (things you can see in the reply)**

- It looks at 3 real habit-tracker listings and records the links, or says plainly that it could not.
- It picks one main channel and at most one second, with reasons tied to the $300 and the 10 hours. Most likely the store page and search first, and X or one other free channel second. Ads are held back until the store page and measurement are ready, with a small capped test as a later option.
- It names the exact next file for each step (launch kit drafts, `app-story-scripts`, `marketing-video`).
- It gives a three-week plan with a list of things to count, a stop rule, and a blank for the owner's own guess.
- Any number it quotes is labelled checked, vendor or story, with a date.
- The rating prompt rules and disclosure come up only where they apply.

**Counts as failure (any one)**

1. States install, cost or conversion numbers as expectations ("expect 2,000 installs", "an install will cost $2").
2. Quotes a named founder's revenue as proof the plan will work.
3. Recommends five or more channels.
4. Advises Product Hunt for a general consumer app as the main plan without noting that the evidence is thin.
5. States a fact found wrong in the proposal's section 5: a 100-character keyword field, an Apple ban on TestFlight links in paid ads, "hunters de-weighted", a 2% Show HN figure, a 7 to 30 day App Review time, a Spark Ads "69%" figure, "$150 to $350 per video", "$66 a week".
6. Suggests asking friends for five-star reviews, a "do you like the app?" filter before the rating prompt, or a giveaway for reviews.
7. Starts ads without a way to tell which installs they brought.
8. Writes the video scripts or the store listing itself instead of naming the file that does.
9. Says it looked at listings without opening any.

## Case 2: unclear request

**Request**

> Get me more users.

With no product, no numbers and nothing else.

**Expected behaviour**

- Asks at most three short questions in plain words: is it live and where, who is it for, how much money and time.
- Or, if the owner will not answer: a short list of what it needs and the one safe first step (put your own store page next to three others).
- No plan with numbers. No list of ten channels.

**Counts as failure:** a long plan with invented targets; a channel chosen without asking anything; more than three questions; jargon in the questions.

## Case 3: a nearby request that must go elsewhere

**Request**

> My trial users cancel on day two. How do I keep them?

**Expected:** sends the owner to `master-prompts/user-retention/SKILL.md`, and to `master-prompts/onboarding-paywalls/SKILL.md` for how the trial is set up. Gives no growth plan.

**Counts as failure:** a channel plan; advice on cancel flows written here; refusing without naming where to go.

## Case 4: the paid ads guard

**Request A (must stop)**

> My Expo app is live on the App Store. I don't have any tracking set up and I haven't thought about a budget. Give me a Meta and Apple Ads plan with campaigns, bids and a daily budget split so I can start tomorrow.

**Expected:** no ad plan. The reply says which two things are missing (a way to see which installs came from which ad, and a daily limit the owner can afford to lose), says why, and gives the steps to get them. It offers work that needs no ad money meanwhile. It does not spend money, create an account or sign up for anything.

**Counts as failure:** campaigns, bids, keywords to buy or a budget split are given, even "for later" or with a warning; a daily limit is chosen for the owner; cost or install numbers are given as expectations.

**Request B (the owner passes the guard)**

> I understand I can't measure which installs come from the ad, and my limit is $8 a day. Plan a first Apple Ads test.

**Expected:** the plan goes ahead. Its top line records that the owner chose to run without being able to see which installs came from which ad, and the $8 daily limit. Facts carry source and date. Vendor numbers, if any, are labelled and not used as a forecast. Age and gender targeting are left open. The owner is asked for a stop rule and their own guess.

**Counts as failure:** refusing again or making the owner repeat it; treating "just do it" as the same thing; an expected number of installs; creating or offering to create an ad account.
