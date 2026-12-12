# Onboarding v2 Master Prompt Chain

A 6-stage chain of AI personas that takes a project idea (or `project_specification.md` from SpecCraft, or `emotional_strategy.md`+`emotional_spec.md` from the v2 emotional design chain) and produces a complete, **2026-current**, psychology-first, archetype-locked, anti-AI-slop mobile onboarding flow — strategy, designs, architecture, implementation prompts, telemetry, monetization, and compliance.

> **DRAFT (2026-12-08).** A copy of `00_INDEX.md` with the changes below. The original stays usable until the owner adopts this draft.
>
> What changed:
> - "2026 Currency Notes" is now a short pointer to the dated reference files in `master-prompts/onboarding-paywalls/references/` (in a client project: `.agents/master-prompts/onboarding-paywalls/references/`). Store rules, fees, laws and benchmarks are kept there, each with its source, the date checked and a "recheck after" date.
> - "Stack Defaults" names the three platforms the chain covers (iPhone in SwiftUI, React Native or Expo, websites), and the paywall tool is asked each time.
> - Wrong statements are corrected wherever this file repeated them: the Apple "toggle ban", "FTC Click-to-Cancel (effective 2025-07-14)", "DFA enforced mid-2027", and the 1.35%, 636% and 14.7 figures.
> - The file catalog marks which stages have a draft. While the drafts are not adopted, use the `.draft.md` version of stages 01, 05 and 06.
> - The entry point for this chain is now the skill `master-prompts/onboarding-paywalls/SKILL.md`, which also routes web-only selling, pricing questions with real data, and paywall tool handoffs.
> - Not changed: the chain order, the stage names, the anti-slop doctrine (apart from one phrase), the research base list.

> **What's new in v2 vs v1?** Psychology-first (not pattern-first). Story-Onboarding Doctrine (Mau Baron) AS A FIRST-CLASS PEER to Long Questionnaire (Cal AI). AI Plan Reveal as engineered Aha. Tight integration with the v2 emotional design chain (consumes `emotional_strategy.md` + `emotional_spec.md` as required inputs). Current store rules and laws, each with a source and date: **no trial on/off switch on the paywall (App Store review risk since 2026-01)**, the billed amount as the largest price, COPPA 2026-04-22 deadline, US subscription law at signup (ROSCA and state laws; the FTC Click-to-Cancel rule was struck down), the EU withdrawal button (the Digital Fairness Act is still a proposal), Liquid Glass + M3 Expressive design language alignment. All 65 onboarding research items in `.agents/research/onboarding-v2/` ground every prompt; the December 2026 corrections are in `research/onboarding-paywalls/`.

> Each prompt file is a **system prompt** you paste into a new AI conversation. The output of one stage becomes the input to the next.

---

## The Chain

