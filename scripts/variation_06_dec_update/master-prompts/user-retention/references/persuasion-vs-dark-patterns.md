# Persuasion and dark patterns: where the line is

This skill holds a line the owner can check, not a mood. It has two parts that must not be mixed up:

- **The five fairness tests** are this skill's own standard. They are not law.
- **The legal rows** further down are what named sources say. **This is not legal advice.** Laws change, and how they apply depends on facts this file cannot know. Subscription law (cancel duties, save offers, renewal notices) is in `master-prompts/onboarding-paywalls/references/subscription-law.md`. Have a lawyer check anything that matters before launch.

Most persuasion is legal. Do not tell the owner that a pattern is illegal unless a row here, or in the subscription law file, says so.

## The five fairness tests

A mechanic is **fair** when all five hold. If one fails, say "not recommended", name the test and give the fix.

| # | Test | Passes | Fails |
|---|---|---|---|
| 1 | **Honest.** What the screen says is true. | A streak that counts only real sessions. "Your plan ends on Friday 12 March" when it does. | A countdown that restarts. "3 people are looking at this." Progress the user did not make, shown as theirs with no explanation. |
| 2 | **Equal exit.** Leaving is as easy as joining, in the same place. | A cancel screen with a pause offer and, beside it, a Cancel button of normal size and contrast that works at once. | An offer screen where "Cancel" is a pale link below the fold, or appears only after three more screens. Cancelling by email or phone when signup was online. |
| 3 | **Chosen by the user.** Reminders of value are about things the user built or earned on purpose. | "You have 40 journal entries saved." A streak the user switched on. | "You'll lose your progress!" about a number the app started counting without asking. |
| 4 | **Ignorable.** The user can mute or pause the mechanic and keep the core product. | A streak with a pause. Reminders that can be switched off by type. | A streak that cannot be hidden. Features locked until notifications are allowed (also against Apple's rule, see [platform-notifications.md](platform-notifications.md), PN1). |
| 5 | **Not aimed at weakness.** No targeting of detected loneliness, compulsive use or children. No shaming. | "Ready when you are." | "You missed Tuesday!" "No, I don't want to be healthy." A late-night push sent because the user is known to open the app when they cannot sleep. |

The rule on save offers is test 2 and it is also law in some places: **a save offer may sit beside a visible Cancel button. It never replaces or hides it.** California (row L4 in the subscription law file) and Colorado ([cancel-save-winback.md](cancel-save-winback.md), row CS12) both require this.

## Worked examples

**"Don't lose your 12-day streak!" at 8pm.** Test 1 passes if the streak is real. Test 3 passes only if the user chose the streak and the reminder. Test 5: "Don't lose" is loss-framed; it is allowed for adults who opted in, and is not the default. Default wording is neutral: "Your 12-day streak is waiting. Two minutes today?" If users may be under 18: reminder off by default, no loss wording.

**A cancel screen that says "Wait! Get 50% off" with a large button and a small grey "No thanks, I don't care about my goals".** Fails test 2 (Cancel is not clearly visible) and test 5 (shaming). Fix: keep the offer, put a plain "Cancel subscription" button beside it at the same size, and delete the shaming line.

**Two stamps given free on a 10-step progress card.** This is the "endowed progress" idea ([streaks-and-habits-evidence.md](streaks-and-habits-evidence.md), SH1). Test 1 passes only if the screen says why the head start was given (for example "2 steps done: you set up your profile"). Invented progress with no reason fails.

**A win-back email with "Your data will be deleted in 24 hours".** Fails test 1 unless it is exactly true, and then the email is a required notice, not an offer; keep the offer out of it.

## If users may be under 18

Ask for each app. Until the owner says "adults only", use these defaults (this skill's standard, following the EU guidance in row K2):

- Streaks off by default; the user may switch one on.
- Push reminders off by default, and never during normal sleep hours.
- No loss-framed wording. No leagues or public rankings by default.
- Suggest a legal check before launch, naming the rows below.

For adults only, the five tests still apply in full. The defaults above become choices.

## What the law says (dated; not legal advice)

| # | Point | Source | Checked | Recheck after | Limits |
|---|---|---|---|---|---|
| K1 | **EU Digital Services Act, Article 25 (deceptive design) does not bind every app.** It binds "online platforms": services that store users' content and show it to the public. Micro and small firms are exempt from that section. It also steps aside where the Unfair Commercial Practices Directive or GDPR already apply. A typical subscription app with no public user content is not an online platform. For a consumer cancel flow in the EU, the relevant rules are the Unfair Commercial Practices Directive and the Consumer Rights Directive. | [Regulation (EU) 2022/2065](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32022R2065), Articles 3(i), 19, 25 | 2026-12-08 | 2027-06-08 | Whether an app with community features counts as an online platform is decided case by case. |
| K2 | **EU guidance for minors (Article 28 guidelines).** The European Commission's guidelines recommend that, for minors, push notifications be off by default and always off during core sleep hours, that autoplay be off, and that features that may add to excessive use (such as streaks, like counts and read receipts) be off by default. They also say minors should not be exposed to persuasive design aimed mainly at engagement, including notifications timed to win back attention. | [Guidelines, OJ C/2025/5519](https://eur-lex.europa.eu/eli/C/2025/5519/oj/eng), paras 57(b) and 61(b); published 2025-10-10 | 2026-12-08 | 2027-06-08 | Guidance, not a statute. Article 28(1) applies only to online platforms open to minors, and not to micro or small firms. Following the guidelines does not by itself prove compliance. This skill uses them as its careful default for any app. |
| K3 | **US COPPA has no specific rule on push or streaks.** The updated rule (in effect 2025-06-23, compliance by 2026-04-22) considered limiting prompts that encourage children's use and did not adopt it. The FTC said it may still act against practices that maximize children's engagement under its general unfairness power. COPPA covers services directed to children under 13 or that knowingly collect their data; the data collection behind any prompt must follow it. | [Federal Register, 90 FR 16918](https://www.govinfo.gov/content/pkg/FR-2025-04-22/html/2025-05904.htm), 2025-04-22 | 2026-12-08 | 2027-06-08 | The FTC did not rule on streaks specifically. |
| K4 | **UK Children's Code, Standard 13 (nudge techniques)** is about nudging children to give unnecessary personal data or to weaken their privacy settings. Streaks and reward loops are not named in its headline. | ICO, Age appropriate design code, Standard 13 | 2026-12-08 | 2027-03-08 | **Weak source.** The ICO pages could not be opened; the wording comes from search excerpts. Whether another standard covers streaks is **not confirmed**. Applies to online services likely to be used by under-18s in the UK. Ask a lawyer. |
| K5 | **California Age-Appropriate Design Code: unsettled.** On 2026-03-12 a federal appeals court kept the block on the law's data-use and dark-pattern parts and lifted the block on other parts. What happened after the case went back to the lower court was not found. | [NetChoice v. Bonta, 9th Cir. No. 25-2366](https://cdn.ca9.uscourts.gov/datastore/opinions/2026/03/12/25-2366.pdf) | 2026-12-08 | 2027-03-08 | Do not state what this law requires today. Check the case before relying on it. |

Carried over from the subscription law file, without change. State them only with that file's source and date:

- The FTC "Click-to-Cancel" rule was struck down in July 2025 and never took effect (its row L1).
- The EU Digital Fairness Act is a proposal, not law (its row L9).

## Do not say

- "The DSA bans dark patterns in your app." (See K1.)
- "COPPA bans streak notifications for children." (See K3.)
- "The UK Children's Code bans streaks." (Not confirmed, K4.)
- That any named law bans a named pattern, unless a row here or in the subscription law file says so.
