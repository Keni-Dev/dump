---
name: research
description: Turn a research topic or Gemini report into a source-checked research outline and field definitions. Use before a multi-item investigation or when adding scope to an existing outline.
---

## Prepare the outline

1. Read the user’s topic, source material and any existing outline or field definitions. Identify the decision the research will inform. Propose the items to investigate and the fields to record. Ask what to change and which time range matters. Use a choice already supplied by the user.
2. Ask one available web researcher to check the framework for gaps, recent additions and missing fields. If there is no separate researcher, do that search directly. Inspect primary sources and record the links. When search is unavailable, label the outline provisional.
3. Ask about an existing field template if none was supplied and that would affect the work. Merge relevant fields, resolve overlapping items, and give each item a distinct name.
4. Agree on how many items to research together and how many each researcher will cover. Show the outline and field definitions before the deep pass. A user can approve all planned batches together. Retain that decision when resuming.

Save the following files together in the chosen topic directory. Paths in the outline are relative to that directory. This example shows the schema; set the topic, items, fields and batch values for the real job.

```yaml
# outline.yaml
topic: Paywall review prompts
items:
  - name: Offer timing
    description: What can a reviewer establish from screens and from funnel data?
execution:
  batch_size: 1
  items_per_agent: 1
  output_dir: ./results
```

```yaml
# fields.yaml
fields:
  research:
    - name: evidence
      description: Claim, original source, date checked and limits.
      detail_level: detailed
    - name: prompt_change
      description: Instruction affected and when to apply it.
      detail_level: detailed
    - name: acceptance_case
      description: Input and observable expected output.
      detail_level: moderate
uncertain: []
```

Give the exact outline path to `research-deep`. Keep both files, so another person can inspect the scope and resume the work.
