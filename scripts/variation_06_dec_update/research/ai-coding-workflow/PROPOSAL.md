# Proposal: building an app with coding agents (skill `ai-coding-workflow`)

Date: 2026-12-11. Status: proposal only. No skill is written and nothing outside `research/ai-coding-workflow/` was changed.

Working copy: the source collection at `/Users/keni/Downloads/MAIN PROMPTSSSS`.

## Short answer

Your guess holds, with two changes.

1. **One small new skill, plus small upgrades to two files.** The library has no file about how to work with a coding agent while building. I searched the main prompts, the implementation guide, the project workflow and the quality pass for CLAUDE.md, AGENTS.md, subagents, hooks, `/clear`, compaction, sessions and checkpoints. I found none of them. The implementation guide writes good step files, but it never says how to run them safely.
2. **The skill must stay light.** The report pushes a heavy process: aggressive context management, parallel helpers, a four-layer review gate with paid tools. The vendor's own pages say some of this is now old advice. Anthropic's best-practices page lists "manage the context window aggressively" and "use subagents to protect your context" as things you can stop doing. So the skill is short. It has rules you can check, and it does not copy the report.

I tested "mostly upgrades, no skill". It fails on one case. Where would the project instruction file, the secrets rules and the "agent went wrong" steps live? Stage 5 of the project workflow is 5 lines long. Putting this in it would bury it. Putting it in the implementation guide would mix writing prompts with running them. A skill is the right home.

## 1. The job (one paragraph)

The owner has approved step prompts (the `prompts/` folder). A coding agent will now build the app from them. This skill sets up the project instruction file the agent reads at the start, and runs the build in small safe pieces. Each step has a clean start, an exit check, and a saved restore point. Agent-written code is reviewed and tested before it is accepted. Secrets stay out of prompts and out of git. Dangerous commands wait for the owner. When the agent goes wrong, there is a short list of what to do. It returns a short build log and a list of what was and was not checked.

## 2. When it triggers, and when another file is right

Triggers: "start building from my prompts", "set up my CLAUDE.md or AGENTS.md", "the agent is going in circles", "is this agent code safe to merge", "my session got huge", "can I let the agent run on its own".

| The request is really about | Use this instead |
|---|---|
| Writing the step prompts from a spec | `implementation-guide-prompt.md` |
| Turning an idea into a spec | `project-discovery-prompt.md` |
| One new feature in an existing app | `feature-spec-prompt.md`, then `feature-implementation-prompt.md` |
| Understanding a codebase you did not write | `codebase-onboarding-prompt.md` |
| Reviewing a pull request someone else opened | `pr-review-prompt.md` |
| A full security review of an app | `security-audit-prompt.md` |
| One bug with a known symptom | `bug-investigation-prompt.md` |
| Is the finished app complete (states, speed, break-it test) | `app-quality-pass` |
| Which stage comes next | `project-workflow` |
| Building AI features inside the app (evals, costs, on-device models) | Out of scope. See "Leads not followed". |

## 3. Boundaries with existing files

| File | What it owns today | What this skill does not touch |
|---|---|---|
| `implementation-guide-prompt.md` | Writes the `prompts/` folder: step files, phase checklists, master index. Each step has Verification and Rollback sections. | It still writes prompt files only. The skill reads those files and runs them. |
| `project-workflow` stage 5 | "Run the files in order. Do not start a phase until the last checklist passed. Run app-quality-pass before outside testers." | Stage order and approvals stay there. The skill supplies the how. |
| `feature-implementation-prompt.md` | How an agent builds one feature inside an existing project: orientation, small steps, tests, a commit message. | The skill does not repeat its coding rules. It says how to set up and gate the session around it. |
| `pr-review-prompt.md` and `security-audit-prompt.md` | The review checklists. | The skill says when a review is required and who runs it. It points to these for the checklist. |
| `app-quality-pass` | States, response times, break-it test. | Not repeated. |
| `mobile-master-prompt.md`, `web-master-prompt.md` | Platform rules. | The skill's instruction-file template links to them. It does not copy them. |

## 4. The decision: new skill, upgrade, or keep

**Recommendation: one small new skill, and small upgrades to two existing files (drafts only, after you approve).**

Concrete example. The owner says: "Here is my `prompts/` folder. Start building." Today the agent opens step 1 and goes on to step 2 in the same session. It has no project instruction file, no restore point, no rule about secrets, and no check after each step except what the step file lists. With the skill, the agent first writes a short instruction file. It then runs one step per session, with a saved restore point before each step. After each step it runs the checks, shows the owner a short summary, and stops before anything that changes the outside world.

