# The project instruction file

The instruction file is a short file in the project's top folder. The coding tool reads it at the start of every session. It tells the agent what it cannot work out from the code.

Its name depends on the tool. The names, and what each tool reads, are in [the tool notes](tool-notes-2026-12.md). Read them before creating the file.

## Who writes it

- The implementation guide writes a draft with the step files: `prompts/appendix/E_AGENT_INSTRUCTIONS.md`. (This comes from the guide's draft version. Older `prompts/` folders will not have it.)
- This skill **installs** it: copy the draft into the project's top folder under the right name, then shorten it with the checks below.
- If there is no draft, write the file from the template below, using the step files, the spec (`project_specification.md`) and the platform prompt for the stack (`master-prompts/mobile-master-prompt.md` or `master-prompts/web-master-prompt.md`). Link to those, do not copy them.
- If an instruction file already exists, do not overwrite it. Show the owner what you would add or cut, and change it only with their yes.

## What goes in

Only what the agent cannot work out by reading the code:

1. **The exact commands**: build, run, test, type check, lint (a lint is a style check). One line each. If a command is not known yet because the project is empty, write "not set yet, added in step N".
2. **Folder rules**: where new screens, components, tests and server code go. One line per rule. No folder tree.
3. **A never-touch list**: files and folders the agent must not edit, such as environment files, generated files, the `prompts/` folder and signing files.
4. **Where things are**: the step files, the spec, the design files. Paths only.
5. **How work is saved**: commit on the working branch only, never push, never touch the main branch, no co-author or "generated with" lines.
6. **Ask-first actions**: the destructive commands from the skill's Never list.
7. **Secrets rule**: variable names live in the example environment file; values are never written anywhere the agent can commit.

## What stays out

- Secrets of any kind.
- A folder tree. The agent can list the folders itself.
- The spec, or any copy of a step file.
- Style rules a lint or type check already enforces.
- General advice ("write clean code").
- Facts about one computer, such as which tools are or are not installed on it. Those go in the build log.
- Two rules that disagree with each other.

## How long

**Under 200 lines.** Anthropic's documentation for Claude Code says to "target under 200 lines" per file, because longer files use more of the session and are followed less well (code.claude.com/docs/en/memory, checked 2026-12-11). This is the vendor's guidance, not a hard limit, and it is used here as the limit for every tool. The other tools publish size limits in bytes: see the tool notes. A file for a new app is usually far shorter. Thirty to sixty lines is normal.

## An instruction is a request, not a lock

A line in this file asks the agent to do something. It does not force it. A rule that must never break needs a check that fails when it is broken: a test, a type check, a protected branch, or one of the tool's own blocking features (see the tool notes for what each tool offers and its limits). When the owner says "it must never do X", write the line in the file **and** say which check enforces it. If nothing enforces it, say so.

## Template

Copy, fill in, and delete what does not apply.

```markdown
# [Project name]: instructions for the coding agent

## Commands
- Build: `[command]`
- Run: `[command]`
- Tests: `[command]`
- Type check: `[command]`
- Lint: `[command]`

## Where things go
- [One line per rule. Example: screens in `app/screens/`, one file per screen.]

## Never edit
- Environment files (`.env`, `.env.*`). Variable names are in `.env.example`.
- `prompts/` (the step files) and `project_specification.md`.
- [Generated files, signing files, lock files unless the step says so.]

## Where to look
- Step files: `prompts/00_MASTER_INDEX.md`
- Spec: `project_specification.md`
- Design: `[path]`

## How to work
- Build only what the current step file names. If the step leaves something open, ask before editing.
- List every file you changed at the end of the step.
- Run the tests and the type check before saying a step is finished. Say which you could not run.

## Saving work
- Commit on the working branch `[name]` only. Never push. Never change the main branch.
- No co-author line and no "generated with" line in any commit or pull request.

## Ask first, every time
- Deleting files or folders the step does not name.
- Dropping, resetting or migrating a database. Anything against a live service or live data.
- Rewriting git history or throwing away uncommitted work.
- Installing a package, plugin or skill the step does not name.

## Secrets
- Never write a key, password or token into any file that git tracks, or into a reply.
```

## Checks on the finished file

- Under 200 lines.
- No secret. No folder tree. No copy of the spec or a step file.
- Every command was run once and works, or is marked "not set yet".
- No two lines disagree.
- The file name matches what the owner's tools read, per the tool notes, with the note's date.
- If the owner uses more than one tool: one file holds the content and the others point to it, as the tool notes describe. The content is not kept in two places.
