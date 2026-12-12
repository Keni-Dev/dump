# Web

Ask which browsers matter before using this page. All support rows come from the web-platform-dx "web-features" data, MDN or the browser's own notes and are **checked 2026-12-08**. Browser support changes fast: re-check a row before using it to fail a review.

"Baseline Newly available" means the feature works in the current versions of Chrome, Edge, Firefox and Safari. "Widely available" means it has done so for about 30 months. Newly available features are still missing for many real users, so detect them and give a fallback.

## Support table

| Feature | Status | Versions | What to do |
|---|---|---|---|
| `prefers-reduced-motion` | Baseline Widely available since January 2020 | all main browsers | Use it. |
| CSS `linear()` easing | Baseline Widely available since 2026-06-11 (new 2023-12-11) | Chrome/Edge 113, Firefox 112, Safari 17.2 | Fine to use. Keep a plain easing as the fallback for old devices. |
| Same-page View Transitions (`document.startViewTransition`) | Baseline Newly available since 2025-10-14 | Chrome/Edge 111, Safari 18, Firefox 144 | Use with a check: `if (document.startViewTransition)`. Without it, change the page with no transition. |
| View transition **types** | Later in Firefox (147) than the base feature | | Code that depends on types needs a fallback. |
| **Cross-page** View Transitions (`@view-transition { navigation: auto }`) | **Not Baseline** | Chrome/Edge 126, Safari 18.2, Firefox: treat as not supported | Treat as an extra. The page must work without it. |
| Scroll-driven animations (`animation-timeline: scroll()` / `view()`) | Baseline Newly available since 2026-10-27 | Chrome/Edge 115, Safari 26, Firefox 159 | Very new in Firefox. Wrap in `@supports (animation-timeline: scroll())`. |

Interop 2026 lists View Transitions and scroll-driven animations as focus areas. That is a goal for passing shared tests, not a promise that a feature has shipped everywhere.

Do not write "View Transitions are Baseline" without saying which of the two features is meant.

## Which tool for which job

| Job | Use | Label |
|---|---|---|
| A state change (hover, open, selected) | CSS transition. It can be interrupted and redirected. | **checked** as stated by Emil Kowalski (practitioner source) |
| A set sequence that never needs redirecting (a loader, an entrance that plays once) | CSS `@keyframes`. It restarts if interrupted. | same |
| Dragging, release-with-speed, springs that must be caught mid-way | A JavaScript spring (for example Motion). CSS cannot read pointer speed. | **practitioner guidance** |
| A spring shape on a simple state change | `linear()` with a generated curve. Fixed length. | **practitioner guidance** (Chrome's guidance describes the technique) |
| When the page's main thread is busy | Prefer CSS or the Web Animations API over a JavaScript frame loop. | **practitioner guidance** (Kowalski; MDN describes the same mechanism) |

## Which properties are cheap to animate

- `transform` and `opacity`: safe everywhere. web.dev's guidance is to keep animation to these two.
- `filter`: often accelerated, but it depends on the browser.
- `background-color`, `clip-path`: not guaranteed. Measure before relying on them.
- Avoid animating `width`, `height`, `margin`, `padding`, `top`, `left`: they make the browser lay the page out again on every frame (web.dev).
- "Only transform and opacity run off the main thread" is too strong, and no current official list was found. Use the lines above.

`linear()` is not accelerated by itself; the property it animates decides. A WebKit bug report from April 2026 said Safari ran `linear()` animations on the main thread. Whether current Safari still does: not confirmed, check before relying on it.

Motion (the library once called Framer Motion) runs some values through the Web Animations API and the rest in JavaScript on the main thread. Which is which is not fully listed in its docs.

A frame at 60 per second is 16.67 ms, but the browser needs part of it. Google's older RAIL guidance said aim for about 10 ms of your own work per frame; RAIL has since been replaced by Core Web Vitals. Frame-rate problems go to `master-prompts/performance-audit-prompt.md`.

## Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  .sheet { transition: opacity 200ms ease-out; transform: none; }
}
```

- Replace movement with a color or opacity change. MDN's own example swaps a scaling animation for a dissolve. The 200 ms is **practitioner guidance**; no source sets it.
- Never use a blur as the replacement. See [reduced motion](reduced-motion.md).
- Put smooth scrolling inside `@media (prefers-reduced-motion: no-preference)`.
- In JavaScript read `matchMedia('(prefers-reduced-motion: reduce)')` and listen for its `change` event, so a change of setting while the page is open is picked up.
- The blanket reset (`* { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }`) is a safety net only. It does not touch JavaScript animations, and writers on the subject disagree about it. The reason for 0.01 ms and not 0 is sound: the CSS Transitions spec says a transition with a total duration of 0 never starts, so `transitionend` never fires. Whether `animationend` behaves the same way: not confirmed, check before relying on it.
- Honoring this setting does not cover autoplaying content. Anything that starts by itself, runs for more than five seconds and sits beside other content also needs a visible pause, stop or hide control (WCAG 2.2.2).

## Small things worth doing (practitioner guidance, Emil Kowalski)

- A dropdown or popover grows from its trigger: set `transform-origin` to the trigger's position. Radix exposes `--radix-popover-content-transform-origin`. (Other Radix variable names were not re-checked.)
- A web drawer in the iPhone style: Vaul uses 0.5 s and `cubic-bezier(0.32, 0.72, 0, 1)`. **checked** against Vaul's source; it is one library's choice and may change.

## Not confirmed, check before relying on it

- That scroll-driven animations always run off the main thread.
- Firefox support for cross-page View Transitions (one site says "partial"; Mozilla's tracking bug is still open).
- AI streaming patterns (shimmer while thinking, word-by-word text, a blinking cursor, "100 to 300 ms"): a design suggestion with no study or standard behind it.
