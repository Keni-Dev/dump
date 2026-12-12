# Record sheet for the app quality pass

Copy this sheet into the answer, or into the project (for example `docs/quality/quality-pass-YYYY-MM-DD.md`), and fill it in. Keep one sheet per pass. Do not overwrite an older one.

**The four marks**

- **passed**: it was run, and it did the right thing.
- **failed**: it was run or read, and it is missing or breaks a rule. If the rule is practitioner guidance, write "failed (guidance only)".
- **not tested**: it was not run. Add "found in code" if you saw it in the code. Give the steps to run it.
- **not applicable**: this app or screen can never be in this situation. Give the reason.

A check that was not run cannot be "passed". A row without a mark is not finished.

## 1. The pass

| | |
|---|---|
| App and version | |
| Date | |
| Full pass or short form, and why | |
| Platforms checked | |
| What was looked at (code, running build, screenshots, list of screens) | |
| Device or simulator used | |
| Who ran it | |
| Assumptions made | |

## 2. References seen

| Link | What it shows | What was taken from it | Seen in browser, or text only |
|---|---|---|---|
| | | | |

If none: write "no references seen", what was tried, and what the owner was asked for.

## 3. States per screen

One row per core screen. One mark per cell. Add the reason for every "not applicable".

| Screen | 1 Loading | 2 Success | 3 Undo, delete | 4 Empty | 5 Invalid input | 6 Offline | 7 Permission denied | 8 Limit reached | 9 Payment failed, sync conflict | 10 Unknown error |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

Where iPhone and Android differ (states 7 and 9), use two rows for the screen, one per platform.

## 4. Response times

| What was measured | Platform | Result | Compared with (number, source, date) | Mark |
|---|---|---|---|---|
| | | | | |

Only a measured time against a platform's own number can be passed or failed. A time that was not measured is "not tested".

## 5. Break-it test

| Block | Step | Platform | What happened | Mark | If not tested: steps to run it |
|---|---|---|---|---|---|
| 1 Fresh account | | | | | |
| 2 Network | | | | | |
| 3 Payments | | | | | |
| 4 Delete, undo, permissions | | | | | |
| 5 Every control, same words | | | | | |
| 6 Leave and come back | | | | | |

In the short form, write "not tested in the short form" for every step that was left out.

## 6. Same words everywhere

| Check | The two places that differ, with both wordings | Mark |
|---|---|---|
| | | |

## 7. Result

| Passed | Failed | Not tested | Not applicable |
|---|---|---|---|
| | | | |

**What is left before release** (every failed and not tested row, most serious first):

1.

Do not write "ready to ship" while this list has anything in it.

**Sent to other skills** (looks, motion and haptics, payment messages, price):

-
