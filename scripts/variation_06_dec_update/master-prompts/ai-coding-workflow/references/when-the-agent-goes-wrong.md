# When the agent goes wrong

Four moves, in this order: **stop, go back, narrow, start fresh.**

Use this when the agent fails the same step twice, edits files it was not asked to, goes in circles, or the owner says "it broke everything".

## First: is data at risk?

Ask this before anything else. "Data" means things that are not in git: a database, uploaded files, a live service, the owner's own uncommitted work.

If data may have been deleted or changed:

1. **Stop all other work.** Run nothing that writes, resets or cleans.
2. Tell the owner what to check, in this order: whether the database provider keeps backups or has a restore tool (look in the provider's dashboard); whether the computer has its own backups; whether an export or copy exists anywhere.
3. Touch nothing until the owner has looked.
4. **Make no promise that data can be recovered.** Say what is known and what is not.

Git can bring back files it has saved. It cannot bring back a dropped database or a file that was never committed.

## 1. Stop

Tell the owner to stop the agent now, if it is still running. Do not let it "just finish". Do not ask it to fix its own mess in the same session.

## 2. Look, without changing anything

Only read. Do not reset, clean, delete or check out anything yet.

- What does "broken" look like: it does not build, it behaves wrongly, or something is gone?
- Is the project under git? Which branch is checked out?
- What are the last few commits, and which one is the last restore point? Check the build log (`docs/build-log.md`) if there is one.
- Which files changed since then, and which new files exist that git has never saved?

Read the diff before blaming anything. The cause may be the step file, a missing key, or a change the owner made.

What counts as looking:

- Reading files, the git status, the git history and the diff is looking.
- Running the project's own test or build command to see the failure is fine, if it only reads the project. Do not run anything that installs, migrates, resets or writes.
- Hiding the uncommitted changes away (a git "stash") is **not** looking. It changes the working files. It needs the owner's yes like any other way of going back.
- Do not open an environment file. It is enough to know that it exists and that git ignores it.
- If the earlier agent committed on the main branch, say so. Do not move or undo those commits yourself. The owner decides.

In this route, ask only about the damage. Which coding tool the owner uses, and the instruction file, can wait until the project works again.

**If you can ask the owner, ask one short question at a time.** Start with these two: "Is the agent still running? If yes, stop it first." Then: "What does broken look like: it will not build, it does the wrong thing, or something is missing?"

## 3. Go back to the restore point

Going back throws away everything since the restore point, so it is a destructive command. The owner picks.

- Show the owner the candidates: commit id, date, message, and what would be lost by going back to each.
- **Never guess which commit is good.** If the build log names a restore point for the failed step, say so. You may say which commit the evidence points to and why, clearly marked as a suggestion. The last commit is not "good" just because it is the last one. The owner still confirms.
- Before going back, offer to keep the broken state on a side branch, so nothing is lost and it can be looked at later. This is almost always worth doing.
- Then show the exact command and wait for a yes to that command.
- Do not overwrite history on a server, and do not push. Do not delete files "to clean up": files git never saved cannot be brought back.

If there is no git history at all: say so plainly. There is no restore point. Make a full copy of the project folder first, then work forward from the broken state, slowly, with the owner. Set up git before the next step.

## 4. Narrow the step

Work out why the step failed before trying again.

| What happened | Change |
|---|---|
| The step was too big | Split it. Run the first half only. |
| The step file left something open and the agent guessed | Ask the owner, write the answer into the prompt for the retry |
| The agent edited files outside the step | Say in the prompt which files it may touch, and that all others are off limits |
| A command or a tool was missing | Fix the setup first, as its own small piece of work |
| The same error twice | Give the agent the exact error text and ask it for the cause before any edit |

Do not edit the approved step file without the owner's yes. Write the narrowed prompt beside it or in the build log.

## 5. Start a fresh session

Run the narrowed step in a new session, from the restore point. Not in the session that failed: it carries the failed tries with it.

**The two-tries rule.** If you have corrected the agent twice on the same problem and it is still wrong, stop correcting. Go back to the restore point and write a better prompt. The vendor's own advice says the same (see [the tool notes](tool-notes-2026-12.md)).

## 6. Write it down

Add an entry to the build log: what went wrong, which restore point was used, what was thrown away or kept on a side branch, and how the step was narrowed.

## When to stop and ask for help

- The same step fails three times, even narrowed. The plan may be wrong. Go back to the spec or the step file with the owner.
- For one bug with a clear symptom, use `master-prompts/bug-investigation-prompt.md`.
- Data is gone and there is no backup. Say so plainly. Do not keep trying things.
