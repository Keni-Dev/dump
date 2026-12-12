# Streaks, points, leagues and habits: what the evidence supports

Papers and company statements, each with where it was tested and what it does not show. All sources were checked on **2026-12-08**. Recheck after **2027-12-08**: published papers do not change, but newer studies may appear. Recheck company pages after **2027-06-08**.

Where a row says "abstract only" or "from a summary", the full paper could not be opened, and the figures come from the place named.

## The short answer to "should I add a streak?"

**It is a hypothesis for this product, with a known risk.**

- Proven in other settings: highlighting a streak can raise use (SH6), and showing a **broken** streak lowers later use (SH5). So a streak that resets hard can hurt the very people it was meant to keep.
- Game mechanics tested in health studies helped in some designs and not in others, and the effect shrank after the programme ended (SH7, SH8).
- Nothing here tests a streak's effect on **subscription** retention.

So: ask first, design forgivingly, measure, promise nothing.

## Ask before designing

1. **How often is the product naturally used?** A journal may be three times a week. A daily streak on a three-times-a-week habit sets most users up to break it. Match the streak's unit to the real rhythm (for example "3 sessions this week").
2. **Do any numbers on returning users exist?** If yes, the reading of them goes to `master-prompts/research-development/06_data_analysis.md` first.
3. **May users be under 18?** If so, or if not known: streak off by default, no loss-framed words ([persuasion-vs-dark-patterns.md](persuasion-vs-dark-patterns.md)).
4. **Is the task one people already enjoy?** See SH3 before adding rewards to it.

## Design rules that follow from the evidence and the fairness tests

- **Counts only real actions** (fairness test 1).
- **Can be paused, and a missed day can be repaired.** SH5 found the streak effect is weaker when a streak can be repaired, and that a broken streak hurts. A pause is also fairness test 4.
- **Can be hidden or switched off** without losing the product.
- **Neutral words by default.** "Your 12-day streak is waiting", not "Don't lose your streak!". Loss-framed words only for adults who chose the streak and its reminder, never by default. Loss framing helped only while it lasted in the one trial read (SH9), and whether losses weigh more than gains in general is debated (SH10).
- **No shaming** when a streak breaks (fairness test 5). Show what was achieved.
- **Progress shown toward a goal the user set**, with any head start explained (SH1).
- **Leagues and public rankings:** hypothesis only (SH12). Off by default if users may be under 18.
- **How it looks and moves** belongs to `master-prompts/ui-visual-craft/SKILL.md` and `master-prompts/interaction-motion/SKILL.md`.

## What to measure

Week-4 and week-8 return of new users who got the streak, against new users who did not. Also: among users whose streak broke, the share who came back in the following two weeks. Check with `master-prompts/research-development/08_prototyping_and_experiments.md` whether the product has enough users for a comparison.

## Proven, in the setting named

