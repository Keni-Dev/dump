---
name: "UI and UX design workflow"
description: "An annotated studio guide for reading, inspecting examples and copying design prompts."
colors:
  ink: "#172b4d"
  secondary: "#415777"
  action: "#174cda"
  action-hover: "#113bb0"
  paper: "#fff"
  canvas: "#f4f7fc"
  annotation: "#edf3ff"
  rule: "#d8e2f0"
  focus: "#174cda"
  error: "#9d2636"
  error-bg: "#fff1f2"
  success: "#145c44"
  success-bg: "#eaf7f1"
  action-active: "#0b2c91"
  control-border: "#8397b5"
  secondary-border: "#b9cbee"
  secondary-hover: "#eaf1ff"
  nav-hover: "#e8eef9"
  nav-current: "#e2ebff"
  annotation-ink: "#304b74"
typography:
  headline:
    fontFamily: "-apple-system, BlinkMacSystemFont, \"Segoe UI\", Arial, sans-serif"
    fontSize: "clamp(1.65rem,2.5vw,2.15rem)"
    fontWeight: 650
    lineHeight: 1.2
    letterSpacing: "-.025em"
  title:
    fontFamily: "-apple-system, BlinkMacSystemFont, \"Segoe UI\", Arial, sans-serif"
    fontSize: "1.17rem"
    fontWeight: 650
    lineHeight: 1.2
    letterSpacing: "-.012em"
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, \"Segoe UI\", Arial, sans-serif"
    fontSize: "16px"
    lineHeight: 1.6
  intro:
    fontFamily: "-apple-system, BlinkMacSystemFont, \"Segoe UI\", Arial, sans-serif"
    fontSize: "1.05rem"
    lineHeight: 1.65
  label:
    fontFamily: "-apple-system, BlinkMacSystemFont, \"Segoe UI\", Arial, sans-serif"
    fontSize: ".9rem"
    fontWeight: 600
    lineHeight: 1.35
  small:
    fontFamily: "-apple-system, BlinkMacSystemFont, \"Segoe UI\", Arial, sans-serif"
    fontSize: ".85rem"
    lineHeight: 1.6
  prompt:
    fontFamily: "-apple-system, BlinkMacSystemFont, \"Segoe UI\", Arial, sans-serif"
    fontSize: ".88rem"
    lineHeight: 1.7
rounded:
  sheet: "2px"
  control: "4px"
  button: "5px"
spacing:
  inline: "8px"
  row: "12px"
  compact: "18px"
  block: "24px"
  annotation: "22px 25px"
  reading-gutter: "clamp(22px,3vw,44px)"
  sheet-inset: "clamp(25px,3.5vw,46px)"
components:
  button-primary:
    backgroundColor: "{colors.action}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
    rounded: "{rounded.button}"
    padding: "9px 15px"
  button-primary-hover:
    backgroundColor: "{colors.action-hover}"
  button-primary-active:
    backgroundColor: "{colors.action-active}"
  button-secondary:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.action}"
    typography: "{typography.label}"
    rounded: "{rounded.button}"
    padding: "9px 15px"
  button-secondary-hover:
    backgroundColor: "{colors.secondary-hover}"
  source-input:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "10px 13px"
  chapter-link:
    textColor: "{colors.secondary}"
    rounded: "{rounded.control}"
    padding: "10px 12px"
  chapter-link-current:
    backgroundColor: "{colors.nav-current}"
    textColor: "{colors.action}"
  source-reference:
    backgroundColor: "{colors.annotation}"
    textColor: "{colors.action}"
    rounded: "{rounded.sheet}"
    padding: "0 4px"
  reading-sheet:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sheet}"
    padding: "{spacing.sheet-inset}"
  annotation:
    backgroundColor: "{colors.annotation}"
    textColor: "{colors.annotation-ink}"
    padding: "{spacing.annotation}"
  prompt-block:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.prompt}"
    padding: "{spacing.annotation}"
---

# Design System: UI and UX design workflow

## Overview

**Creative North Star: "Annotated studio guide"**

The Annotated studio guide places white reading sheets on a cool canvas. Ink-blue text carries the research; clear blue identifies actions and references. Pale annotation panels and thin rules separate explanations from the material they explain.

The interface supports sustained reading with a restrained type hierarchy and short control labels. Native disclosures, form fields and visible focus outlines keep navigation and teaching examples recognizable. Copy feedback provides immediate confirmation without entrance animation.

**Key Characteristics:**

- White reading sheets with thin blue-gray rules.
- Blue actions and references with pale explanatory surfaces.
- Readable prose, native controls and responsive chapter navigation.

## Colors

The palette uses cool ink, clear blue interaction and pale explanatory surfaces. Token values in the frontmatter are normative.

### Primary

- **Action blue:** buttons, links, disclosures, source references and current navigation. Its darker hover and active variants confirm interaction.
- **Focus blue:** visible keyboard focus uses the action hue.

### Neutral

- **Ink blue:** headings and reading text. **Secondary ink:** metadata, supporting copy and inactive chapter links.
- **White paper:** reading sheets and controls. **Cool canvas:** page background and prompt blocks.
- **Annotation blue:** explanation panels, table headings and numbered steps. **Rule blue-gray:** sheet borders and content dividers.
- **Control border:** native fields. **Secondary border:** outlined buttons and annotation rails.

The teaching form adds error red with a pale error surface and success green with a pale success surface. These are feedback roles, not alternative brand accents.

