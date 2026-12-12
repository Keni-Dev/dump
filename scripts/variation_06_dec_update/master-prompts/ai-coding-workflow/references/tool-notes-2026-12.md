# Tool notes: Claude Code, Codex, Antigravity

Checked on **2026-12-11**. Recheck after **2027-03-11**.

**These tools change fast.** If today is more than about three months after the "checked on" date, open the vendor's own page again before relying on any line here, or write "not confirmed, check the tool's own page". The same goes for anything not in this file: do not fill a gap from memory.

How to read this file:

- Every line comes from the vendor's own page, named beside it. Nothing here was tested by running the tool.
- The pages were read through a helper that fetches and sums up a page. Wording in quote marks is the vendor's. The rest is a summary.
- Version numbers and setting names are what the pages said on the date above.
- "Not confirmed" means no vendor page was opened for it. It does not mean the thing is false.
- Cursor is not covered. Its documentation could not be opened from its own site when this was checked.

## One instruction file for all three tools

| Tool | Reads `AGENTS.md` in the project's top folder | Reads `CLAUDE.md` |
|---|---|---|
| Claude Code | Only when there is no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` in the working folder or above it. If both kinds exist, only the CLAUDE files load, unless a setting is changed. | Yes |
| Codex | Yes | Not unless it is added as a fallback file name (this is the checker's reading of the fallback setting; the page does not mention `CLAUDE.md`) |
| Antigravity | Yes, and `GEMINI.md` | The rules page does not mention it |

So:

- **Claude Code only:** name the file `CLAUDE.md`.
- **Codex or Antigravity only:** name it `AGENTS.md`.
- **Claude Code together with either of the others:** put the content in `AGENTS.md`, and make `CLAUDE.md` a file with one line, `@AGENTS.md`, which pulls it in (Claude-only notes may follow under it). Do not keep the content in two files.

Never say "Claude Code reads AGENTS.md" without the condition in the table.

## Claude Code (the owner's main tool)

### Instruction file
Source: code.claude.com/docs/en/memory, checked 2026-12-11. The page shows no date; it mentions version 2.1.283.

- Length: "target under 200 lines" per `CLAUDE.md` file. Longer files use more of the session and are followed less well. Guidance, not a hard limit.
- `AGENTS.md`: read only under the condition in the table above. The setting that loads both is "Project instructions" set to `claude-md-and-agents-md`, and needs version 2.1.277 or later. Some older setups read `CLAUDE.md` only; the fix the page gives is the `@AGENTS.md` line inside `CLAUDE.md`. `AGENTS.local.md` and `AGENTS.override.md` are not read. Adding a `CLAUDE.local.md` to a project that has only `AGENTS.md` stops `AGENTS.md` from loading.
- `/init` reads the code and writes a starting `CLAUDE.md`. If one exists it suggests changes and does not overwrite.
- `CLAUDE.local.md` is for private notes. It loads beside `CLAUDE.md`. Add it to the ignore file.
- `/doctor prompt-audit` looks through instruction files, rules and skills for outdated or conflicting lines, and changes nothing until asked. Needs version 2.1.283 or later. Not run for this note.

### Sessions
Sources: code.claude.com/docs/en/best-practices and code.claude.com/docs/en/costs, checked 2026-12-11.

- `/clear` starts fresh. The vendor recommends it between unrelated tasks, and after two failed corrections ("run /clear and write a better prompt" is the sense of it). The reason given is cost and focus.
- The same page lists "manage context window aggressively" as old advice you can stop following. So a fresh session per step is a habit for focus, not an emergency measure.
- `/compact` shortens a long session and accepts a line saying what to keep. On a long session it is itself a large request.
- `/context` shows what is using space in the session.
- The tool shortens long sessions by itself ("auto-compaction"). The point where it does so depends on the model and can be changed by the user (code.claude.com/docs/en/model-config, checked 2026-12-11). Do not quote a size from memory, and do not plan the build around it.
- The best-practices page suggests asking the agent to interview you and write a spec file, then building from it in a fresh session. A second session is also suggested as an independent reviewer.

### Helpers (subagents)
Sources: code.claude.com/docs/en/sub-agents and code.claude.com/docs/en/best-practices, checked 2026-12-11.

- A helper has its own memory and does not see the main conversation. Only its final summary comes back.
- Each helper makes its own requests, counted against the same usage limits.
- The vendor says handing the same task to a helper does not improve the answer. A fresh reviewer helps because it has not seen your reasoning. "Use subagents to protect your context window" is listed as old advice.

### Plan mode
Source: code.claude.com/docs/en/permission-modes, checked 2026-12-11.

- In plan mode the agent reads and proposes before editing, and file edits are usually blocked until you approve. Shell commands can still change files, depending on setup. It is not a read-only guarantee.

### Permissions: what they do and do not cover
Source: code.claude.com/docs/en/permissions, checked 2026-12-11.

- Rules come in three lists, checked in this order: deny, then ask, then allow.
- A deny rule for reading a file (for example an environment file) is applied to the built-in file tools on a **"best-effort"** basis.
- Deny rules for shell commands match the command's text and are **"not a security boundary"**. Another way of writing the same command can slip through.
- A script the agent runs can open files by itself. Permission rules do not cover that.
- Modes named on the page include `acceptEdits` (file edits accepted without asking), `dontAsk` (anything that would ask is refused) and `bypassPermissions` (no prompts at all; the page says to use it only in isolated environments). **Do not use `bypassPermissions` on the owner's computer.**

So: a deny rule on the environment file is worth having, and it is one layer. It does not make the file safe. Keep secrets out of the project folder where you can.

### Sandbox
Source: code.claude.com/docs/en/sandboxing, checked 2026-12-11. The last part of the page was not read.

- Available on macOS (Seatbelt) and on Linux and WSL2 (bubblewrap). Native Windows is not sandboxed.
- Commands may write to the working folder and temporary folders. Network goes through a list of allowed sites that starts empty.
- It is **not a hard wall by default**: when a command fails inside the sandbox, the agent can retry it outside. Setting `sandbox.allowUnsandboxedCommands` to false blocks that.
- The built-in file and web tools are not inside the sandbox. They follow the permission rules.
- In `bypassPermissions` mode, sites outside the allowed list are allowed without a prompt.

### Hooks (checks the tool runs for you)
Sources: code.claude.com/docs/en/hooks and code.claude.com/docs/en/permissions, checked 2026-12-11. Only the first third of the hooks page was read.

- A hook is a script the tool runs at a set moment, such as before a tool call or when the agent finishes. A hook that exits with code 2 blocks the action and sends its message back to the agent.
- A blocking hook before a tool call beats an allow rule. It cannot override a matching deny rule.
- This is how a rule that must not break is enforced, for example "the type check must pass before finishing". **Not confirmed:** how to stop such a hook from looping (the setting for it was not read). Check the hooks page before writing one.

### Commit credit lines
**Not confirmed, check the tool's own page.** Whether Claude Code adds a co-author or "generated with" line to commits and pull requests by default, and the setting that turns it off, were not checked. Until checked: say so in the instruction file, and read every commit message and pull request text before it is saved.

### Skills, plugins and connectors
Source: code.claude.com/docs/en/skills, checked 2026-12-11.

- Skills live in `~/.claude/skills/<name>/SKILL.md` (personal) and `.claude/skills/<name>/SKILL.md` (project).
- The vendor's safety advice is to use only skills you trust and to read all the files that come with them.
- **Not confirmed:** any way to lock a skill to a fingerprint or a fixed version. Not found on the vendor's pages.

## Codex

The Codex documentation now sits at `learn.chatgpt.com`. The older `developers.openai.com/codex/...` addresses redirect there.

### Instruction file
Source: learn.chatgpt.com/docs/agent-configuration/agents-md, checked 2026-12-11.

- Codex reads `AGENTS.override.md` if present, otherwise `AGENTS.md`, first from its home folder (`~/.codex`), then from the project's top folder down to the working folder. At most one file per folder. Files closer to the working folder come later.
- Combined size limit: 32 KiB by default (about 32,000 characters).
- Other file names are ignored unless added as fallback names in the configuration.

### Sessions and helpers
Sources: learn.chatgpt.com/docs/developer-commands and learn.chatgpt.com/docs/agent-configuration/subagents, checked 2026-12-11.

- `/new` starts a new chat. `/clear` clears the screen and starts a fresh chat. `/compact` shortens the chat. `/fork` copies the chat into a new one. `codex resume` continues an earlier session.
- The pages state no "one session per task" rule. That rule is this skill's own.
- Codex has helpers ("subagents"), on by default. They run when you ask or when the instruction file asks. The page says they use more tokens than a single agent doing the same work. So do not write "spawn agents" into `AGENTS.md`.

### Approvals and sandbox
Source: learn.chatgpt.com/docs/agent-approvals-security, checked 2026-12-11.

- Sandbox modes: `read-only`, `workspace-write`, `danger-full-access`.
- Approval settings: `on-request`, `never`, and a granular setting. The older `untrusted` setting is retired; the page says leaving it in the configuration may stop Codex from starting.
- The "Auto" preset is `workspace-write` with `on-request`. In `workspace-write` the network is off by default. A folder that is not under git gets `read-only`.
- Inside folders it may write to, `.git`, `.agents`, `.codex` and `.aws` stay read-only.
- `--yolo` means no sandbox and no approvals. **Do not use it on the owner's computer.** The same goes for `danger-full-access`.
- **Not confirmed:** whether the page states limits of the sandbox in the way the Claude Code page does. Its wording on that was not recorded. Do not describe the Codex sandbox as a guarantee.

### Commit credit lines
**Not confirmed, check the tool's own page.** Read every commit message before it is saved.

## Antigravity (Google)

Antigravity was not part of the research. These lines come from Antigravity's own pages, opened on 2026-12-11 only. None of the pages shows a date. The product has several forms (an app, a command-line tool called `agy`, an IDE, and extensions) and the pages describe them separately, so check which one the owner uses.

### Instruction file
Source: antigravity.google/docs/rules.md, checked 2026-12-11.

- Project rules can be in `AGENTS.md` or `GEMINI.md`, or as separate files in a `.agents/rules/` folder. They are read from the workspace folder "and in any parent folder up to the repository root". Rules in folders below the workspace folder are not loaded.
- User-wide rules: `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, and files in `~/.gemini/config/rules/`.
- `AGENTS.md` and `GEMINI.md` are always active and use no header block. Files in the rules folder need a header that says when they apply; a file with a missing or wrong header is dropped without a warning.
- Rules add up: the page says Antigravity "combines all the rules it finds into the prompt".
- Size: a single rule file over 24,000 bytes is cut off. There is also a shared budget for all always-active rules; past it, the largest files are replaced by a pointer.
- With the command-line tool, project rules are read from the folder where it is started, and its parents.
- **Not confirmed:** which wins when `AGENTS.md` and `GEMINI.md` disagree. The page does not say. Keep one of them, not both.
- **Not confirmed:** whether Antigravity reads `CLAUDE.md`. The page does not mention it.

