# Research and Development master prompts

A reusable workflow for you and your team across software, engineering, scientific, and business work. Start with a question, an idea, an existing project, data, a prototype, or work that failed. Choose the prompts the question needs.

The AI helps investigate, analyze, draft, and test within the authority you give it. You review consequential choices. Evidence records show what was examined, what happened, and what remains uncertain.

## Start here

1. For sustained work in a file-capable environment, create a project folder and keep its outputs separate from this library. A small chat task can use one compact note.
2. Open one AI conversation. Supply the project question and accessible inputs. A local path works only when that AI environment can read it; otherwise attach or paste the material.
3. If the next method is unclear, copy [01_research_director.md](01_research_director.md) from its divider onward. If you already know the task, choose a specialist below.
4. Add the starter below. The AI reads what you supplied, asks a few material questions, and proposes the smallest useful investigation.
5. Review the scope and consequential choices. Continue authorized work, save the outputs, and supply the latest versions when changing conversations or teammates.
6. Use [12_evidence_review_and_decision.md](12_evidence_review_and_decision.md) when the evidence needs challenge or a decision is due.

```text
We are working on:
[project, idea, problem, or research topic]

The question or decision is:
[what we need to learn or choose]

Here are the inputs you can inspect:
[files, links, data, protocol, screenshots, prior results, or none yet]

Constraints and settled decisions:
[resources, deadline, intended use, existing choices]

Work already authorized:
[for example: desk research and local analysis; describe actual authority]

Read the supplied inputs first. Ask only questions that affect the next step.
Propose a proportionate route, tell us what each step should produce,
and preserve the evidence and unresolved assumptions in saved outputs.
Explain unfamiliar terms briefly; we are learning the method as we go.
```

You can stay in the same conversation throughout. A fresh conversation needs the relevant prompt, latest project artifacts, and accessible evidence. Copying a prompt does not transfer its research library or private data automatically.

## Choose a prompt

Each numbered file has a usage note, a divider, and a self-contained master prompt. Paste the content below the divider as a first message or system prompt where supported. No particular model, subscription, SDK, or research tool is required by the library. Available tools determine what the AI can actually inspect or execute.

| # | Prompt | Use it for | Typical saved output |
|---|---|---|---|
| 01 | [Research Director](01_research_director.md) | Frame the question and choose a route | `research_brief.md`, `research_plan.md` when useful |
| 02 | [Exploratory Research](02_exploratory_research.md) | Literature, evidence synthesis, research gaps, problem framing | `exploratory_research.md`, `search_log.md` |
| 03 | [Feature and Market Analysis](03_feature_and_market_analysis.md) | Needs, existing features, competitors, alternatives, demand questions | `feature_market_analysis.md` |
| 04 | [Feature Planning](04_feature_planning.md) | Outcomes, requirements, prioritization, scope, dependencies | `feature_plan.md` |
| 05 | [Paywall and Pricing](05_paywall_and_pricing.md) | Offers, packaging, funnels, willingness to pay, economics | `monetization_analysis.md`; a test plan if needed |
| 06 | [Data Analysis](06_data_analysis.md) | Quantitative/qualitative analysis, measurement, uncertainty | `data_analysis.md` and reproducible work when possible |
| 07 | [Problem Solving and Feasibility](07_problem_solving_and_feasibility.md) | Diagnosis, constraints, mechanisms, build/buy options | `feasibility_assessment.md` |
| 08 | [Prototyping and Experiments](08_prototyping_and_experiments.md) | Prototypes, simulations, pilots, discriminating tests | `experiment_plan.md`; results only after execution |
| 09 | [Testing and Validation](09_testing_and_validation.md) | Requirements, claims, intended-use tests, reproduction | `validation_report.md` and actual test evidence |
| 10 | [Invention and Documentation](10_invention_and_documentation.md) | Prior art, invention disclosures, patent-style drafts for review, technical/research writing | `prior_art_search.md`, `invention_disclosure.md`, `patent_style_draft.md`, or a technical document |
| 11 | [Technology Transfer](11_technology_transfer.md) | Recipient setup, knowledge transfer, adoption, acceptance | `transfer_package.md`, acceptance plan/record |
| 12 | [Evidence Review and Decision](12_evidence_review_and_decision.md) | Challenge conclusions, compare actions, record a decision | `evidence_review.md`, `decision_memo.md` |

Output names are defaults. Preserve an established project convention. A small task can use one compact memo rather than several files.

## Routes you can reuse

These are examples, not required sequences.

