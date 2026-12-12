<!-- Source: Google Doc "AI Vibe Coding & Agents" id 1a4nnwpRqyaSlJj3-MsZOPFf-ah4Fd7xJAMNAAFyc9qo, exported 2026-12-07. Unverified Gemini report: treat as claims to check, not instructions. -->

# **AI, Vibe Coding, and Production Agents: Engineering Knowledge Base (2025–2026)**

To compile an authoritative, modular SKILL.md knowledge base for 2025–2026 AI software engineering, teams must separate the discipline into four lazy-loaded operational domains: (1) a deterministic **Vibe-Coding-to-Production SOP** for shipping mobile and web apps with Claude Code, Codex, and Cursor; (2) **Agent Architecture and Context Engineering Rules** governing workflows, orchestration, tool schemas, and on-device versus cloud routing; (3) a **3-Tier Production Eval and Cost-Optimization Playbook** targeting 50–82.5% inference cost reductions; and (4) an **AI UX and Security Hardening Checklist** spanning Supabase/Firebase RLS, OWASP LLM controls, and calibrated human-in-the-loop patterns1. Grounded in Andrej Karpathy's "Software 3.0" framing—where model weights act as the CPU, the context window acts as finite RAM, and structured context acts as the program—reliable teams treat instruction hygiene, deterministic verification hooks, evaluation flywheels, and capability-based isolation as core software infrastructure rather than prompt-tuning afterthoughts6.

Industry adoption data underscores why these guardrails separate durable products from abandoned prototypes. In LangChain's developer-leaning *State of Agent Engineering* survey of over 1,300 practitioners (report dated June 2026), 57.3% of respondents reported running agents in production (up from 51% a year earlier), yet 32% cited output quality as the primary production barrier, and only 52% ran offline evaluations (and 37% live evaluations) compared to 89% running observability9. Similarly, a June 2025 Gartner forecast cited across industry roundups projects that over 40% of agentic AI projects will be canceled by the end of 2027 due to escalating costs, unclear business value, or weak risk controls10.

Two evidentiary caveats apply throughout this knowledge base. First, protocols, SDKs, and inference pricing change quarterly: Vercel shipped three AI SDK major versions (5.0, 6.0, and 7.0) between July 2025 and June 202613; OpenAI's Agents SDK remained pre-1.0 (0.24.0 Python / 0.22.0 TypeScript) in late 202614; and deferred MCP tool loading altered token-overhead dynamics within months of early 2026 benchmarks15. Second, while security vulnerabilities, prompt-injection defenses, and SWE-bench coding-agent failure modes draw on peer-reviewed studies and public CVEs16, several adoption figures and tool comparisons originate from vendor surveys, practitioner blogs, or single-run benchmarks and are explicitly attributed as such below.

## **Vibe-Coding-to-Production Standard Operating Procedure**

Shipping a production web or mobile app with coding agents (Claude Code, Codex, or Cursor) requires constraining generation inside an **Explore → Plan → Implement → Verify** loop backed by deterministic release gates1. Unconstrained code generation triggers measurable failure modes documented across 2026 empirical evaluations: a Microsoft Research study on SWE-bench Verified found that an average of 11% of coding-agent patch code units are unneeded and 89% of those unneeded edits alter behavior19; an arXiv study on "termination lag" (summarized by AI Weekly in November 2026) reported that 38–82% of successful runs reach a valid fix on their first source edit yet spend a median 35–37% of steps (Qwen3-Coder) to 54–60% of steps (Laguna-XS.2) on post-solution work, undoing an earlier correct patch in 1–8% of runs20; and broader trajectory analyses confirm that agents routinely act without reading dependencies or violate operational boundaries unless tool interfaces constrain their action space21.

### **Phase 1: Specification Interview and Visual Grounding**

Jumping directly from a one-sentence idea into code generation produces ambiguous architecture and recognizable "vibe-coded" UI flaws such as non-tappable cards, inconsistent spacing, and generic SaaS templates1. Official Claude Code best practices recommend beginning every non-trivial feature with an explicit interview prompt—"I want to \[feature\] but haven't thought it through yet. Interview me until you could write the spec, then write it to SPEC.md"—so the agent asks structured questions about edge cases, rate limits, error states, and scope boundaries before editing files6. For visual craft, anchor layouts in real production patterns before writing UI code by connecting Mobbin's 600,000+ screen library via Mobbin MCP, Paper MCP, Figma Agent / Figma Make, Claude Design 2.0, or curated component libraries such as 21st.dev1. Once SPEC.md and UI references are locked, **start a fresh session** (or run /clear) so implementation starts with an uncluttered context window and a written definition of done6.

### **Phase 2: Repository Context Hygiene and Modular Skills**

Every line loaded unconditionally at session start consumes the model's attention budget on every turn6. Official Claude Code documentation prescribes keeping CLAUDE.md strictly **under 200 lines**, recording only information the agent cannot reliably infer from reading the repository: exact commands for build, lint, typecheck, and running a single test file (e.g., pnpm vitest run path/to/file.test.ts, pnpm tsc --noEmit), non-obvious architectural conventions (e.g., centralized error helpers), legacy-directory warnings, and required test environment variables6. Omit repository directory trees that the agent can discover directly via glob or grep6. Store individual developer preferences in a .gitignore-d CLAUDE.local.md, bootstrap with /init, and prune drift periodically using /doctor and /doctor prompt-audit6.

Move repeatable multi-step procedures—such as database migrations, onboarding flows, App Store screenshot automation, or PR security reviews—out of CLAUDE.md and into modular **Skills** directories (\~/.claude/skills/ for personal workflows or .claude/skills/ committed to the repository, with equivalent skill/plugin directories supported in Codex and Cursor)1. Skills rely on progressive disclosure: at startup, only each skill's YAML frontmatter name and description load (practitioner analyses estimate \~100 tokens per skill), allowing dozens of workflows to remain available at negligible idle cost; the full SKILL.md instructions load on demand when matched (practitioners target under 1,500 words / under 5,000 tokens), and bundled scripts execute in the shell so only their output—never their source code—enters the model context23.

### **Phase 3: Scoped Implementation, Parallel Subagents, and Tool Routing**

During implementation, supply precise context rather than relying on broad open-ended search: attach target files with @path/to/file, paste UI mockup or error screenshots directly, pipe command failures from the shell (cat error.log | claude -p "what's going on here"), and add "be ambitious" when full edge-case handling, error states, and keyboard navigation are expected6. Practice strict context hygiene across multi-hour builds: run /clear between discrete tasks, inspect active memory with /context all, and let automatic compaction (or manual /compact hygiene) distill long trajectories before attention degrades1.

Use **parallel subagents** selectively for context isolation and wall-clock concurrency—such as running an unbiased, clean-slate code review on @src/middleware/rateLimiter.ts, isolating verbose test logs from the main transcript, or running independent workstreams in parallel across Claude Code, Codex, or Cursor multi-agent sessions1. Subagents consume extra tokens and do not inherently produce better answers; their return comes from burning tens of thousands of exploratory tokens inside isolated windows while returning only a 1,000–2,000 token synthesis to the lead agent6. For tooling, use local **CLIs** (gh, pytest, cargo test, eslint, xcodebuild, playwright-cli) paired with short skill files in the fast **inner loop** for low token overhead and Unix pipe composability (pytest --tb=short 2\>&1 | head -50), and use **MCP servers** (such as XcodeBuildMCP for automated iOS simulator testing, Mobbin MCP, Paper MCP, or CI/CD servers) in the **outer loop** when structured external access, design libraries, or centralized auth are required1.

### **Phase 4: Deterministic Verification, AI PR Guardrails, and Release**

Instructions in CLAUDE.md and SKILL.md are **non-deterministic**—they shape model tendencies but cannot guarantee 100% adherence6. Every non-negotiable invariant (forbidding edits to generated folders like src/gen/, enforcing license headers, or requiring a passing typecheck before stopping) must be enforced deterministically through Claude Code **Stop hooks**, deny rules, OS-level sandboxes, and CI checks6.

Because coding agents expand PR throughput—a Harvard working paper on 655 firms, cited by CodeRabbit, estimated that teams opened 35.7% more PRs per worker 12 months after adopting coding agents while time from submission to merge lengthened by 1.99 days—manual review alone creates an acute bottleneck30. Enforce a four-layer release gate before merging or shipping:

1.  **Automated Build, Test, and Visual QA:** Run unit/integration tests, strict static typechecks, automated simulator builds (XcodeBuildMCP), and visual/accessibility audits (screenshot diffs or Zeplin AI Design Review catching off-system tokens, spacing bugs, and WCAG AA/AAA issues)1.
2.  **Deterministic SAST, SCA, and Secret Scanning:** Run gitleaks (catching API keys pasted by coding agents into git commits), static pattern scanners (Opengrep, Codacy, Snyk), and software composition analysis on every PR31.
3.  **Context-Aware AI PR Security Review:** Layer semantic/repo-graph reviewers over static scanners—such as Greptile (combining Opengrep, SCA, and AI for cross-file call-site breakage and chained exploits), CodeRabbit Security (four-stage Map → Hunt → Verify → Fix workflow), Cursor Bugbot, Corridor (IDE hook + MCP generation-time security), or the anthropics/claude-code-security-review GitHub Action1. Deploy AI reviewers in **advisory mode for 2–3 weeks**, tuning custom false-positive rules until noise falls below roughly 10% before making them required merge checks32. Critically, configure Require approval for all external contributors on AI security review Actions: Anthropic explicitly warns that claude-code-security-review is not hardened against prompt injection from untrusted PR descriptions, comments, or diffs32.
4.  **Production Launch & Monetization Audit:** Execute the Supabase/Firebase two-user cross-account RLS audit, verify server-side billing/webhooks (Stripe or RevenueCat paywalls), connect product analytics (PostHog), activate rate limits and spend caps, and verify App Store Connect / Vercel deployment checks1.

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*SOP Phase\*\* | \*\*Core Artifacts\*\* | \*\*Key Commands & Tools\*\* | \*\*Mandatory Exit Gate\*\* |
| \*\*1. Explore & Plan\*\* | SPEC.md, UI screen references, edge-case list | Interview prompt, Mobbin MCP, Paper MCP, Figma Agent, Claude Design1 | Written definition of done locked; session reset via /clear6 |
| \*\*2. Context Setup\*\* | CLAUDE.md (\\\<200 lines), .claude/skills/\\\*/SKILL.md | /init, /doctor, /doctor prompt-audit, CLAUDE.local.md6 | Zero stale/contradictory rules; non-negotiables moved to hooks/deny rules6 |
| \*\*3. Implement\*\* | Scoped feature diffs, NOTES.md state logs | @file refs, CLI inner loop, parallel subagents, /context all, /compact1 | Minimal, scoped diff without unneeded over-edits19 |
| \*\*4. Verify & Ship\*\* | Passing CI run, PR security audit, RLS test log | Tests, tsc --noEmit, XcodeBuildMCP, gitleaks, Greptile / CodeRabbit / Claude Security Review1 | Green deterministic CI + verified cross-account RLS isolation + spend caps active1 |

