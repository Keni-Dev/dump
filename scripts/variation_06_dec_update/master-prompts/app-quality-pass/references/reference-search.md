# Reference search: how real apps handle these states

**This step is required, not optional.** Run it before proposing or reviewing any state screen. The owner's standing rule is that design work starts from real, current examples, and that the answer says honestly what was and was not seen.

A reply that only asks a question, or only sends the owner to another skill, needs no search.

## What to search for

| State | Search for | Where |
|---|---|---|
| Empty | Empty screens for first use, cleared lists and "no results" | Mobbin, Refero, Dribbble, Page Flows; live App Store pages of comparable apps |
| Error and unknown error | Error screens, inline form errors, "something went wrong" screens with retry | Mobbin, Refero, Page Flows |
| Offline | Offline banners, "you are offline" screens, "will save when you reconnect" notices | Mobbin, Refero; live apps with the network turned off |
| Permission denied | The screen before a system prompt, and the screen after a denial with a Settings link | Mobbin, Page Flows; Apple's and Android's own sample screens in their documentation |
| Limit reached | Quota and usage screens, "3 of 3 used" badges, limit messages | Mobbin, Refero, Page Flows |
| Payment problem | Billing-problem banners and "update your payment details" notices inside an app | Page Flows, Refero, Mobbin |
| Loading | Skeleton and placeholder screens for the same kind of content | Mobbin, Refero, Dribbble |
| Undo and delete | Undo toasts, "Recently deleted" and Trash views, delete confirm steps | Mobbin, Refero; live apps |

Search for the owner's kind of app too, for example "habit tracker empty state", not only the pattern.

**Live apps.** One of the best references is a comparable app on a phone or in a browser, with the network off or a permission denied. If the session can open one, do. If only the owner can, ask them for two or three screenshots.

## Steps

1. Run a web search for the states in question. Use at least two different searches.
2. Open what the search returns. Look at the design if the page shows it. A tool that fetches a page as text cannot see a design. If the session has a browser tool that shows the page, use it for gallery pages. If it has none, every reference is "text only", and the answer says so.
3. If the search returns nothing from Mobbin, Page Flows, Refero or Dribbble, **try opening one or two of them directly**. Gallery sites often do not appear in search results.
4. Open the live App Store page of one or two comparable apps. Store screenshots rarely show error or offline states, so say so if they do not.
5. Record every reference in the table below.
6. Then do the review.

For a small request about one state, the search may be limited to that one state. It is still run.

## What to record

| Link | What it shows | What was taken from it | Seen in browser, or text only |
|---|---|---|---|
| the exact address opened | the app, the state, what is on the screen | the one idea used, or "nothing" | "seen in browser" if the design itself was viewed; "text only" if only words about it were read |

Put this record near the top of the answer. If nothing was seen, write "no references seen" there instead, with what was tried.

## Honesty rules

- **Text only.** If you read a page's words but did not see its design, write "text only". Do not describe a layout, a color, a position or exact wording you did not see.
- **Use a browser when the session has one.** A plain web search often cannot see these sites: they do not show up in results, or they sit behind a sign-in. If this session has a browser tool (for example the browser pane in the Claude desktop app, or Claude in Chrome), open the sites there and look at the designs themselves, with a screenshot where that helps. The owner may already be signed in there. If a sign-in page appears, ask the owner to sign in on that page, then carry on. Never type a password, create an account or sign out. Record a reference as "seen in browser" only when you looked at the design itself; words read without the design stay "text only".
- **Blocked or missing.** If web search is not available in this session, or a site needs a sign-in this session does not have, say so in plain words, name the site, and ask the owner for screenshots or links. Then carry on with the parts of the work that do not depend on references.
- **Never pretend.** Do not say or imply that you looked at something you did not open. Do not write "apps like X usually..." as if you had just checked. If it comes from memory, say "from memory, not checked today".
- **What a reference proves.** A reference shows what an app does. It is not evidence that the pattern works, however famous the app. See [what not to claim](what-not-to-claim.md).
- **References guide direction.** They are never copied.
- **A reference does not override a rule.** If a real app breaks a standard or platform rule in [screen states](screen-states.md), for example a red border with no words, or one permission screen used on both platforms, record it and say that it breaks the rule. Seeing it in a real app does not make it right.

## Not done in the research

The research behind this skill checked claims against their sources. It did not open Mobbin, Page Flows or Dribbble. So this skill ships with no stored examples. The search above has to be run each time.