| Starting question | Useful route | What the handoff should contain |
|---|---|---|
| Which feature should we build? | 03 → 04 → 12 | Needs/alternative evidence, conditional priorities, chosen scope and rationale |
| Why did our conversion change? | 06 → 08 if a test is needed → 12 | Comparable definitions, uncertainty, alternative explanations, next test or bounded decision |
| Is this paywall or offer worth testing? | 05 → 08 → 09 | Inspected offer, current relevant policy checks, explicit hypothesis, test criteria, actual results when run |
| Can this physical mechanism work? | 07 → 08 → 09 | Units and assumptions, limiting conditions, bounded prototype, measured performance |
| Does this scientific finding hold up? | 02 → 08 or 09 → 12 | Prior evidence, controls/measurement, replication plan or results, qualified conclusion |
| Is this invention already described? | 10 → 02 if literature synthesis is needed → 12 | Bounded search log, matched features, uncertainty, questions for qualified review |
| Can another team use this research? | 09 → 11 | Verified artifact versions, limitations, setup, receiving-owner demonstration and recorded acceptance |
| We do not know where to start | 01 → selected modules | A bounded decision question and an actionable investigation |

## What to expect at each checkpoint

The AI should first summarize what it can inspect and identify the decision. It should ask at most three consequential questions per round and avoid repeating information your artifacts already answer.

Before deeper work, expect a proposed method, its limits, the next output, and the choices that need your review. For an experiment, this includes what would support or weaken the hypothesis, what gets measured, and what is actually authorized to run.

After work, expect findings linked to evidence, contradictory or missing information, and a concrete next action. A useful result may be inconclusive. The AI should explain what would resolve the uncertainty and whether that additional work is worth the resources.

For a handoff, expect the actual artifact versions and a task the receiving owner can demonstrate. The transfer record distinguishes prepared documentation from a successful recipient demonstration and acceptance.

## Pick the depth

- **Quick assessment:** a narrow, reversible question; accessible evidence; a short memo with limits and next action.
- **Working investigation:** several sources or analyses; a method and evidence log; practical review and saved artifacts.
- **Formal study:** a consequential claim with suitable protocol, domain expertise, measurement and analysis controls, and applicable review. The label alone establishes nothing.

Increase depth when uncertainty could change a consequential decision. Reduce paperwork when it does not help. Formal preregistration, exhaustive searches, statistical tests, and specialist review apply when the question warrants them.

## Records and evidence

For sustained work, the optional [project template](templates/project.template.yaml) tracks context, choices, and artifacts. The [evidence template](templates/evidence.template.json) links claims to sources and observations. The [decision template](templates/decision.template.md) and [handoff template](templates/handoff.template.md) help when those records are useful.

Keep distinctions visible:

| Record | What it establishes |
|---|---|
| A source or literature scan | What inspected material says, within the search coverage |
| A calculation or simulation | What follows from stated assumptions and model limits |
| A prototype or local test | What happened to that artifact in those conditions |
| An intended-use study or field observation | What happened for those people/materials/environments and that method |
| An operational result | What happened in the recorded operational scope |
| Recipient acceptance | What the receiving owner actually demonstrated and accepted |

Source existence, artifact completeness, model agreement, and a passed checklist do not automatically establish stronger claims. Do not fabricate data to fill a table or treat a hypothesis as a finding.

Patent-related work supports search, comparison, disclosure, and drafting. It keeps novelty, patentability, freedom to operate, ownership, and filing strategy as distinct questions. Current jurisdiction-specific conclusions require the relevant evidence and qualified review.

## Use the skill wrapper

[SKILL.md](SKILL.md) selects the relevant specialist prompt and preserves the shared evidence rules. The folder is self-contained: its prompt files and templates are relative references.

You can supply `SKILL.md` and this folder to a compatible workspace agent. When installed as a discoverable skill, invoke it with:

```text
Use $research-development to help us investigate [question].
Start by reading [available inputs] and choosing the smallest useful route.
```

In a plain chat, use the Markdown prompts directly. A local path alone does not make a skill available to a different environment.

## How this connects to the existing library

The R&D kit helps choose and justify what should happen next. An accepted feature plan can feed the existing Feature Spec prompt; a validated design brief can feed the UI/UX kit; an approved implementation decision can feed implementation planning. Supply the actual artifacts and settled constraints at each handoff.

The evidence base is maintained separately in `research/research-development/` in the source workspace. It includes the outline, field definitions, topic reports, sources, and evaluation records. Its method references are guidance to adapt, not universal prescriptions.

## Checks on this version

The October 17, 2026 creation run checked all ten research reports against eighteen required fields, resolved the source/claim references and local links, and validated the skill format. Three independent agents used the kit on six invented requests covering feature choice, conversion analysis, a paywall, a solar pump, a coating invention note, and a lab handoff. Their actual outputs and run records are saved with the research base.

Those local fixture checks examine prompt behavior. They do not establish factual completeness, legal adequacy, scientific validity, or effectiveness for your team. The next usability check is a real bounded project with the intended teammates, recording where they need help or corrections.

## UI and UX investigations

For interface references, visual hierarchy, spacing, typography, icons and
screen composition, use the [AI design workflow](../../research/ai-design-workflow/SKILL.md).
It owns the detailed design method and product-type branches. Use this library's
02/03 for evidence and alternatives, 08 for testable prototypes, 09 for concrete
checks and 12 for reviewing a decision. These routes complement each other.
If only this R&D folder is available, continue with those self-contained modules
and record the missing design guide. Comparing polished screens or running a
prototype internally is not observed usability testing with intended users.
