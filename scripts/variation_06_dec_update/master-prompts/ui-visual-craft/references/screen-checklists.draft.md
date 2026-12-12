> **Draft note (2026-12-11).** Draft copy of `screen-checklists.md`. One change: a pointer line was added at the end of "Empty, error and loading states", sending the question of whether each state exists to the app-quality-pass skill. Nothing else was changed. The original stays in use until the owner adopts this draft.

# Screen checklists

Read only the part for the screen in front of you.

**The three labels**

- **standard**: a published standard. Can fail a review.
- **platform guidance**: what Apple, Google or a store says in its own documents. A stated minimum or requirement can fail a review. Advice worded as "consider" is reported as a suggestion.
- **starting default (change with a reason)**: a practitioner habit. No standard is behind it. It can never fail a review. If the project uses something else and has a reason, keep the project's choice and write the reason down.

Codes such as [I8] or [W1] point to a row in [platform-rules.md](platform-rules.md). That row holds the source, the date checked and the limits. Copy the source and date into your finding. Starting defaults come from practitioner writing (summaries of Refactoring UI, and articles by Kasava and LogRocket), read in December 2026.

Mark each line passed, failed, not tested, or not applicable with a reason. A line you did not check is not tested.

## Checks for every screen

- **platform guidance** iPhone: each control is 44×44 pt by default. Below 44 pt needs a stated reason. Below 28×28 pt fails. [I8]
- **platform guidance** Android: each touch area is at least 48×48 dp with 8 dp between neighbours. The picture inside may be smaller. [A1]
- **standard** Web: each target is at least 24×24 CSS px, or meets one of the exceptions. [W4]
- **standard** Web: text contrast is at least 4.5:1, or 3:1 for large text. Compute it from the two color values and show the number. [W1]
- **standard** Web: whatever is needed to identify a control or see its state has 3:1 contrast, and so does the focus indicator. [W2]
- **platform guidance** iPhone: text uses text styles and grows with the user's text size. Test at the largest accessibility sizes. [I9]
- **platform guidance** Android: content does not sit under the status bar or the gesture bar. [A2] [A3] [A4]
- **starting default (change with a reason)** For native apps, use the web contrast numbers (4.5:1 and 3:1) as the target as well. They are a standard for web content; for apps they are guidance. [W11]
- **starting default (change with a reason)** Spacing comes from one small scale, for example 4, 8, 16, 24, 32, 48, 64. If the project has `space.*` tokens, those win.
- **starting default (change with a reason)** Text weights in a few tiers, for example 600 to 700 for titles, 500 for labels, 400 for body text.
- **starting default (change with a reason)** Do not draw interface icons with emoji. Emoji look different on each platform. If one is used, ask for the reason and check how a screen reader reads it.

Review questions, never failures. Ask "is this here for a reason?" and record the answer:

- A purple or blue gradient as the main visual idea.
- One font at one weight for everything.
- Three equal cards in a row as the whole layout.
- A colored icon tile on every heading.

## Navigation

