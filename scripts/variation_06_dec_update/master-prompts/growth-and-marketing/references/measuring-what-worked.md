# Measuring what worked

How an owner working alone can tell which channel brought which users, and what the numbers can and cannot say. This file is also where the paid ads guard sends an owner who cannot yet see which installs came from which ad.

Reading a real table of numbers is the job of the [data analysis prompt](../../research-development/06_data_analysis.md). Designing a proper test is the job of the [experiments prompt](../../research-development/08_prototyping_and_experiments.md). This file gets the owner to the point where there is something to read.

**Platform facts here were checked on 2026-12-11. Recheck after 2027-06-11**, and before spending money. If you cannot open the source, write "not confirmed today".

## The one idea

**Give each source its own door.** If every post, creator and ad sends people through the same link to the same page, nobody can tell afterwards who came from where. If each has its own link or its own page, the count at each door is the answer.

## Ways to make separate doors

| Way | What it is | Checked facts | Not checked |
|---|---|---|---|
| A separate store page per source (iPhone) | Apple's custom product pages: up to 70 per app, each with its own link | The limit and the keyword feature: row S2 in [store and search facts](store-and-search-facts.md) | Exactly which counts App Store Connect shows per page. Open App Store Connect and look before relying on it. |
| A separate listing per source (Android) | Google Play custom store listings: up to 50, and a listing can be aimed at ad traffic | Row S5 in [store and search facts](store-and-search-facts.md) | Exactly which counts the Play Console shows per listing |
| The ad platform's own report | Each ad platform reports the installs it counts for each ad | For Apple Ads: the install-tracking answer says "not from an ad" for campaigns that use age or gender targeting (row P4 in [paid ads basics](paid-ads-basics.md)). For Meta: which reporting windows exist and the double-counting rule (rows P6, P7). | How each platform decides an install "belongs" to an ad. Read its help page. |
| A tagged link (website) | A link with a label on the end that the site's analytics can read | None needed; this is how web links work | Which analytics tool the owner uses and what it shows |
| A code or a question | A code typed at sign-up, or one question in the app: "Where did you hear about us?" | None needed | People skip questions and forget. It gives a rough share, not a count. |

**Links that open the app.** Firebase Dynamic Links, a Google tool many older guides recommend for links that open an app or its store page, shuts down on **2027-01-11**. After that its links return an error. Do not build on it; if the owner uses it, plan a replacement. (Source: [Firebase Dynamic Links FAQ](https://firebase.google.com/support/dynamic-links-faq), page updated 2026-12-10, checked 2026-12-11. The date has moved before. Read the page again before relying on it.)

## For the paid ads guard

The guard asks: "If you ran two ads tomorrow, where would you look to see how many installs each one brought?"

The owner passes that part when they can name a place they can open today. For example: "the campaign report in Apple Ads", "the two custom product pages in App Store Connect", "my site analytics, by link label". To get there:

1. Pick the way from the table that fits the platform.
2. Set it up with no ad running. For example, make the custom page or the tagged link.
3. Send a little free traffic through it (one post, a message to a few people) and check that a visit shows up where the owner expects.
4. Write down where to look. That sentence is the owner's answer to the guard.

If the owner cannot do this yet, the answer is "not yet", and the guard holds unless the owner passes it in their own words (see `SKILL.md`).

## What to count

For every channel, write each count as **what, out of what, over which days**. "Conversion was 20%" means nothing until it says 20% of whom.

| Step | Count | Out of |
|---|---|---|
| Saw it | Views of the post, ad or search result | (the platform's own count) |
| Came | Visits to the store page or site through this source's door | Views, if known |
| Installed or signed up | First-time installs or sign-ups through this door | Visits through this door |
| Used it | People who finished the first real action in the product | Installs through this door |
| Came back | People who opened it again on a later day | Installs through this door |
| Paid | People who started paying | Installs through this door |
| Cost | Money and hours spent on this source | (per install and per payer, once there are enough to mean anything) |

Count "came back" and "paid", not only installs. A channel that brings many installs that never return is not working. What to do about people who leave belongs to [user-retention](../../user-retention/SKILL.md).

Keep the event names the project already uses. Do not invent a second set.

## What the numbers cannot tell you

- **Small counts are mostly chance.** With a few dozen installs, a gap between two sources can come from luck alone. Say so. Do not name a winner. The experiments prompt explains what a small test can and cannot support.
- **Each platform counts by its own rule.** How each ad platform decides that an install belongs to its ad was not checked here. Two platforms may both count the same install, so do not add their totals together. Read each platform's help page before comparing them.
- **Many people cannot be tracked.** On iPhone, most App Store searches come from devices with Personalized Ads turned off (Apple: 78 percent of search volume on iOS 17 and later, its 2024 financial year; row P5). Counts are a floor and a rough guide, not a full record.
- **Timing changes the answer.** A report that counts installs within 1 day of a click and one that counts within 7 days will not agree (row P6 lists which windows Meta still reports). Compare like with like.
- **The same event sent twice is counted twice** unless the IDs match (row P7).
- **"After" is not "because of".** Installs rising in the week of a post may have other causes: a store feature, a season, another post. Without a comparison it is a guess. Label it as one.
- **Someone else's benchmark is not your baseline.** Compare this month with the owner's own earlier weeks, not with a vendor report.

## The record to keep

One line per thing tried. Simple enough to keep in a notes file.

| Date started | Channel and what was done | Its own link or page | Money and hours | My guess beforehand | What I counted (what, out of what, which days) | Decision |
|---|---|---|---|---|---|---|

The guess goes in **before** the run. The decision is one of: stop, change one thing and run again, keep going.

## When the owner brings numbers

1. Ask what each number counts, out of what, and over which days.
2. Check that each source had its own door. If not, say plainly that the sources cannot be told apart, and set up doors before the next run.
3. Do not explain a rise or a fall with a cause that was not measured.
4. Hand the table to the [data analysis prompt](../../research-development/06_data_analysis.md). If the owner wants to test one change properly, hand that to the [experiments prompt](../../research-development/08_prototyping_and_experiments.md).
