# Check what people will see and do

Scale the check to the change. A literal demo-name edit needs a targeted readback and affected-layout check. A new filter, table layout or shared style needs representative states and interactions. Reuse existing evidence only when its source/build version and scope still match.

## Rendered composition

Capture the full viewport at the actual target sizes, then a crop if it helps diagnose the issue. Check hierarchy, spacing, font roles, readable metadata, all cell alignments, icon alignment, border weight and competing accents. Wait for fonts and destination content to settle. Do not treat a route change as proof that the new screen has rendered.

Include a normal and a stressful example: long title/ID, wrapped label, missing value, large text, empty/crowded list, and a selected row/open panel where relevant. Shorter demo data does not replace long-content verification. App text scaling and browser zoom are separate checks; name which ran.

When measured, record viewport, element, computed style, bounding box and method. Inspect the winner in the CSS cascade rather than assuming the last rule or inline intent is effective. Verify a shared style across its affected components. Keep evidence of a real failure and its corrected revision.

## Interaction and accessibility

- Use actual triggers and check the visible result. Distinguish a selected row from an open filter and from keyboard focus.
- Replay open, close, repeated activation, selecting a different record, Escape, outside click where supported, and Back to the right filtered list or record.
- Check tab order, accessible names, selected/expanded semantics, focus restoration, and no keyboard access to visually closed content.
- Check pointer/touch areas without changing the desired visual text size. This kit recommends comfortable mobile targets, commonly 44px or larger where the platform calls for it. WCAG 2.2 AA's target-size criterion specifies 24×24 CSS pixels with exceptions including spacing; do not mislabel 44px as its universal AA minimum. [W3C target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- Verify contrast and text resize/reflow for the relevant roles. Thin decorative lines and input boundaries have different jobs.
- Check warnings, field errors, missing evidence, role restrictions, loading and unavailable states. Unknown or unavailable data must not become a reassuring zero or success.
- For animation, observe intermediate frames or a recording in both directions. Check interruption and reduced motion in the runtime. Do not rely only on source declarations.

If a reported problem is browser-specific, reproduce it in that browser when available. Chromium evidence does not prove Safari behavior. Separate viewport emulation from physical-device evidence and automated semantics from screen-reader use.

## Counts and meaning

Check where summary numbers come from, what they count, their scope/date and destination. Versions of one record are not automatically additional requests. A card labeled “awaiting review” must use that condition for the selected role. Click through and compare the exact matching records. Preserve required source, reason, identity and version information during copy reduction.

## Record evidence honestly

Use separate fields for source inspection, rendered visual review, interaction checks, accessibility, observed user tasks and connected/production behavior. Record environment, build/version, actual steps, outcome and gaps. A design detector, passing assertion count or screenshot is evidence only for what it checked.

If automation times out after an action, inspect current state before repeating a mutation or calling it a product failure. URL-matcher errors and wrong heading selectors belong to the test harness. Do not count them as interface defects or erase them from the execution record.

Plan a batched review, fix the material findings, then confirm the changed paths. Stop after the agreed checks pass unless new evidence or a user request reopens the work. Do not turn an open native-device check into an endless desktop retest.

## Human task check

When participants are authorized and available, ask actual or likely users to complete realistic tasks without teaching the path. Observe whether they find the right record, understand its state, choose the intended action and recover from errors. Record assistance and mistaken completion as well as success. Keep preferences, team critique and observed behavior separate. If no participants were observed, say so. [GOV.UK moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)

Finalize component/brand documentation from the chosen, reviewed build. Include tokens, typography roles, spacing, icons, state/emphasis rules, responsive and motion behavior plus known limits. Brandkit completion is not evidence of real-user or production acceptance.

## Completion checklist for the current scope
- References: name the sources actually inspected or reused, the relevant state, the proposed transfer and any access limits.
- Spacing and hierarchy: record whole-row/card/screen findings, including padding, alignment, text roles, competing emphasis and relevant wrapped/open states.
- UX: list the actual task and recovery paths exercised, viewport/platform, keyboard behavior and outcomes; distinguish internal checks from authorized participant observations.
- Remaining gaps: list unresolved findings, unrun checks and next steps. Use passed, failed, not tested, or not applicable with a reason; unrun checks cannot pass.
Keep this brief for a small fix. Record only work actually done; research-only work marks rendered checks not applicable, and unavailable required checks remain not tested.

Recruit or contact participants, arrange sessions, or collect recordings only when explicitly authorized. Otherwise prepare task scenarios and a testing plan, perform authorized internal checks, and mark observed usability NOT_TESTED.
