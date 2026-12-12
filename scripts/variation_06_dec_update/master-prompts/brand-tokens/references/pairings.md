# Starting pairings (free fonts only)

Ten places to start. They are starting points, not a ranking. The "feels like" column is a design opinion. Let the references you collected, the product and the owner's words decide.

Licence facts come from [font-licences.md](font-licences.md), checked 2026-12-07. Short forms used in the table:

- **OFL**: SIL Open Font License 1.1, no reserved name. App and website: allowed; ship `OFL.txt`. Subsetting allowed.
- **OFL, name reserved**: the same, but a subset must be renamed.
- **ITF**: Fontshare's ITF Free Font License v2.0. App and website: allowed; ship the files unchanged. **No subsetting, no converting, no user font pickers.**
- **Logo**: not confirmed for any font here. Logo use under the OFL and the ITF licence was not checked. Check before relying on it, and write `not-confirmed` in the record.

| # | Display | Body | Feels like | App | Website | Logo | Notes |
|---|---|---|---|---|---|---|---|
| 1 | Fraunces | Figtree | Warm, calm, a little bookish | OFL | OFL | not confirmed | Serif headings with a friendly sans. |
| 2 | Newsreader | Hanken Grotesk | Trustworthy, made for reading | OFL | OFL | not confirmed | Good where there is a lot of text. |
| 3 | Schibsted Grotesk | Newsreader | Clear, news-like, direct | OFL | OFL | not confirmed | Sans headings over a serif body. |
| 4 | Figtree | Figtree | Friendly and simple | OFL | OFL | not confirmed | One family. Fewest files to load. |
| 5 | Atkinson Hyperlegible Next | Atkinson Hyperlegible Next | Plain, clear, access first | OFL | OFL | not confirmed | One family. See the legibility note below. |
| 6 | IBM Plex Sans | IBM Plex Sans, with IBM Plex Mono for numbers and code | Technical, exact | OFL, name reserved | OFL, name reserved | not confirmed | The name "Plex" is reserved. Ship whole files, or rename a subset. |
| 7 | Google Sans Flex | Google Sans Flex | Neutral, modern | OFL | OFL | not confirmed | One family. |
| 8 | Cabinet Grotesk | Hanken Grotesk | Bold, editorial | ITF | ITF (display), OFL (body) | not confirmed | Cabinet Grotesk is by Indian Type Foundry, free on Fontshare. Its page lists mostly Latin-alphabet languages. |
| 9 | Clash Display | Satoshi | Loud headings, clean body | ITF | ITF | not confirmed | Both are Fontshare fonts. Their own pages were not opened: confirm each says "ITF Free Font License" before use. |
| 10 | General Sans | Newsreader | Swiss-neutral with a reading serif | ITF | ITF (display), OFL (body) | not confirmed | General Sans's own page was not opened: confirm its licence before use. Switzer is a similar option with the same caveat. |

## What was not checked

- Which languages and scripts each font covers. Open the font's page when a launch language is not written in the Latin alphabet.
- Which weights exist and whether there is a variable file.
- Any font not in this table. Space Grotesk, Instrument Serif, Geist, Manrope and others often suggested elsewhere were not checked. Read their licence before offering them.

## Choosing among them

- **Start from the job.** How much reading is there? Are there many numbers? What languages? How small is the smallest label? Pick for that first and for mood second.
- **One family is a fine answer.** Two fonts are not better than one.
- **An approved font stays.** If the owner already uses a font and it is licensed for the surface, keep it. A font being popular is not a reason to replace it.
- **System font is allowed.** For an iPhone-only app the system font is a valid body choice: it costs nothing to load and scales with the user's text size by default. Pair it with a display font for character. Remember it looks different on Android and the web.
- **Define the roles together.** Choose display, title, heading, body, small and caption as one set, then look at real strings from the product at the smallest size.

## What the legibility research does and does not say

- No font is "the most readable" for everyone. In one study each reader was about 35% faster in their own fastest font than in their slowest, and the font they liked did not predict their speed (Wallace et al., ACM TOCHI 2022, 352 readers kept of 500, online, English paragraphs; checked 2026-12-07). Do not claim a font is fastest. In an app built for long reading, a reader font switch can be worth offering, using fonts whose licence allows it.
- For tiny glance labels only: one lab task found all-lowercase took 26% longer and condensed type 11.2% longer (reported by NN/g, checked 2026-12-07; single made-up words, one typeface, small sizes; the original paper was not opened). Use this only as a reason to avoid condensed, all-lowercase type at the smallest sizes. It is not a general rule about text.
- Claims that x-height decides reading speed are too weak to use.
