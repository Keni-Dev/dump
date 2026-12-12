# Migrating from Onboarding v1 to v2

> Apply this when an app's onboarding was built with `.agents/master-prompts/onboarding/` (v1) and you want to upgrade to v2 — or when auditing any existing app for 2026 compliance.

---

> **DRAFT (2026-12-08).** A copy of `MIGRATION_v1_to_v2.md` with the changes below. The original stays usable until the owner adopts this draft.
>
> What changed:
> - Audit 1: the trial on/off switch is described as a review risk reported by developers. Apple has no written rule, so "100% rejection" is removed. The check for the billed amount being the largest price is added.
> - Audit 3: rewritten. The FTC Click-to-Cancel rule was struck down on 2025-07-08 and never took effect. The audit now checks what US law in force asks for.
> - Audit 4: the EU Digital Fairness Act is a proposal (2026-11-11), not a rule enforced from 2027. The EU withdrawal button is added.
> - Critical reminders 1, 3, 4 and 5 are corrected to match.
> - The migration path no longer names "annual + 3-day trial" as the plan to move to, and the paywall tool is asked, not assumed.
> - Sources and dates for every point are in `master-prompts/onboarding-paywalls/references/` (in a client project: `.agents/master-prompts/onboarding-paywalls/references/`). Row codes such as A5 and L4 point there. The legal points are not legal advice.
> - Not changed: Audit 2 (COPPA, not rechecked in this round), the structural differences table apart from one row, and the workflow steps apart from the wording of steps 4 and 7.

## Critical 2026 Audit (do this FIRST, before anything else)

Run these 4 audits on the existing app. **Each one is a store review risk or a legal risk if failed.**

### 🚨 Audit 1 — Trial on/off switch on the paywall (App Store review risk since 2026-01)

**Check:** Open existing paywall. Is there a "Free trial enabled" toggle / switch above the CTA?

| Result | Action |
|---|---|
| ✅ No toggle, side-by-side cards or a trial timeline | Pass on this point. |
| 🚨 Toggle present | **HIGH RISK:** developers have reported App Store rejections for this, citing Guideline 3.1.2, since about mid-January 2026. Apple has published no written rule, so the size of the risk is not known (row A5). Replace it before the next submission. Run Stage 06 (GateCraft v2) Audit Mode. |

