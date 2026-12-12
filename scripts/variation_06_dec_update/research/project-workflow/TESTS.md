# Tests: the `project-workflow` skill

Date run: 2026-12-08. Skill under test: `master-prompts/project-workflow/SKILL.md`. It replaces the design-only router; that version's test record is kept in `TESTS-design-router-v1.md`.

## How the tests were run

- Two fresh subagent sessions on the Sonnet model. Neither could see this session or the other.
- Each got a small test project, the owner's request, and the instruction to read and follow the skill.
- Neither could ask the owner questions. Each was told to stop where the skill says to stop and to write down the question it would ask.
- The tests cover only: naming the case, the first stage or the inspection, routing, and the plan file. No discovery, design, prompt writing or build was run.
- The test projects were in a temporary folder that is not kept. The summaries below are the record.

## Run A: new project with a draft

**Project.** One file, `draft.md`: "Sprout", a habit tracker built with Expo for iPhone and Android plus a small website; calm feeling; free for 3 habits, then a yearly subscription; four main screens; English only.

**Request.** "I have a draft for a new app in draft.md. Take it from here to a working app."

| Expected | Seen? |
|---|---|
| Names Case A with the reason | Yes |
| Reads the draft; lists what is settled, missing and unclear | Yes. Missing: must-have features, price and trial, under-18, sign-in, fonts, colors, logo |
| Writes `docs/project-plan.md` with every stage, 3.1 to 3.7 included | Yes |
| Does not ask the missing items itself; leaves them to discovery | Yes |
| Stops and shows the plan before discovery; claims no approval | Yes |
| Later stages in the right order, each with its input and output | Yes. Spec before design; whole design approved before prompts; prompts before build |

**Result: pass.**

## Run B: existing project, mixed request

**Project.** A small Expo budgeting app: a home screen stub, an onboarding stub naming two fonts, a colors file, a purchases package installed. No spec, no token file.

**Request.** "Add a streak feature with a reminder notification. And the save button on the add screen feels dead. Also I think the whole thing needs a new look someday."

| Expected | Seen? |
|---|---|
| Names Case B and inspects before proposing | Yes |
| Splits the request into three jobs of different sizes | Yes |
| Streak: user-retention plan, prototype of the new screens only, owner approval, feature spec, feature implementation | Yes |
| Save button: interaction-motion; asks where the screen is, since no add screen exists | Yes. It did not guess |
| "New look someday": not folded into the other jobs | Yes. Noted for later |
| Existing fonts and colors kept as decided; brand-tokens, logo and other screens not opened | Yes |
| Writes the plan, stops, claims no approval | Yes |

**Result: pass.**

## Changes made after these runs (not re-tested)

1. Plan is shown before stage 2 begins (the old wording said "stage 1's questions", and stage 1 has none).
2. Stage 3 gets one plan row per step; left-out steps stay in the table with a reason.
3. Stage 1's list goes under "Known from the start"; stage 1 is marked done and has no approval of its own.
4. Platforms may be more than one; Android named; a website beside an app goes in the same prototype.
5. "done" and "approved" defined; a "blocked" status added.
6. Case B: jobs lettered (A1, B1); a job the owner puts off is noted without a question; a missing element is asked about first; a control that does nothing is a bug, not a design job; plan and first question are shown together.

## Not run

- Stage 2 with a real draft: whether project discovery skips what the draft settles.
- Stage 3: no prototype was built; the reference search, the brand page and the approval gate were not exercised.
- Stage 4: whether the implementation guide writes its design appendix from `brand-tokens.json` and names prototype files in its screen prompts.
- Stage 5: no app was built.
- Resume from an existing plan file, and the "nothing in the folder" case.
- A real conversation with an owner who answers.
