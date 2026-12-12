# Skill map

Last updated 2026-12-12. The map before this update is kept as `SKILL-MAP.backup-2026-12-12.md`.

This is the index of the library. Read it to find which file to open. Then open that file and follow it; do not work from this map alone.

## Start here

| Your situation | Open |
|---|---|
| A whole project, or you are not sure what comes next (a new app from a draft, or an existing app to redesign, extend or change) | [Project workflow](project-workflow/SKILL.md). It picks the stage and the files, and stops for the owner between stages. |
| One clear job (one screen, one paywall, one video, one bug) | The row for that job in "Find the file by request" below |
| Changing this library itself (a new or better prompt or skill) | [Master prompt builder](master-prompt-builder.md) |

If the owner names a file or a skill, open that one. Do not route them somewhere else.

An existing app and one clear job ("add a paywall", "review this screen") is the second row: open the file for that job. Use the project workflow when the request holds several jobs, or when you cannot tell which file owns it.

## The path of a project

The order a new app goes through. Each step reads what the steps before it wrote, so do not skip ahead. The project workflow runs this path; the table is here so you can see where a single job sits.

| # | Step | Open | Needs first | Writes |
|---|---|---|---|---|
| 1 | Check the idea is worth building (optional) | [Validating app ideas](validating-app-ideas/00_INDEX.md) | an idea | a go or no-go with evidence |
| 2 | Turn a draft into a full specification | [Project discovery](project-discovery-prompt.md) | the owner's draft | `project_specification.md` |
| 3 | Fonts and colors | [Brand tokens](brand-tokens/SKILL.md) | the spec, or a description of the product | `docs/design/brand-tokens.json` |
| 4 | Logo and app icon | [Logo and icon](logo-and-icon/SKILL.md) | `brand-tokens.json` | the mark and the icon files |
| 5 | First-run journey and paywall | [Onboarding and paywalls](onboarding-paywalls/SKILL.md) | the spec; `brand-tokens.json` for its screens | the onboarding and paywall plan |
| 6 | Design prototype in HTML | [UI/UX design workflow](../research/ai-design-workflow/SKILL.md), with [UI visual craft](ui-visual-craft/SKILL.md) and [Interaction and motion](interaction-motion/SKILL.md) for each screen | steps 3 to 5 | `docs/design/prototype/` |
| 7 | Implementation prompts | [Implementation guide](implementation-guide-prompt.md) | the spec and the approved design | the `prompts/` folder |
| 8 | Build, one step at a time | [AI coding workflow](ai-coding-workflow/SKILL.md) | `prompts/` | the working app |
| 9 | Check it is finished | [App quality pass](app-quality-pass/SKILL.md) | a working app | a filled-in record sheet |
| 10 | Get users | [Growth and marketing](growth-and-marketing/SKILL.md), then the [Launch kit](launch/00_INDEX.md) | a working app | a channel plan, the store listing |
| 11 | Marketing videos | [App story scripts](app-story-scripts/SKILL.md), then [Marketing video](marketing-video/SKILL.md) | a working app; the script before the video | `docs/marketing/scripts/`, then the video files |
| 12 | Keep users | [User retention](user-retention/SKILL.md) | a live product, real numbers if any | cancel, payment, notification and streak plans |

For an existing app, the project workflow's "Case B" picks only the steps the change needs.

## Find the file by request

| Request | File to open |
|---|---|
| Check whether an app idea is worth building | [Validating app ideas](validating-app-ideas/00_INDEX.md) |
| Write a full specification from an idea or a draft | [Project discovery](project-discovery-prompt.md) |
| Turn an approved specification and design into step-by-step build prompts | [Implementation guide](implementation-guide-prompt.md) |
| Specify, then build, one feature in an existing codebase | [Feature spec](feature-spec-prompt.md), then [Feature implementation](feature-implementation-prompt.md) |
| Understand an unfamiliar codebase | [Codebase onboarding](codebase-onboarding-prompt.md) |
| A bug, a slow screen, a refactor, a security check, a code review, documentation | [Bug investigation](bug-investigation-prompt.md), [Performance audit](performance-audit-prompt.md), [Refactoring](refactoring-prompt.md), [Security audit](security-audit-prompt.md), [PR review](pr-review-prompt.md), [Documentation](documentation-prompt.md) |
| Plan a launch, the store listing, a waitlist, press outreach, launch day | [Launch kit](launch/00_INDEX.md) |
| App Store screenshots | [App Store screenshots](appstore-screenshots-prompt.md); sizes are in [store screenshots](ui-visual-craft/references/store-screenshots.md) |
| Brand feel and the wider design chain (emotional spec, asset strategy and production) | [v2 design chain](v2/README.md) |
| Take a new project from a draft to a working app (discovery, design prototype, implementation prompts, build), or redesign, extend or change an existing one, and not sure what comes next | [Project workflow](project-workflow/SKILL.md) |
| Make or revise a reusable prompt | [Master prompt builder](master-prompt-builder.md) |
| Decide what to research and what to record | [Research](../skills/research/SKILL.md) |
| Investigate the items in an approved outline | [Research deep](../skills/research-deep/SKILL.md) |
| Use a research or development method on a real decision | [R&D](research-development/SKILL.md) |
| Design or review an interface | [UI/UX design workflow](../research/ai-design-workflow/SKILL.md) |
| Choose fonts and colors and write the token file | [Brand tokens](brand-tokens/SKILL.md) |
| Build or review a screen against current platform rules | [UI visual craft](ui-visual-craft/SKILL.md) |
| Plan onboarding, a paywall or web checkout | [Onboarding and paywalls](onboarding-paywalls/SKILL.md) |
| Build, review or translate motion and haptics | [Interaction and motion](interaction-motion/SKILL.md) |
| Make a logo mark and the app icon files | [Logo and icon](logo-and-icon/SKILL.md) |
| Cancel flows, failed payments, win-back, notifications, streaks | [User retention](user-retention/SKILL.md) |
| Check that a working app is finished: screen states, response times, a one-hour break-it test | [App quality pass](app-quality-pass/SKILL.md) |
| Build with a coding agent step by step: instruction file, restore points, review and test gates | [AI coding workflow](ai-coding-workflow/SKILL.md) |
| Take one live app apart and learn from it | The app teardown part of [feature and market analysis (draft)](research-development/03_feature_and_market_analysis.draft.md) |
| Choose how to get users: channels, ads, creators, measuring | [Growth and marketing](growth-and-marketing/SKILL.md) |
| Write the script for an app marketing video | [App story scripts](app-story-scripts/SKILL.md) |
| Turn a script into a finished video for a store page, a launch, a post or a paid ad | [Marketing video](marketing-video/SKILL.md) |


