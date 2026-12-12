# Research prompts for UI/UX decisions

These six prompts are unchanged copies from the existing Research and Development master library. The paths below work inside this bundle. Read only the module needed by the current question; the UI/UX kit supplies the design-specific workflow.

| Decision | Read | Save |
| --- | --- | --- |
| The research question or next method is unclear | [01 Research Director](01_research_director.md) | A bounded question, route, inputs, owners and review point |
| We need evidence about a UI/UX principle, audience situation or unfamiliar interaction | [02 Exploratory Research](02_exploratory_research.md) | Search/inspection log, source passages, applicability and gaps |
| We need to compare product features, complete flows or current alternatives | [03 Feature and Market Analysis](03_feature_and_market_analysis.md) | Task-specific comparison; observed behavior separate from claims |
| We need comparable screen studies or a testable interaction prototype | [08 Prototyping and Experiments](08_prototyping_and_experiments.md) | Shared content/state conditions, prototype and planned-versus-run checks |
| We need to check a concrete design, accessibility or implementation claim | [09 Testing and Validation](09_testing_and_validation.md) | Actual method, environment, evidence, result and remaining gaps |
| We need to challenge a conclusion or select a direction | [12 Evidence Review and Decision](12_evidence_review_and_decision.md) | Bounded recommendation and the human owner's actual choice |

For new visual design, use this sequence with proportionate research depth:

1. Inspect product inputs and settled constraints. Frame a question only where an answer could change the design.
2. Find relevant online UI examples. Use Mobbin when access is available; Pinterest can supply visual leads, while publisher pages and official platform sources help verify actual examples and component guidance. Respect access limits and use public sources when paid access is unavailable.
3. Present a visual reference board with source links, what was observed, a proposed transfer and limits. The person chooses references or specific parts before dependent screen generation.
4. Research the selected design questions using the modules above. Inspect button emphasis, fonts/licenses, touch areas, padding/keylines, density and accessibility from suitable primary sources. Keep measurements, screenshot observations and proposed token values distinct.
5. Build comparable task-specific screen families with the same content, states and viewport. Ask the person to choose a direction, then save the actual system and expand its required states.
6. Brief and generate needed raster art with ImageGen, inspect it in its intended placement, and save exact provenance. Reuse good approved art. Keep code/native text, icons, charts and actual geographic data as code/native elements. Add a background only when it serves the chosen design.
7. Review every screen's content necessity. Remove repeated process/demo labels, implementation explanations and filler. Preserve the action, state, privacy, source age and simulation context that the person needs to understand the task.
8. Verify claims at their real scope, review material findings and record the human decision. Source checks are not rendered inspection, user validation or native acceptance.

Copy a numbered prompt below its divider when using it in a plain chat. In a file-capable agent, supply this folder and the current project artifacts. A path or copied starter prompt alone does not transfer evidence. The prompts' original research dates describe their creation; refresh unstable facts for the current project.

`source-manifest.json` records the original relative locator, unchanged byte hash and bundled file. The full upstream catalogue and unrelated specialist modules are not required to use these six self-contained prompts and are not bundled here.