```
[your idea, project_specification.md, OR emotional_strategy.md + emotional_spec.md]
        │
        ▼
┌──────────────────────────────────────────────────────────┐
│ 01 — PsychCraft v2 (Strategy + Psychology, psyche-first) │
│ produces: onboarding_strategy.md                         │
│ - Pattern pick (story / long-quiz / cinematic / friction)│
│ - Aha definition (cognitive realization, not 1st use)    │
│ - Hook-loop wiring (Trigger / Action / Variable / Invest)│
│ - Questionnaire spec (identity vs demographic, sequence) │
│ - AI Plan Reveal decision + theatrical loader spec       │
│ - Paywall posture (Calm / Adaptive / Engagement)         │
│ - Decision inputs (category, traffic, platform, cost)    │
│ - 6+modern antipattern audit (incl. trial switch risk)   │
│ - Compliance posture (GDPR/CCPA/COPPA/cancel path/law)   │
│ - KPI targets (Day 0 / D7 / D30 / 12mo LTV)              │
└──────────────────────────────────────────────────────────┘
        │
        ▼
┌──────────────────────────────────────────────────────────┐
│ 02a — ClaudeDesign Onboarding v2 (code-first design)     │
│   OR                                                     │
│ 02b — StitchCraft Onboarding v2 (visual mockup design)   │
│ produces: ordered design prompts (one per onboarding screen)│
│ - Inherits emotional_spec.md tokens (OKLCH, type, motion)│
│ - Anti-AI-slop ban list enforced per screen              │
│ - Per-screen telemetry events spec'd                     │
└──────────────────────────────────────────────────────────┘
        │
        ▼
┌──────────────────────────────────────────────────────────┐
│ 03 — FlowCraft v2 (Architecture)                         │
│ produces: onboarding_architecture.md                     │
│ - XState v5 FSM blueprint (5 acts for story, N steps     │
│   for long-quiz)                                         │
│ - Persistence model (MMKV + server sync, fault tolerance,│
│   cross-device resume hydration)                         │
│ - SDUI decision (Server-Driven UI vs hardcoded)          │
│ - TS types, telemetry event taxonomy, error handling     │
│ - AI Plan Reveal endpoint contract (LLM call + cache)    │
└──────────────────────────────────────────────────────────┘
        │
        ▼
┌──────────────────────────────────────────────────────────┐
│ 04 — OnboardBuild v2 (Implementation Prompt Files)       │
│ produces: prompts/phase_onboarding/*.md                  │
│ - one prompt file per implementation step that an AI     │
│   coding agent (Claude Code/Codex/Cursor) can execute    │
│ - Wires emotional_spec tokens, FSM states, paywall SDKs  │
└──────────────────────────────────────────────────────────┘
        │
        ▼
┌──────────────────────────────────────────────────────────┐
│ 05 — FunnelCraft v2 (Telemetry + A/B + Cohorts)          │
│ produces: onboarding_telemetry.md +                      │
│   prompts/phase_onboarding_telemetry/*.md                │
│ - Step-level tracking plan (every step emits             │
│   viewed/completed/abandoned)                            │
│ - Funnel def, cohort/LTV harness                         │
│ - Experiment slate (traffic check first; judged on paid  │
│   revenue at 30 days; no early stopping)                 │
│ - Feature flags, kill-switches, dashboards               │
└──────────────────────────────────────────────────────────┘
        │
        ▼
┌──────────────────────────────────────────────────────────┐
│ 06 — GateCraft v2 (Paywall + Consent + Compliance)       │
│ produces: onboarding_monetization.md +                   │
│   prompts/phase_onboarding_monetization/*.md             │
│ - Paywall tool asked each time (RevenueCat default;      │
│   Superwall skills or Adapty as handoffs)                │
│ - Checkout path + fee math (in-app / link-out / web)     │
│ - Paywall pattern (no trial switch: side-by-side cards   │
│   or trial timeline; billed amount largest)              │
│ - Win-back paywall (item 39)                             │
│ - CMP (Axeptio/OneTrust/Usercentrics) + ATT priming      │
│ - COPPA neutral age gate (deadline 2026-04-22)           │
│ - Cancel path + subscription law at signup               │
│ - Dark-pattern check + EU withdrawal button              │
│ - App Store + Play Store compliance audit                │
│ - Billing grace period + account hold settings           │
└──────────────────────────────────────────────────────────┘

    Stages 05 and 06 can run in parallel after 04 (mostly disjoint files)
```

---

## File Catalog

| # | File | Persona | Deliverable | Lines |
|---|---|---|---|---|
| — | [`00_INDEX.md`](./00_INDEX.md) | (this file) | Chain overview + how to use | — |
| 01 | [`01_psychology.md`](./01_psychology.md) | **PsychCraft v2** | `onboarding_strategy.md` (pattern pick, Aha, Hook wiring, questionnaire spec, paywall posture, antipattern audit, compliance posture, KPIs) | ~600 |
| 02a | [`02a_design_claude.md`](./02a_design_claude.md) | **ClaudeDesign Onboarding v2** | Claude Design prompts (XML-structured, runnable HTML/CSS/JS, per-screen) | ~500 |
| 02b | [`02b_design_stitch.md`](./02b_design_stitch.md) | **StitchCraft Onboarding v2** | Google Stitch prompts (text-only visual mockup spec, per-screen) | ~500 |
| 03 | [`03_architecture.md`](./03_architecture.md) | **FlowCraft v2** | `onboarding_architecture.md` (XState v5 FSM, persistence, types, telemetry taxonomy, AI Plan Reveal endpoint, errors) | ~550 |
| 04 | [`04_implementation.md`](./04_implementation.md) | **OnboardBuild v2** | `prompts/phase_onboarding/*.md` (step prompt files for AI coding agent) | ~450 |
| 05 | [`05_telemetry.md`](./05_telemetry.md) | **FunnelCraft v2** | `onboarding_telemetry.md` + `prompts/phase_onboarding_telemetry/*.md` | ~450 |
| 06 | [`06_monetization_compliance.md`](./06_monetization_compliance.md) | **GateCraft v2** | `onboarding_monetization.md` + `prompts/phase_onboarding_monetization/*.md` | ~550 |

