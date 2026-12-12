# Tests: the `design-router` skill

Date run: 2026-12-08. Skill under test: `master-prompts/design-router/SKILL.md`.

## How the tests were run

- Two fresh subagent runs on the Sonnet model, one per case. Neither could see the main session.
- Each was told to read and follow the skill, to do the case check and the planning only, and not to run or open any of the six skills.
- Neither could ask the owner questions. Each listed the questions it would ask.
- The projects were small made-up folders in a temporary directory, which is not kept. The summaries below are the record.
- There was no baseline run without the skill: with no router, there is no routing plan to compare.

## Run A: new project with a draft

**Input.** A folder holding only `draft.md`: a habit tracker called Sprout, built with Expo for iPhone and Android plus a marketing website, calm and encouraging, free for 3 habits then a yearly subscription, four main screens, English only. Request: "Here's my draft for a new app. Set up the design work."

**Output.** Named Case A, with the reason. Pulled product, audience, platforms, feeling, subscription, screens and language from the draft. Marked as missing: existing fonts, colors or logo, and whether users may be under 18. Marked as unclear: whether the website sells anything. Planned all six skills in the default order, none left out. Wrote the plan file.

**Result: pass.**

## Run B: existing project

**Input.** A small Expo app (a budgeting app) with a three-slide onboarding stub, a colors file, two fonts named in a comment, and a purchases package installed. No `brand-tokens.json`. Request: "Redo the onboarding in this app, it's just three boring slides. Also the save button on the home screen feels dead when you tap it."

**Output.** Named Case B, and split the request into two jobs: onboarding as an addition, the button as a small repair. Kept the existing fonts and colors, recorded "from the code". Planned two skills only: onboarding-paywalls, then interaction-motion. Did not add brand-tokens, and offered the owner that choice. Said it could not find the save button and would ask where it is. Under "Noticed, not done": no token file, a dark-mode color clash, and the onboarding file being a stub.

**Result: pass.** It did not widen the job.

## Changes made to the skill after these runs

Both runs listed unclear points. These edits were made afterwards and have **not** been re-tested:

1. Case A: the plan is written first with gaps marked, then only the question that blocks the first step is asked. Later gaps wait for their step.
2. Case A table: "never for a new project" read as a contradiction. It now says "do not leave it out of a new project".
3. A website beside an app is a platform, not a separate set of steps.
4. Case B: added the steps to ask only blocking questions, write the plan and show it before starting.
5. Case B: fonts and colors already in the code count as decided. brand-tokens is added first only when the project has none.
6. Case B: when the thing the owner named cannot be found, ask where it is.
7. Route table: "the button feels dead" is named as an interaction-motion request.
8. Plan template: a line for missing or unclear items, and a rule that an assumed item is confirmed before the skill that depends on it.

## Not run

- **Running the skills through the router.** Both tests stopped at the plan. Starting request: run A's request in a real project folder and let it continue.
- **Resume.** A folder with a `design-plan.md` that has steps left. Expected: it carries on from the first step not done.
- **Full redesign of an existing product.** Starting request: "Redesign this whole app, it looks dated."
- **Nothing in the folder.** Expected: it asks for a description or points to project discovery.
- **A real interview.** No run could ask questions and get answers.
- **Skill selection by description.** Each run was told which skill to use.