**Also check on the same screen** (Apple's subscriptions page, rows A1 to A4): the amount that will be billed is the largest price; the plan name, length and renewal price are shown; there is a restore or sign-in route; the Terms and Privacy links are there; a trial states its length and the price after it.

**Migration path:**
1. Replace toggle with side-by-side cards, with the trial stated on the card it belongs to. Which plans and whether there is a trial come from Stage 01 Batch 7; there is no default plan set.
2. OR replace with a trial timeline: single CTA + sub-headline `Today: free. Day 4: billed $79.99/yr. Cancel anytime in Settings.`
3. Update the paywall in the tool the app uses (ask which: RevenueCat, Superwall, Adapty). For RevenueCat Paywalls: `compatibility.min_paywall_version = 2`; check the keys against RevenueCat's current docs.
4. Test on TestFlight production-like build (NOT sandbox-only).
5. Submit with `Notes for Reviewer` describing the plan cards or the trial timeline.

### 🚨 Audit 2 — COPPA Compliance (deadline 2026-04-22)

**Check:** Does the app:
- (a) target users under 13?
- (b) have a "mixed audience" (general consumer with no age restriction)?
- (c) collect persistent IDs, biometric, geolocation, or behavioral/inferred data?

| Combo | Action |
|---|---|
| Pure 18+ (App Store rated 17+ or 18+) | Pass — no COPPA exposure. |
| Mixed audience + asks "Are you 13+?" boolean gate | **CRITICAL:** Non-compliant under amended COPPA Rule (April 2025). Replace with neutral birthdate gate by 2026-04-22. |
| Mixed audience + collects expanded "personal information" types | **HIGH:** All collection of behavioral/inferred data on under-13s requires verifiable parental consent (VPC). Disney $10M FTC settlement Dec 2025 sets enforcement tone. |

**Migration path:**
1. Replace boolean age gate with date-of-birth picker (neutral).
2. If under-13 detected, route to VPC flow (PRIVO / KidsXP / SuperAwesome).
3. Audit telemetry — disable behavioral profiling events for under-13 cohorts.
4. Update Play Data Safety form + App Store privacy declarations.

### 🚨 Audit 3 — Cancel path and subscription law at signup

**The FTC Click-to-Cancel rule is not law.** A federal appeals court struck down the whole rule on 2025-07-08, before its planned 2025-07-14 compliance date. It never took effect (row L1). What applies in the US is ROSCA (a federal law) and state laws, above all California, New York (and New York City from 2026-10-01) and Massachusetts (rows L3 to L7). This is not legal advice; have a lawyer check before launch.

**Check, for US buyers:**

| Check | Result | Action |
|---|---|---|
| Next to the buy button, before payment: price, how often it is charged, that it renews, the price after any trial, and how to cancel | Y/N | **HIGH** if missing. Add them beside the button, not in a footer. |
| An online way to cancel, reached by a clear link in Settings or account (for store-billed apps: a "Manage subscription" link that opens the store's subscription page) | Y/N | **HIGH** if missing. |
| A confirmation the buyer can keep (email is one way) with the terms and how to cancel, for sales through your own checkout | Y/N | Required for California and New York buyers. |
| If a save offer is shown when someone cancels: a cancel button stays visible beside it | Y/N | Required for California buyers. |

Counting taps (signup against cancel) is a useful internal measure. It is not a legal test: no law read gives a step count.

One open point: for subscriptions billed by Apple or Google, the store is the seller of record, and no source read settles which of these duties fall on the developer. Show the disclosures anyway and flag it for a lawyer.

**Migration path:**
1. Add `Settings → Subscription → Cancel` (or "Manage subscription") at the top level.
2. Remove confirm-shaming double-confirms ("Are you sure?", "What about your streak?").
3. Put the price, renewal and cancel wording beside the buy button.
4. The design of the cancel flow and any save offer belongs to the planned retention skill.

### ⚠️ Audit 4 — Dark-pattern check and EU withdrawal button

**The EU Digital Fairness Act is a proposal, not law.** The European Commission proposed it on 2026-11-11. It has no enforcement date (row L9). The matrix below is this chain's house standard.

**Check this matrix:**

| Practice | Present in your app? | Required action |
|---|---|---|
| Confirm-shaming exit ("Are you sure you want to give up on yourself?") | Y/N | Replace with neutral "Maybe later" / "Continue free". |
| Fake urgency (countdown timers) | Y/N | Real expirations only OR no countdown. |
| Hard-to-find cancel path | Y/N | See Audit 3. |
| Pre-checked consent boxes | Y/N | All defaults off; explicit opt-in only. |
| Manipulative consent UIs (double-negatives) | Y/N | Plain English. |
| Streak loss-aversion targeting minors | Y/N | UK AADC + CA AADC compliance + parental controls. |

Mark items with present-pattern as `house_standard` priority.

**EU withdrawal button (in force since 2026-06-19, row L8).** If you sell to EU buyers through your own checkout (web checkout or a link-out), and the buyer has the 14-day right to withdraw, you need a function labelled "withdraw from contract here", available for those 14 days. It is not a general cancel button. For store-billed subscriptions, who must provide it is open; flag it for a lawyer.

---

## Structural Differences (v1 → v2)

| Aspect | v1 | v2 | Migration |
|---|---|---|---|
| Foundation | Pattern-first (HookCraft picks pattern) | Psychology-first (PsychCraft v2 interrogates emotional reality, then patterns fall out) | Re-run Stage 01 with v2 prompts; existing outputs from v1 are partial |
| Pattern taxonomy | One "long" pattern | **Story-Onboarding (Mau-Baron)** vs **Long-Questionnaire (Cal-AI)** as distinct peers | Re-classify your existing flow; if metrics-led → keep as Long-Quiz; if identity-led → migrate to Story-Onboarding |
| Aha engineering | Implicit | Explicit AI Plan Reveal slot at step N-1 with theatrical loader spec | Add AI Plan Reveal step before paywall if absent (Cal AI / Mau Baron pattern) |
| Emotional integration | None | Requires v2 emotional chain (`emotional_strategy.md` + `emotional_spec.md`) upstream | Run `.agents/master-prompts/v2/01_emotional_discovery.md` + `02_emotional_spec.md` first; pass artifacts into onboarding-v2 |
| Anti-AI-slop ban list | Light | Aggressive per-stage (no Inter, no indigo-500, no rounded-xl, no toggle paywall) | Audit existing screens; replace defaults with archetype-locked tokens |
| 2026 currency | Up to 2024 | Trial-switch review risk, COPPA, US subscription law at signup, EU withdrawal button, WCAG 2.2, Liquid Glass, M3 Expressive, with dated sources | See 4 audits above |
| Implementation prompt files | `prompts/phase_onboarding/` | Same path; v2 prompts include explicit FSM state names + telemetry events per file | Generate fresh prompts via Stage 04; existing v1 prompts work but lack 2026 currency |

---

## Migration Workflow (full)

For an existing app:

### Step 1 — Run the 4 critical audits above.
Stop and fix any 🚨 critical immediately. Don't proceed until all are compliant.

### Step 2 — Run v2 emotional design chain if not already done.
- Open new conversation with `.agents/master-prompts/v2/01_emotional_discovery.md` (Mode D — Audit) and existing app screenshots.
- Get `emotional_strategy.md`.
- Open new conversation with `.agents/master-prompts/v2/02_emotional_spec.md` (Mode C — Audit) and current tokens.
- Get `emotional_spec.md`.

### Step 3 — Run onboarding-v2 Stage 01 in Audit Mode.
- Paste `01_psychology.md` system prompt.
- Provide: existing onboarding screenshots, current paywall config, current age gate, existing telemetry.
- PsychCraft v2 produces a gap-analysis `onboarding_strategy_v2.md` with priorities.

### Step 4 — Decide on scope.
The audit will surface 5–15 issues. Pick a scope:

- **Minimal (compliance-only):** fix toggle paywall, billed-amount prominence, COPPA gate, cancel path and signup disclosures. ~1 week solo dev.
- **Quality bump:** add AI Plan Reveal at step N-1, theatrical loader, cross-step personalization stitching. ~2–3 weeks.
- **Full re-do:** restructure to Story-Onboarding pattern; new design with v2 emotional spec; new architecture. ~4–6 weeks.

### Step 5 — Run remaining stages incrementally.
- Stage 02 (design) for new/modified screens.
- Stage 03 (architecture) if FSM is missing or migrating to XState v5.
- Stage 04 (implementation) for new prompt files.
- Stage 05 (telemetry) to upgrade tracking plan.
- Stage 06 (monetization+compliance) — start here if compliance is the priority.

### Step 6 — Test on TestFlight production-like build.
NOT sandbox. Sandbox masks paywall timing, receipt validation latency, deep-link return.

### Step 7 — Submit with explicit compliance notes.
Apple `Notes for Reviewer`: "Plans are shown as separate cards with no trial switch. The billed amount is the most prominent price. Trial length and the price after the trial are stated on the purchase screen. Neutral birthdate age gate per amended COPPA Rule (compliance deadline 2026-04-22)."

---

## Common v1 Patterns Worth Preserving

If your v1 onboarding has these, KEEP them — v2 inherits:

- ✅ XState FSM (already 2026-current)
- ✅ MMKV + Supabase persistence (still default)
- ✅ The paywall tool you already use (RevenueCat is still the chain's default; Superwall and Adapty are also supported; Stage 06 asks which)
- ✅ PostHog telemetry (still default)
- ✅ Axeptio CMP (still default)

## Common v1 Patterns to Replace

- ❌ Toggle paywall → side-by-side or timeline transparency
- ❌ Boolean age gate ("Are you 13+?") → neutral birthdate gate
- ❌ "Don't lose your streak!" loss-framed copy → archetype-aligned gain-framed copy
- ❌ Hard-to-find cancel path → a clear cancel or "Manage subscription" link in Settings
- ❌ Confirm-shaming win-back → neutral "We made a more affordable option for you"
- ❌ Fake countdown timers → real expirations or no countdown
- ❌ Inter / indigo-500 / purple-blue gradient defaults → archetype-locked tokens from emotional_spec.md
- ❌ Lucide cube/check/lightning trinity → archetype-aligned icon set (Phosphor Duotone, custom, etc.)

---

## Quick-Reference: v2 Stage Map

| If you need... | Run this stage |
|---|---|
| To pick the right pattern for your category | 01 PsychCraft v2 |
| To fix toggle paywall before App Store rejection | 06 GateCraft v2 (Audit Mode) |
| To add AI Plan Reveal | 01 (define) → 03 (endpoint contract) → 04 (implement) |
| To wire step-level analytics | 05 FunnelCraft v2 |
| To migrate to XState v5 + cross-device resume | 03 FlowCraft v2 |
| To add side-by-side paywall (no trial switch) | 06 GateCraft v2 |
| To bake in COPPA + cancel path and subscription law + dark-pattern check | 06 GateCraft v2 |
| To decide whether to sell on the web as well | 06 GateCraft v2, Batch 2b |
| To get archetype-locked microcopy | v2 emotional chain `01_emotional_discovery.md` first, then 02a/02b |

---

## Critical Reminders

1. **A trial on/off switch on the paywall is a real App Store review risk.** Developers have reported rejections citing Guideline 3.1.2 since about mid-January 2026. Apple has published no written rule and no announcement, so nobody outside Apple knows how often it is rejected. Replace the switch before the next submission. (RevenueCat and Adapty blogs, 2026-02-09, checked 2026-12-07.)

2. **COPPA 2026-04-22 compliance deadline is fixed.** Disney $10M settlement (Dec 2025) sets enforcement tone. If your app has any mixed-audience exposure, address before April 2026.

3. **The EU Digital Fairness Act is a proposal, not law.** The European Commission proposed it on 2026-11-11. It has no enforcement date. Removing dark patterns now costs little and is this chain's house standard. The EU rule that is in force is the withdrawal button (from 2026-06-19), which applies where the buyer has the 14-day right to withdraw. (European Commission press release IP/26/2407; Directive (EU) 2023/2673; checked 2026-12-07.)

4. **The FTC Click-to-Cancel rule is not in force.** A federal appeals court struck it down on 2025-07-08 and it never took effect. US buyers are still protected by ROSCA and by state laws (California, New York, Massachusetts and others): disclose price, renewal and how to cancel next to the buy button, and give an online way to cancel. (8th Circuit No. 24-3137; 15 U.S.C. 8403; checked 2026-12-07. Not legal advice.)

5. **Replacing the trial switch lowers review risk. It is not known to raise conversion.** No source shows that side-by-side cards convert better than a switch. The "1.35%" figure quoted in the original is a different Adapty metric and does not compare the two. Measure your own paywall before and after.