### Permissions
Sources: antigravity.google/docs/permissions.md and antigravity.google/docs/ide/settings, checked 2026-12-11.

- The app has three presets. **Request Review** is the default: commands run in the sandbox, and it asks before sensitive actions. **Auto**: commands run in the sandbox; outside it, commands it judges safe and reversible run without asking, and risky ones still ask. **Turbo**: sandbox off, commands unrestricted, whole file system open. **Do not use Turbo on the owner's computer.**
- The command-line tool has its own names: `request-review` (default), `proceed-in-sandbox`, `strict` (asks before every action, even reading a file) and `always-proceed`, which the page marks "highest risk, use with caution". The IDE names its two terminal settings Request Review and Always Proceed ("High autonomy, high risk"). **Do not use `always-proceed` or Always Proceed on the owner's computer.**
- Rules come in three lists with a fixed order: "Deny > Ask > Allow". A rule looks like `command(git)`, `read_file(/path)`, `write_file(.env)` or `read_url(domain)`.
- For the command-line tool, user-wide rules are stored in `~/.gemini/antigravity-cli/settings.json`. Where project rules are stored is not given on the page: not confirmed.
- Files inside the project can be read and changed without asking. Files outside it need approval in the app.
- Agents that run remotely default to Turbo, per the permissions page. This skill does not use unwatched or remote runs.
- Business and enterprise accounts have older, differently named settings. Check the page if that applies.