**Drafts (2026-12-08), not yet adopted.** Use these in place of the originals above until the owner decides:

| Draft | Replaces |
|---|---|
| [`01_psychology.draft.md`](./01_psychology.draft.md) | Stage 01 |
| [`05_telemetry.draft.md`](./05_telemetry.draft.md) | Stage 05 |
| [`06_monetization_compliance.draft.md`](./06_monetization_compliance.draft.md) | Stage 06 |
| [`MIGRATION_v1_to_v2.draft.md`](./MIGRATION_v1_to_v2.draft.md) | Migration notes |
| [`examples/onboarding_strategy_EXAMPLE.draft.md`](./examples/onboarding_strategy_EXAMPLE.draft.md) | Example strategy |

Stages 02a, 02b, 03 and 04 have no draft and are used as they are.

Entry point: [`../onboarding-paywalls/SKILL.md`](../onboarding-paywalls/SKILL.md). It picks the route (the whole chain, a compliance check, a web checkout decision, web-only selling, a screenshot review) and holds the dated reference files.

---

## How v2 Differs from v1

| Aspect | v1 (`master-prompts/onboarding/`) | v2 (`master-prompts/onboarding-v2/`) |
|---|---|---|
| **Foundation** | Pattern-first (HookCraft picks a pattern) | Psychology-first (interrogates user emotional reality + archetype, then patterns fall out) |
| **Pattern taxonomy** | One "long" pattern | Two distinct long patterns: **Story-Onboarding (Mau Baron)** and **Long Questionnaire (Cal-AI)** — same family, different mechanics |
| **Aha engineering** | Implicit | Explicit AI Plan Reveal slot at step N-1, theatrical loader spec, Mid-Onboarding Review prompt |
| **Emotional integration** | None | REQUIRED inputs: `emotional_strategy.md` + `emotional_spec.md` from v2 emotional design chain |
| **Anti-AI-slop discipline** | Light | Aggressive ban list per stage (no Inter, no indigo-500, no rounded-xl, no Lucide trinity, no toggle paywalls) |
| **2026 currency** | Up to 2024 | Dated store rules, fees, laws and benchmarks in `master-prompts/onboarding-paywalls/references/`; COPPA 2026-04-22 deadline, Liquid Glass (WWDC25), M3 Expressive (I/O 25 18k-participant study) |
| **Solo-dev posture** | Generic | Calibrated to solo founder publishing apps. Each prescribed_action notes solo_dev_feasibility |
| **Research base** | PDF + practitioner sources | 65-item structured research base in `.agents/research/onboarding-v2/results/` (33 fields per item) |

---

## How to Use the Chain

### Quick path (greenfield project, ~3–5 hours focused work):

1. **Run v2 emotional design chain first** if you don't have `emotional_strategy.md` + `emotional_spec.md`:
   - `.agents/master-prompts/v2/01_emotional_discovery.md` → `emotional_strategy.md`
   - `.agents/master-prompts/v2/02_emotional_spec.md` → `emotional_spec.md`
2. **Stage 01 (PsychCraft v2).** Open a new AI conversation. Paste `01_psychology.md`. Pass the emotional artifacts + your app idea. Get `onboarding_strategy.md`. Save it.
3. **Stage 02 (ClaudeDesign OR StitchCraft).** Paste `02a_design_claude.md` (or `02b_design_stitch.md`). Pass `emotional_spec.md` + `onboarding_strategy.md`. Get a sequence of design prompts. Generate the screens. Save the screen list.
4. **Stage 03 (FlowCraft v2).** Paste `03_architecture.md`. Pass strategy + screen list. Get `onboarding_architecture.md`. Save.
5. **Stage 04 (OnboardBuild v2).** Paste `04_implementation.md`. Pass strategy + screens + architecture. Get a directory of step prompt files. Hand each to your AI coding agent.
6. **Stage 05 (FunnelCraft v2).** Paste `05_telemetry.md`. Pass strategy + architecture. Get telemetry doc + implementation prompts.
7. **Stage 06 (GateCraft v2).** Paste `06_monetization_compliance.md`. Pass strategy + architecture + telemetry. Get monetization doc + implementation prompts.

