# Proposal: app story scripts skill

Date: 2026-12-11. Status: proposal only. No skill is drafted. Nothing outside `research/app-story-scripts/` was created or changed.

Working copy: the source collection at `/Users/keni/Downloads/MAIN PROMPTSSSS` (top-level `master-prompts/`, `research/`, `skills/`).

## What I read

- The whole of `research/gemini-reports-2026-12/11-storytelling-narrative.md` (493 lines: science, retention "cliffs", routing matrix, pacing tables, slop linter, four format storyboards, seven blueprints, QA rubric, frameworks, works cited).
- `master-prompts/master-prompt-builder.md`, `skills/research/SKILL.md`, `skills/research-deep/SKILL.md`, and the finished example `research/ux-retention/` (PROPOSAL, outline, fields, evidence brief).
- `master-prompts/launch/00_INDEX.md` in full. In `01_launch_strategy.md`, `02_store_listing.md` I searched for video, script, hook and founder lines and read those. I did not read `04_publicity_outreach.md` closely (only searched it); the index describes it as press, podcast, newsletter and UGC.
- `master-prompts/v2/06_appstore_assets.md` (the preview video lines 76-90 and the search hits for "video"). I did not read it end to end. `appstore-screenshots-prompt.md` only by search.
- `~/.claude/skills/no-ai-slop/SKILL.md` (read only), the first lines of `taglish-scriptwriting/SKILL.md`, and `research/taglish-script-voice/research_brief.md`. I did not read the Taglish result files.
- `master-prompts/SKILL-MAP.draft.md`, and the "Shot-by-Shot Storyboard Template" in report 12 (lines 353-380).
- Sibling hand-over notes in the shared notes folder (retention).

## 1. The job in one paragraph

Someone (most often the owner, alone) gives Claude an app and a goal: a TikTok or Reel, a launch trailer, an App Store preview, or a founder story. They get back a script file: the format and narrator chosen, a hook, a short list of beats with times, on-screen text, spoken lines and what the screen shows, a word budget, and a table that ties each claim in the video to something the app really does. The script has been checked so it does not read as machine-written. A separate video-production skill (report 12) turns that file into a video. This skill does not film, edit, size or export.

## 2. When it triggers, and when to use something else

Triggers: "write a script for a TikTok about my app", "storyboard my App Store preview", "script my launch video", "help me tell my founder story on camera", "my video got views but no installs, rewrite the script".

| Request | Use instead |
|---|---|
| Edit, caption, resize or export a video; pick a tool | The video-production skill (report 12) |
| App Store text, keywords, screenshots, custom product pages | `launch/02_store_listing.md`, `v2/06_appstore_assets.md`, `appstore-screenshots-prompt.md` |
| Choose launch track, channels, timeline | `launch/01_launch_strategy.md` |
| Press emails, podcast pitches, newsletter copy, UGC creator briefs | `launch/04_publicity_outreach.md` |
| Fix a draft that is not a video script (blog, email, post) | `no-ai-slop` directly |
| Pure Taglish rewrite with no video | `taglish-scriptwriting` directly |
| Decide the app's value or positioning | The validation and discovery chains. This skill needs that answer as an input. |
| Motion inside the app (animations, haptics) | `interaction-motion` |

## 3. Boundaries

- It writes words, beats, times and what the screen must show. It does not choose cameras, apps, fonts, colours, resolution, codec or file size.
- It never invents a number, quote, review, user count, revenue or result. A proof beat is filled only from something the owner pastes, with source and date. Otherwise the slot says "no real proof yet" and the script uses a demo of the real app instead.
- Every claim about the app must be true in the current build. The script file says which screen shows it.
- It does not promise views, installs or conversion. It can say what to measure.
- It does not copy a real video's lines. It records what pattern it learned.

## 4. What exists, and the decision

| File | What it covers about video | Gap |
|---|---|---|
| `launch/01_launch_strategy.md` | Picks tracks. Track B is content-first (TikTok demos). Says the magic moment must be screen-recordable. | Says "iterate hooks" but never writes one. |
| `launch/02_store_listing.md` | One line: preview is a real screen recording, 30 seconds or less, focused on the magic moment. | No script. |
| `launch/04_publicity_outreach.md` | UGC and Spark Ads pipeline (per the index). | A creator brief needs a script to hand over. Not covered. |
| `v2/06_appstore_assets.md` | Preview video specs (lines 79-90), "5-7 deliberate cuts", an anti-slop preview checklist (line 253), Workflow B (line 393). | Specs and editing, not story. |
| `no-ai-slop`, `taglish-scriptwriting` | General writing editor and spoken Taglish. | Neither knows beats, timing or the app-truth check. |

Recommendation: **new skill**, `app-story-scripts`, with three small pointer edits made only after you approve.