- **platform guidance** iPhone: glass is used only on navigation and controls that float above content. [I1]
- **platform guidance** iPhone: one prominent action in the toolbar, on the trailing side. [I4]
- **platform guidance** iPhone: a search tab, when there is one, sits at the trailing end of the tab bar. A tab bar that shrinks on scroll works on iPhone only. [I5]
- **platform guidance** Android: the bottom bar and its last item clear the gesture bar. [A2] [A3]
- **platform guidance** Android: before calling a Material component "outdated", ask which library and version the app uses. [A6]
- **standard** Web: a focused item is not fully hidden behind a sticky header or footer. [W5]
- **starting default (change with a reason)** Show where the person is: the current tab or section is marked. Baymard reports that 94% of large mobile shopping sites do not show the current section in their main navigation ([Baymard](https://baymard.com/research/mcommerce-usability), checked 2026-12-07; headline figure only, shopping sites only). Use it as a reason to check, not as a target.
- **starting default (change with a reason)** Do not force every action into a "thumb zone" at the bottom. People shift their grip. [X3]
- Review question: is a frequent action sitting in a top corner? This is a practitioner rule of thumb with no study behind it. Ask whether it is reachable enough for this app.

## Cards and lists

- **platform guidance** iPhone: lists, cards and body text are not on glass. [I1]
- **platform guidance** iPhone: tappable rows and the controls inside them meet the control sizes. [I8]
- **platform guidance** Android: a switch or checkbox in a row has a 48 dp touch area, or the whole row is the touch target. [A1]
- **platform guidance** iPhone, when nested rounded shapes are used: `ConcentricRectangle` and `containerShape` exist from iOS 26. Check the exact code in Xcode. [I7]
- **starting default (change with a reason)** No fixed row height where text can grow or wrap. [X1] [X2]
- **starting default (change with a reason)** A soft two-layer shadow for raised cards.
- Not confirmed, check before relying on it: Material list row height (56 dp) and card corner (12 dp). Do not use these to fail anything.
- Follow the kit's visual craft file for alignment inside rows and for consistent card edges.

## Forms

- **standard** Web: do not ask people to re-enter what they already gave in the same process. [W5]
- **standard** Web: sign-in does not depend on a memory or puzzle test alone. [W5]
- **standard** Web: a field's edge needs 3:1 contrast only when the edge is what identifies the field. A field identified another way does not fail on its border. [W2]
- **standard** Web: content survives the user's own text spacing settings. [W3]
- **platform guidance** iPhone and Android: every field, button and toggle meets the size rule for its platform. [I8] [A1]
- **starting default (change with a reason)** An error message says what is wrong with *this* input and how to fix it. Baymard reports that 93% of large mobile shopping sites show only generic error messages ([Baymard](https://baymard.com/research/mcommerce-usability), checked 2026-12-07; headline figure only, shopping sites only).
- **starting default (change with a reason)** A single-column form between about 300 and 500 px wide on the web.
- **starting default (change with a reason)** Field labels have room to grow 2 to 3 times in translation. [X1]
- Not confirmed, check before relying on it: Material text field height (56 dp).

## Dashboards

- **standard** Web: chart marks and other graphic parts needed to read the data have 3:1 contrast against what is next to them. [W2]
- **starting default (change with a reason)** About three or four sections, and no more than six to eight cards, on one screen.
- **starting default (change with a reason)** A line of reading text between about 45 and 75 characters long.
- **starting default (change with a reason)** Empty space is somewhere around 40 to 60% of the screen. Dense screens for frequent comparison may use much less; see the kit's product types file.
- Follow the kit's visual craft file: a chart only when real data and a real comparison exist; a number with enough context to understand it.

## Empty, error and loading states

- **standard** Web: text in these states meets the same contrast numbers as any other text. [W1]
- **platform guidance** The action in an empty or error state meets the size rule for its platform. [I8] [A1]
- **platform guidance** Android: new loading components (`LoadingIndicator`, wavy progress) exist in Compose Material3 1.5.0. They matter only if the app uses Compose. [A7]
- **starting default (change with a reason)** Each state says what happened and offers one next step.
- **starting default (change with a reason)** Unknown or missing data is shown as unknown, never as zero or as success. (From the kit's verification file.)
- How a loading state moves belongs to the motion skill. Here, check only that the state exists and reads clearly.
- Whether each state exists at all (empty, error, offline, permission denied, limit reached, payment failed), what it says and what it does: see the [app-quality-pass](../../app-quality-pass/SKILL.md) skill.

## Dark mode

- **standard** Web: measure every text and control pair again in dark mode. A pair that passes in light mode can fail in dark. [W1] [W2]
- **platform guidance** iPhone: prefer the system background colors. Pure black is allowed; Apple's own dark background is pure black. [I14]
- **platform guidance** iPhone with glass: test with the user's glass setting at its clearest and at its most tinted, and with Reduce Transparency and Increase Contrast on. Do not predict the result; test it. [I11] [I12]
- **platform guidance** Web: set `color-scheme` so form controls and scrollbars match. You still style your own content. [W9]
- **starting default (change with a reason)** Android and web: pure black or dark grey is a choice, not a rule. Material 2 suggested #121212 ([Material 2, Dark theme](https://m2.material.io/design/color/dark-theme), seen through a search summary on 2026-12-07). Pick one on purpose and check that raised surfaces can still be told apart.
- **starting default (change with a reason)** Offer a light mode as well, and test small text in dark mode. [X4]
- **starting default (change with a reason)** APCA may be shown as a second opinion for dark mode. Name the tool. It never decides pass or fail. [W8]
- Take dark colors from `color.dark.*` in `brand-tokens.json` when it exists. A dark palette that fails here goes back to brand-tokens.
- Not confirmed, check before relying on it: Material 3 dark surface tone 10, primary tone 80, "avoid pure black" as a Material rule, three built-in contrast levels.

## Localization and right-to-left

- **starting default (change with a reason)** Use start and end, not left and right: `leading` / `trailing` in SwiftUI, `start` / `end` styles in React Native, logical properties such as `inset-inline` and `margin-inline` on the web.
- **platform guidance** Flip: the back arrow, progress controls, ordered navigation, and icons that show forward or backward movement. [I15] [A10]
- **platform guidance** Do not flip: logos, photos, clocks, icons of real-world objects. [I16] (clocks on Android as well: [A10]). The logo rule is sourced to Apple only. On Android, report a mirrored logo as a strong recommendation and say the source is Apple's page.
- **platform guidance** Numbers: digits inside one number keep their order. A row of numbers that shows steps or progress reverses. [I16]
- **platform guidance** iPhone: the checkmark is not flipped. [I16] Android has no confirmed rule for checkmarks.
- **platform guidance** Android: media playback buttons and the media progress bar are not mirrored. [A10] On iPhone, Apple's page does not cover media buttons, so follow the system components.
- **starting default (change with a reason)** Short labels (up to 10 characters) have room for 2 to 3 times their English width. [X1]
- **starting default (change with a reason)** No fixed-height text boxes. Arabic, Thai and Devanagari can need taller lines. Check the line height with real text in that language. [X2]
- Not confirmed, do not state: that Hebrew keeps timelines and media controls left-to-right.
- Right-to-left layout is **not tested** until the app is run in that language. Reading code does not count as a rendered check.