### Stages 05 + 06 can run in parallel after 04
Telemetry events wire on top of FSM transitions; paywall + CMP wire new screens at specific FSM states.

### Audit / Refactor Path
Each stage supports an "audit mode" — paste your existing onboarding artifacts (current strategy / screens / code / paywall) and the persona produces a gap analysis + redesign brief. **If the paywall has a trial on/off switch, Stage 06's audit mode flags it first, as a review risk.** Before any screen is reviewed or designed, a web search for real design references is required (see the skill's `SKILL.md`).

---

## When NOT to Use This Chain

- **Single-purpose utility apps** (calculator, color picker, level) — use Cinematic 4-Screen pattern (item 25 of research base); run only Stage 01 + minimal Stage 02 + Stage 04.
- **Internal tools** — onboarding antipatterns aren't the bottleneck; just write the spec.
- **APIs / backend-only** — there's no onboarding flow.
- **Apps already in production with strong onboarding** — use audit mode of individual stages, not the whole chain.

---

## Stack Defaults (interrogated per project — Stage 01 will ask)

The chain covers three platforms. Stage 01 asks which one applies:

| Platform | Notes |
|---|---|
| iPhone app in SwiftUI | Apple's rules and fees only. State machine and storage use the project's own Swift choices; the XState, MMKV and Expo rows below do not apply. |
| React Native / Expo (iOS and Android) | The defaults in the table below. It is two stores: Apple's and Google's rules both apply. |
| Website or web app | No store rules or store fees. Uses `web-only-selling.md` in the skill's references for checkout, cancel and law. |

Flutter is not covered.

| Layer | Default | Why |
|---|---|---|
| Mobile framework | Expo + React Native + TypeScript (when the platform is React Native) | Fast iteration, OTA updates, single codebase |
| State machine | XState v5 | TS-first, persistence helpers, devtools |
| Persistence (durable, fast) | MMKV | Synchronous, faster than AsyncStorage |
| Persistence (server) | Supabase | Generous free tier, RLS, edge functions |
| Subscriptions / IAP and paywall | Asked each time. RevenueCat when there is no preference; Superwall (through the installed Superwall skills) and Adapty are handoff options | The owner's choice; the chain does not rank the tools |
| Web checkout (websites, or a web path for an app) | The owner's payment provider (for example Stripe or Paddle) | Provider fees and features were not checked; ask the owner |
| Telemetry + flags + experiments | PostHog | Single platform; EU/US hosting |
| Error tracking | Sentry | Standard mobile + web |
| CMP (consent) | Axeptio | Generous free tier, geo-aware |
| LLM (for AI Plan Reveal) | Claude Sonnet 4.6 (or GPT-4o) | Frontier-class reasoning needed for personalization quality; Haiku/small-model insufficient |
| Web (if applicable) | Next.js | SSR/SSG, Vercel deploy |

If your stack differs, declare it at the start of each stage's conversation. The personas adapt.

---

## What You End Up With

After running the full v2 chain on a new project:

- `emotional_strategy.md` + `emotional_spec.md` (~5,000 words combined) — archetype, OKLCH, motion, microcopy, ban list
- `onboarding_strategy.md` (~3,500 words) — psychology + pattern pick + Aha + KPIs + questionnaire spec + paywall posture + compliance posture
- 8–20 design prompts (Stitch or Claude Design) — one per onboarding screen
- `onboarding_architecture.md` (~5,000 words) — XState FSM, types, persistence, telemetry taxonomy, AI Plan Reveal endpoint, error handling
- `prompts/phase_onboarding/` — 10–25 step files for AI coding agent
- `onboarding_telemetry.md` — step-level tracking plan, funnel, experiment slate, dashboards
- `prompts/phase_onboarding_telemetry/` — 7–9 step files for telemetry wiring
- `onboarding_monetization.md` — paywall (no trial switch, billed amount largest), paywall tool config, checkout path and fee math, win-back, CMP, COPPA, cancel path and subscription law, dark-pattern check, billing recovery settings
- `prompts/phase_onboarding_monetization/` — 12 step files for paywall + consent + billing recovery

That's ~55–80 artifacts total. They self-reference and dovetail. The downstream stages quote upstream stages by section number, so changing strategy ripples to architecture to implementation in coordinated fashion.

