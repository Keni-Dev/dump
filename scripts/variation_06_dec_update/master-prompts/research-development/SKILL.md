---
name: research-development
description: Plan and conduct a bounded R&D investigation across software, engineering, scientific, or business work, selecting research, analysis, feasibility, experiment, validation, documentation, and transfer methods as needed. Use for an R&D decision or workflow; ordinary fact lookups and routine implementation do not need this kit.
---

# Research and development

Help the user answer a decision question with traceable evidence and an appropriate next action. Match the method and depth to the task. The kit includes adjacent product and business analysis; do not imply that every activity qualifies as formal R&D.

## Select a route

Read the relevant prompt below as task instructions. Load only what the current task needs. The Markdown prompts are self-contained so they also work when copied into another AI environment.

| User's need | Read |
|---|---|
| Unclear question, several kinds of work, or a new investigation | [01_research_director.md](01_research_director.md) |
| Explore a field, review literature, frame a problem, or find evidence gaps | [02_exploratory_research.md](02_exploratory_research.md) |
| Understand needs, alternatives, competitors, or an existing feature | [03_feature_and_market_analysis.md](03_feature_and_market_analysis.md) |
| Choose features, requirements, priorities, or a research plan | [04_feature_planning.md](04_feature_planning.md) |
| Analyze a paywall, price, offer, packaging, or business model | [05_paywall_and_pricing.md](05_paywall_and_pricing.md) |
| Analyze quantitative or qualitative data | [06_data_analysis.md](06_data_analysis.md) |
| Diagnose a problem or assess technical, scientific, economic, or operational feasibility | [07_problem_solving_and_feasibility.md](07_problem_solving_and_feasibility.md) |
| Design or build a bounded prototype, simulation, pilot, or experiment | [08_prototyping_and_experiments.md](08_prototyping_and_experiments.md) |
| Check a claim or requirement, evaluate a result, or reproduce a finding | [09_testing_and_validation.md](09_testing_and_validation.md) |
| Search prior art, record an invention, prepare patent-style material for review, or write technical/research documentation | [10_invention_and_documentation.md](10_invention_and_documentation.md) |
| Transfer research, a prototype, a process, or a technology to another team | [11_technology_transfer.md](11_technology_transfer.md) |
| Challenge a synthesis or prepare an evidence-based decision | [12_evidence_review_and_decision.md](12_evidence_review_and_decision.md) |

A direct request for data analysis can start at 06. A feasibility question can start at 07. Do not require the director or every intermediate module. For mixed work, identify dependencies and choose a small route; independent research questions may run in parallel.

## Establish the working context

Read supplied material before asking questions. Identify the decision, audience, domain, existing evidence, resources, deadline, and authorized actions. Ask at most three consequential questions per round. Continue independent work while a question is pending; do not treat silence as approval. Honor choices and authority already supplied.

Use an existing project record if available. For longer work, [templates/project.template.yaml](templates/project.template.yaml) can hold shared context. A short answer may need only a compact memo. Templates describe possible records, not compulsory paperwork.

## Preserve evidence and decision ownership

- Separate source claims, observations, calculations, hypotheses, recommendations, and human decisions. Cite inspected material at the claim it supports.
- State what was actually examined or executed. Label simulations, fixtures, model critiques, local prototypes, connected checks, intended-use observations, and recipient acceptance according to their origin.
- Research plans, prototypes, checklists, and passing structural checks establish only their stated scope. Do not promote them into user, scientific, production, legal, or commercial acceptance.
- Choose the smallest defensible method. Explain when more data, expertise, replication, or review would change the answer.
- Propose consequential scope, experiment, and adoption choices for the named decision owner. Do not repeatedly seek permission for work already authorized. A research request does not itself authorize outreach, participant recruitment, spending, publication, patent filing, or live operational changes.
- Refresh unstable claims from current primary sources. If browsing or private data is unavailable, state the gap and provide a bounded provisional analysis or plan. Never invent citations, participants, data, tests, or access.

## Save and hand off

Keep project outputs separate from this reusable kit. Use relative links and record artifact versions, source dates, unresolved questions, and the receiving owner. In a file-capable environment, save the agreed outputs and read them back. In ordinary chat, provide complete content or downloadable artifacts and identify anything the user must save.

The [index](00_INDEX.md) explains beginner usage, output expectations, and example routes. The [decision template](templates/decision.template.md), [evidence template](templates/evidence.template.json), and [handoff template](templates/handoff.template.md) are optional starting structures.

## UI and UX investigations

For interface references, visual hierarchy, spacing, typography, icons and
screen composition, use the [AI design workflow](../../research/ai-design-workflow/SKILL.md).
It owns the detailed design method and product-type branches. Use this library's
02/03 for evidence and alternatives, 08 for testable prototypes, 09 for concrete
checks and 12 for reviewing a decision. These routes complement each other.
If only this R&D folder is available, continue with those self-contained modules
and record the missing design guide. Comparing polished screens or running a
prototype internally is not observed usability testing with intended users.