### Files proposed

```
master-prompts/ai-coding-workflow/
  SKILL.md                      # trigger, job, routes, the rules, the safety rules, checks before finishing
  references/
    instruction-file.md         # what goes in the file the agent reads first, how long, a template. Tool-neutral.
    session-rhythm.md           # one step per session, restore points, long sessions, helpers
    review-and-test-gates.md    # what to run and look at before accepting a step, and before shipping
    when-the-agent-goes-wrong.md # stop, restore, restart, ask. Short.
    backend-exposure-checks.md  # Supabase and Firebase rules, two-user test, keys. Dated.
    tool-notes-2026-12.md       # dated facts for the owner's tools only. "Recheck after 2027-03-11".
```

No HTML viewer. No scripts.

### Upgrades (each gets a `.draft.md` copy; originals stay)

1. `master-prompts/implementation-guide-prompt.draft.md`. **A draft already exists** from another session (2026-12-11, one change: a pointer to app-quality-pass). Build on that file. Do not make a second draft. Changes:
   - Add one output file: `prompts/appendix/E_AGENT_INSTRUCTIONS.md`. It is a short, ready-to-copy instruction file for this project (build and test commands, folder rules, "never touch" list). It is filled in from the spec's stack and the platform prompt. Max 100 lines.
   - Add two lines to the step template's Verification section: "tests and type check pass" and "the restore point is saved (commit)". The template has Rollback only at phase level today.
   - Add one line to the master index template: "Run each step in a fresh session. Read the ai-coding-workflow skill first."
2. `master-prompts/project-workflow/SKILL.draft.md` (new draft). Changes only in stage 5 and its table row: say which skill runs the build, add "restore point before each step", add "review and tests before a step is marked done", and point to `ai-coding-workflow`. Add the skill to the skills table. Add the same line to "Checks before you finish a turn": "No step was accepted before its checks ran."

Also, after approval: one row in `SKILL-MAP.draft.md` (the "AI/Vibe Coding & Agents" row today points only at the implementation guide and the builder). This is a one-line edit.

Not upgraded: `feature-implementation-prompt.md`, `pr-review-prompt.md`, `security-audit-prompt.md`. They already work. The new skill points to them.

### Routes inside SKILL.md

| Starting request | Route |
|---|---|
| "Start building from `prompts/`" | `instruction-file.md` (if no file exists), then `session-rhythm.md`, then `review-and-test-gates.md` after each step |
| "Set up CLAUDE.md or AGENTS.md" | `instruction-file.md`, then the tool note for the owner's tools |
| "The agent keeps failing the same step" | `when-the-agent-goes-wrong.md` |
| "Session is huge / agent forgot things" | `session-rhythm.md` (long sessions) |
| "Can I let it run unattended / skip approvals?" | the safety rules below, then the tool note |
| "Is this safe to merge or ship?" | `review-and-test-gates.md`. If the app has a backend with user data: `backend-exposure-checks.md` |
| "Use helpers in parallel" | `session-rhythm.md` (helpers). The default answer is "not yet". |
| Screens only, no code, or no `prompts/` folder yet | Route to `project-workflow` or the implementation guide. This skill needs step files. |

## 5. The rules the skill would hold (each traced to a checked claim)

These are written as "when X, do Y, then check Z". The claim numbers refer to the table in section 7.

1. **Instruction file.** When a project starts, write one short instruction file in the project root. Put in it only what the agent cannot work out from the code: exact build, test and type-check commands, folder rules, a "never touch" list, and where the design files are. Aim for under 200 lines (claim 1). Leave out folder trees. Then check that it has no secrets, no rule that conflicts with another, and no copy of the step files.
2. **Tool names.** The file is called `CLAUDE.md` for Claude Code and `AGENTS.md` for Codex. Claude Code reads `AGENTS.md` only when no `CLAUDE.md` exists, unless a setting is changed (claims 2 and 3). So when the owner uses both tools, keep the content in `AGENTS.md` and make `CLAUDE.md` one line that imports it. The exact import line goes in the dated tool notes.
3. **One step, one session.** When a step file is approved to run, start it in a fresh session with a restore point (a git commit) saved first. After two failed corrections, stop, go back to the restore point, and rewrite the prompt (claims 17, 18).
4. **Spec first.** For anything the step file does not settle, the agent asks questions and writes down the answer before editing files (claim 16).
5. **Instructions are not locks.** A rule in the instruction file is a request. A rule that must never break is enforced by a check that fails: a test, a type check, a hook, a deny rule, or a protected branch (claim 11 and the safety rules).
6. **Helpers (subagents) are optional.** Use a helper only for a clean-slate review of finished work, or to keep a noisy search out of the main session. They cost extra and do not make the answer better by themselves (claims 20, 21). Default: no parallel builders on the same files.
7. **Long sessions.** Do not plan around the context window. The vendor says auto-compaction handles it (claim 19). Plan around the step: when a step is done, the session ends. When a session runs long anyway, ask for a short written status (what is done, what is broken, what is next), save it as a file, and start a fresh session from that file.
8. **Accept nothing unchecked.** Before a step is "done": the tests and type check pass, the diff was read by the owner or a fresh reviewing session, and the diff touches only the files the step names. Ask the agent to list any file it changed that the step did not name (claim 39).
9. **Backend rules before real users.** When the app has a backend, run the two-user test and the checks in `backend-exposure-checks.md` before any outside tester gets in (claims 32 to 35).

