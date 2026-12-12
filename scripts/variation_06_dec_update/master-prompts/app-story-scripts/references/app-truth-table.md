# The truth table

The truth table ties each thing the video claims to something the app really does. Build it **before** writing the beats. A beat that cannot point to a row is not written.

## Why it exists

Numbers and claims drift when they are retold. In the research behind this skill, several well-known app success figures turned out to be missing from the source they were credited to, or changed on the way. A solo builder's video must not add to that. One false line can also get a store preview rejected or an advert pulled.

## How to build it

1. **List the claims.** Everything the video will say or show about the app: what it does, how many steps it takes, what the user sees afterwards, any number, any quote.
2. **Find the screen.** For each claim, name the real screen and state that shows it.
   - If you are inside the app's project, read the code to find the screen (a SwiftUI view, a React Native screen, a web page) and what happens on the action. Record the file.
   - If you can run the app or see a screenshot or recording, look at it.
   - If you can do neither, ask the owner which screen shows it.
3. **Record how you know.** Use one of these exact words:
   - **seen running**: you saw the app do it (a run, a recording, a screenshot).
   - **seen in code**: you read the code that does it. Code alone does not show how it looks on screen, so say so.
   - **owner says**: the owner told you. Put it in "Open questions" to confirm on the build that will be filmed.
4. **Record the build and the date.** The version or build number the video will show, and the date you checked. If the build is not known, write "build not given" and ask.
5. **Drop what has no source.** A claim with no real screen and no real source gets the status "no real source: left out". It stays in the table so the owner can see what was dropped. It does not appear in any beat.

## The table

| Ref | Claim | Screen and state that shows it | How known | Build | Checked on | Status |
|---|---|---|---|---|---|---|
| T1 | Logging a habit takes one tap | Today screen; tap a habit row; the row ticks | seen in code (`TodayView.swift`) | 1.0 (12) | 2026-12-11 | used in beats 3, 4 |
| T2 | "Thousands of users" | none | none | n/a | 2026-12-11 | no real source: left out |

Every beat's `truth_ref` names one or more rows (T1, T2...). A beat that only names the problem, before the app appears, still needs a row: either the owner's own statement of the problem ("owner says"), or the real screen of the old way if it is shown.

## Proof used

Proof is anything that asks the viewer to believe a result: a user count, a rating, a review, a quote, revenue, a press mention.

- It comes only from the owner, pasted, with **where it came from** and **its date**.
- Record it in the "Proof used" section of the script file, word for word.
- Do not round up, do not reword a review, do not turn "about 900" into "nearly a thousand".
- With no real proof, write "none", and make the proof beat a real demo of the app. **Never write placeholder proof**, such as "X users" or "[review here]". A placeholder can reach a published video.
- A real demo's sample figures (a streak of 3, a list of five habits) go in `demo_data` so nobody mistakes them for results.

## Honesty rules for every script

1. No invented testimonial, review, user quote, user count, revenue, rating or "as seen in".
2. A first-person line ("I wasted four hours a week") is written only if the owner said it. If you shaped it from the owner's rough words, list it in "Open questions" for the owner to confirm.
3. Every statement about the app is true in the build being filmed and shown on a named screen.
4. No fake before-and-after. No staged result shown as real use. Nothing a store preview could not honestly show.
5. A result shown in the video is what a first-time user gets in the first session. Not a long-term outcome.
6. A paid feature shown in a store preview carries the disclosure line (see [store video rules](store-video-rules.md), row SV3).
7. Numbers come from the owner with source and date, or they are left out.
8. Never say the script "will" perform. List what to measure instead.
9. Do not copy a line from a real video. Record the pattern learned, in your own words.

## If the app changes

The truth table is true for one build. If the owner films a later build, the rows must be checked again and a new version of the script saved. Say this in the reply when the build is still changing.