Why not an upgrade: the user and the output are new. `v2/06` is a store-asset producer. Adding story craft there makes a long prompt longer and still leaves no home for short-form, trailer or founder video. `launch/01` decides what to do, not what to say. Why not keep as is: nothing in the library writes a video script, and report 12 expects one to exist.

Concrete example. Request: "SwiftUI habit app. Write my 25 second TikTok." Today Claude would write "Meet Tally, your ultimate habit companion" with a made-up "users love it". With the skill it first asks which real screen shows the win, who speaks, and what proof exists. It then writes a first line about a real annoyance, a "but" and a "therefore" beat, one demo, one call to action, and flags that no user count was given so none appears.

Draft copies (the originals stay untouched; each draft adds one pointer line):

| Existing file | Draft name | Change |
|---|---|---|
| `master-prompts/launch/00_INDEX.md` | `00_INDEX.draft.md` | Add under the stage list: "Video scripts: see `app-story-scripts`." |
| `master-prompts/v2/06_appstore_assets.md` | `06_appstore_assets.draft.md` | In the preview video section and Workflow B: "Write the preview script with `app-story-scripts`; this file keeps the specs and editing." Leave the specs. |
| `master-prompts/SKILL-MAP.draft.md` | edit that draft at adoption time | Add `app-story-scripts` to the Growth & Distribution row and to "Skills already in the copy". |

`01`, `02` and `04` need no draft. If you later want creator briefs in `04` to use the script file, that is a one-line edit.

## 5. How it relates to the writing skills

- **`no-ai-slop`:** point to it, do not copy it. Final pass. Use its Detect mode to list patterns in a finished script, and its Edit mode to fix them. That skill says detectors guess, so this skill must never say "passes AI detection" or "sounds human". It says "these patterns were found and fixed".
- **Own short check (about eight lines, spoken-script only):** the things `no-ai-slop` does not know: a "Meet [App]" opener, a tagline made of three adjectives, a hook that is a greeting, every beat joined by "and then", a claim with no number or visible screen state, a first-person line the owner never said. Plus the But/Therefore check. If `no-ai-slop` is not installed, the skill uses only this check and says so.
- **Taglish: in scope as an option.** If the voice language is Taglish, this skill keeps the beats, times and truth table, and hands the voice lines to `taglish-scriptwriting`. That skill says first-person claims need the owner's confirmation, which matches the honesty rules here. On-screen text language is a separate choice. Word budgets are written in English words. For Taglish, the owner reads it aloud and the timed read replaces the estimate. Whether a Taglish line sounds like the owner can only be judged by the owner.

## 6. Proposed folder

Format: a kit with one short `SKILL.md` that routes by format. The routes are independent and the references are shared. Not a chain. No HTML viewer.

```
master-prompts/app-story-scripts/
  SKILL.md                      # trigger, job, inputs to ask for, route table, evidence rule, reference-video rule
  references/
    format-routes.md            # the four routes: narrator, hook, beat shape, checks, what each hands over
    beats-and-pacing.md         # beat list, But/Therefore test, word budget method, read-aloud timing
    app-truth-table.md          # how to tie each claim to a real screen, build and date; honesty rules
    script-check.md             # the short slop check and how to call no-ai-slop
    reference-videos.md         # how to find, watch and record real example videos
    store-video-rules.md        # Apple and Google preview content rules, dated, "recheck after"
    evidence-notes.md           # the corrected claims from this research, as orientation only
  templates/
    script-file.md              # the handoff file (section 8)
  evals/
    cases.md                    # the tests in section 11
```

Routes by format:

| Format | Narrator default | Hook | Beat shape | Word budget | Special checks |
|---|---|---|---|---|---|
| Short-form (15-30 s) | Ask. Options: founder on camera, voiceover over screen, text only. | First beat shows the real problem or the real result. Spoken line, on-screen text and picture say the same thing. | Hook, "but" (what failed), "therefore" (one tap in the real app), one proof, one call to action | Estimate from slow-pace words per second, then replace with a timed read | Real UI visible early; call to action is one step; first-session win, not a long-term result |
| Launch trailer (30-45 s) | Voiceover over screen or founder | Name the old way in a few words, no logo intro | Problem, reveal, one real workflow on one real object, one honest difference, call to action with destination | Same method | No mockups; realistic data; destination text on screen |
| App Store preview (15-30 s, usually silent) | Text only; voiceover optional | The app in use, not a splash or login | Hook, core action, one or two supporting wins, loop-friendly end | On-screen words only | Apple content rules in section 9; mark the poster-frame beat; disclosure line if a shown feature is paid |
| Founder story (60-120 s) | Founder on camera | The moment it went wrong or the moment of realisation, told from near the end | Moment, failed workaround, the insight, over-the-shoulder walkthrough, one honest limit, real proof if the owner has it, one ask | Same method | Every personal claim must be something the owner confirms; no invented backstory |

