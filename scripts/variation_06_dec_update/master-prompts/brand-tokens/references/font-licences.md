# Font licences, by where the font is used

A font licence can allow one use and forbid another. Check three places for every font: inside an **app**, on a **website**, and in a **logo**. Write the answer for each into the font's licence record.

Every fact below was checked on 2026-12-07 unless it says otherwise. Licences change. If today is more than a few months after that date, or the font is not named here, open the source and read it again. This file is not legal advice.

## How to check any font

1. Open the font's own page or its licence file. Do not rely on memory or on a blog post.
2. Find the licence name and version or date.
3. Answer for app, website and logo: allowed, allowed with conditions, not allowed, or not confirmed.
4. Answer: may the file be subset (unused characters removed) or converted to another format?
5. Write the record (see the end of this file) with the source link and today's date.

If you cannot open the source, the font is "not confirmed" and is not offered.

## Fontshare closed-source fonts (ITF Free Font License)

Applies to fonts whose Fontshare page says "Closed Source / ITF Free Font License". The licence research lists Satoshi, Cabinet Grotesk, Clash Display, General Sans and Switzer in this group. Only Cabinet Grotesk's own page was opened, so check the page of any other font before use. Fontshare's "open source" fonts use the OFL instead.

Source: fontshare.com/licenses/itf-ffl, "Version 2.0 – 17 Aug 2026", read live, checked 2026-12-07.

| Question | Answer |
|---|---|
| App | Allowed. Section 01: "You may embed the Font Software in mobile or desktop applications". Bundle the files unchanged. |
| Website | Allowed. Commercial use and self-hosting with `@font-face` are allowed. Using the Fontshare API is optional. |
| Logo | Not confirmed, check before relying on it. The licence allows commercial use in print, websites and apps, but logo use was not checked. |
| Subsetting or converting | **Forbidden.** Section 02 forbids changing the fonts, including subsetting, format conversion, and changing font names or other metadata, without written consent. |

Rules:

- Ship the files exactly as downloaded. Never subset, strip, rename or convert them.
- Whether the download includes web font files (WOFF2) was not checked. If it does not, do not convert the files yourself. Use the Fontshare API for the website instead.
- Do not point a build tool or font loader that subsets or converts files at one of these fonts. Check what the tool does to the file first.
- **No font pickers.** Section 02 forbids offering the font for third-party users to select in an app, software service, design tool or template editor. Flag any feature that lets users choose fonts, and any white-label theming.
- Do not pass the files to a client, agency or contractor. Each party downloads their own copy.
- A copy downloaded earlier may carry an older licence. Read the licence file in the download.
- Cabinet Grotesk is designed by Indian Type Foundry and is free on Fontshare (fontshare.com/fonts/cabinet-grotesk, checked 2026-12-07). It is not a Pangram Pangram font.

## SIL Open Font License (OFL) fonts

Sources: openfontlicense.org/ofl-faq and openfontlicense.org/webfonts-and-reserved-font-names, checked 2026-12-07.

| Question | Answer |
|---|---|
| App | Allowed, including paid apps (FAQ 1.3, 1.4). The font cannot be sold by itself. |
| Website | Allowed. Self-hosting is allowed. |
| Logo | Not confirmed, check before relying on it. Logo use was not checked. |
| Subsetting | Allowed, with one catch: the Reserved Font Name. See below. |
| Converting to WOFF / WOFF2 | Not a change, as long as the font data is the same apart from compression and the metadata is kept (FAQ 2.2). |

Rules:

- Copy the family's `OFL.txt` and copyright notice into the project and ship them with the font. The FAQ allows leaving the text out when the font is bundled inside a program, and advises against doing so. Also list the font in the app's licences or acknowledgements screen.
- **Reserved Font Name.** Open `OFL.txt` and read the copyright line. If it says "with Reserved Font Name", a subset or otherwise changed font must be renamed. An exception exists for changes that keep the font "functionally equivalent" (same characters, same behaviour); SIL itself says this is hard to meet, so do not count on it.
- A changed font must stay under the OFL.

Families checked in `google/fonts` (`ofl/<family>/OFL.txt`) and the Google Sans Flex repository, 2026-12-07:

| Family | Licence | Reserved name |
|---|---|---|
| Atkinson Hyperlegible Next | OFL 1.1 | none |
| Newsreader | OFL 1.1 | none |
| Fraunces | OFL 1.1 | none |
| Figtree | OFL 1.1 | none |
| Hanken Grotesk | OFL 1.1 | none |
| Schibsted Grotesk | OFL 1.1 | none |
| Google Sans Flex | OFL 1.1 | none |
| IBM Plex Sans, IBM Plex Mono | OFL 1.1 | **"Plex"** |

IBM Plex is fine to bundle and self-host whole. If you subset it, rename it. Only these families were checked; a copy from another site, or an older package, may differ. Read the `OFL.txt` that comes with the files you ship.

## Apple system fonts (San Francisco, New York)

Sources: developer.apple.com/fonts (San Francisco licence text), Apple Human Interface Guidelines, WebKit blog, MDN; checked 2026-12-07. The page showed licence text for SF and SF Compact only. The terms for the SF Pro and New York downloads were not read, so treat them as carrying the same limits until read.

- The licence allows the font files for mock-ups of Apple-platform interfaces only. It says "You may not embed the Apple Font in any software programs", and it forbids use in website content and on non-Apple platforms.
- So: never copy SF or New York files into an app, a website or an Android build. Call the system font instead. An iPhone app gets it from the system; see [platform-handoff.md](platform-handoff.md).
- Record a system font with `"status": "system font"`, app and website as `allowed-with-conditions` ("through the system only, no files"), and logo as `not-allowed`: the licence covers interface mock-ups only.
- On Android and Windows the "system font" is a different font. If the brand must look the same everywhere, pick an OFL font.

## Paid fonts

This skill suggests free fonts only. When the owner names a paid font, follow "When the owner names a paid font" in [SKILL.md](../SKILL.md). Facts that were checked:

- Pangram Pangram trial fonts are for personal use that is not commercial. A website needs the Web licence. An app, and a web app, needs the App licence (pangrampangram.com/pages/faq, checked 2026-12-07).
- Atipo's desktop licence forbids converting fonts to web formats (atipofoundry.com/license, checked 2026-12-07). Whether its desktop or web licence covers apps is not confirmed; the page lists apps under licences to ask for.
- Other foundries, including Klim (Söhne), were not checked. Read the foundry's licence page.

## The licence record

One record per font in `$extensions["brand-tokens"].fonts`, keyed by the font's name:

```json
"Figtree": {
  "licence": "SIL Open Font License 1.1",
  "reservedFontName": null,
  "source": "https://github.com/google/fonts/tree/main/ofl/figtree",
  "surfaces": { "app": "allowed-with-conditions", "website": "allowed-with-conditions", "logo": "not-confirmed" },
  "conditions": "Ship OFL.txt and the copyright notice with the font files.",
  "subsettingAllowed": true,
  "dateChecked": "2026-12-07",
  "status": "cleared"
}
```

- `surfaces` values: `allowed`, `allowed-with-conditions`, `not-allowed`, `not-confirmed`.
- `status` values: `cleared`, `pending licence` (named but no licence yet; keep the files out of the project), `system font`.
- `dateChecked` is the day the source was last read, not the day the file was written.
- For a Fontshare closed-source font, `subsettingAllowed` is `false`. The checker fails the file otherwise.