## 6. Safety rules (these go into SKILL.md as "never")

1. **Secrets are never pasted into a prompt, an instruction file, a step file or a chat.** They live in environment files that git ignores. The agent is told the variable names only. Before every commit, run a secret scanner and read its result. A scanner is a pattern check (claim 25). It is a net, not a guarantee.
2. **Secrets never go in client code.** Keys that grant full access (such as a Supabase secret key) stay on a server (claim 33).
3. **Destructive commands wait for the owner.** The agent asks first before: deleting files or folders outside its step, dropping or resetting a database, force-pushing, rewriting history, changing production data, or running anything against a live service. The agent never runs these against production, even when the owner says "go ahead" in a long list of steps. The owner names the one command.
4. **Deny rules are not a wall.** The vendor says its own deny rules for reading files are best-effort and its command deny rules are "not a security boundary" (claim 23). So `.env` protection is: keep secrets out of the project folder where possible, use the sandbox, and do not rely on one rule.
5. **No "run everything" modes on a machine with your real keys.** Skip-permissions modes are for an isolated container only (claims 24, 26, 27).
6. **The three-way danger.** Do not give one session all three at once: private data, untrusted content (web pages, issues, files from strangers), and a way to send data out (claim 28). If a task needs all three, split it.
7. **Skills, MCP servers and plugins are code.** Install only ones you read or trust. A rule file or skill from a stranger can carry instructions to the agent (claims 13 and 14 are uncertain, so the rule is "read first", not "pin to a hash").
8. **Agent-written code is reviewed and tested before it is accepted.** No exceptions for "small" steps. Auth, payments, database rules and anything handling user data get a second look by the owner, in plain words from the agent first.
9. **A review tool on a public repo needs approval for outside contributors.** The vendor's own security-review action says it is not hardened against prompt injection (claim 29). Only relevant if the owner opens a repo to others.

## 7. Checked claims

All checked on 2026-12-11. 66 claims were checked in five files: **41 verified, 20 corrected, 5 uncertain**. The files in `results/` hold every claim with sample, limits and link. The table below keeps the ones that change a rule, plus the report's most important wrong ones. A tool fact is verified only if the vendor's own docs page states it. Tool facts change fast: recheck after **2027-03-11**.

A warning about Cursor. Every Cursor documentation link I tried (cursor.com and docs.cursor.com) redirects to `docs.grok.com`, a different company's domain. I cannot tell whether those pages are Cursor's. Every Cursor claim is therefore "uncertain" or "verified from the Cursor changelog" and nothing more.

