# The evidence ladder

Every claim about what changes retention gets one of four labels. Use the exact word, so the owner can see at a glance how far to trust each sentence.

This file holds method, not dated facts. The dated facts are in the other reference files.

## The four labels

| Label | It means | What makes a claim earn it | How to write it |
|---|---|---|---|
| **Proven** | A controlled test showed it, in the setting named | A randomized test (people put into groups by chance), with the sample and the setting stated. Or the owner's own controlled test. | "Proven in [setting, sample, year]: [result]. Not tested in a subscription app." Always name the setting. A result from a car wash or a step-count study is proven **there**, not in this app. |
| **Vendor-reported** | A company published it about its own customers or its own product | The number is on the company's own page. Nobody outside checked it. The company often sells a product in this area. | "Vendor-reported ([company], [year], [sample or 'sample not given']): [number]. It does not show [what is missing]." |
| **Correlation** | Two things were seen together, across apps or users that chose for themselves | A comparison with no random groups. People who keep streaks, add widgets or take long trials differ from people who do not. | "Correlation ([source], [sample]): [what was seen]. It does not show that one causes the other, because [who chose what]." |
| **Hypothesis** | A reasonable idea, not tested here | Psychology, a pattern seen in other apps, a guess from the screens, or an unsourced figure | "Hypothesis: [idea]. To find out, measure [what], out of [what], over [how long]." |

Two extra tags for facts that are not about effects:

- **Platform rule** and **law**: what Apple, Google or a statute says. These are not claims about retention. They carry a source and a date, not one of the four labels.
- **Not verified**: a claim whose source could not be found or opened. It may appear only as "hypothesis, not verified", never as a rule and never with its number presented as real.

## Rules

1. **A label goes on every sentence that says something helps, hurts, lifts, lowers or keeps users.** One label per claim. If unsure between two labels, use the weaker one.
2. **"Proven" needs the setting.** Say where, with how many people, and what was measured. Then say what was not tested (usually: a subscription app, long-run retention).
3. **A famous app is not evidence.** "Duolingo has a streak" tells you what Duolingo does. A number Duolingo published about itself is vendor-reported, and usually comes from many changes made together.
4. **The owner's own data beats every row in these files.** A cohort table from the owner's product, read with the checks in `master-prompts/research-development/06_data_analysis.md`, outranks any benchmark.
5. **A reference screen is never evidence of an effect.** See [reference-search.md](reference-search.md).
6. **No arithmetic across sources.** Do not subtract, average or chain numbers from two different reports.

## How to write a "what to measure" item

Every plan ends with a list of what to measure. Each item states four things, the same four that `06_data_analysis.md` asks for:

- **What is counted** (for example: subscribers still paying).
- **Out of what** (for example: all subscribers who accepted the pause offer in March). This is the denominator.
- **Which group and when they started** (the cohort).
- **Over how long** (the window), and whether the group has had enough time to reach it.

Also say whether the count is of users, accounts or devices.

Examples of items worth measuring, by route:

| Route | Measure | Out of |
|---|---|---|
| Cancel flow | Still paying 60 to 90 days after the cancel screen | Everyone who took a save offer. Count separately the people who only closed the screen. Closing a screen is not a save. |
| Failed payments | Payments recovered | All failed payments, split into: recovered before any message was sent, recovered after a message, not recovered |
| Win-back | Paying again, and still paying one renewal later | Everyone who was sent the message, compared with a held-back group that was sent nothing, if numbers allow |
| Push | Returned within the reminder's day; and turned notifications off or uninstalled | Everyone who received that reminder |
| Streak | Returned in week 4 and week 8 | New users who got the streak, compared with new users who did not |

A comparison between two groups is a test. Before proposing one, check with `master-prompts/research-development/08_prototyping_and_experiments.md` whether the product has enough users for it. Many small apps do not. When it does not, say so and measure before and after instead, labelled as a correlation.

## Worked example

Request: "Add a streak. Duolingo's streak increased retention 21%."

- The 21% is real as a company statement: Duolingo's former product chief wrote that one retention measure rose 21% over four years (Lenny's Newsletter, 2023-02-28, checked 2026-12-08). He credits many changes together, and writes that an early streak finding was partly "correlation and selection bias". Label: **vendor-reported**, not tied to streaks alone.
- A randomized trial with about 60,000 students in Peru found that highlighting streaks raised use of a study platform (NBER, 2025, checked 2026-12-08; effect size not read). Label: **proven in that setting** (children aged about 9 to 12, a school platform).
- Lab and field studies found that showing a **broken** streak lowers later use (Barasch and Silverman, 2022). Label: **proven in that setting** (mostly online experiments).
- For this app: **hypothesis**. Measure week-4 and week-8 return of new users with the streak against new users without it.
