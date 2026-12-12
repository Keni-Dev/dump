# Image tools and their terms

Used in step 4, before anything is generated.

**This table goes out of date quickly.** Every row was checked on 2026-12-08. On each run, open the vendor's terms page again and read it before generating anything. If the page differs from the row, the page wins: tell the owner what changed and write the new date in the brief. If you cannot open the page, say so and write "terms not re-read today" in the brief and the report.

This file is not legal advice. Tell the owner to read the terms themselves.

## The route for this owner

The owner pays for ChatGPT and Gemini. So:

1. Make the black-on-white silhouettes in ChatGPT or Gemini.
2. Trace and clean the picked one into a vector ([vector-cleanup.md](vector-cleanup.md)).
3. Recraft's free plan may be used only to explore ideas. Nothing made on it may become the shipped logo or icon. Say so each time it is used.

If another owner uses this skill, ask which tools and plans they have and route by the table.

## Ask first, every time

- Which tool, and which plan or tier are you on?
- **Before any Recraft run: which Recraft plan are you on?** Free plan means ideas only.
- Record in the brief: tool, exact model name, plan, terms link, date read.

## What the terms said on 2026-12-08

| Tool | What the vendor's page says | What to do | Source, checked 2026-12-08 |
|---|---|---|---|
| ChatGPT / OpenAI image models | The user owns the output, and OpenAI assigns its rights "if any". The output may not be unique: another user can get a similar picture. You may not present output as made by a human. | Allowed for the shipped mark. Tell the owner the picture may not be unique, which is one more reason for the hand clean-up and the look-alike search. | openai.com/policies/terms-of-use (effective 2026-01-01). API customers are under a separate agreement that was not read: not confirmed, check before relying on it. |
| OpenAI model names | Shut down: `gpt-image-1` (2026-10-23); `gpt-image-1.5`, `gpt-image-1-mini`, `chatgpt-image-latest` (2026-12-01). `gpt-image-2` is deprecated and ends 2027-02-10. Current IDs: `gpt-image-2.6-sunburst`, `gpt-image-2.6-flare` (also `gpt-image-2.5-sunburst`, `gpt-image-2.5-flare`). Sunburst and Flare are two variants of each version. | Only matters when calling the API. Use an exact current ID. Never route to a shut-down or deprecated ID. | developers.openai.com/api/docs/deprecations and developers.openai.com/api/docs/models |
| OpenAI SVG output | OpenAI's guide says SVG output is possible. The exact setting was not found. | Not confirmed, check before relying on it. Test it. If it returns a real SVG, it still goes through the checks in [vector-cleanup.md](vector-cleanup.md). | developers.openai.com/api/docs/guides/image-generation (read in part) |
| Gemini / Google image models | Google "won't claim ownership" of generated content, and may generate similar content for others. All generated images carry an invisible SynthID watermark. On unpaid API use, prompts and outputs may be used to improve products and may be read by people. | Allowed for the shipped mark. Tell the owner about SynthID and that similar output can go to others. | Ownership and data use: aistudio.google.com/docs/terms (effective 2026-03-23). SynthID: aistudio.google.com/docs/image-generation. The terms of the consumer Gemini app were not read: not confirmed, check before relying on it. |
| Google model names | Nano Banana 2.1 = `gemini-nano-banana-2.1`. Nano Banana 2 = `gemini-3.1-flash-image`. Nano Banana Pro = `gemini-3-pro-image`. | Use Google's own names. | aistudio.google.com/docs/image-generation |
| Recraft, **free plan** | Images are public and owned by Recraft. Commercial use is prohibited. Upgrading later does not change images already made on the free plan. | **Ideas only. Never the shipped mark or icon. Never trace or redraw from a free-plan image.** Say this each time. | recraft.ai/docs/trust-and-security/ownership |
| Recraft, paid plan | The user owns what they make, and keeps it after the subscription ends, according to the ownership page. The paid-plans page says commercial rights "while subscribed". The two pages differ. Paid plans start at $12 a month. A vector model (V4.1 Vector) exists. | Allowed if the owner is on a paid plan today. Record both pages in the brief. Which page wins after cancelling: not confirmed, check before relying on it. | recraft.ai/docs/trust-and-security/ownership and recraft.ai/docs/plans-and-billing/paid-plans |
| Ideogram | Ideogram claims no ownership and allows commercial use. Section 4.2 disclaims any liability from commercial use of output. Ideogram holds a licence to the content while it is stored with them. | Allowed. Record the disclaimer as a risk the owner accepts. | ideogram.ai/legal/tos (last revised 2024-08-14) |
| Claude (design artifacts) | Claude Design is now a kind of artifact inside Claude. The separate site closes on 2026-12-14. Who owns output depends on the owner's plan and which Anthropic terms apply. | Do not send the owner to a separate site. Record which terms apply. | claude.com/changelog/claude-design-has-moved-into-claude |

## Not checked

These were not checked. Do not state anything about them as fact. Read their terms pages today if the owner wants to use one: Microsoft Designer, Midjourney, Adobe Firefly, Leonardo, "Imagen 4" as a current model name.

## Claims to leave out

- "Recraft was the only tool to return a true SVG" comes from Recraft's own blog. It is a vendor claim, not evidence of quality.
- "SVG is Recraft's cheapest option" is wrong according to Recraft's credits page.
- Any ranking of tools by "copyright strength". No source supports one.

## What to write in the brief

```
Tool: [name]
Model: [exact name or ID shown by the tool]
Plan: [free / paid plan name / API]
Terms page: [link]
Terms read on: [date]
What the terms allow: [one sentence in plain words]
Used for: [ideas only / the shipped mark]
```

Fail gate 10 in [quality-check.md](quality-check.md) if any shipped file has no such record, if the record says Recraft free plan, or if it names a shut-down model.