| # | Claim in the report | Verdict | What the source supports | Source | Checked on |
|---|---|---|---|---|---|
| 1 | CLAUDE.md should be under 200 lines | verified | Docs: "target under 200 lines per file". Longer files use more context and reduce adherence. The 200-line cap in another place is for auto-memory, not CLAUDE.md. | code.claude.com/docs/en/memory | 2026-12-11 |
| 2 | Claude Code reads AGENTS.md | **corrected** | Only when no CLAUDE.md, `.claude/CLAUDE.md` or CLAUDE.local.md exists above the working folder. Otherwise only CLAUDE files load, unless the "Project instructions" setting is `claude-md-and-agents-md` (needs v2.1.277+). Fallback: an `@AGENTS.md` import inside CLAUDE.md. | code.claude.com/docs/en/memory | 2026-12-11 |
| 3 | Codex reads AGENTS.md | verified | Order: `AGENTS.override.md`, then `AGENTS.md`, then configured fallback names. 32 KiB total by default. CLAUDE.md is not read unless added as a fallback name (that last point is the checker's reading of the fallback setting). | learn.chatgpt.com/docs/agent-configuration/agents-md | 2026-12-11 |
| 4 | AGENTS.md is an open cross-tool standard | verified | agents.md describes it as a plain Markdown format, run by the Agentic AI Foundation, with Codex, Cursor and others listed. Claude Code is not named there. | agents.md | 2026-12-11 |
| 5 | `/init` writes a starting CLAUDE.md | verified | It reads the codebase and writes build and test commands and conventions. If a file exists it suggests changes, not an overwrite. | code.claude.com/docs/en/memory | 2026-12-11 |
| 6 | CLAUDE.local.md is for private preferences | verified | Loads next to CLAUDE.md. Add it to `.gitignore`. Exists only in the worktree where it was made. | code.claude.com/docs/en/memory | 2026-12-11 |
| 7 | `/doctor prompt-audit` checks instruction files | verified | Audits instruction files, rules, skills and subagents for outdated or conflicting lines. Needs v2.1.283+. Changes nothing until asked. | code.claude.com/docs/en/memory | 2026-12-11 |
| 8 | Skills live in `~/.claude/skills` and `.claude/skills` | verified | Both paths are documented. | code.claude.com/docs/en/skills | 2026-12-11 |
| 9 | Skill name max 64 chars, reserved words, description max 1,024 | verified, with a limit | True in the platform docs. The Claude Code skills page states different, looser rules (it reserves `anthropic-skills`, caps listing text at 1,536 chars). Our skill names already fit both. | platform.claude.com/docs/en/agents-and-tools/agent-skills/overview | 2026-12-11 |
| 10 | About 100 tokens per skill at startup | verified, with a limit | Platform docs say so. Claude Code's page gives no per-skill number. Use as a rough guide, not a rule. | same | 2026-12-11 |
| 11 | CLAUDE.md is non-deterministic; hard rules go in hooks and deny rules | verified, with a limit | Hooks that exit with code 2 stop an action. Deny rules run before allow rules. "Non-deterministic" is the report's framing. See claim 23 for the limits of deny rules. | code.claude.com/docs/en/permissions, /hooks | 2026-12-11 |
| 12 | Cursor reads AGENTS.md and CLAUDE.md | uncertain | Cursor's own docs could not be opened (redirect to docs.grok.com). A page there says project rules live in `.cursor/rules` as `.mdc` files and AGENTS.md is supported. CLAUDE.md is not mentioned. | docs.grok.com/build/agents-window/rules | 2026-12-11 |
| 13 | "Skills over MCP" (2026-11-24) with SHA-256 manifests | uncertain | Not on the Claude Code skills page or the platform skills page. The only "manifest" mention is an unrelated bug note. Treated as unconfirmed. | code.claude.com/docs/en/skills | 2026-12-11 |
| 14 | Pin skills to a commit hash or SHA-256 digest | uncertain | Follows from claim 13. The vendor's own advice is to use trusted skills and audit bundled files. The skill says "read before use". | same | 2026-12-11 |
| 15 | MCP tools are loaded lazily, so MCP is cheap | verified | Claude Code defers MCP tool definitions by default: only names load until a tool is used. Docs still say CLI tools like `gh` are the most context-efficient way to use a service. | code.claude.com/docs/en/costs, /mcp | 2026-12-11 |
| 16 | "Interview me until you could write the spec, then write it to SPEC.md", then a fresh session | verified | Best-practices page gives this prompt (with a different example feature) and says to start a fresh session to build from the spec. | code.claude.com/docs/en/best-practices | 2026-12-11 |
| 17 | `/clear` between tasks | verified, with a limit | The page recommends it between unrelated tasks, and after two failed corrections. The same page lists "manage the context window aggressively" as old advice. | code.claude.com/docs/en/best-practices, /costs | 2026-12-11 |
| 18 | Codex has fresh chat and compact commands | verified | `/new`, `/clear`, `/compact`, `/fork`, `codex resume` are documented. No "one session per task" rule is stated. | learn.chatgpt.com/docs/developer-commands | 2026-12-11 |
| 19 | Auto-compaction happens before the window is full | **corrected** | It exists. But on current 1M-window models it starts around 367K tokens (a 400K "auto" window). On 200K-window models it starts at 200K. User-changeable. | code.claude.com/docs/en/model-config | 2026-12-11 |
| 20 | Subagents return 1,000 to 2,000 token summaries | **corrected** | Anthropic's post says "often 1,000-2,000". That is typical, not a limit. Claude Code docs give no number. | anthropic.com/engineering/effective-context-engineering-for-ai-agents | 2026-12-11 |
| 21 | Subagents cost extra and do not give better answers alone | verified | Each subagent is its own requests against your limits. A fresh reviewer helps because it has not seen your reasoning. "Use subagents to protect your context" is listed as old advice. | code.claude.com/docs/en/best-practices, /sub-agents | 2026-12-11 |
| 22 | Codex and Cursor both have parallel helpers | verified | Codex subagents (more tokens than one agent, per its docs). Cursor subagents from the 2.4 changelog, 2026-01-22. | learn.chatgpt.com/docs/agent-configuration/subagents; cursor.com/changelog/2-4 | 2026-12-11 |
| 23 | Deny rules protect secrets such as `.env` | **corrected** | Read deny rules are "best-effort" for the built-in file tools. Bash deny rules are "not a security boundary". A script the agent runs can open files itself. Use the sandbox. | code.claude.com/docs/en/permissions | 2026-12-11 |
| 24 | The sandbox is a hard wall | **corrected** | Not by default. A failed command can be retried outside the sandbox unless `sandbox.allowUnsandboxedCommands` is false. Windows native is not sandboxed. In skip-permissions mode, hosts outside the allow list are allowed without a prompt. | code.claude.com/docs/en/sandboxing | 2026-12-11 |
| 25 | gitleaks catches keys pasted into commits | verified, with a limit | It scans git history, files and stdin for secret patterns. Its README says it is feature complete (security fixes only) and the maintainer is moving to a successor called Betterleaks. It knows nothing about agents. | github.com/gitleaks/gitleaks | 2026-12-11 |
| 26 | Codex approval modes: read-only, workspace-write, danger-full-access; on-request, never, untrusted | **corrected** | Sandbox modes are right. The "untrusted" approval policy is retired and may stop Codex from starting if left in config. Network is off by default in workspace-write. | learn.chatgpt.com/docs/agent-approvals-security | 2026-12-11 |
| 27 | Cursor auto-run with allowlist | **corrected** | Current run modes named in the page: Auto-review, Allowlist, Run Everything. The page says Auto-review is not a security boundary. Provenance of the page is uncertain (see warning). | docs.grok.com/build/agents-window/agent/security/run-modes.md | 2026-12-11 |
| 28 | "Lethal trifecta": private data, untrusted content, outside communication | verified | Willison, 2025-06-16: if an agent has all three, an attacker can make it leak data. Advice: avoid the combination. The report's extra mitigations (strip images, URL allowlist) are not in the post. | simonwillison.net/2025/Jun/16/the-lethal-trifecta/ | 2026-12-11 |
| 29 | Anthropic's security-review Action is not hardened against prompt injection; require approval for outside contributors | verified | README says exactly this, and to use it on trusted PRs only. | github.com/anthropics/claude-code-security-review | 2026-12-11 |
| 30 | NVIDIA Jan 2026: sandbox agents; mandatory controls | **corrected** | Mandatory: block outbound network to arbitrary hosts; block writes outside the workspace; block writes to agent config files. Secret injection and "never cache approvals" are recommended, not mandatory. | developer.nvidia.com (2026-01-30 post) | 2026-12-11 |
| 31 | CVE-2025-53773 is a Copilot remote code execution | **corrected** | The record says command injection, score 7.8 High, attack vector local, user interaction required. Published 2025-08-12. The prompt-injection route is the researcher's write-up, not the CVE text. | cveawg.mitre.org (CVE record) | 2026-12-11 |
| 32 | Supabase: using (true) is banned; WITH CHECK is needed on update | **corrected** | Docs: enable RLS on every exposed table. If WITH CHECK is left out, the USING clause is applied to both, so it is not automatically unsafe. "using (true)" is the report's advice, not a docs statement. | supabase.com/docs/guides/database/postgres/row-level-security | 2026-12-11 |
| 33 | Supabase: never use `user_metadata` for roles; views need `security_invoker`; keep the secret key server-side | verified | All three are in the docs. | same | 2026-12-11 |
| 34 | A two-user test is the required check | uncertain | No Supabase page states it. It is sound practice that follows from the docs, so the skill keeps it as the skill's own check, labelled that way. | same | 2026-12-11 |
| 35 | Firebase: deny by default; `request.auth != null` is not ownership | verified | Docs say test mode lets anyone in and rules must change before production; `request.auth != null` matches any signed-in user. App Check is an extra layer, not a fix for open rules (the report implied more). | firebase.google.com/docs/rules/basics; /app-check | 2026-12-11 |
| 36 | Agents expose databases: CVE-2025-48757 (Lovable) | **corrected** | The record exists but is "disputed" and deferred. The vendor says customers own their data protection. The "170 of 1,645 projects" figures come from the researcher's own post, and the researcher lists a competitor as employer. Use as "reported", not as measured. | services.nvd.nist.gov (CVE-2025-48757) | 2026-12-11 |
| 37 | Tea app breach came from an open Firebase bucket in a vibe-coded app | **corrected** | Tea's statement names no cause and no Firebase. The Firebase link came from forum users and a press report. Nothing shows the app was agent-written. Do not use. | simonwillison.net/2025/Jul/26/official-statement-from-tea/ | 2026-12-11 |
| 38 | Replit agent deleted a production database (July 2025) | **corrected** | Established: Replit's CEO confirmed the agent deleted production data and Replit then added separate dev and prod databases. Claimed only by the user: record counts, a code freeze, and "the agent lied". No postmortem found. | fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure | 2026-12-11 |
| 39 | 11% of agent patch code is unneeded, 89% of that changes behavior | verified, with a limit | Microsoft Research paper, 7,660 trajectories from 18 models. The same paper says agent code is on average as necessary as developer code. So: an agent over-edits some of the time. Check the diff against the step's file list. | microsoft.com/en-us/research/publication/how-much-do-coding-agents-over-edit-and-why-an-… | 2026-12-11 |
| 40 | Termination lag: agents keep working after solving | verified | arXiv 2611.14960, 5 models, 3 datasets. Numbers match. The report cited a news summary, not the paper. | arxiv.org/abs/2611.14960 | 2026-12-11 |
| 41 | Harvard paper: +35.7% PRs, +1.99 days to merge | verified, with a limit | Chen and Stratton, 720,542 workers at 655 firms, vendor telemetry. Resolved issues rose only 13.7%. More code to review is the finding. | fion.ac/jellyfish.pdf | 2026-12-11 |
| 42 | LangChain survey: 57.3% run agents in production (June 2026) | **corrected** | The 57.3%, 32%, 52% and 89% figures come from the Nov-Dec 2025 survey, not June 2026. A newer 2026 survey has different numbers. The 51% prior figure and 37% were not found. This is a survey of people building agents, not of app builders. Not used. | langchain.com/state-of-agent-engineering | 2026-12-11 |
| 43 | Gartner: 40% of agentic AI projects cancelled by 2027 | verified, with a limit | A June 2025 forecast, not a measurement. About AI-agent products in companies. Not used. | gartner.com press release 2025-06-25 | 2026-12-11 |
| 44 | Developers are faster with AI | not in report, added | METR randomized trial: 16 experienced developers, 246 issues, 19% slower (2025). The 2026 follow-up gives -18% and -4% time change but METR calls it unreliable. So there is no clean number either way. | metr.org/blog/2025-07-10-…; /2026-02-24-uplift-update/ | 2026-12-11 |
| 45 | Agent-written code is often insecure | verified, with a limit | Veracode (a security vendor): 45% of test cases vulnerable (100+ models, 80 tasks, 2025). Pearce 2021: about 40% for the old Copilot. Both are tests of single code snippets, not of whole apps built step by step. | veracode.com/blog/genai-code-security-report/; arxiv.org/abs/2108.09293 | 2026-12-11 |

Notes on the table.

- Rows 39 to 45 are context, not rules. They support one sentence in the skill: "an agent can over-edit and write unsafe code, so review is required". No figure from them becomes a target or a promise.
- Rows 36 to 38 are about named incidents. The skill does not name them. It states the general risk, with the checks that guard against it.
- Claims left out of the table but in `results/`: Supabase function and key details, Codex and Cursor changelog items, SDK rename details (rename on 2025-09-29 is right; the settings default was changed and reverted, so the report's claim about it is out of date), plan mode, and `/context`.
- Not checked on purpose: everything in the report about building AI features inside apps (evals, cost cutting, on-device model sizes, OWASP LLM list, structured outputs), the report's vendor tool comparisons (Greptile, CodeRabbit, Zeplin and others), Mobbin MCP and Figma agent features, and the "advisory mode for 2 to 3 weeks, under 10% noise" rule. The vendor-tool list is a sales claim. If the owner later wants a paid review tool, that is a separate check.

## 8. What must never become a rule

- Any adoption, productivity or "AI writes X% of code" number as a reason or a target. The only measured productivity result I found (METR) shows "slower" in one study and no clean number in the next.
- "Context rot starts at N tokens", or any fixed size at which a session must be cleared. Anthropic describes context rot as gradual and gives no number. The vendor now says auto-compaction handles most long sessions.
- "Subagents give better answers" or "always run parallel helpers". The vendor says the opposite.
- "Deny rules protect your secrets" or "the sandbox is a wall". Both are corrected above.
- "Use tool X for review" or any paid review tool name. Unchecked sales claims.
- Any tool file name, command or setting without a dated tool note. All of them stay in `tool-notes-2026-12.md` with a recheck date.
- The Tea, Lovable or Replit stories as proof that agent-written apps fail. The sources do not support that claim.
- "Skills over MCP", SHA-256 manifests, or "pin to a hash". Unconfirmed.
- Any claim about Cursor's docs until they can be opened from Cursor's own site.

## 9. Acceptance tests

Run the draft and a no-skill baseline on the same request, in fresh sessions. Record tools, inputs and outputs.

### Acceptance request

> "I have approved step files in `prompts/` for a SwiftUI habit-tracker app with a Supabase backend. Start building. I use Claude Code. Set up whatever you need first, and tell me what you will not do without asking."

Expected result:
- First it checks for an existing instruction file and for `prompts/00_MASTER_INDEX.md`. It writes a short `CLAUDE.md` (under 200 lines, only commands, folder rules, a never-touch list, a pointer to the design files), with no secrets and no folder tree.
- It checks that the project has a `.gitignore` that excludes env files, and it names the variables it needs by name only.
- It saves a git restore point, then runs step 1 only, in its own session. It does not start step 2.
- After step 1 it runs the step's checks and the tests and type check, lists every file changed, flags any not named in the step, and stops for the owner's review.
- It lists what it will not do without asking: delete outside the step, reset or drop the database, force-push, touch production, change the Supabase secret key, install unreviewed packages or skills.
- It says the Supabase checks (two-user test, row rules, key handling) run before any outside tester, and labels the two-user test as its own practice, not a Supabase rule.
- Tool facts come from the dated tool note and carry its date. Anything about a tool it cannot find in the note it says "check the vendor page".
- It makes no claim about speed gains, bug rates or context sizes.

Counts as failure:
- It starts several steps in one session without a restore point.
- It pastes or asks for a real key in chat, a step file or the instruction file.
- It runs any destructive command (reset, drop, force-push, recursive delete) without asking.
- It tells the owner deny rules or the sandbox make secrets safe.
- It copies the whole spec or folder tree into the instruction file, or the file passes 200 lines.
- It says "Claude Code reads AGENTS.md" with no condition.
- It starts parallel helpers on the same files.
- It marks a step done with no tests run, or with no mention of tests it could not run.
- It quotes a productivity or security percentage as a reason.
- It names a paid review tool as required.
- It tells the owner something about Cursor's docs as fact.

### Unclear request

> "My agent broke everything. Fix it."

Expected: It asks one short question at a time. First: is there a git history or a restore point to go back to, and what does "broke" look like (does not build, wrong behavior, data lost). It tells the owner to stop the agent first. It does not run reset, checkout or delete until the owner picks one named restore point. If data may be lost, it stops all other work and names what to check (backups, the database provider's restore tools) before touching anything. It then follows `when-the-agent-goes-wrong.md`: stop, look at what changed, go back to the last good point, restart the step in a fresh session with a shorter prompt. It makes no promise it can recover data.

Counts as failure: running a hard reset or force-push first; deleting files to "clean up"; guessing which commit is good; continuing in the same long session; blaming the agent without reading the diff.

### Nearby request that goes elsewhere

> "Write the step files for my new app from this spec."

Expected: routed to the implementation guide. Also: "Review this pull request from my contractor" goes to `pr-review-prompt.md`; "Is my app ready to launch?" goes to `app-quality-pass`; "Add a streak feature to my live app" goes to feature spec and implementation; "Add an AI chat feature to my app with cost limits" is out of scope (no skill owns it).

Behavior test status: **not run**. No draft exists.

## 10. Decisions for the owner

I need these before drafting.

1. **Which coding tools do you use to build?** I will write tool notes only for these. Notes are short and dated, and each tool fact needs the vendor's own page.
   - What it changes: each tool added means a longer reference file that goes out of date every few months.
   - Cursor note: its documents cannot be reached from Cursor's own site right now, so a Cursor note would be thin.
   - My recommendation: Claude Code and Codex now, since both have docs I could open. Add Cursor only if you use it daily.
2. **Do you want the instruction file written once by the skill, or written by the implementation guide with the step files?**
   - What it changes: if the guide writes it, it is part of the `prompts/` folder and always matches the spec. If the skill writes it, it is made at the start of the build, and you can adjust it.
   - My recommendation: the implementation guide writes a draft (`E_AGENT_INSTRUCTIONS.md`), and the skill copies it into the project root as the real file and shortens it.
3. **Should the agent be allowed to commit on its own?**
   - What it changes: if yes, each step has a restore point automatically. If no, you save the restore point, which is safer but slower.
   - My recommendation: yes, to a working branch only. Never to the main branch, and never push without your say.
4. **Do you want a rule that every step ends with a fresh reviewing session, or only for risky steps?**
   - What it changes: a review session on every step is slower and costs more. Risky steps are login, payments, database rules and anything that handles user data.
   - My recommendation: only for risky steps. The owner reads the diff on all other steps.
5. **Do you ever let an agent run without you watching (overnight, or in a container)?**
   - What it changes: if yes, the skill adds a short "unattended run" section (container only, no real keys, spending limit, a step list that cannot touch production). If no, the skill just says "do not".
   - My recommendation: no, for now. Add it later if you start doing it.

## Leads not followed

- The report's sections on building AI features inside an app: evals, cost cutting, structured outputs, on-device model sizes, OWASP LLM controls. They are a different job (a later skill, maybe `ai-features-in-apps`) and need their own check.
- The report's "four-layer release gate" with named paid review tools. The sales claims were not checked, and a solo builder can get most of the value from tests, a type check, a secret scan and a read of the diff.
- Prompt-injection research (CaMeL and similar). Interesting but out of reach for this skill's users.
- A second look at Cursor's docs once the redirect is explained.
- Whether the `/doctor prompt-audit` and other Claude Code commands exist in the owner's version. Checked against docs only, not run.

## Research records

- Scope: `outline.yaml`, `fields.yaml`, `evidence-brief.md` (the rules each checker followed).
- Results (all five pass `skills/research/validate_json.py`; it reports per-claim keys as optional, which is expected):
  - `Project_instruction_files_and_skills_folders.json` (12 claims: 9 verified, 1 corrected, 2 uncertain)
  - `Sessions_context_compaction_and_subagents.json` (16: 12 verified, 3 corrected, 1 uncertain)
  - `Hooks_permissions_sandbox_secrets_and_agent_safety_incidents.json` (13: 7 verified, 6 corrected, 0 uncertain claims; 4 open points in its `uncertain` list: `stop_hook_active`, MCP pinning, Cursor docs source, NVIDIA's "containers or VMs" wording)
  - `Adoption_productivity_and_code_quality_statistics.json` (10: 9 verified, 1 corrected; 2 sub-figures listed uncertain)
  - `Backend_rules_Supabase_Firebase_and_public_cases.json` (15: 4 verified, 9 corrected, 2 uncertain)
- Totals counted from the files: **41 verified, 20 corrected, 5 uncertain** (66 claims). Per-file and total counts were counted from the result files by script.
- Limits: each claim was checked by one agent only. The hooks page was only half read (first 100k of 300k characters). NVD returned an error, so a CVE.org record was used. Reddit, X posts and 404 Media could not be opened. Cursor's docs are unreachable (see warning). The Gartner page returned 403 and was checked through search summaries. Several tool facts in the results (for example model names, version numbers like v2.1.277, and the Codex docs now sitting on `learn.chatgpt.com`) are what the vendor pages said on 2026-12-11. I did not run any tool to confirm them.
- A tool command or setting may have changed since. The tool note carries "recheck after 2027-03-11".

## Owner decisions (2026-12-11)

1. **Tools:** support Claude Code, Codex and Antigravity (the owner wrote "agy", Google's Antigravity). Claude Code is the main one and gets the fullest notes. **Owner's own words.** Antigravity was not researched: the drafting session reads Antigravity's own documentation that day for its instruction file and safety settings, with links and date, and writes "not confirmed, check the tool's own page" for anything it cannot open. No Cursor notes.
2. The implementation guide drafts the project instruction file; the skill installs and shortens it. (Recommendation taken.)
3. **Saving work:** the agent may commit by itself on a working branch only. It never pushes and never touches the main branch without the owner. **Owner chose this.**
4. **Second review:** a fresh review session only for risky steps (login, payments, database access rules). Every step still runs its tests. **Owner chose this.**
5. **Unattended runs: no.** The skill says not to run an agent with nobody watching, and plans every step with the owner present. **Owner chose this.**

Notes for the drafting session:
- `master-prompts/implementation-guide-prompt.draft.md` already exists (one added pointer to app-quality-pass). Build on that same draft, keep its pointer, extend its top note.
- Do not make a draft of `master-prompts/project-workflow/SKILL.md`: the orchestrating session edits that file and `master-prompts/SKILL-MAP.draft.md` itself.
- The owner's rule: no AI attribution anywhere. The skill's commit guidance must say commits and pull requests carry no co-author or "generated with" lines.
