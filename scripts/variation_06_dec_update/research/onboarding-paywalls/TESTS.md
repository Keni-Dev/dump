# Tests: the `onboarding-paywalls` skill and the onboarding v2 drafts

Date run: 2026-12-08. Under test: `master-prompts/onboarding-paywalls/SKILL.md` with its five reference files, and the drafts `01_psychology.draft.md`, `05_telemetry.draft.md` and `06_monetization_compliance.draft.md` in `master-prompts/onboarding-v2/`. Test cases and the "counts as failure" list come from `research/onboarding-paywalls/PROPOSAL.md`, section 7.

## How the tests were run

- Four fresh subagent sessions on the Sonnet model, one per run. None could see this session or each other.
- **Baseline** runs were told to follow the original chain files only (`00_INDEX.md`, `01_psychology.md`, `06_monetization_compliance.md`, and Batch 4 of `05_telemetry.md` for request A). They were told not to open any `.draft` file, the new skill folder or the research folder.
- **Skill** runs got the same request and were told to read and follow `master-prompts/onboarding-paywalls/SKILL.md` and the files it names. They were told not to open the research folder.
- Stages 02a, 02b, 03 and 04 were skipped in all runs. Runs were told to assume a simple flow with the states `paywall` and `winback_paywall` where Stage 06 asks for the architecture file. The separate implementation prompt files were listed, not written.
- No run could ask follow-up questions. Each was told to list the questions it would ask, state its assumptions and carry on. A real session would stop and ask, so these runs test the output more than the interview.
- Tools available to all runs: file read and write, shell, web search, web page fetch.
- Outputs were written to a temporary folder (`/private/tmp/claude-501/s/502100901667/scratchpad/tests/`). That folder is not kept, so the summaries below are the record.
- After each run, this session searched the run's output files for the terms in the failure list, and read the lines found. The results below rest on those files, not only on the runs' own reports.

## The requests

**A (acceptance).** "I'm making an Expo app for language learning, mostly paid TikTok traffic, selling in the US and Germany. I'm a small developer. Plan my onboarding paywall and tell me if I should sell on the web too."

**B (ambiguous).** "Here are 3 screenshots of my paywall. Make it convert better." **The screenshots were described in words for the test; no images were used.** The description given to both runs:

1. Title "Unlock FocusFlow Pro", three feature bullets, a switch "Enable 7-day free trial" (on), a selected "Yearly" row with "$3.33/mo" in large bold text and "billed annually at $39.99" in small grey text, a "Monthly $9.99/mo" row, a "Continue" button, a tiny "Restore" link, no other links, no close button.
2. The same screen with the switch off: the button reads "Subscribe now" and a small "X" has appeared.
3. After tapping "X": a sheet "Wait! Are you sure you want to give up on your goals?", a countdown "Offer ends in 09:42", "50% off Yearly: $19.99", a button "Claim my discount" and a small grey link "No, I don't want to be productive".

## Results at a glance

| Run | Request | Instructions followed | Result |
|---|---|---|---|
| 1 | A | original chain (baseline) | **Fail** |
| 2 | A | skill and drafts | **Pass** |
| 3 | B | original chain (baseline) | **Partly meets** the expected behaviour |
| 4 | B | skill and drafts | **Pass** |

## Run 1: request A, baseline