## When two files seem to fit

| The request is about | Use | Not |
|---|---|---|
| Choosing fonts or colors | brand-tokens | ui-visual-craft (it uses the tokens, it does not choose them) |
| Reviewing a screen that exists ("it looks off") | ui-visual-craft | the UI/UX design workflow (that is for a new screen, a new flow or a new direction) |
| Choosing a visual direction or a mood | the UI/UX design workflow | ui-visual-craft (it checks a screen against platform rules) |
| How something moves or feels to touch | interaction-motion | ui-visual-craft |
| A screen that is missing its empty, error or offline state | app-quality-pass | ui-visual-craft |
| The app shows a blank screen or freezes when something fails | app-quality-pass, then the skill that owns the message (user-retention for payments) | — |
| A button or control that does nothing at all | [Bug investigation](bug-investigation-prompt.md) | interaction-motion (that is for a control that works but feels wrong) |
| A failed payment or a cancel flow: what to say and offer | user-retention | app-quality-pass (it only tests that the failure is handled) |
| The first-run journey, a paywall, prices, store and law rules | onboarding-paywalls | user-retention (that starts after the user has subscribed) |
| What a video says | app-story-scripts | marketing-video |
| Sizes, recording, export, music for a video | marketing-video | app-story-scripts |
| Which channel to use, ads, creators | growth-and-marketing | the launch kit (that is for the release itself) |
| Writing the build steps | the implementation guide | ai-coding-workflow (that runs the steps) |
| A brand-board image | the `brandkit` skill, when the session has it | brand-tokens |

## Files the skills pass to each other

A skill that needs one of these files checks for it first. If it is missing, say so and offer to run the skill that writes it.

| File in the owner's project | Written by | Read by |
|---|---|---|
| `docs/project-plan.md` | project-workflow | project-workflow, to resume |
| `project_specification.md` | project discovery | the design skills, the implementation guide |
| `docs/design/brand-tokens.json` | brand-tokens | logo-and-icon, ui-visual-craft, onboarding-paywalls, the prototype, the v2 emotional spec (draft) |
| `docs/design/prototype/` | the UI/UX design workflow | the implementation guide |
| `prompts/` | the implementation guide | ai-coding-workflow |
| `docs/marketing/scripts/<app>-<format>-<platform>-v<N>.md` | app-story-scripts | marketing-video |

## Rules every skill here follows

- **Look at real examples first.** Any skill with a visual or marketing step searches for real references (Dribbble, Mobbin, live store pages, real videos), in a browser when the session has one, and says plainly when it could not look.
- **Facts carry a source and a date.** A platform, legal or price fact older than about six months is checked again before it is relied on. A claim marked "not confirmed" is never stated as a rule.
- **Published numbers are not targets.** Benchmarks and success stories are context only.
- **Say what was not tested.** A check that was not run cannot pass.
- **One question at a time,** in plain words, with a recommended answer. Ask only what the files do not already answer.
- **Stop between stages** and show the owner the result before the next one.

## Files ending in `.draft.md`

A file named `<name>.draft.md` is a proposed change waiting for the owner. The file without `.draft` is the one in use. A draft sits in the same folder as its original. Open the draft only when the owner asks for it, or when a row in this map names it. One row does: the app teardown method exists only in a draft. If the owner asks whether to use a draft, open it and its original, read the note at the top of the draft that lists what changed, and tell them the difference. Adopting it is the owner's choice.

## Optional outside skills

Everything from here down is for choosing optional skills from outside this library. Finding a file in this library needs only the sections above.

