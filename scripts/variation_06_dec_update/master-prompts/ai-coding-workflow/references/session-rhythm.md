# Session rhythm: one step, one fresh session, one restore point

This file says how to run the step files. The tool commands for starting a fresh session are in [the tool notes](tool-notes-2026-12.md).

## Before the first step

1. **Git.** The project must be under git, because the restore point is a git commit. If it is not, tell the owner and ask before setting it up.
2. **Uncommitted work.** If there are changes that are not saved in a commit, they are the owner's. Do not commit them, hide them or throw them away. Show the list and ask what to do.
3. **Working branch.** Create one working branch from the current state, for example `build`. All the agent's commits go there, for the whole build, unless the owner asks for a branch per phase. The main branch is not touched.
4. **Ignore file.** Check that the ignore file (`.gitignore`) leaves out environment files (`.env` and its variants), and that an example file with variable names only exists or is planned in a step. If one of the step files creates the ignore file, leave that work to the step, and check first that no environment file exists that a commit could pick up. If a real environment file is already tracked by git, stop and tell the owner: the key in it may need to be replaced, and that is their call.
5. **Variable names.** List the environment variables the build will need, by name only. The owner puts the values in the environment file themselves.
6. **Commit the setup.** The instruction file and the build log are new files. Commit them on the working branch as their own commit, before the first step. That commit is the first step's restore point.

## The loop for each step

1. **Fresh session.** Start a new session for the step. Setup and the first step may share one. A fresh session matters for two reasons the vendor gives: it costs less, and the agent stays on the task (see the tool notes for the source). It is not about a size limit.
2. **Restore point.** Check that everything is committed on the working branch. The last commit is the restore point. Write its short id in the step report. If the last step left changes that were never accepted, do not build on top of them: ask the owner.
3. **Read the step file, and only that one.** Plus the instruction file and whatever the step file itself names.
4. **Settle what is open before editing.** If the step file does not settle something that changes what gets built, ask. Write the answer in the build log. Then edit. Do not guess and build.
5. **Build only what the step names.** No tidy-ups, no extra files, no "while I am here".
6. **Run the gate.** Follow [review and test gates](review-and-test-gates.md).
7. **Commit on the working branch**, once the checks have passed and before the owner's review, so the step's work is one clean commit the owner can read or undo. The message says what the step did, in plain words. No co-author line, no "generated with" line. Read the message back before saving it, because a tool may add such a line by itself (see the tool notes).
8. **Report and stop.** The step is "done" only after the owner has read the report and accepted it. Until then it is "waiting for the owner".

If the checks fail, do not commit. Follow [when the agent goes wrong](when-the-agent-goes-wrong.md).

## Phases

The step files are grouped in phases, each ending in a `99_PHASE_CHECKLIST.md`. Run that checklist in its own session when the phase's last step is accepted. Do not start the next phase until it has passed or the owner has accepted the gap. That rule belongs to [project-workflow](../../project-workflow/SKILL.md), stage 5. This skill only runs it.

## The build log

Keep `docs/build-log.md` in the project. One short entry per step:

```markdown
## Step 1.2: database schema (2026-12-11)
- Restore point: a1b2c3d on build
- Result: done / waiting for the owner / went back to the restore point
- Checks: tests passed, type check passed, secret scan not run (no scanner installed)
- Files changed: 4, all named in the step
- Decided on the way: [question and answer]
- Not checked: [list]
```

If the project has a `docs/project-plan.md` (from project-workflow), add one line of progress there as well.

## Long sessions

Do not plan around how big a session can get. The tool vendors handle long sessions themselves (see the tool notes), and no source gives a size at which a session must be ended. Plan around the step: when the step is done, the session ends.

When a session has run long anyway, or the agent has started to forget what was agreed:

1. Ask the agent for a short written status: what is done, what is broken, what is next, what was decided.
2. Save it as a file, for example `docs/status-step-1.2.md`.
3. Start a fresh session. Give it the step file and the status file.

Do not give a number of messages or tokens as the moment to do this. The signs are plain: the agent repeats a mistake it was corrected on, forgets a decision, or edits files the step does not name.

## Helpers (several agents at once)

A helper is a second agent the main agent starts, with its own fresh memory. The default is **no helpers**.

- Never run two builders on the same files at once.
- A helper costs extra. It does not make the answer better by itself (see the tool notes for the vendor's wording).
- A helper is worth it in two cases: a **fresh review** of finished work, because the reviewer has not seen the builder's reasoning; and a **noisy search** whose long output you want kept out of the main session.
- If the owner asks for helpers in parallel to go faster, say what it costs and that the steps are written to run in order. Offer the review helper for risky steps.
