# From references to a usable design

Use this for a new visual direction or a material change to structure or interaction. A small correction can reuse the chosen references.

For new or materially changed patterns: understand the task and constraints, inspect relevant references, then design the flow and screen. Early task discovery may describe the current journey; do not commit to a new navigation or interaction pattern before reference inspection. Reuse inspected approved references for narrow repairs; a chosen style does not remove the need to inspect an unresolved interaction.

## 1. Name the decision

Write a practical question: “How can staff find records needing review without reading every row?” is more useful than “Make the dashboard premium.” Identify the user, task frequency, data size, device, language, cost of mistakes and required information. Read existing answers first. Treat unknowns as open questions, not invented user needs.

Ask about outcomes rather than implementation: “What should staff notice first?” or “Do they compare many records, or open one at a time?” Explain why the answer changes the screen. Do not quiz the user on design terminology or ask them to repeat settled preferences.

## 2. Select references that can answer it

Start with a small set that includes a comparable task, a useful alternative approach, and relevant official component/platform guidance. Two to four products can be a useful starting range for comparison, not a quota for every edit. Expand only for an unanswered question. A polished product from another industry can teach hierarchy while its workflow may be unsuitable. NN/G describes task-focused competitive evaluations and distinguishes expert review from testing with users. [Competitive evaluations](https://www.nngroup.com/articles/competitive-usability-evaluations/)

Use actual products, accessible demos, complete screen flows and official design systems. Mobbin can help when accessible; promotional images can suggest visual direction but do not prove runtime sizes. Search results help locate sources; open the relevant source before asserting what it does. Do not infer a company's design budget or treat its popularity as proof.

## 3. Inspect beyond the attractive screenshot

For each relevant reference, inspect:

| View | What it can reveal |
| --- | --- |
| Whole viewport | Content hierarchy, density, margins, navigation and competing attention |
| Component crop | Alignment, type roles, padding, borders, icons and selected states |
| Actual interaction | Trigger, feedback, dismissal, focus, return and data effect |
| Narrow view | Reordered content, wrapped labels, reachable controls and disclosure behavior |
| Difficult state | Empty, loading, failure, missing evidence, long content and recovery |

Record unavailable states as unavailable. For motion, observe a live transition or a recording and include opening, closing and interruption. A static screenshot cannot prove direction, duration or character-by-character animation. Do not report screenshot scale as measured CSS pixels.

## 4. Make the reference choice reviewable

Show a numbered board with readable images or accessible live examples and direct links. Each entry needs:

- Task, platform, state and access date.
- A visible observation separated from an inference about why it helps.
- The pattern proposed for this product and its limits.
- Evidence method: screenshot, live interaction, computed measurement or published guidance.
- What should stay different: terminology, permissions, required fields, brand or platform behavior.

Ask which direction or parts the user prefers. Recommend an option with a concrete reason. Preserve explicit reference choices; do not restart this step for minor fixes. Where access is missing, offer a bounded provisional design and say what remains unverified.

## 5. Turn observations into design decisions

Use a compact transfer table so “Mercury-inspired” becomes a usable specification:

| Our problem | Observed pattern | Proposed adaptation | Check |
| --- | --- | --- | --- |
| Summary card contains too many messages | A reference separates summary and footer actions | Keep count and context prominent; reveal optional reasons on request | Can the user identify the next task and find the reasons? |
| Toolbar looks like a large form | A reference uses compact filter triggers | Retain visible search; show applied values and a reset path | Keyboard, mobile, open/applied distinction and filter results |
| Every status attracts attention | A design system separates semantic meaning and emphasis | Highlight action-needed state; use plain text where routine state is secondary | Same meaning across views; warnings remain visible |
| Wide list changes when a panel opens | Reference preserves identity in a narrower layout | Define column priority and metadata placement before animating | Long title, all cell centers, focus, open/close and return |

These are proposed adaptations, not claims of proven user performance. Existing brand and content constraints still apply. Do not combine unrelated font, radius, button and navigation systems without reconciling their roles.

## 6. Compare complete screen studies

Keep content, state, task and viewport the same across alternatives. Show enough of the flow to judge behavior as well as appearance. Variation should change a meaningful layout or hierarchy decision; tint swaps alone do not answer a structural question.

Explain what becomes easier to see, what moves behind a disclosure, and the tradeoff. Save the chosen version and the reason. Treat personal preferences as scoped decisions, not rules for every product.

## 7. Keep evidence attached during implementation

For each important component, save its selected reference, anatomy, typography roles, spacing relationships, semantic states, responsive behavior and acceptance checks. Capture the current source/build revision with screenshots. An old screenshot or a green automated check does not prove the latest build matches the chosen design.

A reference review supports a design hypothesis. Observe actual or likely users completing realistic tasks when usability claims matter. Record wrong turns, assistance, mistaken completion and recovery. See the existing UX and evaluation prompts and [GOV.UK's moderated testing guidance](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing).