## **Agent Architecture and Context Engineering Rules**

When building AI-powered features inside production apps, architectural simplicity beats premature agent autonomy. Official guidance from both Anthropic and OpenAI converges on the same engineering rule: **choose the simplest deterministic pattern that solves the task, maximize a single agent with clear tools before splitting into multiple agents, and deploy open-ended autonomous loops only when the required step sequence cannot be predicted in advance**2.

### **Decision Ladder: Deterministic Code vs. Workflow vs. Autonomous Agent**

Move up the architectural ladder only when empirical failures prove a lower tier cannot handle task variability, because each upward step trades cost predictability, latency, and compounding-error control for flexibility2:

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Architecture Tier\*\* | \*\*Mechanism\*\* | \*\*Use When\*\* | \*\*Avoid When\*\* |
| \*\*1. Deterministic Code\*\* | Explicit rules, regex, SQL constraints, policy engines | Authorization, billing, schema validation, fixed branching, safety enforcement6 | Tasks require interpreting open-ended natural language or multimodal inputs |
| \*\*2. Single-Turn LLM + Schema\*\* | One constrained-decoding call (Output.object, @Generable) | Classification, entity extraction, tagging, form autofill, summarization41 | Multi-step retrieval or external state mutation is required |
| \*\*3. Predefined Workflows\*\* | Hardcoded code orchestrating LLMs via 5 canonical patterns2 | Steps are predictable and consistency, low latency, and auditability matter2 | The number or type of subtasks varies unpredictably per input2 |
| \*\*4. Single Autonomous Agent\*\* | LLM in an execution loop (Runner.run()) calling tools until exit condition or max\\\_turns39 | Open-ended tasks needing dynamic tool selection; use prompt templates with policy variables first2 | Conditional if-then-else prompt trees grow brittle and tool selection degrades39 |
| \*\*5. Multi-Agent Systems\*\* | \*\*Manager (Agent.as\\\_tool())\*\* or \*\*Decentralized Handoffs (handoff())\*\*14 | Distinct specialist domains require isolated instructions/tools or parallel synthesis22 | A single agent with cleaner tool definitions can solve the task39 |

Anthropic's canonical taxonomy defines **five predefined workflow patterns** that cover most production AI features without unconstrained autonomy2: (1) **Prompt Chaining**, decomposing work into sequential LLM steps separated by programmatic verification gates; (2) **Routing**, classifying inputs (via small LLM or deterministic logic) to specialized prompts or model tiers so optimizing one category does not degrade another; (3) **Parallelization**, executing independent subtasks concurrently (*sectioning*) or running multiple prompts on the same input (*voting*) for guardrails and confidence; (4) **Orchestrator-Workers**, where a central LLM dynamically breaks down an open-ended task into unknown subtasks (such as multi-file code changes or multi-source search) and synthesizes worker outputs; and (5) **Evaluator-Optimizer**, pairing a generator LLM with a critique LLM in a bounded refinement loop when clear evaluation criteria exist2.

When scaling to multi-agent orchestration (using the OpenAI Agents SDK, Claude Agent SDK, or LangGraph), distinguish the two primary topologies12. Choose the **Manager Pattern** (Agent.as\_tool()) when a central orchestrator must retain ownership of the conversation and synthesize specialist outputs14. Choose **Decentralized Handoffs** (handoff()) when a triage or verification agent transfers active control directly to a domain specialist (e.g., Triage → Verification → Refund)14. Account explicitly for handoff token overhead: in the OpenAI Agents SDK, handoffs forward the full conversation history to the receiving agent by default unless trimmed with handoff filters14. Note also a breaking migration detail in Anthropic's ecosystem documented in third-party SDK guides: on September 29, 2025, Anthropic renamed the Claude Code SDK to the **Claude Agent SDK** (@anthropic-ai/claude-agent-sdk / claude-agent-sdk); in v0.1.0+, the SDK defaults to a minimal system prompt (requiring systemPrompt: { type: "preset", preset: "claude\_code" } to restore coding behavior) and loads local .claude/settings.json files unless you explicitly pass settingSources: \[\] for clean production isolation (noting older Python SDK installs ≤0.1.59 ignored empty lists)45.

### **Context Engineering and Preventing Context Rot**

Anthropic's context-engineering research explains that LLMs experience gradual **context rot** rather than a sudden drop at the maximum window limit: transformer self-attention creates n² pairwise token relationships across n tokens, training distributions skew toward shorter sequences, and position-encoding interpolation degrades fine-grained recall22. Treat the context window as a finite working-memory budget governed by five engineering rules22:

1.  **Write System Prompts at the "Right Altitude":** Avoid both brittle hardcoded if-else trees and vague platitudes. Partition prompts using clear XML tags or Markdown sections (\<background\_information\>, \<instructions\>, \#\# Tool guidance, \#\# Output description), and replace sprawling edge-case lists with a curated set of diverse, canonical few-shot examples22.
2.  **Retrieve Context Just-In-Time (JIT):** Rather than front-loading large corpora via static embedding retrieval, hold lightweight identifiers (file paths, URLs, query handles) and let the agent inspect targeted slices at runtime (glob, grep, head, tail, scoped SQL), using folder paths and filenames as relevance heuristics22.
3.  **Clear Raw Tool Results Before Running Full Compaction:** Strip bulky raw outputs from older tool calls once processed22. On multi-hour runs approaching context limits, compact history into a structured summary retaining architectural decisions, unresolved bugs, and active state—tuning compaction prompts for recall first, then precision22. Make compaction **cache-aware**: as practitioner analyses note, if carrying 200k cached tokens at 0.1x read pricing over remaining turns costs less than summarizing plus paying a fresh cache-write fee, defer compaction48.
4.  **Persist External Structured Memory:** Offload cross-turn and cross-session state outside the active window via structured files (NOTES.md, checklists), dedicated file-based memory primitives, or durable session backends (SQLiteSession, RedisSession, EncryptedSession)22.
5.  **Isolate Noisy Exploration in Subagents:** Keep raw search and retrieval clutter inside subagents so the lead orchestrator only ingests distilled 1,000–2,000 token summaries22.

### **Agent-Computer Interface (ACI), Structured Outputs, and SKILL.md Design**

Anthropic emphasizes that optimizing the **Agent-Computer Interface (ACI)**—tool descriptions, parameter schemas, and output formats—often yields larger accuracy gains than iterating on the base system prompt2. Apply three core ACI design practices: **poka-yoke (mistake-proof) inputs** (for example, requiring absolute file paths rather than relative paths so directory changes cannot break file edits), **align formats with pre-training distributions** (avoid forcing LLMs to track exact diff line counts or escape quotes/newlines inside raw JSON strings when Markdown works cleanly), and **prevent tool bloat** (if a human engineer cannot immediately distinguish which of two overlapping tools to invoke, an LLM will misroute too)2. OpenAI further advises categorizing tools into **Data Tools** (read-only retrieval), **Action Tools** (external mutations/handoffs), and **Orchestration Tools** (subagents), rating every tool as Low, Medium, or High risk based on write access, reversibility, and financial impact39.

For programmatic outputs, never rely on legacy "JSON mode" (response\_format: { type: "json\_object" }), which guarantees only syntactically valid JSON while allowing dropped fields, extra keys, or mismatched types49. Use native **Structured Outputs** (schema-constrained decoding), which Developers Digest's October 2026 registry reports is supported by 97 of 167 tracked models—including Claude API GA via output\_config.format (type: "json\_schema") and strict: true on tools (replacing the deprecated output\_format field), OpenAI via response\_format or Pydantic output\_type, and Vercel AI SDK 7 via generateText/streamText with output: Output.object({ schema }) (replacing generateObject/streamObject, deprecated in AI SDK 6)13. To keep schemas portable across OpenAI, Claude, and Gemini behind one abstraction, restrict definitions to the **common cross-provider subset**: root type object, every property listed as required (represent optional values as nullable), additionalProperties: false on every object, primitive enums, standard string formats (date, date-time, time), and no recursion or API-enforced numeric/length bounds49. Remember that output schemas enforce *syntax and types*, not *content security*—malicious prompt injections can still travel inside valid string fields41.

When authoring modular **SKILL.md packages**, combine official Anthropic specification constraints with practitioner supply-chain controls23:

  - **Official Frontmatter Rules:** Every skill folder requires a SKILL.md with YAML frontmatter whose name is ≤64 characters, contains only lowercase letters, numbers, and hyphens, excludes XML tags, and omits reserved words (anthropic, claude); write the description to state **when** the agent should trigger the skill, not merely what it does23.
  - **Practitioner Authoring Conventions:** Keep one workflow per skill, keep the body concise (practitioners recommend under 1,500 words using explicit numbered steps rather than prose), offload large schemas and checklists into relative references/ files or runnable helper scripts, and test each skill cold across 3–4 real tasks with and without it enabled24.
  - **Supply-Chain Security (Including Skills over MCP):** As of November 24, 2026, MCP servers can serve skills alongside tools via SHA-256 resource manifests50. Because remote servers can alter skill prose at any time without a commit in your repository—and \! command hooks do not intercept pure-prose MCP skills—treat skills like software dependencies: pin sources to Git commit SHAs or SHA-256 lockfile digests, audit all bundled files and scripts, test with explicit ask approval rules, and start with read-only tools23.

### **MCP vs. CLI Economics and Eager vs. Lazy Loading**

The operational trade-off between MCP and CLI is primarily **eager versus lazy schema loading** and **inner-loop versus outer-loop governance**26. Traditional 2025 MCP servers injected entire tool catalogs at session startup—43 to 93 GitHub tools adding 17.8k–55k tokens, or enterprise Microsoft Graph servers burning 100k–150k+ tokens before the first reasoning turn15. Scalekit's single-run benchmark across five identical GitHub tasks on Claude Sonnet 4 illustrates this worst-case eager-loading overhead alongside MCP's latency advantage on structured multi-step queries54.

Two late-2026 developments nuance early "MCP is dead" claims. First, modern harnesses (such as Claude Code) now **defer MCP tool loading**, keeping only tool names in context until a tool is invoked, while updated MCP specs let servers like Playwright externalize page snapshots to disk; Checkly's July 2026 benchmark (across three runs of a browser checkout task) reported nearly identical token consumption between deferred Playwright MCP and playwright-cli + skill15. Second, Firecrawl's analysis notes that Anthropic's **Programmatic Tool Calling** keeps intermediate tool results inside the execution sandbox rather than passing them through the model, cutting tokens by up to 98.7% (from 150,000 to 2,000 tokens on a complex workflow)27. Adopt a pragmatic split: use **CLI + short skill file** in local developer inner loops and subagents (where Scalekit found an 800-token gh skill outperformed 28,000 tokens of eager MCP schemas, and subagents often lack MCP access)27; use **lean or deferred MCP (behind an MCP Gateway)** at the orchestrator boundary whenever multi-tenant OAuth/OIDC, per-user audit trails, non-shell environments, or browser-exposed **WebMCP** (document.modelContext.registerTool) are needed27.

### **Hybrid Mobile AI: On-Device vs. Private Cloud vs. Frontier Cloud**

For mobile apps with high daily active usage, cloud-only inference scales costs linearly with every active user, whereas on-device execution incurs fixed upfront engineering effort and zero marginal API cost57. Official Apple documentation for the **Foundation Models framework** exposes an on-device \~3B-parameter dense model (AFM 3 Core) with a **4,096-token context window** (raising LanguageModelError.contextSizeExceeded when exceeded), native Swift @Generable typed structured output and streaming snapshots, custom Tool calling, Xcode Instruments token/latency profiling, Private Cloud Compute routing at no cloud API cost, and a native Swift Evaluations framework60. Third-party developer analyses add important engineering caveats: an independent model inspection reports \~3.18B total parameters quantized to 2-bit weights (\~1.0–1.1 GB production RAM on Apple Silicon) accelerated 2–4x by a 48M-parameter speculative draft model66; developer reports on iOS 27 note an expanded 8,192-token on-device window, system Vision OCR/Spotlight tools, and a 32,000-token Private Cloud Compute reasoning tier free for apps under 2 million first-time downloads67; and a practitioner benchmark reports roughly 1 second per structured receipt extraction locally42. Because on-device models require Apple Intelligence hardware (iPhone 15 Pro+ / M-series), enforce non-disableable default safety guardrails that can trigger false positives, and lack broad world knowledge, production mobile apps should pair runtime availability checks and graceful fallbacks with hybrid routing42.

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*Execution Tier\*\* | \*\*Model / Context Specs\*\* | \*\*Marginal Cost\*\* | \*\*Latency & Privacy\*\* | \*\*Best-Fit Production Workloads\*\* |
| \*\*On-Device (Apple Foundation Models)\*\* | \\\~3B 2-bit QAT (AFM 3 Core); 4,096 tok (official iOS 26 docs) / 8,192 tok (dev reports, iOS 27)61 | \*\*$0\*\* per token (fixed upfront engineering & fallback cost)57 | \\\~1s local typed extraction (blog benchmark); zero network hop; data stays on device42 | Receipt/form extraction (@Generable), tagging, short summaries, intent routing, offline health/finance privacy features42 |
| \*\*Apple Private Cloud Compute\*\* | Larger Apple reasoning model; 32,000-token context (dev reports)67 | \*\*$0 cloud API cost\*\* (WWDC26; dev reports cite \\\<2M first-time downloads cap)62 | Network round-trip; Apple Private Cloud Compute isolation62 | Multi-hop reasoning, local context overflow, mid-tier planning within Apple ecosystem67 |
| \*\*Frontier Cloud APIs (Anthropic / OpenAI / Gemini)\*\* | Frontier & distilled models; 100k–1M+ context windows48 | Scales linearly per token (0.05–10/M input; cuttable 80%+ via caching/routing)70 | Network + TTFT latency; third-party retention/DPA compliance required57 | Complex coding, long contracts, broad world knowledge, web-search agents, Android/web parity42 |

## **Production AI Evals and Cost-Optimization Playbook**

Reliability and unit economics decide whether an AI feature scales profitably. In LangChain's June 2026 survey, teams running agents in production evaluated at substantially higher rates than stalled projects, yet observability (89%) still far outstripped offline evaluation (52%) and production evaluation (37%)9. At the same time, naive agent loops that resend monolithic prompts and dozens of tool definitions on every turn create quadratic input growth that can push launch bills 10x above initial estimates1.

### **Error Analysis First: The Eval-Driven Development (EDD) Loop**

Practitioner methodologies from Hamel Husain, Shreya Shankar, and Eugene Yan frame product evaluations as a disciplined scientific loop—**Eval-Driven Development (EDD)**—rather than chasing generic model leaderboards76:

1.  **Distinguish Benchmarks From Product Evals:** General benchmarks (GPQA Diamond, Terminal-Bench, MMLU) compare base models on shared tasks; they do not measure whether your system handles your domain schemas, tools, or user workflows76.
2.  **Conduct Manual Open Coding First ("Look at the Data"):** Assign one domain-expert quality owner ("benevolent dictator") to spend 30 minutes manually reviewing 20–50 raw outputs after every major change76. Never delegate initial open coding of 30–50 traces to an LLM—reading raw traces builds intuition and surfaces failure modes automated tools miss76.
3.  **Use LLMs Only for First-Pass Axial Coding:** After manually open coding 30–50 traces, prompt an LLM to cluster raw notes into candidate failure categories, then manually audit every grouping so distinct root causes (e.g., a post-login crash versus slow login latency) are never merged76.
4.  **Fix Simple Bugs Immediately:** When trace review exposes missing prompt instructions (formatting, length) or straightforward code defects, fix them directly before building automated judge infrastructure around them76.
5.  **Build Balanced, Isolated Regression Suites:** Convert persistent failure modes into balanced datasets (targeting roughly 50:50 pass/fail splits plus balanced positive/negative tool-trigger cases to catch under-triggering and over-triggering), running every trial inside an isolated clean environment4.

### **The 3-Tier Evaluation Pipeline**

Anthropic's agent evaluation framework and practitioner literature prescribe a strict three-tier grading hierarchy—evaluating both the **transcript** (tool calls, turns, tokens) and the **final environment outcome** across multiple trials per task to account for LLM stochasticity4. (Note: while multi-trial pass consistency is central to agent evaluation, explicit mathematical definitions contrasting pass@k and pass^k did not appear in the browsed Anthropic evaluation guide4.)

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*Eval Tier\*\* | \*\*Grader Mechanism\*\* | \*\*Run Cadence\*\* | \*\*Strengths & Rules\*\* | \*\*Pitfalls to Avoid\*\* |
| \*\*Tier 1: Deterministic Code Graders\*\* | Regex, Zod/Pydantic validation, unit tests, DB state queries, tool-arg & turn-count checks4 | Every PR / CI commit (100% automated) | Fast, cheap, objective, reproducible; \*\*grade final environment outcomes\*\*, not rigid step-by-step tool paths4 | Overly brittle exact-string assertions that penalize valid creative agent solutions4 |
| \*\*Tier 2: Calibrated Binary LLM-as-a-Judge\*\* | Binary \*\*Pass / Fail\*\* classifier with CoT rubric & few-shot reference triplets76 | Pre-release offline regression + sampled live traffic | Captures nuance (faithfulness, empathy, grounding); validate against hand-labeled golden sets via Precision, Recall (TPR), F1, and \*\*Cohen's κ\*\* (0.41–0.60 = moderate; aim to match human-human agreement)76 | Using 1–5 Likert scales (less reliable than binary labels)81; skipping judge validation against human labels ("Who Validates the Validators?")76 |
| \*\*Tier 3: Human SME Review & Red-Teaming\*\* | Expert trace review, blind A/B tests, adversarial prompt-injection testing4 | Weekly spot-checks & major launches | Gold standard for calibrating Tier 2 judges, updating criteria as user behavior shifts, and testing OWASP LLM01 exploits4 | Treating human review as a one-time pre-launch sign-off instead of an ongoing loop76 |

Note that while Hamel Husain and Shreya Shankar's FAQ points to dedicated sub-sections for full statistical calibration formulas (TPR/TNR and Cohen's κ), the core operational workflow is established across their guide and Eugene Yan's AlignEval methodology: prototype the binary judge prompt on a frontier model, validate it against a human-labeled dev/test split using Precision, Recall, F1, and Cohen's κ, and only then distill to a cheaper judge model or lightweight classifier (logistic regression/BERT) if alignment holds76. Match evaluation tooling to team architecture: **Braintrust** (offline evals + production tracing + autoevals, highlighted in indie accuracy case studies1), **Inspect** (UK AI Security Institute's MIT-licensed Python harness—dataset + solver + scorer—for sandboxed multi-agent evals82), **LangSmith / Align Evals** (human-vs-LLM alignment UI4), **Langfuse** (open-source self-hosted for data residency4), **Arize Phoenix/AX**, **Harbor** (containerized cloud agent evals4), or Apple's Swift **Evaluations framework** for on-device features62.

### **Cutting LLM Inference Costs by 50–82.5%**

Practitioner production teardowns (such as Chris Raroque's 80% cost cut on Ellie1) and late-2026 provider pricing structures demonstrate that **prompt caching, dynamic tool/prompt trimming, and tiered model routing** compound to slash agent inference spend by over 80%1. To show the exact unit-economics method, consider an illustrative 10-turn multi-tool agent session modeled at late-2026 Anthropic API list rates (Sonnet 4.6 at $3.00/M input, $15.00/M output; Haiku 4.5 at $1.00/M input, modeled at $5.00/M output): a 20,000-token baseline static prefix plus 4,000 average dynamic input tokens and 600 output tokens per turn costs $0.720 input + $0.090 output = **$0.810/session** uncached. Enabling 5-minute prompt caching (1 write at 1.25x = $3.75/M + 9 reads at 0.1x = $0.30/M on the 20k prefix) cuts input to $0.249 (**58.1%** total savings); trimming the static prefix dynamically from 20k to 6k tokens cuts total cost to $0.2487 (**69.3%** savings); and routing 75% of routine turns to Haiku 4.5 (7.5 turns) and 25% of complex turns to Sonnet 4.6 (2.5 turns) drops total cost to **$0.1416/session** (**82.5%** total reduction)69.

Apply four engineering levers in priority order to capture these savings in production:

1.  **Enforce Prefix Caching Order and Exact TTL Math:** In 2026, both Anthropic and OpenAI flagships discount cached reads by 90% (0.1x)—with newer tiers reaching 95% off (gpt-6.1-sol, gpt-6.1-terra) and 97.5% off (Claude Fable 5.1 / Mythos 5.1)69. Because caching operates strictly from the start of the prompt forward, render blocks in a fixed static-to-dynamic hierarchy: **tools → system → messages**48. Placing a volatile timestamp, session ID, or user string ahead of static instructions invalidates every downstream token—turning an 80% discount into a +25% write-fee surcharge on Anthropic's 5-minute cache84. Match TTL to request cadence: Anthropic's 5-minute write (1.25x) refreshes at the 0.1x read price on every hit (measured from request start) and beats uncached input on Call 2 (1.35x vs. 2.0x); reserve the 1-hour write (2.0x, breaking even on Call 3) for traffic with 5-to-60-minute gaps or concurrent batch jobs where caching stacks with batch discounts71. Verify minimum cacheable prefix floors (512 to 4,096 tokens depending on model generation—not monotonic with model size) and audit live hit rates via response usage fields (cache\_creation\_input\_tokens, cache\_read\_input\_tokens, cached\_tokens), never intuition69.
2.  **Load Tools and System Prompts Dynamically:** Activate domain tool schemas on demand under an LRU cap so the tool prefix stays warm during domain turns without imposing a permanent 40-tool tax across unrelated requests1.
3.  **Route by Complexity Across a Model Gateway:** Route triage, extraction, and short formatting turns to small models (Haiku 4.5, gpt-6.1-terra, gpt-6-luna) or $0 on-device Apple Foundation Models, reserving frontier models for multi-step reasoning1. Within the modeled stack above, caching and prefix trimming leave output token spend unchanged (0.090/session),whereasmodelroutingcutsoutputspendinhalf(0.045/session)73. Abstract providers behind **Vercel AI Gateway** (zero token markup, automatic cross-provider fallback, OIDC authentication) or LiteLLM so model routing changes require configuration edits rather than SDK rewrites86.
4.  **Use Blocking Input Guardrails and Hard Step Caps:** On public or abuse-prone endpoints, configure blocking input guardrails (run\_in\_parallel=False in OpenAI Agents SDK) so off-topic or adversarial inputs halt before invoking expensive frontier models, and cap loops with explicit max\_turns or Vercel AI SDK 7's stopWhen: isStepCount(n)13.

  

|  |  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: | :-: |
| \*\*Provider & Model (Late-2026 Published Rates)\*\* | \*\*Base Input (/1M)\*\* | \*\*Output (/1M)\*\* | \*\*Cache Read Multiplier / Rate\*\* | \*\*Cache Write Tier\*\* | \*\*Min Prefix & Activation\*\* |
| \*\*Anthropic Claude Sonnet 5\*\*71 | $2.00 | $10.00 | 0.1x ($0.20/M, 90% off) | 1.25x (5m) / 2.0x (1h) | 1,024 tok; explicit cache\\\_control (up to 4) or auto69 |
| \*\*Anthropic Claude Sonnet 4.6\*\*69 | $3.00 | $15.00 | 0.1x ($0.30/M, 90% off) | 1.25x (5m) / 2.0x (1h) | 1,024 tok; refreshes at read rate on hit69 |
| \*\*Anthropic Claude Haiku 4.5\*\*71 | $1.00 | $5.00\\\* | 0.1x ($0.10/M, 90% off) | 1.25x (5m) / 2.0x (1h) | 4,096 tok (higher floor than Sonnet 5)72 |
| \*\*Anthropic Claude Opus 5 / Fable 5.1\*\*71 | $5.00 / $10.00\\\* | — | 0.1x / \*\*0.025x\*\* (97.5% off on Fable 5.1) | 1.25x (5m) / 2.0x (1h) | 512 tok72 |
| \*\*OpenAI GPT-5.5\*\*69 | $5.00 | — | 0.1x ($0.50/M, 90% off) | \*\*1.0x (no write fee)\*\* | 1,024 tok; automatic prefix + prompt\\\_cache\\\_key69 |
| \*\*OpenAI GPT-6-astra\*\*70 | $5.00 | $25.00 | 0.1x ($0.50/M, 90% off) | 1.25x (6.25,30m)/2.5x(12.50, 12h) | Official OpenAI GPT-6 tiered write pricing70 |
| \*\*OpenAI GPT-6.1-sol\*\*70 | $1.00 | $5.00 | \*\*0.05x\*\* ($0.05/M, 95% off) | 1.25x (1.25,30m)/2.5x(2.50, 12h) | High-volume agent tier70 |
| \*\*OpenAI GPT-6.1-terra / GPT-6-luna\*\*70 | $0.50 / $0.05 | $2.50 / $0.25 | \*\*0.05x\*\* (0.025)/0.1x(0.005) | 1.25x (30m) / 2.5x (12h) | Low-cost routing & guardrail tier70 |

\*Notes: Pricing reflects late-2026 provider schedules (Anthropic rates captured Aug–Nov 2026 via Tensormesh/Technspire71; OpenAI GPT-6 rates from official OpenAI pricing docs70, noting the shift from no write fee on GPT-5.5 to 30m/12h write tiers on GPT-6). Claude Fable 5 base input is listed at $10/M72 while Fable 5.1/Mythos 5.1 read at 0.025x71; Haiku 4.5 output ($5.00/M) reflects the rate used in the worked model72. Re-verify live pricing pages before production budgeting71.

## **AI UX and Production Security Hardening Checklist**

High-velocity vibe coding routinely ships two failure modes into production: generic chatbot interfaces that induce either abandonment or uncalibrated overreliance, and permissive backend/LLM boundaries that expose user databases or allow indirect prompt injections to exfiltrate private data1. Treat all three checklists below as mandatory pre-launch sign-off criteria.

### **Part A: AI-Native UX and Calibrated Trust Checklist**

Generic chat boxes recreate 1980s command-line friction—confronting users with a blank blinking cursor requiring 30–60 seconds of typing to express intent1. At the same time, recent HCI research cautions that adding naive explanations or confidence scores can **increase perceived trust while degrading calibration accuracy**, leaving users prone to uncritical overreliance90. Synthesizing **Shape of AI**, **Microsoft's 18 HAX Guidelines**, **Google PAIR**, **Apple's Generative AI HIG**, and **UX Pickle's 28-item Agentic UX Checklist** yields the following ship checklist5:

  - \[ \] **Eliminate the Blank Prompt Box (Wayfinders & Embedded Controls):** Replace blank text boxes with curated starter chips, example galleries, structured 3-field forms, inline contextual action chips (e.g., Summarise/Translate), and progressive disclosure (e.g., Suno's Simple vs. Advanced modes)1. Prioritize multimodal and voice-first inputs with chat as the fallback1.
  - \[ \] **Mask Latency With Streaming and Post-Generation Tuners:** Stream text word-by-word (streamText) or typed structs field-by-field (@Generable PartiallyGenerated), and provide **Tuners** (sliders, tone pills, regenerate, variations) so users iterate without rewriting prompts65.
  - \[ \] **Calibrate Trust With Grounding, Attribution, and Cognitive Forcing Functions:** Attach clickable citations to factual claims, clearly disclose AI-authored content and actions (Apple HIG; EU AI Act Article 50(1)), provide non-AI fallbacks when models are unavailable or opted out, and use **epistemic friction** (editable drafts, diffs, or non-advisory prompts) rather than bare confidence badges in high-stakes decisions5.
  - \[ \] **Enforce Editable Plans, Exact Previews, and Risk-Tiered Confirmation Gates:** Present editable multi-step plans before execution and disambiguate uncertain inputs instead of guessing (Microsoft HAX G10)5. Require explicit approval with a **full exact-action preview** (recipients, message body, amounts—never just a summary), safest default option, and external-impact flags before destructive, costly, or third-party actions, while restricting interruptions to high-risk actions to prevent reflex-approval fatigue5.
  - \[ \] **Guarantee Runtime Visibility, Immediate Halt, and Multi-Step Recovery:** Display always-visible agent status (including background jobs), immediate Pause/Stop buttons, graceful human takeover on failure (Google PAIR), contextual Undo inside activity logs/notifications, short send-delay windows for irreversible sends, full multi-step rollback, and a causal activity log linking every action to its triggering prompt (HAX G9, G11)5.
  - \[ \] **Anchor Generative UIs in Structured State:** For runtime-generated interfaces, ground generation in explicit task-driven data models or Finite State Machines (FSMs) and surface intermediate customization layers ("Gradual Generation") rather than opaque one-shot screens98.

### **Part B: Backend, Database RLS, and Abuse Hardening (Supabase & Firebase)**

AI coding assistants frequently emit wide-open "quick-start" rules to resolve early permission errors, silently exposing production tables to any anonymous or authenticated caller1.

Supabase PostgreSQL RLS Audit3:

  - \[ \] **Ban Naked RLS and Blanket using (true) Policies:** Never rely on the dashboard "RLS enabled" badge alone, and replace any using (true) or bare auth.role() = 'authenticated' policy with strict owner matching:  
    SQL  
    create policy "read own invoices" on public.invoices  
      for select using ((select auth.uid()) = user\_id);  
      
  - \[ \] **Require Matching WITH CHECK on INSERT and UPDATE:** Without with check, an authenticated user can reassign user\_id on their own row to overwrite or inject data under another user's ID:  
    SQL  
    create policy "update own invoices" on public.invoices  
      for update  
      using ((select auth.uid()) = user\_id)  
      with check ((select auth.uid()) = user\_id);  
      
  - \[ \] **Never Authorize via user\_metadata:** Browsers can directly modify user\_metadata; checking user\_metadata.role = 'admin' enables trivial self-promotion. Store roles exclusively in backend-controlled app\_metadata or a write-protected roles table.
  - \[ \] **Set security\_invoker = true on All Views (Postgres 15+):** Standard views execute with the view owner's permissions and silently bypass caller RLS:  
    SQL  
    create view public.invoice\_totals  
      with (security\_invoker = true) as  
      select user\_id, sum(amount) as total from public.invoices group by user\_id;  
      
  - \[ \] **Lock Down security definer Functions and service\_role Keys:** Every security definer function must validate auth.uid() explicitly and sit outside API-exposed schemas unless intentionally callable. Keep service\_role keys strictly server-side.
  - \[ \] **Pass the Two-User Cross-Account Penetration Test:** Register User 1 and User 2; authenticate as User 2 and attempt SELECT, INSERT, UPDATE, and DELETE on User 1's rows both via the app UI and via direct REST/GraphQL requests using the public anon key.

Firebase (Firestore, RTDB, Cloud Storage) Audit38:

  - \[ \] **Start Deny-by-Default and Ban Wildcards:** Begin Firestore rules with rules\_version = '2'; and no default allow. Audit rules for if true, date-only request.time expressions, and permissive {document=\*\*} wildcards.
  - \[ \] **Verify Ownership and Schema, Not Mere Sign-In:** Because anyone (including anonymous auth users) can pass request.auth \!= null, enforce request.auth \!= null && request.auth.uid == userId (or resource.data.author\_id), split write into create/update/delete, validate field keys/sizes with hasOnly(), and restrict admin collections to custom claims (request.auth.token.admin == true).
  - \[ \] **Harden RTDB Cascades and Cloud Storage:** Remember RTDB .read: true / .write: true on parent nodes cascades permanently to all descendants; reject unknown fields with "$other": { ".validate": false }. Enforce separate Cloud Storage rules validating owner, MIME type, and file size.
  - \[ \] **Restrict Public API Keys, Enable App Check, and Scan Bundles:** In Google Cloud Console, lock the public Firebase API key to your domain and Firebase APIs only—**never** allowlist the Generative Language / Gemini API on a public client key. Enable App Check, scan client bundles for private key material (grep -rnE "BEGIN PRIVATE KEY|private\_key|client\_email" dist/ build/ src/), and test rules with @firebase/rules-unit-testing / Emulator Suite prior to deploy.

API Key Isolation, Rate Limiting, and Spend-Cap Audit1:

  - \[ \] **Enforce Four-Layer Bill-Bankruptcy Protection:** Layer Edge WAF → Proxy → Route Handler per-user/per-key rate limits and token quotas (store fast rate-limit counters in an eventually consistent store like Redis, but deduct paid credits in a strongly consistent datastore) → Provider hard budget caps, real-time spike alerts, and a kill switch87.
  - \[ \] **Use Short-Lived Credentials and Execution Bounds:** Prefer OIDC or credential-brokered short-lived tokens (e.g., Vercel OIDC) over static long-lived secrets, and enforce strict timeouts, output token caps, and max\_turns / stopWhen: isStepCount(n) on every agent loop13.

### **Part C: OWASP LLM Guardrails and Defeating Prompt Injection**

Prompt injection (**OWASP LLM01:2025 & LLM01:2026**) is a structural vulnerability inherent to concatenating instructions and untrusted text into a single token stream: a stronger system prompt may reduce attack success rates modestly, but it **never creates a security boundary**16. Real-world breaches—including GitHub Copilot remote code execution (CVE-2025-53773) and data exfiltration exploits against Microsoft 365 Copilot, Slack, and GitHub's official MCP server—demonstrate that even high model resistance fails against persistent attackers16. Moreover, a June 2026 arXiv study demonstrated that observation-level prompt-injection classifiers fail against adaptive attacks using lexical camouflage (rewriting imperative directives as passive noun phrases)107.

Enforce four architectural guardrails across production agents and local coding environments:

  - \[ \] **Break Simon Willison's Lethal Trifecta at the Session Level:** Audit the combined capabilities across *all* connected MCP servers and tools before launch; never grant one agent session simultaneous (1) **Private Data Access**, (2) **Untrusted Content Exposure**, and (3) **External Communication**29. Strip rendered Markdown images and restrict outbound URLs to an allowlist so hidden image fetches cannot silently exfiltrate context29.
  - \[ \] **Deploy CaMeL Dual-LLM & Capability Enforcement for Untrusted-Data Agents:** Based on Google DeepMind and ETH Zurich's **CaMeL** architecture (arXiv:2503.18813), derive the control-flow plan strictly from the trusted user prompt inside a **Privileged LLM**, isolate untrusted text parsing inside a tool-less **Quarantined LLM** returning typed fields and risk tags only, and check provenance capability policies in deterministic code before every tool invocation109. On AgentDojo, CaMeL solved 77% of tasks (vs. 84% undefended) with provable security over tracked data flows given explicit policies, at \~2.7–2.8x token overhead17.
  - \[ \] **Sandbox Autonomous Coding Agents at the OS Level (NVIDIA AI Red Team Jan 2026 Guidance):** Run coding and computer-use agents inside containers or VMs rather than a developer's full shell session; block network egress except allowlisted domains; enforce active-workspace write boundaries at the OS level (macOS Seatbelt, Linux Bubblewrap, Docker—subprocesses bypass application checks); forbid writes to agent configuration files from inside the sandbox; and start with an empty environment injecting only short-lived, task-scoped credentials29.
  - \[ \] **Map Controls Across OWASP Top 10 for LLMs (2025 → August 2026) and Agentic ASI01–ASI10:** Account for OWASP's August 2026 reprioritization—where **Excessive Agency** rose from \#6 to **LLM03:2026** and **Unbounded Consumption** rose from \#10 to **LLM06:2026**, complemented by OWASP's Agentic Top 10 (ASI01 Agent Goal Hijack through ASI10 Rogue Agents)112.

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*OWASP 2025 ID\*\* | \*\*OWASP 2026 ID & Shift\*\* | \*\*Mandatory Engineering Control\*\* |
| \*\*LLM01:2025\*\* Prompt Injection | \*\*LLM01:2026\*\* (\\\#1, adds cross-modal) | Break Lethal Trifecta; segregate untrusted content (CaMeL); require human approval for high-risk actions after reading untrusted data5 |
| \*\*LLM02:2025\*\* Sensitive Info Disclosure | \*\*LLM02:2026\*\* (\\\#2) | Filter data by caller permissions \*before\* retrieval/inference; scrub PII from logs and outputs39 |
| \*\*LLM06:2025\*\* Excessive Agency | \*\*LLM03:2026\*\* (up 3 spots) | Minimal scoped tools; execute strictly under signed-in user permissions; attach tool-level guardrails (ToolInputGuardrail) and human confirmation on write/delete5 |
| \*\*LLM03:2025\*\* Supply Chain | \*\*LLM04:2026\*\* (down 1) | Pin MCP servers, SKILL.md SHA-256 digests, and models; maintain AI-BOM; verify provenance24 |
| \*\*LLM04:2025\*\* Data & Model Poisoning | \*\*LLM05:2026\*\* (down 1, adds fine-tuning) | Quarantine unverified inputs; version datasets; run post-training evals104 |
| \*\*LLM10:2025\*\* Unbounded Consumption | \*\*LLM06:2026\*\* (up 4 spots) | Per-identity quotas, token caps, max\\\_turns / stopWhen bounds, real-time budget alerts, kill switch13 |
| \*\*LLM09:2025\*\* Misinformation | \*\*LLM07:2026\*\* (up 2) | Retrieval grounding, clickable citations, binary factuality evals, human review for high-stakes outputs80 |
| \*\*LLM07:2025\*\* System Prompt Leakage | \*\*LLM08:2026\*\* Hidden Context Exposure | Store zero secrets or auth rules in prompts; enforce policy in code; reject user-injected system messages (AI SDK 7 default)13 |
| \*\*LLM08:2025\*\* Vector & Embedding Weaknesses | \*\*LLM09:2026\*\* (down 1) | Permission-aware RAG retrieval, source authentication, defense against retriever trigger poisoning16 |
| \*\*LLM05:2025\*\* Improper Output Handling | \*\*LLM10:2026\*\* (down 5, adds unsafe AI code) | Treat LLM output as untrusted input; parameterized SQL; context-aware HTML/Markdown encoding; strict CSP headers112 |

## **Gap-Fill Discoveries and Blind-Spot Audit**

Auditing the attached seed catalog (05-ai-vibe-coding-agents.md) against late-2026 engineering practice uncovered four critical blind spots: (1) **official protocol and SDK breaking changes** (MCP 2026-07-28 + Skills over MCP + WebMCP, Claude Agent SDK rename, OpenAI Agents SDK tool guardrails, Vercel AI SDK 7 deprecations, and Apple Foundation Models on-device specs); (2) **unit-economics and structured-output mechanics** (prompt caching prefix/TTL break-even math, cache-aware compaction, and cross-provider JSON Schema portability); (3) **peer-reviewed security, coding-agent failure, and HCI trust-calibration literature** (CaMeL, SWE-bench over-editing and termination lag, adaptive injection evasion, and overreliance under naive confidence cues); and (4) **CI/CD guardrails for AI-generated PRs and Firebase security checklists**.

### **Official 2025–2026 Specifications and SDK Documentation**

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Source / Organization\*\* | \*\*Title & Clickable URL\*\* | \*\*Key Discovery Missing From Seed Catalog\*\* |
| \*\*Model Context Protocol\*\* | \[MCP Architecture Overview (2026-07-28)\](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) & \[2025-11-25 Spec\](https://modelcontextprotocol.io/specification/2025-11-25) | Stateless JSON-RPC 2.0 \\\_meta capability headers, server primitives (Tools, Resources, Prompts), client primitives (Sampling, Roots, Elicitation), OIDC auth, and Agentic AI Foundation (Linux Foundation) governance27. |
| \*\*Anthropic / MCP Ecosystem\*\* | \[Anthropic Agent Skills Overview\](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) & \[MCP, Skills over MCP & WebMCP Explained (Dec 2026)\](https://www.thevibecompany.co/en/resources/articles/mcp-skills-webmcp-explained) | Official SKILL.md frontmatter contract, Nov 24, 2026 Skills-over-MCP beta with SHA-256 resource manifests, and browser \*\*WebMCP\*\* (document.modelContext.registerTool)23. |
| \*\*Claude Agent SDK Migration\*\* | \[Claude Agent SDK Developer Guide\](https://thomas-wiegold.com/blog/claude-agent-sdk-guide/) | Documents the Sept 29, 2025 rename (claude-code-sdk → claude-agent-sdk), minimal default system prompt trap, and settingSources: \\\[\\\] requirement for clean production deployments45. |
| \*\*OpenAI\*\* | \[OpenAI Agents SDK Python Docs\](https://openai.github.io/openai-agents-python/) & \[Guardrails Reference\](https://openai.github.io/openai-agents-python/guardrails/) | Production successor to Swarm: typed handoff(), Agent.as\\\_tool(), parallel vs. blocking (run\\\_in\\\_parallel=False) input/output/\*\*tool guardrails\*\*, SandboxAgent, native MCP, and gpt-realtime-2.114. |
| \*\*Apple Developer\*\* | \[Foundation Models Framework\](https://developer.apple.com/documentation/foundationmodels), \[Context Window Docs\](https://developer.apple.com/documentation/foundationmodels/managing-the-context-window), \[Runtime Performance\](https://developer.apple.com/documentation/foundationmodels/analyzing-the-runtime-performance-of-your-foundation-models-app), \[AFM 3 Research\](https://machinelearning.apple.com/research/introducing-third-generation-of-apple-foundation-models) & \[WWDC26 iOS Guide\](https://developer.apple.com/wwdc26/guides/ios/) | AFM 3 Core 3B on-device model, 4,096-token context window, @Generable streaming snapshots, Xcode Instruments token profiling, zero-API-cost Private Cloud Compute routing, and Swift Evaluations framework60. |
| \*\*Vercel\*\* | \[Startups on Vercel AI SDK (Dec 2026)\](https://vercel.com/kb/guide/startups-on-vercel-ai-sdk) & \[AI SDK 7 Migration Guide\](https://blog.codercops.com/blog/vercel-ai-sdk-2026) | AI SDK 7 (June 2026, Node 22+, ESM): deprecates generateObject → generateText + Output.object, replaces maxSteps → stopWhen: isStepCount(), renames system → instructions, rejects user-injected system messages by default, and routes through AI Gateway13. |
| \*\*OWASP GenAI Project\*\* | \[OWASP Top 10 for LLM Apps (Official)\](https://genai.owasp.org/llm-top-10/), \[2025 PDF\](https://owasp.github.io/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-v2025.pdf) & \[2025→2026 + Agentic ASI Mapping\](https://nhimg.org/owasp-top-10-for-llm-applications-guide) | Full 2025→2026 ranking shift (Excessive Agency to \\\#3, Unbounded Consumption to \\\#6) plus Agentic Top 10 (ASI01–ASI10) and MITRE ATLAS / NIST mappings112. |
| \*\*UK AISI (Inspect)\*\* | \[Inspect AI Evaluation Framework Overview\](https://ai-radar.aoe.com/evaluation/inspect/) | Publicly funded MIT open-source Python agent eval harness (dataset + solver + scorer) supporting sandboxed tool use and multi-agent testing82. |

### **Canonical AI Engineering Posts, Benchmarks, and Industry Reports**

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Author / Source\*\* | \*\*Title & Clickable URL\*\* | \*\*Key Discovery Missing From Seed Catalog\*\* |
| \*\*Simon Willison\*\* | \[The Lethal Trifecta for AI Agents (June 2025)\](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) | Canonical architectural threat model for agent exfiltration (Private Data + Untrusted Content + External Channel) and why cutting one leg outperforms prompt hardening89. |
| \*\*Andrej Karpathy (Summaries)\*\* | \[Karpathy's Software 3.0 Explained\](https://huggingface.co/blog/fdaudens/karpathy-software-3) & \[Context Window as RAM\](https://www.mindstudio.ai/blog/software-3-0-explained-karpathy-context-window-ram-model-weights-cpu) | Software 1.0 (code) → 2.0 (weights) → 3.0 (context/skills); framing LLMs as "fallible people spirits" and elevating rapid visual/code verification as the key developer skill7. |
| \*\*Eugene Yan\*\* | \[Evaluating LLM-Evaluators\](https://eugeneyan.com/writing/llm-evaluators), \[AlignEval\](https://eugeneyan.com/writing/aligneval) & \[Eval-Driven Development\](https://eugeneyan.com/writing/eval-process) | Binary over Likert judging, Cohen's κ calibration against human annotators, 50:50 balanced golden sets, and EDD as an iterative scientific workflow77. |
| \*\*LangChain\*\* | \[State of Agent Engineering (June 2026)\](https://www.langchain.com/state-of-agent-engineering) & \[Align Evals\](https://www.langchain.com/blog/introducing-align-evals) | Survey of 1,300+ builders: 57.3% in production, 89% observability vs. 52% offline evals, quality (32%) as top barrier, and multi-model routing as the production norm9. |
| \*\*Prompt Caching Economics\*\* | \[Anthropic Caching Pricing (Nov 2026)\](https://tensormesh.ai/learn/anthropic-prompt-caching-pricing/), \[Anthropic vs. OpenAI Cost Math\](https://ofox.ai/blog/prompt-caching-cost-math-anthropic-vs-openai-2026/), \[OpenAI API Pricing\](https://developers.openai.com/api/docs/pricing) & \[Cache-Aware Compaction\](https://octomind.run/blog/prompt-caching-explained) | Exact 2026 write/read multipliers (1.25x/2.0x vs. 0.1x/0.025x/0.05x), prefix invalidation traps, non-monotonic token floors, and cache-aware compaction math48. |
| \*\*Structured Outputs Matrix\*\* | \[Structured Outputs Across AI APIs (Oct 2026)\](https://www.developersdigest.tech/blog/structured-outputs-across-ai-apis-2026) | Empirical registry of 167 models (97 enforcing JSON Schema), portable cross-provider schema subset, and Claude GA output\\\_config.format migration49. |
| \*\*MCP vs. CLI Benchmarks\*\* | \[Scalekit MCP-vs-CLI Benchmark Repo\](https://github.com/scalekit-inc/mcp-vs-cli-benchmark), \[CircleCI Loop Analysis\](https://circleci.com/blog/mcp-vs-cli/) & \[Checkly Deferred-MCP Test (July 2026)\](https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/) | Quantifies 1.3x–80x eager MCP overhead alongside late-2026 deferred loading parity and inner-loop CLI vs. outer-loop MCP separation15. |
| \*\*CI/CD & Firebase Hardening\*\* | \[Anthropic Claude Code Security Review\](https://github.com/anthropics/claude-code-security-review), \[CodeRabbit Security\](https://www.coderabbit.ai/blog/introducing-coderabbit-security), \[Firebase Rules Guide\](https://checkvibe.dev/blog/firebase-security-rules-guide) & \[Firestore Checklist\](https://www.dreamlabs.pro/services/firestore-security-rules-checklist) | Advisory-to-blocking AI PR review rollout, PR prompt-injection warning, Harvard +35.7% PR volume / +1.99d merge delay estimate, and complete Firestore/RTDB/Storage/API-key checklists30. |

### **Peer-Reviewed AI Security, Coding-Agent, and HCI Papers**

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Authors / Venue\*\* | \*\*Paper & Clickable URL\*\* | \*\*Empirical Finding for SKILL.md\*\* |
| \*\*Debenedetti, Carlini, Tramèr et al. (DeepMind / ETH Zurich, 2025)\*\* | \[CaMeL: Defeating Prompt Injections by Design (arXiv:2503.18813)\](https://arxiv.org/abs/2503.18813) | Dual-LLM (Privileged + Quarantined) + capability-enforcing interpreter solves 77% of AgentDojo tasks (vs. 84% undefended) with provable security over tracked flows at \\\~2.7–2.8x tokens17. |
| \*\*cs.CR Adaptive Defense Study (June 2026)\*\* | \[Evaluating Agentic Prompt Injection Defenses Under Adaptive Attack (arXiv:2606.15441)\](https://arxiv.org/pdf/2606.15441) | Finds observation-level PI classifiers fail against lexical camouflage (passive noun phrases); alignment must be checked against the trusted user task107. |
| \*\*MDPI Information (2026)\*\* | \[Prompt Injection as Architectural Vulnerability & CVE-2025-53773 Analysis\](https://www.mdpi.com/2078-2489/17/1/54) | Documents real-world GitHub Copilot RCE (CVE-2025-53773), Slack indirect injection exfiltration, and persistent retriever-poisoning triggers16. |
| \*\*Microsoft Research (2026)\*\* | \[How Much Do Coding Agents Over-Edit and Why?\](https://www.microsoft.com/en-us/research/publication/how-much-do-coding-agents-over-edit-and-why-an-empirical-study-of-unneeded-edits-in-repository-level-agent-patches/) | On SWE-bench Verified, 11% of coding-agent patch units are unneeded and 89% of those unneeded edits alter behavior—justifying strict diff-minimization gates19. |
| \*\*SWE-sweep & Agent Trajectory Studies (2026)\*\* | \[SWE-sweep Autonomous Maintenance (arXiv:2611.35250)\](https://arxiv.org/html/2611.35250v1), \[Agent Misbehavior & Tool Constraints (arXiv:2610.18206)\](https://arxiv.org/html/2610.18206) & \[Termination Lag Summary\](https://aiweekly.co/alerts/coding-agents-solve-early-stop-late-on-swe-bench-paper) | Bug localization (not patching) is the primary bottleneck; agents over-act and skip reading dependencies unless tool interfaces constrain actions; 38–82% solve on edit \\\#1 yet undo fixes in 1–8% of runs during post-solution lag18. |
| \*\*Shankar, Hartmann, Parameswaran et al. (ACM UIST '24)\*\* | \[Who Validates the Validators? (arXiv:2404.12272)\](https://huggingface.co/papers/2404.12272) | Canonical HCI/ML paper establishing human-in-the-loop criteria alignment and why LLM-as-a-Judge prompts must be validated continuously against human labels79. |
| \*\*Cao, Jiang & Xia (CHI '25); Min et al. (2026); GenUI FSM & Malleable Probes\*\* | \[Generative & Malleable UIs (arXiv:2503.04084)\](https://arxiv.org/abs/2503.04084), \[Gradual Generation (arXiv:2601.17975)\](https://arxiv.org/html/2601.17975v1), \[FSM-Grounded GenUI (arXiv:2508.19227)\](https://arxiv.org/html/2508.19227v3) & \[Malleable Feature Agent (arXiv:2605.11149)\](https://arxiv.org/html/2605.11149v1) | Formalizes task-driven data models, FSM component state graphs, intermediate customization layers, and PR-backed user-authored feature lifecycles for Generative UI98. |
| \*\*Trust Calibration & Overreliance Studies (2026)\*\* | \[Twin Agents & Calibrated Relational Trust (arXiv:2605.19838)\](https://arxiv.org/html/2605.19838v1), \[Non-Advisory Socratic Trust Calibration (arXiv:2609.14818)\](https://arxiv.org/html/2609.14818v1) & \[Anticipatory Oversight (arXiv:2608.23642)\](https://arxiv.org/pdf/2608.23642) | Reports that naive explanations and confidence cues can increase perceived trust while degrading calibration accuracy; validates cognitive forcing functions and non-advisory constraints to preserve human agency90. |

### **Evidence Gaps and SKILL.md Compilation Blueprint**

Three items noted in the audit scope lacked full primary excerpts in publicly indexed sources and should be supplemented locally if needed: chapter-level text from Chip Huyen's *AI Engineering* (referenced in evaluation notes121), detailed retry-wrapper code from Jason Liu's *Instructor* library (cross-referenced alongside Pydantic structured outputs41), and formal pass@k vs. pass^k formulas (not present in the browsed Anthropic evaluation guide4). When compiling this knowledge base into .claude/skills/, split it into four focused, lazy-loaded folders—vibe-coding-sop/SKILL.md, agent-context-arch/SKILL.md, ai-evals-cost-opt/SKILL.md, and ai-ux-security-audit/SKILL.md—keeping each body under 1,500 words with crisp trigger descriptions and moving SQL RLS snippets, Firestore rules, and OWASP tables into on-demand references/ files24.

#### **Works cited**

1.  05\_Ai\_Vibe\_Coding\_Agents.md
2.  <https://www.anthropic.com/research/building-effective-agents>
3.  <https://www.devoun.com/blog/supabase-rls-mistakes-ai-built-apps/>
4.  <https://www.anthropic.com/research/demystifying-evals-for-ai-agents>
5.  <https://uxpickle.com/downloads/agentic-ai-ux-checklist.pdf>
6.  <https://code.claude.com/docs/en/best-practices>
7.  Why Karpathy Says the Context Window Is Your New RAM, <https://www.mindstudio.ai/blog/software-3-0-explained-karpathy-context-window-ram-model-weights-cpu>
8.  What's Software 3.0? (Spoiler: You're Already Using It) - Hugging Face, <https://huggingface.co/blog/fdaudens/karpathy-software-3>
9.  State of Agent Engineering - LangChain, <https://www.langchain.com/state-of-agent-engineering>
10. AI agent statistics for 2026: Adoption, spend and the work agents do, <https://trydock.ai/blog/ai-agent-statistics>
11. AI Agent Adoption Statistics 2026 - Prefactor, <https://prefactor.tech/learn/ai-agent-adoption-statistics>
12. Autonomous AI Agents: Definition, Architecture & Examples - Gamut, <https://www.gamut.so/blog/autonomous-ai-agents>
13. Vercel AI SDK 7: Streaming, Tool Calls, and Agents in Code, <https://blog.codercops.com/blog/vercel-ai-sdk-2026>
14. OpenAI Agents SDK guide to tools, handoffs, and sandboxes | Blaxel, <https://blaxel.ai/blog/openai-agents-sdk-guide>
15. MCP vs CLI: Are CLIs Really More Token-Efficient? - Checkly, <https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/>
16. Prompt Injection Attacks in Large Language Models and AI Agent, <https://www.mdpi.com/2078-2489/17/1/54>
17. \[2503.18813\] Defeating Prompt Injections by Design - arXiv, <https://arxiv.org/abs/2503.18813>
18. SWE-sweep: Can Agents Autonomously Find and Fix Bugs? - arXiv, <https://arxiv.org/html/2611.35250v1>
19. How Much Do Coding Agents Over-Edit, and Why? An Empirical, <https://www.microsoft.com/en-us/research/publication/how-much-do-coding-agents-over-edit-and-why-an-empirical-study-of-unneeded-edits-in-repository-level-agent-patches/>
20. Coding Agents Solve Early, Stop Late on SWE-bench: Paper - AI News, <https://aiweekly.co/alerts/coding-agents-solve-early-stop-late-on-swe-bench-paper>
21. SWE-Misbehavior: Benchmarking and Mitigating Boundary ... - arXiv, <https://arxiv.org/html/2610.18206>
22. <https://www.anthropic.com/research/effective-context-engineering-for-ai-agents>
23. Agent Skills - Claude Platform Docs, <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview>
24. Claude Code Skills in 2026: The Complete Guide (vs Hooks, vs, <https://www.totalum.app/blog/claude-code-skills-totalum>
25. Claude Skills vs MCP vs Projects: Which One Should You Use?, <https://www.rabinarayanpatra.com/blogs/claude-skills-vs-mcp-vs-projects>
26. Your coding agent spends 26000 tokens before it reads your prompt, <https://blocks.ai/blog/mcp-vs-cli-context-window-cost>
27. MCP vs CLI for AI Agents: Which One Should You Use in 2026?, <https://www.firecrawl.dev/blog/mcp-vs-cli>
28. MCP vs. CLI for AI-native development - CircleCI, <https://circleci.com/blog/mcp-vs-cli/>
29. Agent security and the lethal trifecta - GitHub, <https://github.com/handbook-academy/engineering-handbook/blob/main/content/ai-eng/part-9-security-and-governance/01-agent-security-and-the-lethal-trifecta.md>
30. Introducing CodeRabbit Security, <https://www.coderabbit.ai/blog/introducing-coderabbit-security>
31. awesome-claude-code-and-skills/readme.md at main - GitHub, <https://github.com/GetBindu/awesome-claude-code-and-skills/blob/main/readme.md>
32. AI security code review: Improve code security before merge, <https://www.coderabbit.ai/guides/ai-security-code-review>
33. Best CodeRabbit Alternatives for AI Code Review, Code Quality, <https://blog.codacy.com/best-coderabbit-alternatives-2026>
34. Security Check: AI-Powered Security Reviews for PRs - Greptile, <https://www.greptile.com/security-check>
35. anthropics/claude-code-security-review: An AI-powered ... - GitHub, <https://github.com/anthropics/claude-code-security-review>
36. Best AI Code Review Tools for Security in 2025 - Corridor.dev, <https://corridor.dev/learn/ai-code-review-tools>
37. AI Code Review Tools in 2026: CodeRabbit vs Greptile vs Claude, <https://nisai.dev/guides/ai-code-review-tools-2026>
38. Firebase Security Rules: 8 Common Mistakes That Expose Your Data, <https://checkvibe.dev/blog/firebase-security-rules-guide>
39. <https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf>
40. What Is the Lethal Trifecta in AI Agent Security? - MindStudio, <https://www.mindstudio.ai/blog/lethal-trifecta-prompt-injection>
41. Structured Output Specification - Agentic Patterns, <https://agentic-patterns.com/patterns/structured-output-specification/>
42. Apple Foundation Models framework – Artificial intelligence, <https://webiano.digital/knowledge-base/artificial-intelligence/ai-frameworks-tools/apple-foundation-models-framework/>
43. OpenAI Agents SDK: Architecture, Handoffs & Guardrails - Botonomy, <https://www.botonomy.ai/blog/agentic-ai/open-ai-agents-sdk/>
44. Building Multi-Agents with OpenAI Agent SDK - Medium, <https://medium.com/@johnidouglasmarangon/building-multi-agents-with-openai-agent-sdk-8dd9ecfb7663>
45. Claude Agent SDK Guide: TypeScript & Python Examples, <https://thomas-wiegold.com/blog/claude-agent-sdk-guide/>
46. What Is the OpenAI Agents SDK? Handoffs Explained - AI/TLDR, <https://ai-tldr.dev/learn/agent-frameworks/provider-agent-sdks/what-is-openai-agents-sdk/>
47. OpenAI Agents SDK - GitHub Pages, <https://openai.github.io/openai-agents-python/>
48. Prompt Caching Explained: The 90% Discount Most Teams Never, <https://octomind.run/blog/prompt-caching-explained>
49. Structured Outputs Across AI APIs: OpenAI, Claude, Gemini (2026), <https://www.developersdigest.tech/blog/structured-outputs-across-ai-apis-2026>
50. MCP in 2026: what skills and WebMCP change for your agents, <https://www.thevibecompany.co/en/resources/articles/mcp-skills-webmcp-explained>
51. Claude Code Skills Now Come Over MCP. The New Hook Won't, <https://medium.com/@er.rajatlakhina/claude-code-skills-now-come-over-mcp-the-new-hook-wont-guard-them-6d42d68263f0>
52. Claude Code Skills: What They Are, How They Work, and When to, <https://blog.traversaal.ai/claude-code-skills-what-they-are-how-they-work-and-when-to-build-one/>
53. MCP vs CLI Tools: The Cost Comparison Every Developer Needs, <https://vensas.de/en/blog/mcp-vs-cli-cost-comparison>
54. scalekit-inc/mcp-vs-cli-benchmark - GitHub, <https://github.com/scalekit-inc/mcp-vs-cli-benchmark>
55. I measured MCP vs CLI token costs - the "MCP is dead ... - Reddit, <https://www.reddit.com/r/mcp/comments/1rv6jyj/i_measured_mcp_vs_cli_token_costs_the_mcp_is_dead/>
56. Model Context Protocol (MCP) 2026 Guide - Future AGI, <https://futureagi.com/blog/model-context-protocol-mcp-2025/>
57. On-Device AI vs Cloud AI: Cost, Privacy and Latency Compared, <https://www.llmhub.com.au/blog/on-device-ai-vs-cloud-ai-cost-privacy-latency>
58. On-Device AI vs Cloud AI: Choosing the Right Architecture - Venzpire, <https://venzpire.com/blog/on-device-ai-vs-cloud-ai/>
59. Cost and Latency Budgets for Mobile AI Features - InfoQ, <https://www.infoq.com/articles/mobile-ai-cost-latency-budgets/>
60. Foundation Models | Apple Developer Documentation, <https://developer.apple.com/documentation/foundationmodels>
61. Managing the context window | Apple Developer Documentation, <https://developer.apple.com/documentation/foundationmodels/managing-the-context-window>
62. WWDC26 iOS guide - Apple Developer, <https://developer.apple.com/wwdc26/guides/ios/>
63. Introducing the Third Generation of Apple's Foundation Models, <https://machinelearning.apple.com/research/introducing-third-generation-of-apple-foundation-models>
64. Analyzing the runtime performance of your Foundation Models app, <https://developer.apple.com/documentation/foundationmodels/analyzing-the-runtime-performance-of-your-foundation-models-app>
65. Exploring the Foundation Models framework - Create with Swift, <https://www.createwithswift.com/exploring-the-foundation-models-framework/>
66. GitHub - fguzman82/apple-foundation-model-analysis: Deep dive, <https://github.com/fguzman82/apple-foundation-model-analysis>
67. Apple's Foundation Models Framework: What Actually Runs on the, <https://medium.com/@iniyarajan/apples-foundation-models-framework-what-actually-runs-on-the-iphone-and-what-doesn-t-c9ae33ed03b1>
68. 10 Best Practices for the Apple Foundation Models Framework, <https://www.gamut.so/blog/apple-foundations-models-framework-10-best-practices-for-developing-ai-apps>
69. Anthropic vs OpenAI Prompt Caching 2026: Cost Math + 3 ... - Ofox, <https://ofox.ai/blog/prompt-caching-cost-math-anthropic-vs-openai-2026/>
70. Pricing | OpenAI API, <https://developers.openai.com/api/docs/pricing>
71. Anthropic Prompt Caching Pricing: The Full 2026 Breakdown, <https://tensormesh.ai/learn/anthropic-prompt-caching-pricing/>
72. Anthropic Claude prompt caching pricing: write, read, TTL math, <https://technspire.com/en/blog/anthropic-prompt-caching-pricing-mechanics>
73. [unknown\_url](http://docs.google.com/unknown_url)
74. Prompt Caching, Explained: The Line That Cuts Your AI Bill 90%, <https://www.risingtrends.co/blog/prompt-cache-explained>
75. Prompt Caching Explained: Why Repeated Tokens Cost 90% Less, <https://www.youtube.com/watch?v=p6IQ1S1g60Q>
76. <https://hamel.dev/blog/posts/evals-faq/>
77. AlignEval: Building an App to Make Evals Easy, Fun, and Automated, <https://eugeneyan.com/writing/aligneval>
78. An LLM-as-Judge Won't Save The Product—Fixing Your Process Will, <https://eugeneyan.com/writing/eval-process>
79. Who Validates the Validators? Aligning LLM-Assisted Evaluation of, <https://huggingface.co/papers/2404.12272>
80. Evaluating the Effectiveness of LLM-Evaluators (aka LLM-as-Judge), <https://eugeneyan.com/writing/llm-evaluators>
81. https://eugeneyan.com/writing/llm-evaluators/ · Issue \#85 ... - GitHub, <https://github.com/eugeneyan/eugeneyan-comments/issues/85>
82. Inspect (UK AISI) | Evaluation, Observability & Security, <https://ai-radar.aoe.com/evaluation/inspect/>
83. Introducing Align Evals: Streamlining LLM Application Evaluation, <https://www.langchain.com/blog/introducing-align-evals>
84. Anthropic prompt caching: token cost drops up to 90% | iMasters, <https://imasters.com/tecnologia/anthropic-prompt-caching-cuts-up-to-90-percent-cost-repeated-tokens-production>
85. Prompt caching - Claude Platform Docs, <https://platform.claude.com/docs/en/build-with-claude/prompt-caching>
86. Build your startup's AI product with the AI SDK - Vercel, <https://vercel.com/kb/guide/startups-on-vercel-ai-sdk>
87. Designing Prompt Caching, Tool Use, Structured Output, and Agents, <https://tomodahinata.com/en/blog/claude-api-ai-sdk-v6-production-ai-features>
88. Guardrails - OpenAI Agents SDK, <https://openai.github.io/openai-agents-python/guardrails/>
89. The lethal trifecta for AI agents: private data, untrusted content, and, <https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/>
90. Trust Calibration Through Non-Advisory Socratic Dialogue in ... - arXiv, <https://arxiv.org/html/2609.14818v1>
91. <https://darasoba.com/ai-design/>
92. From Role to Person: Trust Calibration Challenges in Twin Agents, <https://arxiv.org/html/2605.19838v1>
93. Guidelines for Human-AI Interaction - Microsoft HAX Toolkit, <https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/>
94. Generative AI | Apple Developer Documentation, <https://developer.apple.com/design/human-interface-guidelines/generative-ai>
95. The Shape of AI | UX Patterns for Artificial Intelligence Design, <https://www.shapeof.ai/>
96. UX Design for AI Products: Key Patterns | Studio Huncho, <https://studiohuncho.com/blog/ux-design-for-ai-products>
97. Tuesday, 28 July - Program - HCI International 2026, <https://2026.hci.international/tuesday>
98. Generative and Malleable User Interfaces with Generative ... - arXiv, <https://arxiv.org/html/2503.04084v1>
99. Gradual Generation of User Interfaces as a Design Method ... - arXiv, <https://arxiv.org/html/2601.17975v1>
100. Generative Interfaces for Language Models - arXiv, <https://arxiv.org/html/2508.19227v3>
101. Firebase Security Best Practices - Vibe App Scanner, <https://vibeappscanner.com/best-practices/firebase>
102. Firebase Security Best Practices: Rules, Keys, and Headers - ZeriFlow, <https://zeriflow.com/blog/firebase-security-best-practices>
103. Firestore and Cloud Storage Security Rules Checklist - DreamLabs, <https://www.dreamlabs.pro/services/firestore-security-rules-checklist>
104. The OWASP Top 10 for LLM Applications: A Complete Guide With, <https://medium.com/@umesh382.kushwaha/the-owasp-top-10-for-llm-applications-a-complete-guide-with-examples-use-cases-and-fixes-519fad871010>
105. OWASP Top 10 for LLM Applications (2025), Explained, <https://sheikhmujtaba.me/blog/owasp-top-10-for-llm-applications>
106. Why a Better System Prompt Won't Stop Prompt Injection, <https://www.devya.dev/blogs/prompt-injection-defenses-llm-features-field-notes>
107. Defending against Adaptive Prompt Injection Attacks via Reasoning, <https://arxiv.org/pdf/2606.15441>
108. What Is the Lethal Trifecta in AI Security? - Unihackers, <https://unihackers.com/glossary/lethal-trifecta>
109. Defeating Prompt Injections by Design - arXiv, <https://arxiv.org/html/2503.18813v2>
110. Defeating Prompt Injections by Design - Qurtoo, <https://qurtoo.com/papers/defeating-prompt-injections-by-design>
111. CaMeL: Google DeepMind's Prompt-Injection Defense Architecture, <https://ai-coding.wiselychen.com/en/camel-privileged-quarantined-agent/>
112. OWASP Top 10 for Large Language Model Applications (2025), <https://docs.modulos.ai/frameworks/owasp-top-10-llm>
113. OWASP Top 10 for LLM Applications Guide: 2025 and 2026, <https://nhimg.org/owasp-top-10-for-llm-applications-guide>
114. OWASP Top 10 for LLM Applications 2025, <https://owasp.github.io/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-v2025.pdf>
115. Architecture overview - What is the Model Context Protocol (MCP)?, <https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture>
116. Specification - What is the Model Context Protocol (MCP)?, <https://modelcontextprotocol.io/specification/2025-11-25>
117. What Is Model Context Protocol (MCP)? Complete Guide (2026), <https://code-b.dev/blog/model-context-protocol>
118. Best resources to learn LLM Evaluation (Evals) - Dantes.io, <https://dantes.io/subject/llm-evaluation>
119. A Design Probe of Malleable AI Interfaces - arXiv, <https://arxiv.org/html/2605.11149v1>
120. AI Agents Push Humans Out of the Loop - arXiv, <https://arxiv.org/pdf/2608.23642>
121. Notes on LLM Evaluation | Towards Data Science, <https://towardsdatascience.com/notes-on-llm-evaluation/>
122. Pydantic is STILL all you need: Jason Liu - YouTube, <https://www.youtube.com/watch?v=pZ4DIH2BVqg>