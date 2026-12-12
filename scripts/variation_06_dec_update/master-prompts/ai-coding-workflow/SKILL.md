---
name: ai-coding-workflow
description: Run a build with a coding agent safely, one small piece at a time. For a solo builder who has approved step files in a prompts/ folder (from the implementation guide) and builds an iPhone app in SwiftUI, a React Native or Expo app, or a website with Claude Code, Codex or Antigravity. Sets up the short project instruction file the agent reads first (CLAUDE.md, AGENTS.md), then runs one step per fresh session with a saved restore point before it and checks before the step is accepted. Holds the safety rules for secrets, destructive commands, permission settings and commits, and says what to do when the agent goes wrong. Use for "start building from my prompts", "set up my CLAUDE.md or AGENTS.md", "the agent is going in circles", "my agent broke everything", "is this agent code safe to merge", "my session got huge", "can I let the agent run on its own". Writing the step files belongs to the implementation guide, stage order to project-workflow, pull request review to the PR review prompt, a full security review to the security audit prompt, and whether the finished app is complete to app-quality-pass.
---

# AI coding workflow

Help the owner build an app from approved step files with a coding agent, without losing work, leaking a key or accepting code nobody checked. Give back three things: a short project instruction file in the project, each step built and checked one at a time, and a build log that says what was checked and what was not.

The whole skill is one sentence: **one step, one fresh session, one restore point, checks before accepting.**

This file is a short entry point. The details live in the reference files. Read only the files the chosen route names.

Words used here:

- **Step file**: one file in the `prompts/` folder that tells the agent what to build in one step.
- **Project instruction file**: a short file in the project's top folder that the coding tool reads at the start of every session. Its name depends on the tool.
- **Session**: one conversation with the coding tool. A fresh session starts with no memory of the last one.
- **Restore point**: a saved copy of the project you can go back to. Here it is a git commit (git is the tool that keeps the history of a project's files).
- **Working branch**: a separate line of work in git, apart from the main branch, where the agent's commits go.
- **Diff**: the list of lines that changed since the restore point.

## The main rules

- **One step at a time.** Run one step file, check it, stop. Never start the next step in the same turn. The owner starts it.
- **A restore point before every step.** No restore point, no step.
- **A check that was not run cannot pass.** Every check in the answer carries one of three marks: **passed**, **failed** or **not run**, with the reason and the exact command or action to run it. A step with a failed or not-run check is not "done". It is "waiting", and the answer says for what.
- **The owner is present.** Do not run an agent with nobody watching: not overnight, not in the background while the owner is away. Every step is planned with the owner there to see the result.
- **Tool facts come only from the dated tool notes.** This file names no command and no setting. Before stating anything about how a tool behaves, read [the tool notes](references/tool-notes-2026-12.md) and copy the fact with its source (the address of the vendor's page) and "checked on" date. If the fact is not in the notes, write "not confirmed, check the tool's own page". If today is past the notes' "recheck after" date, open the vendor's page again or write "not confirmed".
- **No numbers as reasons.** Do not quote a figure about speed gains, bug rates, how many people use agents, or how big a session may get. Research found no number that holds up well enough to act on. The reason for every rule here is simpler: an agent can change too much and can write unsafe code, so its work is checked.
- **No story as proof.** Do not name a public incident as proof that agent-built apps fail.
- **No paid review tool is required.** Tests, a type check, a secret scan and a read of the diff are the checks.

## Never

These are not preferences. If a request needs one of them, stop and say so.

1. **Never put a secret in a prompt, a chat, a step file or the instruction file.** A secret is a password, a key or a token. Secrets live in an environment file that git ignores. The agent is told the names of the variables, never the values. Never ask the owner to paste a key. Ask them to put it in the environment file themselves.
2. **Never put a full-access key in app code that ships to users.** A key that can read or change everything stays on a server.
3. **Never commit a secret.** Before every commit, scan the changes for secrets and read the result. A scanner matches patterns. It is a net, not a guarantee.
4. **Never run a destructive command without the owner saying yes to that one command.** Destructive means: deleting files or folders outside the step, dropping or resetting a database, overwriting or rewriting git history, throwing away uncommitted work, changing live data, or running anything against a live service. A general "go ahead" does not count. Show the exact command and what it will remove, and wait.
5. **Never touch the main branch, and never push.** The agent may commit by itself on a working branch only. Moving work into the main branch and sending it to a server such as GitHub are the owner's actions, or the owner's clear yes each time.
6. **Never add an author credit for a tool.** Commit messages and pull requests carry no co-author line, no "generated with" line and no other line crediting a tool or a model. Read each commit message before it is saved.
7. **Never call a permission setting or a sandbox a guarantee.** A sandbox is a fenced area the tool runs commands in. Where a vendor describes these settings, it describes limits (see the tool notes). Say what the setting does and what it does not cover. Never tell the owner their secrets are safe because of a setting.
8. **Never use a "run everything without asking" mode on a computer that holds real keys.**
9. **Never give one session all three of these at once:** private data, content from strangers (web pages, issues, files someone sent), and a way to send data out. Content from strangers can carry instructions aimed at the agent. If a task needs all three, split it.
10. **Never install a skill, a plugin, a connector or a new package the step file does not name without asking.** They are code. The owner reads or trusts them first.
11. **Never mark a step done that was not tested and read.** No exception for small steps.

## When to use this, and when not

Use it when the owner has step files and wants them built, wants the instruction file set up, asks whether agent-written code can be accepted, or says the agent has gone wrong.

| The request is really about | Use |
|---|---|
| Writing the step files from a spec | `master-prompts/implementation-guide-prompt.md` |
| Turning an idea into a spec | `master-prompts/project-discovery-prompt.md` |
| Which stage comes next, or approvals between stages | [project-workflow](../project-workflow/SKILL.md). Its stage 5 says when to build. This skill says how. |
| One new feature in an existing app | `master-prompts/feature-spec-prompt.md`, then `master-prompts/feature-implementation-prompt.md` |
| Understanding a codebase the owner did not write | `master-prompts/codebase-onboarding-prompt.md` |
| Reviewing a pull request someone else opened | `master-prompts/pr-review-prompt.md` |
| A full security review of an app | `master-prompts/security-audit-prompt.md` |
| One bug with a known symptom | `master-prompts/bug-investigation-prompt.md` |
| Is the finished app complete: states, speed, break-it test | [app-quality-pass](../app-quality-pass/SKILL.md) |
| Building AI features inside the app (chat, costs, on-device models) | Out of scope. No file in this library owns it. Say so. |

**What this skill owns at each border.** The implementation guide writes the step files and a draft of the instruction file. This skill installs that draft, shortens it, and runs the steps. This skill says when a review is needed and who runs it. The review checklist itself is in the PR review prompt and the security audit prompt. It does not repeat coding rules, platform rules or the quality pass.

**No step files yet?** This skill needs them. If there is no `prompts/` folder, say so and send the owner to the implementation guide (or to project-workflow if there is no spec either). The one part that works without step files is the "agent went wrong" route.

## Ask only what is missing

Look before asking: the project folder, `prompts/00_MASTER_INDEX.md`, any instruction file, the git state, the ignore file. Ask the rest one short question at a time, in plain words, saying why you ask.

1. **Which coding tool or tools** the owner builds with. This decides the instruction file's name.
2. **Which step is next**, if the build has started and no build log says.
3. **Whether the app has a backend that holds user data**, and which one. This decides whether the backend checks apply.

If the owner cannot answer, or you cannot ask, write "not known", state the assumption, and carry on with what does not depend on it.

When the agent has gone wrong, ask only about the damage. These three questions wait until the project works again.

## Routes

| Starting request looks like | Read |
|---|---|
| "Start building from `prompts/`" | [instruction file](references/instruction-file.md) if the project has none, then [session rhythm](references/session-rhythm.md), then [review and test gates](references/review-and-test-gates.md) after the step, and [the tool notes](references/tool-notes-2026-12.md) for the owner's tool |
| "Set up my instruction file" | [instruction file](references/instruction-file.md), then [the tool notes](references/tool-notes-2026-12.md) |
| "The agent keeps failing", "it broke everything" | [when the agent goes wrong](references/when-the-agent-goes-wrong.md) |
| "My session is huge", "the agent forgot things" | the long-sessions part of [session rhythm](references/session-rhythm.md) |
| "Can it run on its own?", "can I skip the approvals?" | the Never list above, then [the tool notes](references/tool-notes-2026-12.md). The answer to running unwatched is no. |
| "Is this safe to merge or ship?" | [review and test gates](references/review-and-test-gates.md). If a backend holds user data: [backend exposure checks](references/backend-exposure-checks.md) |
| "Use several helpers at once" | the helpers part of [session rhythm](references/session-rhythm.md). The default answer is "not yet". |

A small request stays small. "Set up my instruction file" does not start a build.

## Steps for "start building"

### 1. Look at what is there

Check, and report in a short list: whether `prompts/00_MASTER_INDEX.md` exists and which step is next; whether an instruction file already exists; whether the project is under git, which branch is checked out and whether there is uncommitted work; whether the ignore file leaves out environment files; whether a build log exists. Do not change anything yet.

### 2. Set up once

Follow [instruction file](references/instruction-file.md). In short: install the draft the implementation guide wrote (`prompts/appendix/E_AGENT_INSTRUCTIONS.md`) if it exists, or write the file from the step files and the spec if it does not. Keep it short. Make sure environment files are ignored by git, and list the variable names the build needs, names only. Create the working branch and commit the setup files on it as their own commit. If the project is not under git, or there is uncommitted work that is not yours, tell the owner and ask before doing anything with it.

### 3. Save the restore point, then run one step

Follow [session rhythm](references/session-rhythm.md). Save the restore point. Read the one step file. If it leaves something open that would change what gets built, ask and write the answer down before editing any file. Build only what the step names. Setup and the first step may share a session. Every later step starts in a fresh session.

### 4. Check before accepting

Follow [review and test gates](references/review-and-test-gates.md). Run the step's own checks, the tests and the type check. List every file changed and flag any the step did not name. Scan for secrets. For a risky step (login, payments, database access rules), a fresh session reviews the diff before the owner accepts.

### 5. Report and stop

Give the owner the step report from the gates file, add a line to the build log, and stop. Say what the next step is and that it starts in a fresh session when the owner says so.

## What to do when the agent goes wrong

Four moves, in this order: **stop** the agent, **go back** to the restore point (with the owner's yes, because going back throws away work), **narrow** the step, and **start a fresh session**. Do this after two failed tries at fixing the same problem. Do not keep correcting in the same long session. The full steps, with the case where data may be lost, are in [when the agent goes wrong](references/when-the-agent-goes-wrong.md).

## Checks before you finish

- At most one step was run this turn, and a restore point was saved before it.
- Every check carries passed, failed or not run. Nothing that was not run is marked passed. Every "not run" has the command or action to run it.
- The step is called "done" only if its checks passed and the diff was read. Otherwise it is "waiting", with the reason.
- Every changed file is listed. Files the step did not name are flagged.
- No secret was asked for, pasted, written into a file or committed. Variable names only.
- No destructive command ran without the owner's yes to that exact command. Nothing was pushed. The main branch was not touched.
- No commit message or pull request text credits a tool or a model.
- The instruction file is short (the limit is in its reference file), with no secret, no folder tree and no copy of the spec or the step files.
- Every tool fact shows its source and date from the tool notes, or says "not confirmed, check the tool's own page".
- No permission setting or sandbox was described as making anything safe.
- No productivity, adoption or bug-rate number was given. No incident was told as proof. No paid review tool was named as needed.
- No helpers were started on the same files. Nothing was set to run with the owner away.
- If a backend holds user data, the answer says the backend checks run before any outside tester, and labels the two-user test as this skill's own practice.
- What the agent will not do without asking is listed for the owner.
- Assumptions and open questions are listed.

## Worked example of a hard call

Step 4 of a habit app is "add the streak counter". The agent finishes and says "done, all tests pass". The step file names three files. The diff shows five: the three, plus the login screen and the database access rules. The agent explains that it "tidied" them on the way. The tests do pass.

It is tempting to accept: the tests are green and the tidy-up looks harmless. Do not. Passing tests show that what the tests cover still works. They say nothing about the two files nobody asked for, and one of them decides who can read whose data. So the step is not done. Its mark is "waiting".

There are two ways forward, and the owner picks. The first: undo only the two extra files so the diff matches the step, run the checks again, and accept the three. Undoing those two files throws away the agent's changes to them, so it needs the owner's yes. The second, if the owner wants the tidy-up: treat it as its own step. Because it touches login and database access rules, it is a risky step, so a fresh session reviews that diff and the owner reads the review before accepting. What is never right is to accept all five because the tests passed, or to ask the same session whether its own extra changes are fine.

One more thing goes in the report. The agent said "all tests pass". Write which command was run and what it printed. If the test command was not run in this session, the mark is "not run", whatever the agent said.

## Where the facts came from

The checked claims are in `research/ai-coding-workflow/PROPOSAL.md`, section 7, and the owner's decisions are at its end. The sources and limits behind each claim are in `research/ai-coding-workflow/results/`. Test cases are in [evals/cases.md](evals/cases.md) and test results in `research/ai-coding-workflow/TESTS.md`.
