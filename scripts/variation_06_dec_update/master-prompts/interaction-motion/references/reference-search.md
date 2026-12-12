# Reference search for motion (required)

This is the owner's standing rule, applied to motion: **always run a web search for real interaction references before proposing or reviewing motion, record what was used, and say plainly when you could not look.** It is a required step in every route, including small ones. For a small repair the search may be limited to the one component in question. It is still run.

## 1. Search first

Before proposing or reviewing, search for the same component in real products ("bottom sheet", "toggle", "pull to refresh", "toast", "delete confirmation").

Where to look, preferring places that show the thing moving:

- Mobbin, flows and videos
- Dribbble, motion shots
- Page Flows, recorded user flows
- Apple's own design videos (WWDC design sessions, the Human Interface Guidelines videos)
- The product's own demo videos, and demo videos of comparable products
- Screen recordings in app reviews or teardown articles

## 2. Prefer recordings

A screenshot shows where something ended, not how it moved. Use video where there is one.

- If you only saw a still image, record the reference as "still only" and take nothing about timing, easing or order from it.
- If you only read words about the interaction, record it as "text only". Do not describe movement you did not see.

## 3. Record each reference

One line or one small block per reference:

| Field | What to write |
|---|---|
| Link | the page or video opened |
| App and component | for example "Things 3, task completion checkbox" |
| What was seen | video, still only, or text only |
| What moved | position, size, opacity, color; in what order |
| Rough timing | count frames at the recording's frame rate (at 60 frames per second one frame is about 16.7 ms). Always write "estimated from video". A recording may be sped up, slowed down or re-encoded, so it is never a measured value. |
| What was taken | the one idea carried over, and why it suits these users |
| What was not taken | anything that conflicts with a checked rule or the project's `emotional_spec.md` |

References guide direction. They are never copied.

## 4. Say plainly when you could not look

**Use a browser when the session has one.** A plain web search often cannot see these sites: they do not show up in results, or they sit behind a sign-in. If this session has a browser tool (for example the browser pane in the Claude desktop app, or Claude in Chrome), open the sites there and look at the designs themselves, with a screenshot where that helps. The owner may already be signed in there. If a sign-in page appears, ask the owner to sign in on that page, then carry on. Never type a password, create an account or sign out. Record a reference as "seen in browser" only when you looked at the design itself; words read without the design stay "text only". A browser can also play the recordings a search cannot.

If web search is not available, a site needs a sign-in this session does not have, or video will not play:

- say so plainly and **name the site**;
- write **"no references seen"** at the top of the output (or "no recordings seen; stills only" when that is the case);
- mark every timing "from checked guidance only";
- **ask the owner for screen recordings or links**;
- carry on with the parts that do not depend on references.

If a search returns nothing from these sites, try opening one or two of them directly. If that also fails, record what was tried.

Never say or imply that you watched, opened or compared something you did not. "Apps like X usually do Y" written from memory is not a reference. If it is used at all, label it "from memory, not seen".

## 5. References never override checked rules

- A reference can show a pattern. It cannot prove that the pattern raises conversion, retention or satisfaction.
- If a reference conflicts with a checked rule (for example it blurs under reduced motion, or bounces a delete button), the rule stands. Record the reference and say why it was not followed.
- A timing estimated from a video is not a checked value. In the output it sits beside the practitioner guidance, with its own label.
- The project's `emotional_spec.md` outranks a reference on brand feel.

## What it looks like in the output

```
References
1. <link> — Mobbin, <app>, delete-account sheet. Video. Sheet rises from the bottom,
   dims the background, about 18 frames at 60 fps (about 300 ms, estimated from video).
   Taken: background dim arrives with the sheet, not after. Not taken: bounce at the top.
2. <link> — Dribbble shot, settings toggle. Still only. Nothing about timing taken.
Could not open: pageflows.com (needs a sign-in). Please send a recording or link
if you have one.
```

Or, when nothing could be seen:

```
No references seen.
Tried: web search (not available in this session); mobbin.com (sign-in needed).
All timings below are from checked guidance only. Please send screen recordings
or links of sheets, toggles and toasts you like.
```

This rule follows the kit's general method for references: see "Research before inventing a new pattern" in `research/ai-design-workflow/SKILL.md`.