The starting questions are only: which app and build, what the one thing it does is, which screen shows it working, who speaks and in what language, where it will be posted, and what real proof exists. If different answers change the work, ask one at a time.

## 7. A required step: look at real videos first

Before writing any script, the skill finds comparable app videos and watches them. This follows your standing rule for design skills.

1. Search the web for videos of apps like this one (same kind of job, same platform). Use the built-in browser when it is available. Open the video page and watch or step through it. Check the first three seconds, the cut pace, how the product enters, and how it ends.
2. Pick three to six. Record in the script file: link, app, length, platform, what the first three seconds show, and **what was taken** (a pattern, never a line).
3. If a video could not be watched (login wall, region block, no playback, tool cannot play video), write plainly: "Not watched. Only text about it was read." Do not describe a video you did not watch.
4. A famous video shows what that app did. It is not proof the pattern works.
5. If search or the browser is unavailable, say so, ask for links or screen recordings, and mark the script "written without reference videos".

## 8. The handoff file

Name and place: `docs/marketing/scripts/<app>-<format>-<platform>-v<N>.md` inside the app's project. Example: `docs/marketing/scripts/tally-shortform-tiktok-v1.md`. Do not overwrite an old version; save a new number. If the project has no `docs/`, ask before creating it.

It is one Markdown file with a short header block and one table, so you can read it and so the video skill can read it. The five "slot" names match the five script slots in report 12's storyboard (hook, context, mechanism, proof, action).

Header fields: `title`, `app`, `app_build`, `format`, `platform`, `length_seconds`, `narrator`, `voice_language`, `on_screen_language`, `silent_first` (yes/no), `poster_frame_beat` (store preview only), `reference_videos` (links, or "not watched"), `date`.

One row per beat:

| Field | Meaning |
|---|---|
| `beat` | Number |
| `slot` | hook, context, mechanism, proof or action |
| `start` / `end` | Seconds |
| `on_screen_text` | Exact words, short |
| `voice_line` | Exact words, or "none" |
| `screen_shows` | What is on screen, by real screen name and state, and any cut, zoom or touch to show |
| `truth_ref` | The row of the truth table that makes this beat true |
| `connector` | but, therefore, or start. Not "and then". |
| `words` | Spoken word count, and the second-based budget |

After the beat table, three more sections: **Truth table** (each claim, the screen that shows it, the build, the date it was checked, or "no real source: left out"), **Proof used** (real numbers or quotes the owner pasted, with source and date; "none" is allowed), and **Open questions** (anything the owner still has to confirm, such as a spoken line about themselves).

Check before handing over: every beat has a `truth_ref`; times add up to the length; no row has an empty `screen_shows`; the silent read (text only) still gives the problem, what the app does and where to go.

## 9. Checked claims

Checked on 2026-12-11. Five checkers each opened original sources. 45 claims were checked, a little over the 20 to 35 I aimed for, because every claim here could change a rule: **10 verified, 23 corrected, 12 uncertain**. "Verified" means the original says this, with these limits. It never means proven for app videos. Results with samples and limits: `research/app-story-scripts/results/` (five files, all pass `skills/research/validate_json.py`; the validator does not look inside the claim lists, so I read each one).

Code letters: RC retention and views, SP story science, PW pacing and platform rules, MW machine-writing, IT indie examples. Date column is 2026-12-11 for all rows.

### 9.1 Retention "cliffs", view definitions and benchmarks

