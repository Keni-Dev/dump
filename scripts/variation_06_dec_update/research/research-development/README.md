# Research base for the R&D prompt kit

Research date: October 17, 2026. The user chose beginner-friendly coverage across software, engineering, scientific, and business work, with Markdown master prompts and a reusable skill wrapper. Foundational sources and current guidance were included. Up to three parallel researchers, one topic per researcher, and all planned batches were approved.

Start using the kit from [the master-prompt index](../../master-prompts/research-development/00_INDEX.md). This folder records how it was developed and checked; it is separate from any future project's research outputs.

## What is saved

| File | Purpose |
|---|---|
| [context.json](context.json) | User choices, audience, deliverables, evidence rules, and authority |
| [supplement.md](supplement.md) | Preliminary research findings and changes to the initial framework |
| [outline.yaml](outline.yaml) | Ten research objects and approved execution settings |
| [fields.yaml](fields.yaml) | Eighteen required fields covering methods, evidence, outputs, domain adaptations, and limits |
| `results/*.json` | Topic reports with inspected sources, claim/source links, methods, templates, examples, and uncertainty |
| `source-index.json` | Aggregated source records and traceable findings, generated after verification |
| `traceability.json` | Which research supports each prompt and which sources it links directly |
| `verification.json` | Actual structural/provenance check results and their limits |
| [evaluation-cases.json](evaluation-cases.json) | Six invented requests for local forward-testing |
| [evaluations/review.json](evaluations/review.json) | Review of six actual saved fixture runs; the neighboring run folders contain their outputs and tool records |
| `package-manifest.json` | Archive and installed-copy content hashes when packaging/installation occurs |
| `dist/research-development.zip` | Portable skill folder with prompts and templates |

Completion counts belong in the generated verification and evaluation records. A missing record means that check has not been established.

This creation run completed ten reports with eighteen required fields each, containing 95 source records across 85 distinct URLs and 105 traceable findings. Six final fixture responses met their bounded review criteria. See [verification.json](verification.json), [validation-tools.json](validation-tools.json), and [the fixture review](evaluations/review.json) for the checks and their scope.

## How the research shaped the kit

The following are design recommendations drawn from the topic research. They are not empirical findings that this combined kit improves research outcomes.

- **Route from the question.** A feature decision, a physical feasibility calculation, a literature review, and a transfer package need different methods. The router selects a subset; it does not prescribe one mandatory chain.
- **Keep claims tied to their evidence.** The same source can support a description without supporting demand, causation, intended-use performance, or commercial value. Search coverage, sampling, measurement, context, and contradictory results remain visible.
- **Scale the method.** A small reversible decision can use one memo. Formal reviews, preregistration, statistical inference, domain review, or controlled experiments apply when the decision and method warrant them.
- **Preserve method disagreements.** Product-prioritization scores and formal multi-criteria appraisal have different contexts. Qualitative approaches have different assumptions and quality criteria. The prompts explain a choice rather than treating one method as universal.
- **Separate planning from execution and acceptance.** Prepared protocols, a model, a local demo, intended-use evidence, operational results, and a recipient's accepted demonstration establish different things.
- **Use stable workflow rules and refresh unstable facts.** Source dates, platform versions, storefronts, legal jurisdictions, prices, fees, and tool capabilities must be checked for the actual task. Old prompt-chain claims are not inherited as facts.
- **Save useful handoffs.** The next person needs the question, artifact versions, actual evidence, assumptions, unresolved issues, and an acceptance task suited to the transfer.

Examples of primary method sources include [NASA decision analysis](https://www.nasa.gov/reference/6-8-decision-analysis/), [GOV.UK research planning](https://www.gov.uk/service-manual/user-research/plan-user-research-for-your-service), [COS preregistration guidance](https://www.cos.io/initiatives/prereg), [National Academies reproducibility and replicability](https://www.nationalacademies.org/read/25303/chapter/3), and [OECD innovation/R&D classification](https://www.oecd.org/en/publications/2018/10/oslo-manual-2018_g1g9373b/full-report/component-10.html). The individual reports describe their applicability and limits. Access-restricted or excerpt-only inspection is recorded in the affected source entries.

## Recheck the bundle

From the source workspace root:

```sh
rtk proxy python3 research/research-development/verify_bundle.py --write
rtk proxy python3 research/research-development/package_bundle.py
```

The first script requires every expected report and module, checks field coverage, verifies source/claim IDs, and resolves portable local links. It fails when expected reports are absent; a zero-result validator run is not accepted as completion. The second creates the portable archive and reads back every entry to compare content hashes.

The optional `--install-to` argument on the packaging script creates a new skill directory and verifies its content against the source. It preserves an existing different directory or symlink rather than overwriting it. Installation outside the source workspace follows the environment's filesystem permissions.

## Evidence limits

The research is a desk-research synthesis of inspected primary-source material and labeled workflow recommendations. Field coverage and source-link checks establish structure and provenance consistency. Independent agent runs on invented requests examine local prompt behavior. They do not establish factual completeness, legal clearance, scientific validity, operational readiness, or usability for the user's team.

For team practice, choose a real, bounded question, retain the actual output and corrections, and observe where people misunderstand a term, choose an unsuitable route, miss an evidence gap, or cannot use a handoff. Revise the relevant prompt from that observed failure rather than adding a universal rule to the entire kit.