**The Action Blue Rule.** Use action blue for interactive text, controls and current navigation; use ink and secondary ink for reading.

## Typography

**Body Font:** the platform sans stack recorded in the frontmatter, with Segoe UI and Arial fallbacks. Labels, prompt text and ordinary section headings use the same reading family. Code identifiers retain browser monospace defaults; there is no custom mono family token.

### Hierarchy

- **Headline:** chapter headings, with the responsive size and tight tracking recorded above. The introductory chapter has a local size override (1.8rem).
- **Title:** ordinary subsection headings. Component headings use nearby contextual sizes rather than a separate display family.
- **Body:** base reading text, with ordinary prose constrained to 70ch.
- **Intro:** larger secondary-ink chapter introductions. The introductory chapter uses a denser local treatment (.98rem, line height 1.55).
- **Label:** semibold action text. Supporting labels and metadata use smaller contextual sizes.
- **Small:** secondary notes. **Prompt:** wrapping preformatted prose in the reading font, with a generous line height.

**The Reading Measure Rule.** Keep ordinary prose within the established 70ch measure; wider structures serve tables and structured records.

The masthead uses system sans as display type in the shipped build. That craft-floor exception is observed, not promoted into a reusable display-font token.

## Layout

The desktop frame is a centered grid with a fixed chapter rail (230px) and a flexible reading area, capped at 1600px. The chapter rail sticks to the viewport and scrolls independently. Main content is capped at 1180px; sheets use fluid insets. Recurring content blocks are separated by rules and roughly 18–30px of space rather than identical cards.

At 1050px and below, masthead actions move under the title and the process map becomes two columns. At 850px and below, the rail becomes an above-content chapter disclosure, its links form two columns, and supporting rail notes disappear. At 560px and below, the teaching example stacks, starter buttons fill the width, metadata rows stack and prompt padding reduces. At 1100px and above, the introductory process map uses eight columns; at 1500px and above, reading gutters expand to 60px.

Tables scroll inside a bordered region. Prompts wrap whitespace and long words; links and structured records wrap long identifiers. Printed output hides controls and navigation, expands all chapters, and starts each later chapter on a new page.

## Elevation & Depth

Depth comes from white sheets on a cool canvas, pale annotation surfaces and thin borders. There are no box shadows. Copy confirmation and the manual-copy fallback use fixed positioning and higher stacking order; their boundaries remain flat.

**The Ruled Surface Rule.** Separate content with thin rules, surface color and spacing. The shipped system has no box shadows.

State feedback is immediate. The stylesheet defines no entrance choreography or custom transition timing. The reduced-motion rule enforces automatic scrolling.

## Shapes

Reading sheets and source references have nearly square corners; fields and chapter links use a slightly softer control radius; buttons and copy feedback use the button radius. Thin borders and left annotation rails carry the structural edges. Numbered process steps use circles with tabular numerals. Annotation panels and prompt blocks remain rectangular.

## Components

### Buttons

Compact text controls name their outcome. Primary controls use white text on action blue; secondary controls use blue text on white with a secondary border. Hover darkens the primary fill or adds a pale secondary fill; active primary controls darken again. Default buttons have a minimum height (44px). Small utility variants use shorter heights (38–40px). All share the visible focus treatment. Disabled controls use muted blue-gray fill, text and border.

### Inputs / Fields

Source search uses a full-width white field with a persistent label, control border, control radius and minimum height (47px). The teaching select keeps native behavior and a persistent label. Error and completion messages use colored surfaces and explicit text. The copy fallback uses a selectable, resizable textarea with the cool canvas fill.

### Navigation

Chapter links use secondary ink at rest, a pale hover fill and blue current-page text on a stronger pale fill. Current links gain weight and an aria-current value. Native disclosure summaries expose chapter and research navigation. The mobile chapter disclosure includes visible Show chapters / Hide chapters text.

### Cards / Containers

The reading sheet is the main bordered container. Annotation panels use pale blue with secondary reading text and no shadow. Teaching forms use a plain bordered white rectangle. Prompt blocks use cool canvas, preserved whitespace and wrapping text; their content stays selectable.

### Source References

Small pale blue inline links identify source records. Their compact radius and semibold text distinguish them from ordinary prose links; hover strengthens the background. They are reference links, not filter chips.

### Annotation Rails and Copy Feedback

A thin left rail and inset explanation accompany the teaching form. Copy confirmation is an ink-colored fixed status message with white text. When clipboard copying fails, a bordered manual-copy panel exposes the same text for selection. These components describe the implemented reading kit; their actions remain local.

## Do's and Don'ts

### Do:

- **Do** preserve visible persistent labels and the three-pixel focus outline with its four-pixel offset.
- **Do** pair teaching-example errors and success colors with explicit text and a recovery or completion state.
- **Do** preserve native disclosure behavior, current-chapter indication and a selectable copy fallback.
- **Do** keep diagrams, teaching examples and source identifiers as inspectable HTML structures.

### Don't:

- **Don't** replace ruled reading structures with shadowed floating cards.
- **Don't** encode error, success or the current chapter through color alone.
- **Don't** make long prompt text or source URLs force horizontal page overflow.

Not canonized: the system-sans masthead display treatment is a craft-floor exception; no reusable display rule is derived from it. No implementation repairs are part of this documentation pass.

Evidence: final inline stylesheet and component structure in `index.html`; generation structure in `viewer.template.html`; product context in `PRODUCT.md`; direction in `.impeccable/surfaces/index-html.md`. This records the shipped source, not a raster comp or observed beginner-use result.
