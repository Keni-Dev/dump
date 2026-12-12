# Visual craft that supports the task

Use this while shaping or reviewing a screen. It defines what to inspect, not a universal Mercury theme. Exact values come from the chosen system, content, platform and rendered checks.

## Hierarchy and visual load

Name what the person should notice first, second and third. Check the whole viewport: headings, counts, warnings, colored tags, buttons, cards and icons all compete for attention. Set emphasis by importance rather than giving every element a strong weight or colored container.

For an operating screen, keep identity, meaningful state, reason and next action easy to find. A summary card should answer a small question with enough context to understand its number. Add a chart only when an actual comparison, distribution or trend helps the task and suitable data exists. A decorative graph or invented trend creates a false signal.

Optional detail can move into a clearly named disclosure. Keep frequent essentials and consequential warnings visible. The distinction depends on the user's task; removing a source number that staff routinely compare may make the screen worse. [Progressive disclosure](https://www.nngroup.com/articles/progressive-disclosure/) and [GOV.UK details](https://design-system.service.gov.uk/components/details/) guide this separation.

Review copy and layout together. Removing a subtitle must not leave a number touching a link, remove a needed explanation, or collapse spacing that depended on the deleted element's margin. Prefer explicit layout gaps over accidental spacing from paragraphs.

## Padding, spacing and alignment

Padding is room inside a container. Gap or margin separates elements. Both affect grouping, legibility, click targets and where people look. Define a small spacing scale and use named roles such as page inset, card inset, row padding, icon-to-label gap, field gap and section gap. Atlassian uses a token-based spacing scale; its exact values are a system choice, not a requirement for every product. [Spacing guidance](https://atlassian.design/foundations/spacing/)

Check these relationships in the rendered screen:

- Related label/value or title/metadata pairs are visibly grouped; separate sections have more separation when that improves comprehension.
- Cards have consistent internal edges, and footer dividers reach the intended width.
- All table cells use the intended vertical alignment, including dates, IDs, units, states and empty values. Fixing the name cell alone is insufficient.
- In a title-plus-metadata group, choose whether an icon belongs to the title line or the complete block. Check both single-line and wrapped titles, especially after opening a side panel.
- Sidebar dividers have deliberate space above and below. Submenu labels have enough rail-to-text room and align with the chosen parent text edge.
- Wrapped navigation labels have active/focus indicators sized to the rendered row, not an assumed fixed height.
- Table and card padding survive dense/sparse content, scaling, an open overlay and narrower viewports.

When a mismatch persists, inspect computed style and geometry: font loading, inherited padding, selector specificity, default margins, line height, grid/flex alignment, border collapse and container width. Do not accumulate compensating overrides without locating the winning rule. Check the affected family of components after changing a shared selector.

## Font family, size, weight and line height

Choose a font for the task, brand, supported languages, readability, numerals, available weights, license and loading behavior. A familiar font can be the right choice. A popularity warning is not a reason to override an approved font; a fashionable font is not a substitute for hierarchy.

Define roles together: page title, section/record title, body, field label, metadata, table cell, button and status. For each, record family, size, weight, line height and color. Use a restrained set of weights. If all titles, labels and controls are bold, their relative importance becomes unclear. Check the actual loaded face and supported weights, including fallback behavior. [Atlassian typography](https://atlassian.design/foundations/typography/) and [applying typography](https://atlassian.design/foundations/typography/applying-typography/) show role-based systems.

Secondary information should be quieter without becoming hard to read. Use placement, spacing and weight before reducing size. An item number may be slightly smaller and muted, but it must remain readable if staff use it. For this kit, flag functional text below 11 CSS px for correction; treat 11px as a review floor, not a recommended body size or a WCAG rule. Choose a comfortable role size for the audience and platform. Check computed size after any app scaling: an 11px token multiplied by 95% becomes 10.45px.

Test long names, IDs, two-line labels, missing values and realistic text density. Permit wrapping or a discoverable full value when appropriate. Do not shorten real records to conceal a layout failure. Shorter fictional demo content is a separately recorded user choice; retain long-content checks for the layout.

## Color, borders, buttons and labels

Separate color meaning from visual emphasis. Neutral surfaces can carry most content; meaningful exceptions and primary actions can receive stronger emphasis. Atlassian distinguishes semantic roles, accent colors and emphasis levels. A decorative category color must not silently mean success or risk. [Color guidance](https://atlassian.design/foundations/color/)

Use one clear primary action within a decision area when the task has one. Give secondary actions less emphasis while keeping them discoverable. Custom filter triggers still need clear labels, selected values, focus and dismissal behavior. A small closed control and a sufficient click/touch area can coexist. [Button usage](https://atlassian.design/components/button/usage)

Define each status's meaning, text, color role, prominence and where it appears. The same underlying state can be plain text in a summary and a chip in a detailed list if that supports hierarchy and is documented. Do not recolor warnings through a preference intended only for status labels. Keep state and version distinct; use a consistent order where displayed together.

Quieter dividers often come from lower contrast, not less than one CSS pixel. Check the intended boundary, double borders, shadows and state fills before changing thickness. Decorative separators may be subtle; controls and required state indicators must remain perceivable. Verify contrast for the role rather than fading everything.

## Icons and initials

Add an icon when it helps recognition, navigation, a warning or a recurring category. Do not add one to every heading because the page feels empty. Keep a coherent icon family, stroke/optical weight, bounding size and spacing. [Atlassian iconography](https://atlassian.design/foundations/iconography/) describes deliberate, consistent icon use.

Center the visible glyph with its text, not merely its SVG box. Inspect line height, internal SVG whitespace and wrapped labels. Use plain icons where a colored tile would compete with the content. Icon-only controls need an accessible name and understandable purpose; a tooltip alone is not enough for touch. Hide redundant decorative icons from assistive technology.

Initials may help distinguish repeated records. Keep initials legible at their actual scale; use a small consistent palette and stable assignment. Explain whether they represent a person, organization or record type. Do not imply a staffed position has an employee photo when the circle only abbreviates the position name.

## Tables, filters and motion

Choose columns by the user's comparison task. A long outlier title should not automatically set the width of every row. Define wrapping, min/max widths, column priority and the compact/mobile alternative. Put important states near the identity if it helps the task; do not universalize one column order. Carbon describes table anatomy, toolbars, density and expansion patterns. [Data tables](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines)

If rows open a preview, preserve a real keyboard control and an obvious focus state. A redundant Action column can go when the remaining interaction is discoverable. Distinguish an open filter from an applied filter, and filtering from sorting. Make reset scope clear and preserve the appropriate return state.

Use animation to explain a state change. Inspect opening and closing, rapid toggles, switching records, focus and reduced motion. Prefer subtle whole-block movement for frequently scanned text; per-character animation requires a clear user preference or reason and a stable accessible text alternative. Do not make important content wait for decorative choreography. A still screenshot cannot verify motion quality. W3C's interaction-animation criterion is Level AAA; honoring reduced-motion preferences is also this workflow's design practice. [Animation from interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