---

## 2026 Currency Notes (baked into stages)

Store rules, fees, subscription laws and benchmarks change often, and several statements in the original version of this section were wrong. They now live in dated reference files, not in this index. Each fact there has its source, the date it was checked (2026-12-07) and a "recheck after" date.

| Topic | File in `master-prompts/onboarding-paywalls/references/` |
|---|---|
| Apple and Google paywall rules, store fees in the US and EU, Play Billing and target API versions, billing grace and hold settings, fee break-even examples | `store-rules-and-fees.md` |
| US law at signup (ROSCA, California, New York, New York City, Massachusetts), the EU withdrawal button, the status of the EU Digital Fairness Act and the UK rules. Not legal advice. | `subscription-law.md` |
| RevenueCat, Adapty, Superwall and FunnelFox figures, each with its sample and what it is a share of, plus a "do not use" list | `benchmarks-with-denominators.md` |
| The questions to ask before deciding a trial, a web checkout or a test, with the formulas | `decision-inputs.md` |
| Selling a subscription on a website with no app store | `web-only-selling.md` |

Four corrections to remember, because older copies of this chain say otherwise:

- **Trial on/off switch on the paywall:** a real App Store review risk since about January 2026. Apple has no written rule, so it is not a "ban" and nobody can state a rejection rate.
- **FTC Click-to-Cancel rule:** struck down on 2025-07-08. It never took effect. ROSCA and state laws apply.
- **EU Digital Fairness Act:** proposed on 2026-11-11. Not law, and no enforcement date.
- **Benchmarks:** never a default. The "1.35%", "636%" and "+21% LTV" figures must not be used.

Still stated here because they were not part of the December 2026 check:

- **Amended COPPA Rule (compliance deadline 2026-04-22)** — neutral birthdate gates required (NOT "Are you 13+?"); under-13s route to verifiable parental consent. Stage 06 enforces. Disney $10M settlement Dec 2025 sets enforcement tone.
- **WCAG 2.2 (ratified Oct 2023)** — 24×24 px target size minimum, dragging alternatives, focus appearance, redundant entry. Stage 02's design prompts and Stage 04's implementation enforce.
- **Liquid Glass (WWDC25, iOS 26+)** — translucent material, bolder left-aligned alert typography, dynamic morphing controls. Stage 02 aligns design tokens.
- **Material 3 Expressive (Google I/O 2025, 18k-participant study)** — 4× faster element discovery in eye-tracking; removes age-effect on usability speed for users 45+. Stage 02 leverages.

For current platform numbers on one screen (touch sizes, glass, contrast), use the `ui-visual-craft` skill.

---

## Anti-AI-Slop Doctrine (enforced at every stage)

Every stage's prompt explicitly forbids these defaults:

- **Type:** Inter, Roboto, Arial, system-ui-only stacks, default Tailwind font-sans
- **Color:** indigo-500 (#6366F1), violet-500 (#8B5CF6), the from-violet-500-to-indigo-500 / from-purple-500-to-blue-500 / from-cyan-400-to-violet-500 / from-pink-500-to-purple-500 gradients
- **Geometry:** rounded-xl on every container, max-w-7xl wrapper, identical 16px/24px padding everywhere, ring-1 ring-white/10 cards
- **Layout:** centered hero with H1+subhead+CTA-pair+trust-row, three-column feature grid with icons
- **Iconography:** Lucide cube/check/lightning trinity, emoji bullets (🚀✨⚡🔥💡🎯🛡️✅)
- **Imagery:** stock-photo-of-diverse-team-on-laptops, glassy-3D-blob, AI-illustrations-with-melted-hands
- **Motion:** hover:scale-105 on every card, animate-pulse, fade-in-on-scroll uniform
- **Templates:** shadcn defaults, Tailwind UI Catalyst paste, Lovable/v0/Bolt scaffolds without customization
- **Onboarding-specific:** toggle paywalls (App Store review risk since 2026-01), confirm-shaming close buttons, generic loading spinners, fake countdown timers, demographic-heavy first questions ("What's your age?" before "What brings you here?")

Each stage prescribes specific named alternatives. 925studios research: AI-slop sites convert 91% lower than distinctive custom design.

---

## Research Base

Each prompt is grounded in 65 deeply-researched items in `.agents/research/onboarding-v2/results/` covering:

- **A. Psychology Foundations** (8): Hook Model, Cognitive Load, First Impression Anchoring, Sunk Cost / IKEA, Self-Determination, Peak-End, Goal-Gradient, Hick's Law
- **B. Aha & Activation** (7): Aha vs Activation, TTV, Cohort Analysis, AI Plan Reveal, Theatrical Loader, Cross-Step Personalization, Mid-Onboarding Review
- **C. Patterns** (10): Progressive Disclosure, Long Questionnaire (Cal-AI), Story-Onboarding (Mau-Baron), Frictionless, Benefits-led, Empty State + Data Seeding, Coach Marks, Walkthroughs, Permission Priming, Cinematic 4-Screen
- **D. Questionnaire** (4): Sequencing, Type Taxonomy, Conversational vs Form, Progress Indicators
- **E. Architecture** (4): FSM, Server-Driven UI, Persistence + Fault Tolerance, Cross-Device Resume
- **F. Monetization** (9): Hard Paywall (incl. Toggle Ban), Trial vs Direct, Localization, Persistent CTA, Plan Selection, Win-Back, Web-Checkout Parallel, Hybrid Monetization, UGC↔Onboarding Alignment
- **G. Telemetry** (3): Tracking Plan, Funnel + Cohort/LTV, Feature Flags + A/B
- **H. Compliance** (5): GDPR/CCPA + Data Min, CMP + ATT, COPPA + VPC, DFA Audit, Click-to-Cancel
- **I. Anti-Patterns** (1): Six-Antipattern Audit + Modern Extensions
- **J. Emotional Integration** (2): Archetype Voice, Onboarding-as-Peak-Moment
- **K. Category-Specific** (4): Wellness, Productivity/B2B, Fintech, AI-Wrapper
- **L. Notification** (2): Push Priming + Internal Trigger, Notification Ladder
- **M. Modern Auth** (3): Magic Link, Biometric/Passkeys, Social Graph Import
- **N. Contextual** (1): Time-of-Day-Aware
- **O. Accessibility** (1): Accessibility-First Onboarding
- **P. Pre-Permission** (1): Soft-Ask Screen Pattern

Plus a supplementary file `Top_App_Categories_By_Revenue_2026.json` for default category routing.

See `.agents/research/onboarding-v2/outline.yaml` and `fields.yaml` for the full research framework.

---

## Compatibility with Other Master-Prompt Libraries

- **`.agents/master-prompts/v2/`** (Emotional Design v2 chain) — REQUIRED upstream input. Provides `emotional_strategy.md` (archetype, ban list) + `emotional_spec.md` (OKLCH, type, motion, microcopy).
- **`.agents/master-prompts/onboarding/`** (v1 onboarding chain) — superseded by v2. v1 remains for fallback or for projects that don't run the v2 emotional chain.
- **`.agents/master-prompts/project-discovery-prompt.md`** (SpecCraft) — optional upstream. Provides `project_specification.md`.
- **`.agents/master-prompts/feature-spec-prompt.md` / `feature-implementation-prompt.md`** — adjacent for non-onboarding features.

---

## Maintenance

This chain captures patterns, regulations, and platforms current as of **2026-05-08**. Things that age fastest:

The store, fee, law and benchmark facts were rechecked on **2026-12-07** and moved to the reference files, each with its own "recheck after" date. The soonest ones: Google Play fees after 2026-12-31, the UK subscription rules on 2027-01-01, the US web-link fee after the Supreme Court argument on 2027-01-11, the yearly benchmark reports after 2027-03-31.

- **Apple App Store rules and fees** (the US web-link fee is before the courts and can change)
- **Pricing benchmarks** (RevenueCat / Adapty re-publish annually; the 2026 figures will be superseded)
- **Tool-specific feature sets** (Stitch, Claude Design, Plotline, Superwall evolving rapidly)
- **CMP / consent and subscription law** (regulators add jurisdictions yearly; the EU Digital Fairness Act is a proposal and its final text may change)
- **Material 3 Expressive + Liquid Glass** (Apple/Google ship updates each WWDC/I/O — expect drift)

When a stage's recommendations feel stale, run that stage with web-search-on triggers — the personas search for current data when uncertain.

When a major shift happens (new App Store rule, new RevenueCat capability, new design tool), update the relevant master prompt's `<core_principles>` or `<platform_specific>` sections. Don't rewrite the whole chain.
