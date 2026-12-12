# Worked lessons from the HRIS prototype

These examples come from Kenny's November 2026 synthetic HRIS prototype review and its saved handoffs. They illustrate decisions and verified defects, not a controlled usability study or universal visual rules. The detailed inventory is kept with the project as `design-workflow-refresh-20261115/FIXES_AND_LESSONS.md`; historical handoffs remain under `hris-v2-mercury-20261111/prototype/app/` in the source workspace. Those project files are not bundled here.

| What happened | Correction or chosen refinement | Reusable check |
| --- | --- | --- |
| A summary count touched its link after explanatory text was removed | Explicit vertical layout and gap | Copy edits must not depend on the removed element for spacing |
| Warning title and explanation ran together | Icon beside a shared text block; bold title above explanation | Check long warnings and shared left edges on narrow screens |
| The position name was centered, but other row cells were high | Centered every relevant body cell | Review the whole row, including long IDs, dates, units and statuses |
| An avatar aligned with a title but not the expanded two-line identity | Preview avatar spans title and metadata | Verify geometry in both collapsed and expanded compositions |
| The table felt heavy despite thin borders | Quieter single-pixel separators with no doubled edge | Contrast, repeated borders and shadows affect perceived weight |
| Large filter fields dominated a table page | Compact visible search and labeled filter disclosures | Keep applied values, reset, keyboard and phone behavior clear |
| A purple training-state chip interrupted the summary card's flow | Plain neutral status text in its footer | Meaning may stay consistent while emphasis changes by context |
| A reason breakdown overloaded the home card | Reasons moved to a named disclosure | Hide optional detail while keeping actionable warnings visible |
| Adopted cards had shrinking bodies and partial footer lines | Corrected inherited flex alignment | Confirm computed layout after adopting a component into its real parent |
| An 11px label fell below the intended floor under 95% scaling | Protected its computed minimum | Test final rendered type size, not only the nominal token |
| Closing header animation jumped to its end | Used compatible start/end clip shapes | Observe reverse motion and intermediate states |
| Sidebar labels sat too close to the rail | Measured parent/child text alignment and rail gap | Include inherited link padding and wrapped active markers |
| The demo's title and ID were unusually long | User approved shorter fictional values | Demo simplification does not justify truncating real data or skipping stress cases |
| A browser test used the wrong destination heading or URL pattern | Corrected the test and reran it | Separate test-tool mistakes from product defects |

The approved HRIS choices included Inter at 95%, restrained surfaces, colored list statuses, a plain training-card state and small repeating initials. Do not transfer those literal settings to every project. Transfer the process: inspect references, explain the task fit, compare the actual composition, preserve meanings, exercise controls and record the user's decision.

Mercury references in this case were supplied screenshots and prior live-inspection records. Atlassian, Carbon and other official guidance informed specific decisions. The kit does not claim to know those companies' budgets, hidden research results or whether their patterns improve HR staff performance. New products still need task-specific research and appropriate user checks.
