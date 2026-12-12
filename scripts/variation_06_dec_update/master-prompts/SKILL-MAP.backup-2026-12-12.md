# Skill map

When you choose a skill, first say which part of the task it will help with. In the project, open candidate files under `.agents/skills/`, `.claude/skills/`, or a location the current session explicitly exposes. Follow the relative paths in the file and check its prerequisites. A catalog entry is a lead. Mark a skill available only after reading its local file. Keep using the local prompt if no optional skill fits.

## Seven research areas

The middle columns point to material included in this library. The last column links to external candidates checked against the 3,288-entry index on December 6, 2026. The linked skills are optional. [Pinned upstream catalog](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills_index.json)

| Area | Start in this library | How to choose | Upstream candidates |
|---|---|---|---|
| UI/Visual Craft | [UI/UX design workflow](../research/ai-design-workflow/SKILL.md) and [v2 design tokens](v2/02_emotional_spec.md) | Use actual screens or real content to judge hierarchy and legibility. | [better-typography](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/better-typography/SKILL.md), [design-system](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/design-system/SKILL.md) |
| UX Psychology & Retention | [Emotional design research](../research/emotional-design/outline.yaml) and [R&D data analysis](research-development/06_data_analysis.md) | Use psychology to form a hypothesis. Ask for cohort or cancellation evidence before claiming an effect on retention. | [marketing-psychology](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/marketing-psychology/SKILL.md), [churn-prevention](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/churn-prevention/SKILL.md) |
| Onboarding & Paywalls | [Onboarding v2](onboarding-v2/00_INDEX.md), [v1 migration notes](onboarding-v2/MIGRATION_v1_to_v2.md) and [R&D pricing](research-development/05_paywall_and_pricing.md) | Use the onboarding chain for a first-run journey. Choose R&D pricing for an offer or pricing decision. | [onboarding-cro](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/onboarding-cro/SKILL.md), [paywall-upgrade-cro](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/paywall-upgrade-cro/SKILL.md) |
| Interaction & Motion | [V2 motion tokens](v2/02_emotional_spec.md) and [UI/UX design workflow](../research/ai-design-workflow/SKILL.md) | Review a real interaction for feedback and reduced motion. Profile when the issue is dropped frames. | [review-animations](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/review-animations/SKILL.md), [animation-performance](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/animation-performance/SKILL.md) |
| AI/Vibe Coding & Agents | [Implementation guide](implementation-guide-prompt.md) and [master prompt builder](master-prompt-builder.md) | Use the implementation guide to plan coding steps. Use the builder to change the reusable instructions and compare behavior. | [agent-evaluation](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/agent-evaluation/SKILL.md), [skill-creator](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/skill-creator/SKILL.md) |
| Product Teardowns | [Feature and market analysis](research-development/03_feature_and_market_analysis.md) and [UI/UX task review](../research/ai-design-workflow/SKILL.md) | Use a walkthrough for observable screen behavior. Use competitor research for positioning or substitutes. Record which steps you could see. | [ux-audit](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/ux-audit/SKILL.md), [product-engineering-competitor-analysis](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/product-engineering-competitor-analysis/SKILL.md) |
| Growth & Distribution | [Launch kit](launch/00_INDEX.md) and [R&D experiment design](research-development/08_prototyping_and_experiments.md) | Use launch for release activities. For ongoing acquisition, define a channel, baseline, experiment and decision rule. | [growth-loops](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/growth-loops/SKILL.md), [ab-test-setup](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/ab-test-setup/SKILL.md) |

The upstream `teardown` skill draws technical illustrations. For an app walkthrough, start with the Product Teardowns row. The upstream paywall skill puts its working instructions in a separate file. If selected for a project, bring its supporting folder too. [Teardown entry](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/teardown/SKILL.md) · [Paywall guide](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/paywall-upgrade-cro/references/detailed-guide.md)

## Skills already in the copy

| Request | File to open |
|---|---|
| Find a business idea from customer problems or decide whether an idea is worth testing | [Business idea validation](business-idea-validation/SKILL.md) |
| Make or revise a reusable prompt | [Master prompt builder](../skills/master-prompt-builder/SKILL.md) |
| Decide what to research and what to record | [Research](../skills/research/SKILL.md) |
| Investigate the items in an approved outline | [Research deep](../skills/research-deep/SKILL.md) |
| Use a research or development method on a real decision | [R&D](research-development/SKILL.md) |
| Design or review an interface | [UI/UX design workflow](../research/ai-design-workflow/SKILL.md) |

Each software prompt that recommends skills also has a short task-specific list. Discovery maps skills to project phases. Implementation checks those paths before including them in the next prompt. A reviewer chooses according to the changed code. Use a verified local path and a one-line purpose in each handoff. If your project exposes a better local skill under another name, use that file.

## Software project phases

These names were checked in the same upstream index. Use the project’s stack and actual task to narrow the list. For instance, an authentication change might need a defensive source review and a database migration check. A text-only copy change would need neither.

| Work in the current phase | Catalog names to check locally |
|---|---|
| Discover a project, plan a feature, record an architecture decision | `brainstorming`, `concise-planning`, `architecture-decision-records` |
| Trace an unfamiliar codebase or service boundary | `codebase-onboarding`, `software-architecture` |
| Implement a React view or review its UI states | `react-patterns`, `react-ui-patterns`, `nextjs-best-practices` |
| Review a mobile screen or React Native implementation | `mobile-design`, `react-native-architecture` |
| Specify an API, data model or ORM migration | `api-patterns`, `database-design`, `prisma-expert` |
| Review authentication, authorization or input handling in source | `cc-skill-security-review`, `api-security-best-practices` |
| Add payments, notifications or search | `stripe-integration`, `email-systems`, `algolia-search` |
| Review analytics events, experiments or AI output | `analytics-tracking`, `ab-test-setup`, `agent-evaluation`, `llm-structured-output` |
| Diagnose a failure, write a regression test or check a browser flow | `systematic-debugging`, `test-driven-development`, `testing-patterns`, `playwright-skill` |
| Measure a bottleneck or review a refactor | `performance-profiling`, `web-performance-optimization`, `code-refactoring-refactor-clean`, `code-review-checklist` |
| Prepare delivery, documentation or diagrams | `ci-cd-and-automation`, `deployment-procedures`, `documentation-templates`, `api-documentation-generator`, `mermaid-expert` |

Several names used by the older prompts were absent from the checked index. For example, check `mermaid-expert` for a diagram previously mapped to `mermaid-specialist`, or `playwright-skill` for a browser test previously mapped to `playwright-expert`. Read the candidate before substituting it. A project may still have its own skill under an older name.

## Updating the map

Check the public index at a named revision, then open each candidate’s actual `SKILL.md`, required references and any prerequisites. Record the revision, path, task supported and date checked. Before copying third-party content, check its own license and attribution. Add only the skills the project will use. Keep their directory structure intact. [Upstream repository](https://github.com/sickn33/agentic-awesome-skills)
