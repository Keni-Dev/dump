# Consistency audit: same words, same places, same status

Checked on 2026-12-11. Recheck after 2027-06-11.

Use this when the owner asks "do my screens say the same thing everywhere?", and in block 5 of [the break-it test](break-it-test.md).

Everything in this file is **practitioner guidance**. No standard or platform rule was checked for it in the research. Mark a row **passed** when the screens agree. Mark it **failed (guidance only)** when they differ, and write the two places and both wordings. Mark it **not tested** if you did not see both screens. A difference the owner chose on purpose stays, with the reason written down.

## How to run it

1. Pick four screens: the first screen, the main work screen, the limit or upgrade screen, and the billing or account screen. Add any screen the owner named.
2. Look at them side by side. From code, read the text strings. From a build or screenshots, read the screens.
3. Go through the table. For every difference, write both places and both wordings.

## What to compare

| # | Check | Example of a difference |
|---|---|---|
| 1 | **One name for one thing.** The main object has the same name on every screen, in buttons, titles, messages and errors. | "Habit" on the list, "Routine" in settings, "Task" in an error |
| 2 | **One name for each plan and each limit.** | "Pro" on the upgrade screen, "Premium" in settings |
| 3 | **The same count everywhere.** A limit or usage number matches on every screen that shows it. | "2 of 3 used" on the list, "1 left" wrong on the upgrade screen |
| 4 | **Navigation stays put.** Back, close and the main tabs are in the same place on every screen. | Close is top-left on one sheet and top-right on the next |
| 5 | **Status notices look and sit the same.** Offline, payment problem and sync notices use one place and one style of wording across screens. | Offline is a top banner on one screen and a pop-up on another |
| 6 | **The same action has the same word.** | "Delete" here, "Remove" there, for the same thing |
| 7 | **Errors sound like one app.** The same kind of failure gets the same kind of message. | "Oops!" on one screen, a raw error code on another |
| 8 | **Dates, times and money are written one way.** | "Jan 5" and "05/01" in the same app |

## What goes elsewhere

- Whether the notices *look* alike (color, size, spacing): [ui-visual-craft](../../ui-visual-craft/SKILL.md).
- Whether they *move* alike: [interaction-motion](../../interaction-motion/SKILL.md).
- What a payment notice should *say*: [user-retention](../../user-retention/SKILL.md).

## Not confirmed

The research report asked that a tap show a result "within 100 ms" to count as alive. That number is not a standard. Record a tap that visibly does nothing. Do not time it against 100 ms.