When you choose a skill, first say which part of the task it will help with. In the project, open candidate files under `.agents/skills/`, `.claude/skills/`, or a location the current session explicitly exposes. Follow the relative paths in the file and check its prerequisites. A catalog entry is a lead. Mark a skill available only after reading its local file. Keep using the local prompt if no optional skill fits.


## Research areas and outside skills

The middle columns point to material included in this library. The last column links to external candidates checked against the 3,288-entry index on December 6, 2026. The linked skills are optional. [Pinned upstream catalog](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills_index.json)

| Area | Start in this library | How to choose | Upstream candidates |
|---|---|---|---|
| UI/Visual Craft | [UI visual craft skill](ui-visual-craft/SKILL.md) for platform rules and per-screen checks, with the [UI/UX design workflow](../research/ai-design-workflow/SKILL.md) for the process | Use actual screens or real content to judge hierarchy and legibility. | [better-typography](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/better-typography/SKILL.md), [design-system](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/design-system/SKILL.md) |
| UX Psychology & Retention | [User retention skill](user-retention/SKILL.md), with [R&D data analysis](research-development/06_data_analysis.md) when real numbers exist | Use psychology to form a hypothesis. Ask for cohort or cancellation evidence before claiming an effect on retention. | [marketing-psychology](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/marketing-psychology/SKILL.md), [churn-prevention](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/churn-prevention/SKILL.md) |
| Onboarding & Paywalls | [Onboarding and paywalls skill](onboarding-paywalls/SKILL.md), which routes into [Onboarding v2](onboarding-v2/00_INDEX.md), the [v1 migration notes](onboarding-v2/MIGRATION_v1_to_v2.md) and [R&D pricing](research-development/05_paywall_and_pricing.md) | Use the onboarding chain for a first-run journey. Choose R&D pricing for an offer or pricing decision. | [onboarding-cro](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/onboarding-cro/SKILL.md), [paywall-upgrade-cro](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/paywall-upgrade-cro/SKILL.md) |
| Interaction & Motion | [Interaction and motion skill](interaction-motion/SKILL.md); brand motion feel stays in [v2 motion tokens](v2/02_emotional_spec.md) | Review a real interaction for feedback and reduced motion. Profile when the issue is dropped frames. | [review-animations](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/review-animations/SKILL.md), [animation-performance](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/animation-performance/SKILL.md) |
| Brand Kit (fonts, colors, tokens) | [Brand tokens skill](brand-tokens/SKILL.md) | Use it to choose fonts and colors and write `brand-tokens.json`. Check each font's licence for the app, the website and a logo before using it. | None checked |
| Logo & App Icon | [Logo and icon skill](logo-and-icon/SKILL.md) | Run brand tokens first. Check the image tool's terms before generating. A look-alike search is a first screen, not clearance. | None checked |
| AI/Vibe Coding & Agents | [AI coding workflow skill](ai-coding-workflow/SKILL.md) for running each step with a coding agent, the [Implementation guide](implementation-guide-prompt.md) for writing the steps, and the [master prompt builder](master-prompt-builder.md) | Use the implementation guide to plan coding steps and the coding workflow to run them. Use the builder to change the reusable instructions and compare behavior. | [agent-evaluation](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/agent-evaluation/SKILL.md), [skill-creator](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/skill-creator/SKILL.md) |
| Product Teardowns | The app teardown method in the [feature and market analysis draft](research-development/03_feature_and_market_analysis.draft.md); the [original](research-development/03_feature_and_market_analysis.md) for market questions; and [UI/UX task review](../research/ai-design-workflow/SKILL.md) | Use a walkthrough for observable screen behavior. Use competitor research for positioning or substitutes. Record which steps you could see. | [ux-audit](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/ux-audit/SKILL.md), [product-engineering-competitor-analysis](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/product-engineering-competitor-analysis/SKILL.md) |
| Growth & Distribution | [Growth and marketing skill](growth-and-marketing/SKILL.md) to pick a channel, then the [Launch kit](launch/00_INDEX.md) and [R&D experiment design](research-development/08_prototyping_and_experiments.md) | Start with the skill to choose a channel. Use launch for release activities. For ongoing acquisition, define a channel, baseline, experiment and decision rule. | [growth-loops](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/growth-loops/SKILL.md), [ab-test-setup](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/ab-test-setup/SKILL.md) |
| App Quality | [App quality pass skill](app-quality-pass/SKILL.md) | Use it on an app that already works on the normal path. It finds missing states and failures; it does not rebuild the app. | None checked |
| Marketing Story & Video | [App story scripts skill](app-story-scripts/SKILL.md) for the script, then the [Marketing video skill](marketing-video/SKILL.md) for the file | Write the script first. The video skill does not start without one. Only real app screens. | None checked |

The upstream `teardown` skill draws technical illustrations. For an app walkthrough, start with the Product Teardowns row. The upstream paywall skill puts its working instructions in a separate file. If selected for a project, bring its supporting folder too. [Teardown entry](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/teardown/SKILL.md) · [Paywall guide](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills/paywall-upgrade-cro/references/detailed-guide.md)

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