### Sandbox
Source: antigravity.google/docs/sandbox, checked 2026-12-11.

- In the app and the command-line tool: commands in the sandbox can write to the project folders, temporary folders and common build caches, and "run without network access by default". Files such as `~/.ssh` and `.env` "are blocked by default" inside the sandbox.
- Available on Linux, macOS, and Windows 11 with a recent update. Where it is not available, the app's sandbox is off and every terminal command needs approval.
- The agent "can request to run such commands outside the sandbox, where they run on your host with full privileges". In Request Review that request waits for you.
- **The pages disagree on whether the sandbox is on by default.** The app's page says it is "enabled by default". The IDE settings page says it is "currently disabled by default". The command-line setting defaults to off. Check the owner's own settings; do not assume it is on.
- The IDE has a strict mode: sandbox on with no network, no access outside the workspace, and ignored files not readable.
- **The pages read make no statement about the limits of these protections**, such as "best-effort" or "not a security boundary". That is not a promise that there are none. Treat them like the other tools' settings: useful layers, never a guarantee. This caution is this skill's own, not Google's wording.

### Sessions, helpers, commit credit lines
**Not confirmed, check the tool's own page.** How to start a fresh conversation, whether there are helpers and what they cost, and whether a credit line is added to commits were not checked.

## Secret scanner

Source: github.com/gitleaks/gitleaks, checked 2026-12-11.

- gitleaks is a free tool that looks for passwords, keys and tokens in a git history, in files, or in text piped to it. Its commands are `git`, `dir` and `stdin`. It can run before each commit.
- It matches patterns. It can miss a secret, and it can flag something that is not one.
- Its own page says it now gets security fixes only, and that its maintainer is moving to a successor called Betterleaks. Betterleaks was not checked.

## Automatic review on a public repository

Source: github.com/anthropics/claude-code-security-review, checked 2026-12-11.

- The tool's own page says it "is not hardened against prompt injection attacks and should only be used to review trusted PRs", and recommends GitHub's setting "Require approval for all external contributors". This matters only if the owner opens a repository to outside contributors.

## The three-way danger

Source: simonwillison.net/2025/Jun/16/the-lethal-trifecta/, published 2025-06-16, checked 2026-12-11. This is one expert's analysis, not a vendor rule and not a measurement.

- If one agent session has private data, content from strangers, and a way to send data out, an attacker can make it leak the data. The advice in the post is to avoid the combination.