| # | Finding | Setting and sample | Source | It does not show |
|---|---|---|---|---|
| SH1 | **Endowed progress.** A reward card needing 10 stamps with 2 given free was completed by 34% of customers; a card needing 8 stamps with none, by 19%. Both needed 8 real purchases. | One car wash, 300 cards (150 each), followed for 9 months, 2004 | Nunes and Dreze, Journal of Consumer Research, 2006 ([copy read](https://www.psicologo-milano.it/wp-content/uploads/2013/08/images_immagini_file_endowedloyalty.pdf); DOI 10.1086/500480) | Anything about apps or streaks. A paid reward at one business. The paper notes the business must give a reason for the free stamps. |
| SH2 | **Goal gradient.** People speed up as they near a reward: 12.7 days to finish a 12-stamp card with 2 bonus stamps against 15.6 days for a plain 10-stamp card. Buying slowed again after the reward was earned. | One campus cafe, 108 customers in the randomized part | Kivetz, Urminsky and Zheng, Journal of Marketing Research, 2006 ([PDF](https://business.columbia.edu/sites/default/files-efs/pubfiles/1200/goalgradient.pdf)) | Long-run retention. A free-coffee programme, not points with no prize. |
| SH3 | **Rewards can lower interest in a task people already like.** Expected, tangible rewards tied to doing or finishing a task reduced how much people chose to do it afterwards. Praise raised it. Unexpected rewards did not reduce it. On **dull** tasks the reduction was not significant. | Review of 128 experiments, mostly in labs, mostly children and students | Deci, Koestner and Ryan, Psychological Bulletin, 1999 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/10589297/)) | That rewards build habits, or that rewards are "fine" for boring tasks. "Not significant" is not proof of benefit. Points and badges are not the money and prizes studied, so applying this to an app is an extension. |
| SH4 | **Effort that ends in success raises attachment** to what was made (the "IKEA effect"). It disappeared when people failed to finish or the item was taken apart. | Four lab studies, physical items | Norton, Mochon and Ariely, Journal of Consumer Psychology, 2012 ([DOI](https://doi.org/10.1016/j.jcps.2011.08.002)); abstract only | Retention. It supports a hypothesis that finished setup work may raise attachment, and that abandoned setup does not. |
| SH5 | **A broken streak lowers later engagement**, compared with an intact one, whatever the person actually did before. Stronger when the user blames themselves; weaker when the streak can be repaired. | Seven studies, mostly online experiments with simulated apps | Barasch and Silverman, Journal of Consumer Research, 2022 ([DOI](https://doi.org/10.1093/jcr/ucac029)); figures from a university summary, not the paper | Real subscription apps over months. |
| SH6 | **Highlighting streaks raised use of a study platform**, compared with no message and with generic reminders. | Randomized trial, about 60,000 pupils in years 4 to 6 in Peru, one platform | Aulagnon, Cristia, Cueto and Malamud, NBER working paper 34173, 2025; abstract only, **effect size not read** | Adults, paid apps, or how large the effect is. |
| SH7 | **A points-and-levels game raised daily steps** by about 953 over a control group during 12 weeks; the gain shrank to about 494 in the 12 weeks after. In a second trial, **only 1 of 4 game designs** beat the control. | 200 adults in families (2017); 500 adults (2021); health research with wearables | Patel and others, JAMA Internal Medicine 2017 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/28973115/)); JAMA Cardiology 2021 | App or subscription retention. The lesson that carries: the details of the design decide whether it works at all. |
| SH8 | **Gamified health programmes helped modestly, and much less at follow-up.** Pooled effect 0.42 during the programme, 0.15 about 14 weeks after it ended (standardized effect sizes). | 16 randomized trials, 2,407 people, physical activity only | Mazeas and others, Journal of Medical Internet Research, 2022 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/34982715/)) | Consumer apps. |
| SH9 | **Loss-framed cash incentives worked while they lasted.** People given money up front and losing some for each missed day met their step goal on 45% of days, against 30% for the control. Gain-framed incentives did not differ from control. After the incentives stopped, all groups fell back to the control level. | 281 employees of one employer, 13 weeks | Patel and others, Annals of Internal Medicine, 2016 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/26881417/)) | That loss-framed **words** about a streak work. The loss was real money. No lasting effect. |
| SH10 | **Loss aversion is real on average and debated in scope.** The best pooled estimate is that losses weigh about 2 times as much as gains (1.96, from 607 estimates). A 2018 review argued losses do not generally outweigh gains; later work found the effect holds but varies with context, knowledge and age. | Mostly lab and survey choices about money | Brown and others, Journal of Economic Literature, 2024 ([preprint](https://doi.org/10.31222/osf.io/hnefr)); Gal and Rucker, Journal of Consumer Psychology, 2018 ([DOI](https://doi.org/10.1002/jcpy.1047)); abstracts only | That loss-framed copy raises retention in an app. Do not write "people feel losses 2 times as strongly" as a design law, and do not use "88% of people are loss averse" (a 2007 working paper on 323 customers of one car maker; the published version gives a lower figure). |
| SH11 | **Novelty can wear off and partly return.** In one course, the effect of game elements fell after about week 4 and partly recovered between weeks 6 and 10. | 756 university students in Brazil, 14 weeks, not randomized | Rodrigues and others, 2022 ([DOI](https://doi.org/10.1186/s41239-021-00314-6)); abstract only | Apps. Label **correlation**. There is no source for "gamification wears off in 6 to 12 weeks". Practical effect: do not judge a streak on its first two weeks. |

## Company statements (vendor-reported)

All from Duolingo or its former staff, about Duolingo. They show what one very large language app says about itself.

| # | Statement | Source | It does not show |
|---|---|---|---|
| SH12 | After leagues were added, "overall learning time increased by 17%" and the number of highly engaged learners "tripled". | Former product chief, [Lenny's Newsletter, 2023-02-28](https://www.lennysnewsletter.com/p/how-duolingo-reignited-user-growth) | Whether it was a test or a rollout, the sample, or what else changed. Not that leagues raise retention elsewhere. |
| SH13 | Over four years one retention measure rose 21% and daily active users grew 4.5 times. | Same | An effect of streaks or any single feature. The author credits many changes and writes that an early link between 10-day streaks and staying was largely "correlation and selection bias". |
| SH14 | Learners who reach a 7-day streak are 3.6 times more likely to finish their course. | [Duolingo blog, 2022-01-31](https://blog.duolingo.com/how-duolingo-streak-builds-habit) | Cause. People who stick with learning also keep streaks. **Correlation.** |
| SH15 | Separating the daily goal from the streak raised day-14 retention by 3.3% (relative), in an A/B test. | [Duolingo blog, 2020-11-19](https://blog.duolingo.com/improving-the-streak) | Sample size or margin of error. A relative change at one company. |
| SH16 | Allowing two streak freezes raised daily active learners by 0.38% (relative). | Duolingo blog, 2022-01-31 | The sample, the test design, or any effect on people who had just broken a streak. It does not show that freezes "remove" a drop-off. |

## Models: ways to think, not evidence

- **Fogg's behaviour model.** The 2009 paper says behaviour needs motivation, ability and a **trigger** (later pages say "prompt"). It is a design idea with no effect sizes. Use it to write a hypothesis, not to justify one. Do not cite the 2009 paper as "B = MAP".
- **The "what-the-hell effect"** (giving up entirely after one slip) comes from 1985 research on dieting. Applying it to app streaks is an analogy. **Hypothesis, not verified.**
- **Hooked, self-determination theory, peak-end.** Vocabulary from the earlier emotional-design research. Useful for describing a design. None is proof of a retention effect.

## Do not use

- "Streaks increase retention by X%", with any number.
- "Streak freezes remove the drop-off after a missed day."
- "Gamification wears off in 6 to 12 weeks."
- "Masicampo and Baumeister (2011) show that commitment pledges work." That paper is about how making a plan quiets nagging thoughts about unfinished goals. It does not test pledges.
- "Rewards are fine for boring tasks, so use them for the first 30 days." Not in Deci and others (SH3).
- "88% of people are loss averse" and "losses hurt 1.5 to 2.5 times as much" as design rules (SH10).
- "Duolingo's churn fell from 47% to 28%." See [benchmarks-with-denominators.md](benchmarks-with-denominators.md).
- Claims about AI memory features and retention, week-one "activation steps", and push or widget advice from creator videos. They were **not checked** on purpose. If one is useful as an idea, call it "hypothesis, not verified".