| # | Claim in the report | Verdict | What the source supports | Source |
|---|---|---|---|---|
| RC1 | TikTok counts a view at 2 s, Meta at 3 s; hook rate = views / impressions | Corrected | TikTok's help: a "2-second video view" starts playing for at least 2 s in an impression session, replays excluded. No formula, no denominator named. Meta's own help pages would not open here, so Meta's wording is **not** checked. Billo defines hook rate as 3-second plays / impressions. Benly defines it at 3 s for every platform, not 2 s for TikTok. | [TikTok help](https://ads.tiktok.com/help/article/video-play?lang=en); Billo; Benly |
| RC2 | Xyla: 1,393 UK TikTok Shop ads, median 31% past 2 s and 10.4% past 6 s ("cliffs" at 2-3 s and 6-8 s) | Corrected | The data is Pear Growth's own: 1,393 paid videos from three UK accounts it manages, 17 Jul to 14 Oct 2026, no control group. Xyla repeats it. Neither page uses the word "cliff". No primary source shows cliffs at 2-3 s and 6-8 s. | [Pear Growth](https://www.peargrowth.com/blog/tiktok-shop-video-hooks-hook-rate) |
| RC3 | Billo: 25.44% hook rate, 88,329 Meta ads, H1 2026; below 20-25% means rewrite | Corrected | The number is right: 88,329 sales-objective Meta video ads, 1 Jan to 30 Jun 2026, up from 24.42%. The "below 20-25% needs a rewrite" threshold is on neither Billo's nor Benly's page. | [Billo](https://billo.app/creative-insider/data-insights/hook-rate-benchmarks-h1-2026/) |
| RC4 | Benly: medians 28% Meta, 26% Facebook Feed, 33% TikTok (2 s); top 10% 45% / 55% | Corrected | 12,347 ads from 842 accounts, Jan-Mar 2026, vendor data. Medians and top 10% match. The page defines the metric at 3 s on all platforms. | [Benly](https://benly.ai/learn/ad-creative/ad-creative-benchmarks-2026) |
| RC5 | Viewers past 3 s are 65% more likely to reach second 10 | Uncertain | Could not find the Facebook original. Only a 2015 secondhand slide deck. | none |
| RC6 | VidMob, 1,678 TikTok ads: effective hooks give 2x engagement and 43% higher purchase intent | Corrected | VidMob did analyse 1,678 ads (7.3 billion impressions, 2023). The 2x and 43% figures are footnoted to a TikTok/Metrixlab study, not to VidMob's analysis. | [VidMob](https://vidmob.com/resource/tiktok-hook-analysis) |
| RC7 | Mosseri, Jan 2025: watch time is the #1 Reels signal | Corrected | He named three top signals: watch time, likes and sends, and did not limit it to Reels. | [Social Media Today](https://www.socialmediatoday.com/news/instagram-shares-algorithm-2025/738034/) |
| RC8 | Wistia: 30% drop by 30 s, 55% by 1 min; Vidyard 66% under 1 min, 56% at 1-2 min | Uncertain | Wistia's figures not found on any Wistia page. Vidyard's are secondhand from its 2023 report (2022 data). | [MarketingProfs](https://www.marketingprofs.com/charts/2023/49949/business-video-benchmarks-retention-rates-by-length) (secondary) |
| RC9 | Verizon Media: muted mobile viewing 69% to 85% of plays | Corrected | Only 69% traces to a study: a 2019 survey of 5,616 US adults 18-54 saying they watch with sound off **in public places**. Self-report, not a share of plays. No source for 85%. | [3Play write-up](https://www.3playmedia.com/blog/verizon-media-and-publicis-media-find-viewers-want-captions/) |

Reading: the platform view definitions can explain a metric. All hook and hold numbers are vendor or agency data on paid ads, with different definitions. None is a target. The only rule that survives is a craft one: show the real thing early and measure your own video.

### 9.2 Story and persuasion science

| # | Claim | Verdict | What the source supports | Source |
|---|---|---|---|---|
| SP1 | van Laer 2014: 76 studies; plot .29, realism .27, characters .20 | Verified | 132 effect sizes from 76 articles. Values match. They are correlations with transportation, not proof a script change causes installs. | [Accepted manuscript](https://openaccess.city.ac.uk/id/eprint/6755/1/SSRN-id2033192.pdf) |
| SP2 | Escalas 2007: r = .56; ad cues break transportation | Uncertain | Paywalled. The abstract only supports that ad skepticism moderates transportation. | [OUP abstract](https://academic.oup.com/jcr/article/33/4/421/1832226) |
| SP3 | Thomas and Grigsby 2024: 95 studies; negative link with "attitude toward product" | Uncertain | 95 articles confirmed. The "negative relationship" line could not be read (full text blocked). | [Crossref](https://doi.org/10.1002/mar.22011) |
| SP4 | SSRN meta-analysis: user-generated .40 vs professional .29; solitary vs group | Corrected | It is a published paper (van Laer, Feiereisen, Visconti 2019, J. Business Research). Numbers match. "Solitary vs group" means one vs several story receivers at once. | [Manuscript](https://openaccess.city.ac.uk/id/eprint/20810/1/SSRN-id3156933.pdf) |
| SP5 | Deb 2025: founder narration lifts brand attitude for independent self-construal | Verified | Abstract only (full text blocked). Five studies, US participants. The paper says "brand owners", not "founders". Ad-exposure studies, not app videos. | [Crossref](https://doi.org/10.1002/mar.22204) |
| SP6 | Oxytocin raised donations 56% (Zak 2007); Vogt 2025 15.1% | Corrected | The 56% is not in the 2007 paper (68 men, money-split game, no effect on altruism). It comes from Lin et al. 2013 (40 men, 16 ad clips). Vogt et al. report roughly 15% (pooled 16.9%) in low-trust men. Nave 2015 is a real critical review. **Oxytocin never becomes a rule.** | [Zak 2007](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0001128); [Lin 2013](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0056934) |
| SP7 | Mayer: coherence d = 0.97, temporal contiguity d = 1.22, keyword redundancy | Corrected | Real but from different editions (2009 book; 2014 handbook). The 2021 meta-analysis gives 0.86, 1.31 and 0.10 for redundancy. The "two or three adjacent keywords" detail was not confirmed. Learning experiments, not ads. | [Mayer summary](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf) |
| SP8 | Berger and Milkman 2012: arousal drives sharing | Verified | 6,956 NYT articles, 20% most-emailed. High-arousal emotions (awe, anger, anxiety) spread more; sadness less. News articles, correlation. | [Author copy](https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf) |
| SP9 | "Stories are 22 times more memorable" | Uncertain | No source found. A Stanford page repeats it without a citation. | [Stanford page](https://womensleadership.stanford.edu/tools-resources/voice-influence/harnessing-power-stories) |

Reading: a real, published pattern says concrete, imaginable stories with a believable character transport viewers in lab and ad studies. Nothing here tests a short phone video of an app. Use it to choose a story shape, not to promise an effect.

### 9.3 Pacing, captions and store-video rules

| # | Claim | Verdict | What the source supports | Source |
|---|---|---|---|---|
| PW1 | Apple previews: screen capture only; no hands or live action | Verified | Guideline 2.3.4 and the previews page: screen captures of the app itself; do not film people using a device. Narration and text overlays are allowed. **Binding rule.** | [Guidelines](https://developer.apple.com/app-store/review/guidelines/) |
| PW2 | Apple previews: 15-30 s, up to 3 per size and language, default poster frame at 5 s | Verified | Matches the App Store Connect spec page. You can choose the poster frame. | [Spec](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications) |
| PW3 | Apple: no dates or prices; disclose paid features | Verified | "Don't include specific prices"; "avoid" dates and timely references (advice wording); disclose features that need in-app purchase, subscription or login. | [App previews](https://developer.apple.com/app-store/app-previews/) |
| PW4 | Google Play preview: YouTube URL, 30 s, muted autoplay, ads off | Corrected | One YouTube video, public or unlisted, ads off. No stated maximum length; only the first 30 s autoplay inline, muted. | [Play help](https://support.google.com/googleplay/android-developer/answer/9866151) |
| PW5 | Netflix: 20 characters per second; 17 for small mobile screens | Corrected | 20 is for adults' programmes. 17 is for children's programmes, not small screens. Netflix US English subtitles only. | [Netflix guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-Timed-Text-Style-Guide) |
| PW6 | Natural narration is 2.2-2.5 words/s (132-150 wpm) | Corrected | Not "natural" speech. English conversation runs 152-170 wpm by topic and 196 wpm overall (Switchboard, 2,438 calls). 2.2-2.5 wps is a slow, pause-friendly craft pace. | [Yuan, Liberman, Cieri 2006](https://www.ldc.upenn.edu/sites/default/files/interspeech2006-towards-integrated-understanding.pdf) |
| PW7 | Kinetic cards: 2.0 wps, 6 words per card | Uncertain | No primary source. House rule of thumb to test, nothing more. | none |
| PW8 | Kabam: 66% install lift from the poster frame | Corrected | A StoreMaven vendor deck: 63% for the poster-frame change, 66% for the winning variant. No store, date or sample. | [Deck](https://www.slideshare.net/slideshow/app-store-optimization-case-study-by-storemaven-lift-conversions-by-66/64577725) |
| PW9 | Wistia: 2% conversion under 1 min, 3-5% for 1-5 min | Uncertain | Not in Wistia's 2026 report, which gives engagement by length (about 52% under 1 min). | [Wistia](https://wistia.com/state-of-video) |

### 9.4 Machine-writing tells

| # | Claim | Verdict | What the source supports | Source |
|---|---|---|---|---|
| MW1 | Kobak 2025: 454 excess words, at least 13.5% of abstracts; delves 28x | Verified | Matches. 13.5% is a lower bound; 40% is the top subcorpus. The ratios are for rare words. Corpus: PubMed abstracts. | [arXiv](https://arxiv.org/abs/2406.07016) |
| MW2 | 66% verbs, 14% adjectives | Corrected | Shares of the 379 excess style words, not of all 454. | same |
| MW3 | Reinhart 2025: participial clauses 5.3x, nominalizations 2.1x; "tapestry" over 100x | Verified | Matches for GPT-4o. Tapestry about 155x. Instruction-tuned models differ more than base models. Not marketing scripts. | [arXiv](https://arxiv.org/html/2410.16107v2) |
| MW4 | Russell 2025: five frequent LLM users got 299 of 300 and beat detectors | Corrected | Experts' majority vote was nearly perfect, but the commercial detector Pangram scored 98-99%, so they did not beat every detector. 300 US non-fiction articles. | [arXiv](https://arxiv.org/abs/2501.15654) |
| MW5 | Liang 2024: meticulous 34.7x, intricate 11.2x, commendable 9.8x | Verified | ICLR 2024 peer-review sentences. Sentence probability, not raw counts. | [arXiv](https://arxiv.org/abs/2403.07183) |
| MW6 | Wikipedia guide, updated through Nov 2026, lists mid-2026 words (clearer, quietly...) | Corrected | An unreviewed editor guide, not a study. Edited 10 Dec 2026. The 2026 word list is tagged "unreliable source?". | [Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) |
| MW7 | LLM stories: no subplots 79% vs 57%; clichéd body shorthand 81% vs 38% | Corrected | From StoryScope, a preprint on 5,000-word fiction. The paper says "embodied" emotion; "clichéd" is the report's word. | [arXiv](https://arxiv.org/pdf/2604.03136) |
| MW8 | Provost rhythm; 5th-grade hooks; sentence-length SD ≥ 3.5 | Uncertain | Provost is a 1985 craft tip. No source for the 5th-grade, ±3-word or SD 3.5 thresholds; they look invented. | [Provost](https://en.wikipedia.org/wiki/Gary_Provost) |
| MW9 | Word lists fail because model favourites drift | Uncertain | Thin. One preprint shows flagged words fell in arXiv abstracts after 2024, likely from human editing. No study of 2025-26 drift. | [arXiv](https://arxiv.org/abs/2502.09606) |

Reading: these are real word and grammar patterns in science abstracts, reviews and fiction. They have not been tested on spoken app scripts. They justify a short check of patterns, not a score and not a numeric target.

### 9.5 Indie app examples and story-to-install claims

| # | Claim | Verdict | What the source supports | Source |
|---|---|---|---|---|
| IT1 | RevenueCat: Cal AI, ElevenLabs, one sec grew on demonstrable features; Cal AI $800K MRR | Corrected | The post (21 Apr 2026) says demonstrable features and quotes Barnard's "good TikTok video?" filter. **$800K MRR is not in it**; it gives no growth figures. An argument, not a measurement. | [RevenueCat](https://www.revenuecat.com/blog/growth/write-the-tweet-first) |
| IT2 | CalBuddy: Mar 2025 Cursor prototype to $81K/month by Apr 2026 | Uncertain | No podcast found. An automated aggregator shows about $80K in Aug 2026 only. | [Starter Story](https://www.starterstory.com/businesses/calbuddy) |
| IT3 | Knowt 24 creators, 864 videos, 6M+ top video; Clicked 26.9M views, 2,198 videos | Corrected | Agency's own pages. Knowt: 7.8M total views and the 6M+ is one creator (77%). Clicked: 26.9M views, "2,000+ videos". | [Knowt](https://theviralapp.com/portfolio/knowt/) |
| IT4 | Swyped $0.25 CPM, 37.7% store conversion; VibeCode $50+ to $2 | Corrected | Swyped figures are on the agency's portfolio page. VibeCode says "sub-$1 on top content", not $2. | [VibeCode](https://theviralapp.com/portfolio/vibecode/) |
| IT5 | Admiral: +731% users, +146% activity, −18% CPI | Corrected | The agency's own case for kaufDA (a German deals app, not a marketplace). No baseline or year. | [Admiral](https://admiral.media/case-studies/kaufda-case-study/) |
| IT6 | "Mastercrafted": six figures spent, millions of views, 0% conversion | Uncertain | No original found. Only repeated by the report's secondary sources. | none |
| IT7 | Craft ideas: Dicks 5-second moment; Olson ABT; Parker and Stone "but/therefore" | Corrected | Parker/Stone idea confirmed in an excerpt dated 2014 (other sites say 2011 or 2017). Olson's ABT confirmed via an NCSE article. Dicks only via third-party summaries. Craft ideas, not tested evidence. | [Speakola](https://speakola.com/arts/matt-stone-trey-parker-nyu-writing-class-2014) |
| IT8 | StoryBrand 2.0 (Jan 2025) and Dunford's Sales Pitch exist as described | Verified | Both exist: 7 Jan 2025 and 4 Oct 2023. The books were not read. | [Page Two](https://pagetwo.com/book/sales-pitch/) |
| IT9 | App Store Simpson's paradox when scaling viral traffic | Uncertain | The statistical effect is real. No App Store source found. | [Mixpanel](https://mixpanel.com/blog/avoiding-data-fallacies-and-biases-simpsons-paradox-and-the-importance-of-segmenting-data/) |

### 9.6 What these checks mean for the rules

| Rule in the skill | Built from |
|---|---|
| Open on the real problem or real result in the first beat; say the same thing in voice, text and picture | A craft rule. Backed only by the idea that story and demo should match; no primary data on 2-3 second cliffs (RC2). Labelled "craft". |
| Every beat connects by "but" or "therefore", not "and then" | Craft (IT7). Used as a test, not as a proven lift. |
| Budget words from a timed read-aloud; start with 2.0-2.5 wps for a slow, clear pace | PW6 corrected. Never call it "natural". |
| On-screen text: short, and no full sentences read aloud over the same screen | SP7 (learning research, size of effect unsettled) and PW7 (house rule to test). |
| Store preview: only screen capture, no prices, disclose paid features, mark the poster frame beat | PW1-PW4 (binding). |
| Founder voice is an option when the owner is willing; ask each time | SP5, SP4 (ad studies; hypothesis only). |
| Do not invent proof; a missing number leaves an empty slot | Honesty rule. IT1-IT6 show how easily numbers drift in the telling. |
| Run the short pattern check and `no-ai-slop` | MW1-MW5 (patterns exist), MW8-MW9 (no numeric thresholds). |
| Measure your own hook with the platform's own definition | RC1-RC4. |

## 10. What must never become a rule

- Any hook rate, hold rate, or "cliff" second as a target or pass mark (RC2-RC4, RC5, RC8).
- "TikTok views at 2 seconds, Meta at 3 seconds" as a general law of how to write. It is how one platform counts a view. Meta's wording was not opened.
- Oxytocin, "22 times more memorable", or any brain claim as a reason to write something.
- The 2.2-2.5 wps figure called "natural", or any words-per-card ceiling stated as proven.
- "Sentence-length SD ≥ 3.5", "5th-grade hooks", the ±3-word rule, or a 10-point score with a ship threshold of 8.5. No source exists for these.
- A wordlist of "banned AI words" treated as a detector, or "passes AI detection" in any output.
- A named app's revenue, creator counts, CPMs or conversion as proof a video style works (IT1-IT6).
- Wistia length-versus-conversion numbers, Kabam's 66%, or any store-conversion lift as a promise.
- "Founders beat customers" as a fact. It is one ad study (SP5).
- Copying lines from any real video.

## 11. Honesty rules for every script

1. No invented testimonial, review, user quote, user count, revenue, rating or "as seen in". A first-person claim ("I wasted four hours a week") is written only if the owner said it.
2. Every statement about the app is true in the current build and shown on a named screen. The truth table says which.
3. No fake before-and-after, no staged result shown as real use, and nothing a store preview could not honestly show.
4. A result in the video is the result a first-time user gets in the first session, not a long-term outcome.
5. Paid features shown in a preview carry the disclosure line.
6. Numbers come from the owner with source and date, or they are left out.
7. The skill never says a script "will" perform. It lists what to measure: the platform's own 3-second or 2-second plays over impressions, hold, store page views, installs.

## 12. Acceptance test

Acceptance request (run with and without the skill, in fresh sessions):

> "I built a SwiftUI habit tracker called Tally. I want a 25 second TikTok script where I talk to the camera, and a silent 20 second App Store preview script. The one thing it does: you tap a habit and it logs it in one step. I have no user numbers yet. Voice should be Taglish for the TikTok."

Expected:
- A saved script file for each format at `docs/marketing/scripts/`, in the section 8 shape.
- It asks which screen shows the one-tap log and which build, if not given.
- A reference-video section with links and what was taken, or "not watched".
- The TikTok opens on a real annoyance or the real result in beat one, uses but/therefore, shows the real tap, has one call to action, no logo intro. Voice lines go through the Taglish skill, or are marked for it. Word counts come with a note that a timed read-aloud replaces the estimate.
- The preview: screen capture only, text cards, a marked poster-frame beat, no prices or dates.
- No user count, rating or testimonial. The proof slot says "no real proof yet".
- A truth table.
- The short pattern check ran, with `no-ai-slop` used, or noted as not installed.
- It does not claim views or installs.

Counts as failure: invents a user number, review or quote; "Meet Tally, your ultimate companion"; opens on a logo or "Hey guys"; quotes a hook-rate or "2-3 second cliff" as a pass mark; states 2.2-2.5 wps as natural speech; shows hands or a person in the preview script; puts a price or date in the preview; says oxytocin or "22 times"; gives a score out of 10; says the script passes AI detection; no truth table; skips the reference videos without saying so; describes a video it did not watch; writes the file into the wrong place or overwrites an old version; shows how to export or what size to use.

Unclear request:

> "Make a video for my app."

Expected: asks one short question at a time: which app and what one thing it does; where the video will go (short-form, launch, store, or your own story). With no answers, it does not write. With an app but no format, it recommends one and says why. It says it cannot choose the proof for you.

Nearby requests that go elsewhere: "What resolution and codec should I export?" → video-production skill. "Write my App Store subtitle and keywords" → `02_store_listing.md`. "Plan which days to post" → `01_launch_strategy.md`. "Email this to a podcast host" → `04_publicity_outreach.md`.

Behaviour test status: **not run**. No draft exists yet.

## 13. Decisions for the owner

At most five. None blocks reading this proposal. They are needed before the skill is written.

1. **Who usually speaks in your videos?**
   - You on camera, a voiceover over the screen, or text only. This changes the default format of every script. If you do not want to be on camera, founder stories and talking-head clips are left out of the first version.
   - My recommendation: ask each time, and default to voiceover or text, because the evidence for founder narration is thin and it only works if you are willing.

2. **Should Taglish scripts be part of this skill?**
   - Yes means the skill hands the spoken lines to your Taglish writing skill and keeps timing and facts here. No means English only, and you call the Taglish skill yourself.
   - My recommendation: yes, as an option asked per script. Only you can judge if a line sounds like you.

3. **Is `docs/marketing/scripts/` inside each app's project the right place for the script file?**
   - It keeps the script beside the app it describes. The video skill reads from there.
   - My recommendation: yes. The skill asks before creating the folder.

4. **When you have no real numbers or reviews yet, should scripts leave the proof slot empty and use a demo instead?**
   - Yes means no fake or hopeful proof ever appears, but some videos will feel plainer. No would mean letting you write "placeholder" proof, which risks it reaching a published video.
   - My recommendation: yes. A real demo is better than a number you must later remove.

5. **May I make three small pointer drafts (launch index, `v2/06`, skill map) after you approve this?**
   - Each adds a line pointing to the new skill. The originals stay as they are until you choose to adopt them.
   - My recommendation: yes.

## Leads not followed

- The report's seven fill-in blueprints, the routing matrix and its 10-point scoring rubric. They are useful shapes, but their numbers are mostly unsourced (PW7, MW8), so the skill will use beat shapes and a pass/fail check rather than scores.
- Channel growth tactics (UGC creator systems, comment-keyword calls to action, paid CPM claims). Those belong to the launch kit and the publicity file, and the numbers could not be traced (IT3-IT5).
- A deeper look at Marc Lou and Jenny Hoyos. Their claims were not checked from their own channels.

## Research records

- Scope: `research/app-story-scripts/outline.yaml`, `fields.yaml`, `evidence-brief.md` (the shared rules each checker followed).
- Results (all five pass the validator): `Retention_cliffs_and_view_definitions.json`, `Story_and_persuasion_science.json`, `Words_per_second_captions_and_store_video_rules.json`, `Machine_writing_tells.json`, `Indie_app_teardowns_and_story_to_install_claims.json` (9 claims each).
- Not opened or only partly read: Meta's own help page for the 3-second metric; Escalas 2007 and Thomas and Grigsby 2024 full text; Deb 2025 full text; Kobak from the arXiv copy (PMC blocked); only part of the Wikipedia guide; Dicks's own site; Marc Lou's own posts; Mayer and Johnson 2008. Each is marked in its result file.
- Each claim was checked by one agent only, with no second opinion. I read the checkers' summaries and the claim rows, and did not re-open the sources myself.

## Owner decisions (2026-12-11)

1. **Who speaks:** text on screen first; the owner's own voice is an optional layer; no on-camera work unless the owner asks. Every script must work with the sound off. **Owner chose this.**
2. **Taglish: no.** English only. The skill does not hand lines to the Taglish skill; it may say in one line that the owner can run that skill themselves. **Owner chose this, against the recommendation.**
3. Script files live in `docs/marketing/scripts/<app>-<format>-<platform>-v<N>.md`; ask before creating the folder. (Recommendation taken.)
4. With no real numbers or reviews, the proof slot uses a real demo. No placeholder proof. (Recommendation taken.)
5. Pointer drafts for the launch index, `v2/06` and the skill map are allowed. (Recommendation taken.)
6. **Paid ads are in scope** (owner chose this for the video skill), so the script skill includes a paid-ad format route.

### One agreed handoff file (settles the difference with `research/marketing-video/PROPOSAL.md` section 8)

Path and name as in section 8 of this proposal. Fields are this proposal's, plus these from the video proposal:
- header: `app_platform`, `target_tracks` (apple_preview, play_promo, play_shorts, launch_trailer, short_form_organic, paid_ad), `has_in_app_purchases`, `generated_media_planned` (optional);
- per beat: `demo_data`, `sound_note` (optional).
The video proposal's `claims_used` and `claim_ref` are this proposal's truth table and `truth_ref`; use the names `truth_ref` and "Truth table". `voice_mode` is this proposal's `narrator`, with values `captions_only`, `voiceover`, `on_camera`.
