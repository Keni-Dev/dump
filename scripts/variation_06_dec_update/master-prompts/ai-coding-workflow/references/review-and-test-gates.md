# Review and test gates

A gate is a set of checks that must pass before the work moves on. There are two: one after every step, one before real users.

Why a gate at all: an agent can change more than it was asked to, and can write code that is not safe. That is all the reason needed. Do not quote a percentage for either.

## Marks

Every check gets one mark.

- **passed**: it was run in this session and the result was seen. Write the command and the result in one line.
- **failed**: it was run and did not pass. Write what failed.
- **not run**: it could not be run here, or was skipped. Write why, and the exact command or action to run it.

What the agent says about its own work is not a mark. "All tests pass" from the agent is "not run" until the command was run and its output seen.

## Gate 1: after every step

1. **The step's own checks.** Each line in the step file's Verification section, one mark each.
2. **Tests.** Run the project's test command from the instruction file. If the project has no tests yet, write "not run: no tests exist yet" and say which step adds them. If the step added behavior and no test, say so.
3. **Type check and lint**, where the stack has them.
4. **The file list.** Ask git for every file changed since the restore point. Compare it with the files the step names. Flag each file the step did not name, with one line on why it changed. An unexplained extra file is undone (with the owner's yes) or becomes its own step.
5. **Secret scan.** Run a secret scanner on the changes and read the output (a scanner and its limits are in [the tool notes](tool-notes-2026-12.md)). If none is installed, write "not run: no scanner installed", look through the diff by hand for anything that looks like a key, and ask the owner whether to install one. Do not install it unasked.
6. **Read the diff.** The owner reads the diff, or a plain-words summary of it that names every file and what changed in it. The owner always sees the summary.
7. **Risky steps get a second look.** If the step touches **login, payments or database access rules**, start a fresh session that has not seen the build, give it the diff and the step file, and have it review with `master-prompts/pr-review-prompt.md`. The owner reads that review before accepting. For other steps this is not needed: the tests and the owner's read are the gate. If unsure whether a step is risky, ask: could a mistake here let one user see or change another user's data, or take money wrongly? If yes, it is risky.

The step is **done** when checks 1 to 5 have passed or the owner has accepted a named gap, and the owner has read the diff or its summary. Otherwise it is **waiting**.

## The step report

Give this to the owner after each step. Keep it short.

```markdown
## Step [N.M]: [title]
Result: waiting for your review / done / failed, went back to the restore point
Restore point: [short commit id] on [working branch]

| Check | Mark | Detail |
|---|---|---|
| Step check: [text] | passed / failed / not run | [command and result, or reason] |
| Tests | | |
| Type check | | |
| Lint | | |
| Secret scan | | |

Files changed ([count]):
- [path]: named in the step
- [path]: NOT named in the step. Why: [reason]

What changed, in plain words: [3 to 6 lines]
Risky step (login, payments, database access rules): yes / no. Second review: [done, by a fresh session / not needed]
Decided on the way: [question and answer, or none]
Not checked: [list]
Next: step [N.M+1], in a fresh session, when you say so.
```

## Gate 2: before real users

Before the first build goes to outside testers or the public:

- Every step of the phases built so far is done, and each phase checklist has passed or the owner accepted the gap.
- If a backend holds user data: [backend exposure checks](backend-exposure-checks.md), every row marked.
- A secret scan over the whole project history, not only the last diff.
- The completeness check: [app-quality-pass](../../app-quality-pass/SKILL.md).
- For a full security review, the owner can run `master-prompts/security-audit-prompt.md`. This skill does not repeat its checklist.

Moving work into the main branch and pushing it are the owner's actions. Say what is ready and stop.

## If the owner opens the repository to other people

Only for a public repository with outside contributors: an automatic review that runs an agent on a stranger's pull request can be steered by text in that pull request. Require the owner's approval before any automatic run on an outside contribution. The source for this is in the tool notes. A private solo project can skip this.

## Things this gate does not do

- It does not name a paid review tool. None is needed for these checks.
- It does not promise the code is free of bugs or safe. It says what was checked and what was not.
- It does not replace the PR review prompt, the security audit prompt or the quality pass. It says when each one is due.
