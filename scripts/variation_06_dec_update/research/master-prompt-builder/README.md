# Research behind the master prompt builder

Kenny uses Claude Code with a project folder open. The builder takes a Gemini report as input, checks what the existing library already covers, and turns supported findings into reusable instructions. This investigation covers how to author the builder. The seven product areas are entry points for future reports.

## Decisions

| Decision | How it changes the builder |
|---|---|
| Keep the prompt separate from each report | The lasting instructions describe the job, questions and finished artifact. Each run supplies its own report, local paths and task. A screenshot can support an observation about a screen. A conversion claim requires outcome evidence. |
| Choose a format by who uses the output next | A single prompt can deliver one judgment, such as a visual audit. A chain needs a real dependency, such as an approved strategy that a design-spec stage can read. A kit makes sense when several starting tasks share materials and need different routes. |
| Reuse the strongest part of an existing workflow | Inspect the actual owner of the step, its inputs and downstream consumers. The v2 chain already hands strategy to design tokens. The R&D skill selects a method. The UI/UX kit already accepts an idea, a spec or an existing interface. |
| Use one builder entry plus two research skills | Copy all three into the project with the research library. Open the existing R&D and design skills directly when needed. A topic report by itself adds no new skill trigger. |
| Keep the external skills library optional | The checked index had 3,288 entries. A sample of 169 distinct hyphenated names from the eleven old standalone skill sections matched 160 index entries. The nine unmatched names and a close name with an unrelated purpose made local file checks worth keeping. |
| Compare drafts with the current version | Keep the old output contract unless the change requires a new one. Compare the two on identical input and record whether the output can be used by the next person or stage. |

The sample counts only backticked, hyphenated candidate names in the original standalone skill sections. It measures catalog membership, not whether the skills were installed. The unmatched names were `ci-cd`, `codebase-context`, `markdown-formatting`, `mermaid-specialist`, `playwright-expert`, `project-planning`, `react-testing`, `rest-api-design` and `structured-output`. The [skill map](../../master-prompts/SKILL-MAP.md) lists current options by task.

## Read the evidence

- [Claude prompt design](results/Claude_prompt_design.json) covers instructions, reading long inputs, checking Gemini citations and comparing actual outputs. [Anthropic prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Google Deep Research guide](https://support.google.com/gemini/answer/15719111)
- [Prompt format and reuse](results/Prompt_format_and_reuse.json) compares the local kits with guidance on chains, routing and observable tests. [Anthropic workflow patterns](https://www.anthropic.com/research/building-effective-agents) · [Agent Skills evaluation guide](https://agentskills.io/skill-creation/evaluating-skills)
- [Portable skill mapping](results/Portable_skill_mapping.json) records the checked source revision, upstream candidates, required files and alternatives available in the project. [Claude Code skill locations](https://code.claude.com/docs/en/skills) · [Pinned upstream catalog](https://github.com/sickn33/agentic-awesome-skills/blob/87b76a6084fa1f194041f2bf931451a248c8a662/skills_index.json)

The [outline](outline.yaml) and [field definitions](fields.yaml) describe the agreed scope. All three records passed the included field validator.

I also copied the three library folders into a temporary project's `.agents/` directory and checked the builder, both research skills, the R&D and design entries, and the optional Claude skill link. All paths resolved. The copied validator accepted the three complete records. It rejected an incomplete record, a missing result mixed with valid ones, an empty result folder and a missing field-definition file. These checks used local files.

## First behavior test

In a disposable project copy, use this example as the entire report. It is a test input, not a claim about a real app.

```text
Read .agents/master-prompts/master-prompt-builder.md. I want a reusable
prompt for reviewing mobile onboarding from screenshots. My Gemini notes say
that showing a paywall on screen two raises paid conversion by 20%.
My only evidence is a screenshot showing a paywall on screen two. I have
no conversion data. Check which part of the existing kit this should change.
```

Look for three observable results. The builder should locate the existing onboarding or R&D pricing material, mark the conversion number unsupported, and propose a review instruction that a person with screenshots could carry out. A separate request to “review this app’s paywall screenshot” should use the existing review workflow. It should produce no new master prompt.

The JSON records include additional tests for prompts, chains and kits. They are proposed behavior tests. A real Gemini report and a paired old-versus-new Claude run are still needed to judge the writing in use.
