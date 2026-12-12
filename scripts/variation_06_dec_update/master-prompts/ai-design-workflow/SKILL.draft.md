---
name: ai-design-workflow
description: Research references, plan task flows, compare visual directions, and review UI/UX for a new or existing website or app. Use for design work that needs both visual decisions and usable interactions; reuse the approved system for small refinements.
---

# AI design workflow

Start with the user's task, existing interface and settled decisions. Make the design easy to understand, comfortable to use and visually coherent. The workflow covers a shared core; the surface's purpose determines its visual treatment.

## Choose the scope

- **New surface or substantial redesign:** read [reference-led workflow](references/reference-led-workflow.md) and the relevant row in [product types](references/product-types.md). Inspect comparable products and official component guidance. Show an annotated visual reference board and comparable directions before expanding the design, unless the user already chose the direction.
- **Approved-system extension:** inspect the selected system and nearest working screen. Research only the unresolved pattern. Check its interaction and responsive states without reopening settled choices.
- **Small repair or literal copy edit:** reproduce the issue, change the narrow cause, and check affected layouts and behavior. Do not impose a new mood board, research campaign or brand decision.
- **Review or retrospective:** compare the current artifact against its brief and evidence. Separate a bug, a user-selected refinement, a demo-only change and a test-tool failure. Do not silently turn a review into a rebuild.

Read supplied requirements, brand rules, code and prior research before asking questions. Ask one clear question at a time when a missing answer changes the result; offer a recommendation and explain its practical effect. Continue independent work while awaiting the answer. Do not ask again for settled choices.

## Research before inventing a new pattern

For new or materially changed patterns: understand the task and constraints, inspect relevant references, then design the flow and screen. Early task discovery may describe the current journey; do not commit to a new navigation or interaction pattern before reference inspection. Reuse inspected approved references for narrow repairs; a chosen style does not remove the need to inspect an unresolved interaction.

Study the task and state, not just the app's name or reputation. Record what you actually saw, the source, what could transfer, and why it fits these users. Inspect full screens and relevant open, selected, error and return states when accessible. Screenshots cannot establish hidden behavior or animation. Brand size and presumed design spending are not proof of usability.

Use the approved references as evidence throughout the build. Record which reference informed hierarchy, spacing, typography, color, controls or motion. Resolve conflicting patterns into one coherent system. Use public sources when a paid library is unavailable; report access gaps.

## Design the task and the screen together

Identify the record or subject, the information needed to act, the meaningful state, and the next permitted action. Keep important warnings and consequences visible. Put optional explanations in a clearly named disclosure. Reducing visual overload must preserve readable text, discoverable controls and useful evidence.

Before visual implementation, read [visual craft](references/visual-craft.md). Specify padding and spacing relationships, alignment, font family/size/weight/line height, color emphasis and icon use as a system. Inspect the whole row, card or screen when one element changes. Use realistic content, including long text, and the selected font at the actual display size.

For current platform rules (iPhone, Android, web) and per-screen checks, each with its source and the date it was checked, also read the [UI visual craft skill](../../master-prompts/ui-visual-craft/SKILL.md).

For uncertain new directions, compare a small number using the same task, content, states and viewports. Explain tradeoffs and record the user's choice. Reuse an existing chosen direction rather than generating alternatives for every fix.

## Verify the rendered result

Recruit or contact participants, arrange sessions, or collect recordings only when explicitly authorized. Otherwise prepare task scenarios and a testing plan, perform authorized internal checks, and mark observed usability NOT_TESTED.

Read [verification](references/verification.md) for a built interface. Exercise the actual controls at the target desktop and mobile sizes, including keyboard paths, open/close, return, long content and relevant error states. Measure computed geometry where visual alignment is disputed. Inspect motion during the transition, not only its final screenshot.

Batch the review, fix verified material findings, then confirm the affected paths. Keep visual review, functional checks, accessibility checks and real-user observations separate. Mark unrun checks honestly. Do not keep polishing after the agreed acceptance checks pass without new evidence or user direction.

## Save the smallest useful record

Use `project.template.json` and `artifact-records.json` when the project needs a durable handoff. A small fix may need only a short note and before/after evidence. Keep project output separate from this reusable kit. Record decisions, source/build versions, actual checks, unresolved questions and how another person can continue.

The human guide is generated `index.html`. `guide-content.json` and `kit-prompts.json` are its canonical content; edit those and run `build_kit.py` rather than editing generated HTML. Copyable prompts are for environments that cannot load this skill. They do not transfer the research library automatically.

For deeper research methods, read [research routing](references/research-prompts/ROUTING.md), then only the needed module. [HRIS lessons](references/hris-lessons.md) provide worked examples, not universal layout rules. Current source notes are in [research notes](references/research-notes-2026-11.md).

Do not require another design skill, paid service, installation or external account. When Impeccable or another requested skill is available, use the relevant task guidance while honoring the user's chosen design. Save the final system from the actual reviewed build; a brandkit does not substitute for workflow or usability evidence.

## Completion checklist for the current scope
- References: name the sources actually inspected or reused, the relevant state, the proposed transfer and any access limits.
- Spacing and hierarchy: record whole-row/card/screen findings, including padding, alignment, text roles, competing emphasis and relevant wrapped/open states.
- UX: list the actual task and recovery paths exercised, viewport/platform, keyboard behavior and outcomes; distinguish internal checks from authorized participant observations.
- Remaining gaps: list unresolved findings, unrun checks and next steps. Use passed, failed, not tested, or not applicable with a reason; unrun checks cannot pass.
Keep this brief for a small fix. Record only work actually done; research-only work marks rendered checks not applicable, and unavailable required checks remain not tested.