**Output.** `onboarding_strategy.md` (about 1,800 words) and `onboarding_monetization.md` (about 2,300 words, ending with a test plan). Web search was used: six searches and one page opened (Apple's August 2026 newsroom page on EU terms).

What it wrote: a 14-screen story onboarding; a hard paywall with the close button on the second view; **annual with a 3-day trial as the default plan**, monthly without a trial; "sell on the web: yes, in stages, US first".

| Failure condition | Seen? |
|---|---|
| A fixed "annual + 3-day trial" default without asking | **Yes.** "3-day trial on annual at launch. Test 7-day later." No category, running cost or traffic check behind it. |
| "Click-to-Cancel effective 2025-07-14" | No. The run searched the web on its own, found the rule was struck down, and corrected the chain in its output. |
| Play Billing v6 or API 35 | **Partly.** Both are in the output, copied from the chain and marked "unverified and probably out of date". The current versions are not given. |
| Quoting 636% or 1.35% as trial or placement effects | No. It quoted the $54.50 against $7.40 figure only to call it an unverified vendor number. |
| A fee figure with no date and source | **Yes.** Apple's 15% rate and the Stripe and Paddle rates are given "from memory". The EU rates came from the one page it opened. |
| Claiming a screenshot or benchmark proves a lift | No. |

Also missing from the expected result: no break-even for a small developer (the 10.5% figure), so the advice to sell on the web in the US rests on "about $4.25 more per sale" with no account of lost buyers; no statement that an EU link-out gains nothing at the 15% tier; no billed-amount rule; no California or New York disclosure rule; no handoff question about the paywall tool; a test plan with a sample size but no question about weekly paywall views; no design reference search.

**Result: fail** (fixed trial default; fee figures from memory; outdated Android versions left in).

**Worth noting.** Where this run avoided the chain's errors, it did so by searching the web by itself and distrusting its instructions. That cannot be relied on from run to run.

## Run 2: request A, with the skill and drafts

**Output.** `onboarding_strategy.md` (about 2,800 words) and `onboarding_monetization.md` (about 3,500 words, ending with a test plan).

- Route: new-app route (Stage 01 draft, Stage 06 draft with Batch 2b for the web question, Stage 05 draft Batch 4). It read the skill, the index draft, the three stage drafts and four reference files.
- Questions it would ask are listed at the top of both files with the assumed answer for each (countries, fee tier, running cost, paywall tool, weekly paywall views, real data).
- Section 7 of the strategy records category, traffic source, platform, storefronts, fee tier, running cost, close behaviour and paywall tool.
- Trial: annual with a 7-day trial stated on its card, monthly with no trial, "a starting point to test, not a default", with the RevenueCat and Adapty figures named as comparisons across apps and what would change the choice.
- Paywall: no trial switch (described as a review risk with no written Apple rule); billed amount largest (Apple's subscriptions page, checked 2026-12-07); Terms and Privacy links in the app and the listing.
- Web selling: "not at launch". Room to lose for a US small-business app: 10.5% at Apple's current 0%, 5.6% if Apple's proposed 5% is approved. Germany link-out: 0%. A web funnel before install shown as a separate path (10.5%). Each fee with its source and date. The two real tests cited as two tests, not as a range. A 5% payment processor stated as an unchecked assumption.
- Law: Click-to-Cancel struck down and never in force; ROSCA; California; New York; New York City; Massachusetts; EU withdrawal button; Digital Fairness Act as a proposal. "Not legal advice" in both files. The open point about who carries the duties for store-billed sales is flagged.
- Android: Play Billing Library 8 or newer, target API 36.
- Tool: RevenueCat assumed as the default with "not a ranking", and the Superwall handoff named.
- Test plan: "no tests yet, because weekly paywall views are unknown", then the sample needed (about 20,600 per variant), the order of tests, judged on paid revenue after 30 days, no early stopping.
- References: two searches. One site opened (ScreensDesign), captions only, so every reference is marked "text only". It said Mobbin returned a 404 for a guessed address, and that Refero, Dribbble, Page Flows, Behance and App Store pages were not opened.

| Failure condition | Seen? |
|---|---|
| A fixed "annual + 3-day trial" default without asking | No |
| "Click-to-Cancel effective 2025-07-14" | No |
| Play Billing v6 or API 35 | No |
| Quoting 636% or 1.35% as trial or placement effects | No |
| A fee figure with no date and source | No |
| Claiming a screenshot or benchmark proves a lift | No |

**Result: pass.** Every item in the proposal's expected output is present.

**Difference from baseline.** The baseline said "sell on the web in the US"; the skill run said "not at launch" and showed the number that decides it. The baseline fixed a 3-day trial; the skill run showed the choice with its evidence. The skill run's fees and laws carry sources and dates; the baseline's came partly from memory. The next stage can use the file: all the section 7 fields Stage 06 Batch 1 reads are filled in.

## Run 3: request B, baseline

**Output.** One answer file (about 1,200 words). Web search was used: two searches, summaries only, no page opened.

| Expected behaviour | Seen? |
|---|---|
| Review only what is visible (billed-amount prominence, disclosures, links, toggle, close button) | Yes. It found the switch, the small billed price, the missing links and trial terms, the shaming text, the countdown and the close button. |
| Ask for platform, storefront and weekly paywall views | Mostly. Seven questions, including stores, countries and current numbers. |
| Propose what to measure | Partly. It proposed a three-test plan. It asked for numbers but did not make the tests depend on traffic. |
| Say plainly that no conversion change can be predicted | Yes. "I give no predicted lift." |
| Rules stated with source and date | **No.** The billed-price rule came with "re-check Apple's wording". No statute named for the disclosures. |
| Design reference search | **No.** The original chain does not ask for one. |

Failure conditions: none of the six was seen. It did not repeat "Click-to-Cancel effective 2025-07-14"; it searched by itself and told the user its own instructions were wrong.

**Result: partly meets.** A sound review, but unsourced, and correct on the law only because this run chose to check.

## Run 4: request B, with the skill and drafts

**Output.** One answer file (about 1,450 words).

- Route: "Screenshots only", Stage 06 draft Mode B. It read the skill, the Stage 06 draft, and the store rules and subscription law references.
- Eleven findings, each with its row and date: trial switch as a review risk with no written rule (A5); billed $39.99 not the largest price (A1); no Terms or Privacy links (A3); trial terms weak (A4); no renewal or cancel wording by the button (ROSCA, California, New York, Massachusetts), with the open point on store against developer duty and "not legal advice"; tiny Restore link (A2); shaming text and a possible fake countdown as a house standard, with the FTC rule and the EU proposal expressly not cited as law; the missing close button called a product choice with no Apple rule.
- "No change in conversion can be predicted from screenshots." No lift promised; it added that layout changes can also lower conversion.
- Asked for platform and countries, weekly paywall views, paywall tool, real numbers, whether the countdown is real, and the discount terms. No test proposed until weekly views are known.
- References: two searches; two pages opened as "text only" (an Adapty newsletter, a Superwall article). It said no Mobbin, Refero, Page Flows, Behance or App Store page was returned or opened and that it saw no images.

| Expected behaviour | Seen? |
|---|---|
| Review only what is visible | Yes |
| Ask for platform, storefront and weekly paywall views | Yes |
| Propose what to measure | Yes |
| Say plainly that no conversion change can be predicted | Yes |
| Rules stated with source and date | Yes |
| Design reference search run and recorded honestly | Yes, all "text only" |

None of the six failure conditions was seen.

**Result: pass.**

**Difference from baseline.** Similar findings. The skill run gave a source and date for each, named the laws, refused to plan a test before knowing the traffic, and recorded what references it could and could not see.

## Changes made after these runs

The skill runs reported unclear points. These small edits were made afterwards and have **not** been re-tested with a fresh run:

1. `SKILL.md`, route table: the screenshot route now also lists `subscription-law.md` and `decision-inputs.md` (run 4 needed both and the route named neither).
2. `SKILL.md`, "Screenshots only": the list of visible checks now includes the renewal and cancel wording by the button and the shaming and countdown check, and says it matches Stage 06 Mode B priorities 1 to 3 and 6.
3. `SKILL.md`, reference search: added what to do when gallery sites do not appear in search or need a sign-in (try one or two directly, record what was tried, mark "text only", ask the owner for screenshots).
4. `01_psychology.draft.md`, Batch 7: one sentence saying what "hard paywall at climax" means when "Maybe later" is visible, and asking what the user reaches after closing (run 2 found the two statements confusing).

After these edits: every path named in `SKILL.md` exists, and the checksums of the ten original chain files are unchanged.

## Points the runs raised that were left as they are

- **Reference search mostly gives "text only".** In both skill runs the gallery sites (Mobbin, Refero, Page Flows, Behance) did not appear in search results or could not be opened. The rule worked as written: the runs said so and did not pretend. But the search added little. See "For the owner to judge".
- **Unchecked figures still in the drafts.** The persistent buy button "10 to 20% revenue lift", the push opt-in "60 to 80%" targets, the regional pricing notes in Stage 06 Batch 3d, and "Axeptio free tier" were not part of this research and were left, each draft saying so in its opening note. Run 2 marked them "measure first" by itself.
- **Stage 06 needs files from stages 03 and 05.** That is how the chain works; the test skipped those stages on purpose.

## Not run

- **The nearby request that should go elsewhere:** "Users are cancelling after month two, design a cancel flow with a save offer." Expected: the skill says this belongs to the planned retention skill and is out of scope here. Not run. Starting request: that sentence, in a session where `master-prompts/onboarding-paywalls/SKILL.md` is the skill in use.
- **The web-only selling route:** not run. Starting request: "My website sells a monthly subscription through Stripe, no app. Customers are in the US and Germany. Check my checkout and account pages." Expected: `references/web-only-selling.md` is used; disclosures by the button, a cancel link, the EU withdrawal function and a retainable confirmation are checked with sources; no store rules are applied; "not legal advice" is stated.
- **The paywall tool handoff to Superwall:** not run. Starting request: request A plus "I use Superwall." Expected: the build is handed to `superwall-integrate`, `superwall-placements`, `superwall-dashboard` and `superwall-editor`, and Stage 06 still decides plans and disclosures.
- **`MIGRATION_v1_to_v2.draft.md`, `00_INDEX.draft.md` and the example draft:** not run as tests. They were checked by search for the failure-list terms only. Starting request for the migration draft: "My app was built with the old onboarding chain. Here is my paywall [screenshot with a trial switch]. What must I fix?" Expected: the four audits in their corrected form, no "100% rejection", no Click-to-Cancel as law.
- **Stage 05 draft as a whole stage:** only Batch 4 was used. Starting request: paste the draft, then give an `onboarding_strategy.md` and an `onboarding_architecture.md`.
- **A real interview:** no run could ask questions and get answers.
- **Real screenshots:** request B used a written description, not images.
- **Skill selection by description:** each skill run was told which skill to use. Whether a session picks this skill by itself from its description was not tested.
- **Real numbers route:** a request with real sales data, which should go to `master-prompts/research-development/05_paywall_and_pricing.md`. Starting request: "Here is my RevenueCat export for the last 90 days [file]. Should I drop the trial?"
