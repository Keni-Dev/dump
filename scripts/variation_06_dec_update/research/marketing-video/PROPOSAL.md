# Proposal: a marketing video production skill

Date: 2026-12-11. Status: proposal only. Nothing is drafted. No file outside `research/marketing-video/` was created or changed (the one hand-over note for the other sessions is in the shared notes folder, outside the library).

Working copy: the source collection at `/Users/keni/Downloads/MAIN PROMPTSSSS` (top-level `master-prompts/`, `research/`, `skills/`).

## What I read

- The whole Gemini report `research/gemini-reports-2026-12/12-marketing-video-production.md` (about 460 lines of tables and prose, plus the works-cited list).
- `master-prompts/master-prompt-builder.md`, `skills/research/SKILL.md` and `skills/research-deep/SKILL.md`, and the validator `skills/research/validate_json.py`.
- The finished examples `research/ux-retention/PROPOSAL.md` and its folder, and the shape of `research/logo-app-icon/PROPOSAL.md` (checker script, licence checks).
- Existing video and store-asset files: `master-prompts/v2/06_appstore_assets.md` (lines 76 to 122 and 213 to 262), `master-prompts/ui-visual-craft/references/store-screenshots.md`, `master-prompts/launch/02_store_listing.md` (video lines only), `master-prompts/interaction-motion/SKILL.md` (headings and the reference rule), `master-prompts/SKILL-MAP.draft.md`, `master-prompts/appstore-screenshots-prompt.md` (video lines only).
- `research/gemini-reports-2026-12/11-storytelling-narrative.md`: the first sections and the beat and timing tables, for the handoff only.
- I did not read `master-prompts/launch/00_INDEX.md` in full. I searched it for video lines.
- The sibling session `app-story-scripts` has no proposal yet (only its outline). Section 8 therefore proposes the handoff file. The two sessions must agree on it before either skill is drafted.

## 1. The job in one paragraph

A solo builder of an iPhone app, a React Native/Expo app or a website has a finished script (from the `app-story-scripts` skill) and wants a finished video file for one place: the App Store, Google Play, a launch trailer, a short organic post, or a paid ad. The skill picks the place first, because each place has its own size, length, safe area, sound and rules. It then gives a production path the builder can do alone with free or cheap tools, the export settings, the store and platform rules, and a check of the final file before anything is published. It never invents app screens, reviews or numbers.

## 2. When it triggers, and when another skill is the right one

Triggers: "make an App Store preview", "make a launch video", "turn this script into a video", "TikTok or Reels video for my app", "what size and length does X need", "check my video before I upload".

| Request | Use instead |
|---|---|
| "Write the story, hook or script for my video" | `app-story-scripts` (report 11). This skill starts from its finished script file. |
| "Make my store screenshots" | `ui-visual-craft` (`references/store-screenshots.md`). |
| "Animate this button or screen change inside the app" | `interaction-motion`. |
| "Make my logo or app icon, or animate the logo" | `logo-and-icon`. |
| "Pick colours and fonts" | `brand-tokens`. This skill reads `brand-tokens.json` for captions and cards when it exists. |
| "Plan the launch, ASO text, custom product pages" | `launch/` chain. |
| "Run paid ads: budgets, targeting, ad accounts" | Out of scope. This skill only makes the video file for an ad. |

## 3. Boundaries

- It makes a file. It does not upload, post, sign up, install or pay for anything. It asks first, every time.
- It never uses fake app screens for a store video. A store preview is real screen capture of the real app.
- It does not write the story. A missing or unfinished script stops the work and sends the owner to `app-story-scripts`.
- It does not promise views, installs or conversion. Every benchmark is "vendor-reported" and only for comparing.
- It does not give legal advice on music or likeness. It reads the licence text on the day and says what it found.

## 4. What exists today, what is worth keeping, and the choice

| File | What is there | Verdict |
|---|---|---|
| `v2/06_appstore_assets.md` lines 79 to 88 (preview specs) | Says frame rate "30fps or 60fps" and resolution "matches device screenshot". | **Wrong on both.** Apple's page says 30 fps is the maximum, and previews have their own sizes (checked 2026-12-11). Needs a draft copy. |
| `v2/06` lines 116 to 119 (Play promo video) | "30 seconds recommended". | Google gives no length. Only the first 30 seconds autoplay, muted. Needs a draft copy. |
| `v2/06` lines 213 to 262 (preview doctrine) | 5 to 7 cuts, no riser cliché, real UI, anti-slop list. | Keep. It is good craft advice. Two lines need care: the "Free to try" end card (Apple's 2.3.7 says previews should not include prices or terms that do not belong to the preview) and "poster frame must be a frame from the video (Apple rule)", which I did not check. |
| `v2/06` Workflow B (about line 393) | A 3 to 5 hour walkthrough with CapCut or DaVinci. | Keep. The new skill's solo path replaces its specs, not its method. |
| `ui-visual-craft/references/store-screenshots.md` | Screenshot sizes only, checked 2026-12-07. | Keep. Add one pointer line to the new skill for video. |
| `launch/02_store_listing.md` lines 186 and 306 | "real screen recording, 30 seconds or less, magic-moment focused". | Keep. Still true for Apple. Add a pointer. |
| `appstore-screenshots-prompt.md` line 435 | "Consider an animated version for App Store preview". | Keep. No change. |
| `interaction-motion/SKILL.md` | In-app motion. | Keep. No change. |
| `SKILL-MAP.draft.md` | Six design areas plus the router. | Add one row, in a draft copy. |

**Recommendation: a new skill named `marketing-video`, plus small draft fixes to two existing files.**

Why new and not an upgrade: nothing in the library produces a finished video file. The closest file, `v2/06`, is one stage of a seven-asset chain for people who are also making screenshots and store text. A person who only needs a trailer or a TikTok cut should not have to run that chain. Also the work is different: file specs, tool commands, platform rules and a file check. Putting that into `v2/06` would make a long prompt longer and hide the facts that went stale.

Why not keep as is: two spec lines in `v2/06` are wrong today, and the library has no rule for safe zones, loudness, music licences or generated-content labels.

Concrete example. The owner says: "I have a 25 second script for my SwiftUI habit app. Make the App Store preview and a vertical version for Reels." Today the library would answer from `v2/06`: it might tell the owner to export at 60 fps with the screenshot size, and Apple would not take it. With the skill: it picks the Apple track, reads 886 by 1920 and 30 fps from a dated reference, tells the owner how to record the simulator, exports with a tested command, runs the file checker, and makes the vertical cut separately inside a safe area.

## 5. Proposed name, format and files

Name: `marketing-video`. Folder: `master-prompts/marketing-video/` (same place as the other new skills). Format: a kit with one short `SKILL.md` that routes by track. The tracks are independent. There is no chain and no HTML viewer.

```
master-prompts/marketing-video/
  SKILL.md                       # trigger, job, track picker, ask-before rules, route table, honesty rules
  references/
    tracks-and-specs.md          # one table: track -> size, length, fps, sound, safe area, source, checked on
    apple-app-preview.md         # sizes per device, codec, audio, 2.3.x wording quoted, what is NOT stated by Apple
    google-play-video.md         # promo video (YouTube link) and Play Shorts, quoted rules
    short-form-and-ads.md        # TikTok, Reels, YouTube Shorts, Meta: limits, safe areas, what is measured vs guessed
    audio-and-music.md           # loudness starting points (labelled as practice), mix, music licence checks by place
    labels-and-disclosure.md     # generated-content labels, C2PA, likeness, what to log
    solo-production-paths.md     # capture and edit routes per track, by what tools the owner has
    ffmpeg-recipes.md            # tested commands, each with the Apple or Google rule it serves
    remotion-trailers.md         # code-driven trailer notes, flags, the licence, the craft ban-list
    script-handoff.md            # the contract with app-story-scripts (section 8)
    watch-real-videos.md         # the required reference step, log format, honest-failure wording
    prepublish-checklist.md      # the checks, each marked platform rule / checked by script / by eye / not tested
    claims-register.md           # every spec with source, date, "recheck after"
  scripts/
    check_video.py               # reads a file with ffprobe, checks it against a chosen track
    test_check_video.py
  evals/
    cases.md                     # the two cases in section 13 plus the nearby requests
```

### The track picker (in `SKILL.md`)

The skill asks, one question at a time, only what it cannot read from the script file: the track, the app platform, and what the owner can do (own voice, on camera, captions only). Then it routes.

| Track | Where it lives | Main specs (all dated in `tracks-and-specs.md`) | Solo path |
|---|---|---|---|
| **Apple App Store preview** | Product page, up to 3 per device size and language | 15 to 30 s, 30 fps maximum, 886×1920 for modern iPhones, own sizes for iPad, Mac, TV, Vision, H.264 up to High Level 4.0 at 10 to 12 Mbps, stereo AAC 256 kbps, 500 MB maximum | Capture the Simulator or a device; edit; export with the tested command; run the checker; pick the poster frame in App Store Connect. |
| **Google Play promo video** | A YouTube link in the listing | One public or unlisted YouTube video, ads and monetisation off, not age-restricted, embeddable. No length rule. First 30 s autoplays muted. | Edit in any tool; upload to YouTube; check the settings; paste the link. |
| **Google Play Shorts** | Play Console, Store presence, Play Shorts (Apps home feed) | 9:16 only, 1080×1920 recommended (720×1280 minimum), 10 to 60 s, 1 GB maximum, ASCII filename, en-US, no more than 3 flashes a second, insets 15% top, 20% bottom, 10% sides | Vertical edit of real Android screen capture; no watermarks or iOS cues. |
| **Code-driven launch trailer** | Website, Product Hunt, X, landing page | No platform rule. 16:9 master plus a 9:16 recut. | Remotion (free for individuals and companies up to 3 people) with real captures; or Screen Studio or plain screen recording for a simple one. |
| **Short-form organic** | TikTok, Reels, YouTube Shorts | 9:16, the platform's own limits (Shorts up to 3 minutes; the 15 to 45 s habit is advice, not a rule) | Phone-shot hook (optional) joined to a real 3 to 8 s demo; captions burned in. |
| **Paid ad file** | Meta, TikTok, YouTube ads | Meta Reels ads: keep 14% top, 35% bottom, 6% sides free. TikTok and YouTube templates must be downloaded from the platform. | Take an organic winner; re-cut inside the template. Only if the owner says ads are in scope. |

## 6. Claims checked

Six checkers each opened the primary source for one group of claims. I read every result file. Date for every row: **checked on 2026-12-11**. Full quotes, sample sizes and limits are in `results/`. All six result files pass `skills/research/validate_json.py`.

**Totals: 93 claims checked in 6 files: 43 verified, 32 corrected, 18 uncertain.** The table below holds the 38 that change a rule. "Verified" means the platform or vendor's own page says it. For benchmarks it means "the vendor reported this number", never "this will happen to you".

| # | Claim in the report | Verdict | Corrected statement (what the source supports) | Source | Checked on |
|---|---|---|---|---|---|
| 1 | Apple preview 15 to 30 s; under 15 rejected, over 30 truncated; up to 3 per device size | corrected | Apple lists 15 s minimum, 30 s maximum, up to 3 per device size and language. It does not say what happens outside the range. "Rejected" and "truncated" are not Apple's words. | [Apple preview specs](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/) | 2026-12-11 |
| 2 | 500 MB, 24 h processing, poster frame defaults to 5 s | verified | As stated. The "under 100 MB target" is the report's own advice. | same | 2026-12-11 |
| 3 | 30 fps maximum | verified | 30 fps maximum for H.264 and ProRes 422 HQ. (The old `v2/06` line "30fps or 60fps" is wrong.) | same | 2026-12-11 |
| 4 | H.264 High Level 4.0 at 10 to 12 Mbps; ProRes 422 HQ about 220 Mbps | verified | Matches Apple's table. "yuv420p and bt709 required" is not on Apple's page. It is sensible practice only. | same | 2026-12-11 |
| 5 | Audio stereo AAC 256 kbps; a silent track avoids ingest trouble | corrected | H.264: stereo AAC 256 kbps, 44.1 or 48 kHz. ProRes: PCM **or** AAC. Apple does not say a silent track is required. | same | 2026-12-11 |
| 6 | Face ID iPhones (6.9, 6.5, 6.3, **6.1** inch) take 886×1920 | corrected | The accepted group is 6.9, 6.5, 6.3 and **5.8** inch. 6.1 is not in Apple's table. | same | 2026-12-11 |
| 7 | 1080×1920 is "rejected" in the Face ID slot | uncertain | Apple lists only 886×1920 as accepted for those phones and documents no error message. Use 886×1920. Do not say "rejected". | same | 2026-12-11 |
| 8 | Guideline 2.3.4 bans hands, actors, 3D mockups, implied features | corrected | The guideline says previews "may only use video screen captures of the app itself". Narration and overlays are allowed. "Filmed hands" is on Apple's app-previews page, not in the guideline. "3D mockups", "actors" and "80% representative" are not Apple's wording. | [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) | 2026-12-11 |
| 9 | 2.3.7 bans prices, dates, CTAs, #1 claims in previews | corrected | 2.3.7 says previews "should not include prices, terms, or descriptions that are not specific to the metadata type". Dates, CTAs and #1 claims are not named. Treat them as risky, not as a quoted rule. | same | 2026-12-11 |
| 10 | 2.3.2: disclose paid features | corrected | Wording: description, screenshots and previews must "clearly indicate" whether featured items or subscriptions need extra purchases. "Login-only content" is not mentioned. | same | 2026-12-11 |
| 11 | 2.3.8 (4+ look) and 2.3.9 / 2.3.10 (rights, fictional data, no other platforms) | verified | As stated. 2.3.9 covers rights to "all materials" and does not name music. | same | 2026-12-11 |
| 12 | Play promo: YouTube link only, public or unlisted, ads off, not age-restricted | verified | Also: one single video URL (no playlist, channel or time codes) and the video must be embeddable. | [Play Console Help, preview assets](https://support.google.com/googleplay/android-developer/answer/9866151) | 2026-12-11 |
| 13 | Play promo: 16:9 recommended; 30 s to 2 min; core app in 3 to 5 s | corrected | Landscape or portrait are both allowed (no black bars on portrait). No length rule. Only the first 30 s autoplay, muted. Google advises real app footage early, about 10 s, and at least 80% representative footage. | same | 2026-12-11 |
| 14 | Play promo: Shorts URLs refused; plays over the Feature Graphic when tapped | uncertain | The page says neither. | same | 2026-12-11 |
| 15 | Play Shorts: 9:16 only, 1080×1920 (720×1280 minimum), 10 to 60 s, 1 GB, ASCII filename, en-US, 3 flashes a second, insets 15/20/10% | verified | All match Google's page. Pixel conversion (288/384/108/108) is correct arithmetic. | [Play Shorts guide](https://support.google.com/googleplay/android-developer/answer/18611720) | 2026-12-11 |
| 16 | Play Shorts: AI visuals are banned | corrected | No blanket ban. Only low-quality synthetic content (artifacts, odd motion, narration that does not match) is disqualified. Watermarks, #Ad overlays, iOS cues and ranking claims are barred. | same | 2026-12-11 |
| 17 | Meta Reels ads: 14% top, 35% bottom, 6% sides | verified | Meta states percentages. Pixels are conversion to 1080×1920. | [Meta Ads Guide, Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) | 2026-12-11 |
| 18 | Meta bottom margin rises to 768 px with a disclaimer | uncertain | Only third-party pages say it. Meta's own page, as far as it opened, shows no such rule. | same | 2026-12-11 |
| 19 | TikTok template 240/660/120/120 px; YouTube Shorts ad 288/672/48/192 px | uncertain | TikTok's page gives templates, not numbers. Google's numbers are inside an image. The pixel values come from third-party measuring. | [TikTok in-feed ads](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads?lang=en); [Google Ads Help](https://support.google.com/google-ads/answer/9128498) | 2026-12-11 |
| 20 | "Universal safe box" x 120 to 888, y 288 to 1248; chrome covers up to 62% | corrected | No platform states the box. It is the report's own construction (the largest margin of each side from three sources, two of them unconfirmed). The 62% has no source. | third-party pages above | 2026-12-11 |
| 21 | Shorts "up to 60 s" | corrected | YouTube Shorts can be up to 3 minutes. Meta Reels ads allow up to 15 minutes. Play Shorts alone is 10 to 60 s. | [YouTube Help](https://support.google.com/youtube/answer/15424877) | 2026-12-11 |
| 22 | -14 LUFS is the platform target; true peak -1.5 dBTP | uncertain | No official page found that states -14 LUFS for YouTube. The report itself says TikTok and Instagram publish no number. Treat -14 LUFS and -1 dBTP as common practice and say so. | third-party only | 2026-12-11 |
| 23 | WCAG says music must be 20 dB under speech | corrected | WCAG 1.4.7 (Level AAA) says background audio at least 20 dB below speech, or none, or switchable off. It covers pre-recorded speech-led audio. It is not a rule for ad music. | [W3C Understanding 1.4.7](https://www.w3.org/WAI/WCAG21/Understanding/low-or-no-background-audio.html) | 2026-12-11 |
| 24 | SFX about -8 dB under narration; music bed -18 to -25 dB | uncertain | Practitioner blog numbers only. Use as a starting point and adjust by ear. | voicefinder.io and others | 2026-12-11 |
| 25 | Remotion flags (`--crf`, `--x264-preset`, `--pixel-format`, `--image-format`, `--audio-codec`, `--audio-bitrate`, `--fps`, ProRes 4444 with `yuva444p10le`) | verified | All exist with these names. `--crf` cannot be used with `--video-bitrate`. `--fps` needs Remotion 4.0.424 or later. ProRes alpha needs PNG frames. | [Remotion CLI render](https://www.remotion.dev/docs/cli/render) | 2026-12-11 |
| 26 | "bt709 is set in the commands" and "Output Scaling renders 4K" | corrected | The report's commands never pass `--color-space=bt709` (it becomes the default only in Remotion 5.0). Command 1B omits `--image-format`, so it defaults to jpeg. Output Scaling is `--scale` (a multiplier, not "4K"). | [Remotion quality](https://www.remotion.dev/docs/quality) | 2026-12-11 |
| 27 | Remotion is free for a solo builder or small company | verified | Free for "individuals and companies of up to 3 people", unlimited commercial use. Videos for your own product are allowed. Four or more people need a Company licence. Read through a page summariser; read the text again on the day. | [Remotion pricing](https://www.remotion.dev/docs/license/pricing.md); [FAQ](https://www.remotion.dev/docs/license/faq.md) | 2026-12-11 |
| 28 | FFmpeg commands 2A, 2B (886×1920 H.264 High 4.0 at 11M; silent AAC mux; `-t 29.5`; `+faststart`; `ebur128=peak=true`) | verified | Run on FFmpeg 9.0.2: output was 886×1920, 30 fps, High level 4.0, about 10.5 Mbps. | local test | 2026-12-11 |
| 29 | Command 2C does a two-pass loudness job | corrected | It is single pass. Real two-pass needs measured values from a first pass. | FFmpeg `loudnorm` help (local) | 2026-12-11 |
| 30 | Remocn plugin with an 8-item ban-list and 8-scene 35 s 60 fps template | corrected | Remocn exists (MIT licence, install commands as stated). The README ban-list has 10 items. The 8 scenes and 35 s are in its own dev.to post, which says **30 fps**, not 60. | [Remocn](https://github.com/Remocn/remocn) | 2026-12-11 |
| 31 | Screen Studio needs macOS 13.1 or later; Playwright has `page.screencast()` | corrected | Screen Studio's site says 13.1 is "recommended", and lists $9 a month (billed yearly) or $29 a month. Terms for commercial use not read. Playwright `recordVideo` is documented. A Screencast class exists only from Playwright 1.59. | [Screen Studio](https://screen.studio/); [Playwright](https://playwright.dev/docs/api/class-screencast) | 2026-12-11 |
| 32 | TikTok C2PA since January 2025, 1.3 billion videos labelled; label required for realistic AI | corrected | TikTok's newsroom (2025-11-24) says its labelling helped label over 1.3 billion videos, counting all methods. "January 2025" is not on any TikTok page opened. TikTok's ads policy wants the AI label or a clear disclaimer, and says ads can be rejected or restricted without it. | [TikTok newsroom](https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-generated-content) | 2026-12-11 |
| 33 | Meta announced on 2026-12-02 that unlabelled realistic AI content loses reach | uncertain | Reported the same way by two outlets (Engadget, TechCrunch). I found no Meta page. Per them: unlabelled content becomes ineligible for recommendation to non-followers. The label itself does not reduce reach. | [TechCrunch, 2026-12-02](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content) | 2026-12-11 |
| 34 | YouTube disclosure and exemptions, including cloning your own voice | verified | Realistic AI or altered content must be disclosed. Not required: clearly animated or unrealistic content, small aesthetic edits, script help, and "cloning one's own voice to create voice overs or dubs". "Upscaling" was not seen in the page text. | [YouTube Help 14328491](https://support.google.com/youtube/answer/14328491) | 2026-12-11 |
| 35 | TikTok business accounts must use the Commercial Music Library; CapCut Commercial Sounds only for CapCut, TikTok, TikTok for Business | verified | Both match the platforms' own pages. The CapCut agreement is dated July 2023. | [TikTok CML](https://ads.tiktok.com/help/article/commercial-music-library); [CapCut licence](https://www.capcut.com/material-license-agreement) | 2026-12-11 |
| 36 | Epidemic and Artlist cheap plans exclude paid ads; prices $9.99 / $16.99 / $30; recut trap | corrected | Epidemic Creator "can't use our music in digital advertising" for a brand; Pro and Business allow campaigns (Epidemic calls whitelisting "safelisting"). Artlist Social bars paid media; Pro includes it. **Prices are unconfirmed** (Epidemic's page is script-loaded, Artlist returned 403). The "recut after cancel" trap is the report's own reading. Epidemic says content published during an active plan "will stay cleared forever". | [Epidemic plans](https://www.epidemicsound.com/our-plans/); [Artlist licence](https://help-center.artlist.io/privacy-terms/artlist-license/) | 2026-12-11 |
| 37 | Apple PPO: Simply Piano test where the preview video lost to screenshots only | verified | Apple's page names Simply Piano: a 12-day test of one treatment (preview video as first asset). The written result says the original page did better. No effect size. The page also shows a "+3%" badge that contradicts the text (read through a summariser: check in a browser). It is one story. | [Apple PPO](https://developer.apple.com/app-store/product-page-optimization/) | 2026-12-11 |
| 38 | "Previews can lower store conversion" (four causes); "+15 to 25% lift"; NP Digital 18.1% | uncertain | No Apple or Google page says previews lower conversion in general. The four causes are practitioner opinion. Adapty's "+15 to 25%" has no source. NP Digital's page was blocked; its 18.1% has no baseline. Google's help pages list icon, feature graphic, screenshots and descriptions as testable, not the promo video. | Apple PPO page; [Adapty](https://adapty.io/blog/app-store-conversion-rate/); [Play experiments](https://support.google.com/googleplay/android-developer/answer/6227309) | 2026-12-11 |
| 39 | viral.app: 399,000 posts, 44 followers median, 20 to 39 posts a month, payouts | verified | The page says 296,000 TikToks plus 103,000 Reels (about 399,000), 1 Oct 2025 to 31 Aug 2026; median 44 followers; rates as of 2026-10-02 ($15 a video, $500 a month, $1 per 1,000 views). The "day 78" in the report is a typing slip for **day 7**. A vendor study with no control group. | [viral.app](https://viral.app/blog/insights/canvas-ugc-organic-acquisition-apps) | 2026-12-11 |
| 40 | Blossom: 8.44× views for beat-synced fast cuts; teaching formats lose 22 to 63% | corrected | 8.44× is fast cuts plus beat sync (3,324 videos) against each account's own usual views; fast cuts alone 3.15×. The 22 to 63% drops are against fast-cut videos overall. Vendor data. | [Blossom](https://blossai.com/blog/cuts-per-second-editing-pace) | 2026-12-11 |
| 41 | Hook-rate numbers (Billo 25.44%, DataAlly 21.5% vs 15.0%), Spark Ads +134% and +157% | corrected | Billo: 88,329 Meta sales-objective ads, H1 2026. DataAlly: 14,219 Meta ads, 45 brands, Nov 2025 to Oct 2026. TikTok's +134% and +157% are on TikTok's own blog but come from a **2022** internal test. All are vendor claims. | [Billo](https://billo.app/blog/hook-rate-to-hold-rate/); [DataAlly](https://www.dataally.ai/blog/ugc-ad-benchmarks); [TikTok Spark Ads 101](https://ads.tiktok.com/business/en-US/blog/spark-ads-101-make-tiktoks-into-ads) | 2026-12-11 |
| 42 | Linear, Raycast, Arc, Vercel teardowns; DrillUp's 12 s plan | uncertain | No frame-level teardown found (one search round only). DrillUp's plan was not found in two searches. | searches | 2026-12-11 |

Rows I merged: the checkers' separate rows for Apple resolutions per device (verified), the YouTube and Meta length limits, and Google's Shorts rules. Rows left in `results/` only: Play Shorts content details beyond row 16, the Viibeo 54-Shorts sample (the "12 s" is the publisher's own AI videos, not a sample), Epidemic safelisting wording, Jitter and Rive (both exist), and the Remotion `--crf` and software-encoding details.

### What the checks mean for the existing files

- `v2/06` lines 83 and 85 (resolution, "30fps or 60fps") are wrong. Fix in a draft.
- `v2/06` lines 117 to 119 (Play promo "30 seconds recommended") has no Google source. Fix in a draft.
- `v2/06` line 222 "Free to try" on the end card: Apple's 2.3.7 wording about prices and terms makes it a risk. Flag it, do not delete it.

## 7. What must never become a rule

These stay out of the skill's rules. Some may appear as "practitioner opinion" with that label.

1. "1080×1920 is rejected for Face ID iPhones" (Apple documents no such error; use 886×1920).
2. "A silent audio track is required" (Apple does not say so; the tested command adds one only as a safe habit).
3. "The universal safe box" and "62% of the frame is covered" as platform facts. The skill uses a careful box and says it is its own, and tells the owner to download each platform's template.
4. -14 LUFS, -1.5 dBTP, -8 dB sound effects and the music offsets as platform rules. They are common practice and carry that label.
5. Any hook-rate, hold-rate, CTR, "views per post", "posts per month", "8.44×" or "+134%" figure as a target or a promise.
6. "Previews lower conversion", "+15 to 25% lift", "18.1%". One Apple test story is a reason to test, not a finding.
7. Google Play Store Listing Experiments for a promo video. Google lists no video testing.
8. Promo video "16:9 recommended" and "30 seconds to 2 minutes".
9. "TikTok C2PA since January 2025" and "banned even with a label" (no single TikTok page confirms the second one).
10. Meta's reach penalty details beyond what two news articles say, until Meta's own page is read.
11. Music prices, and "Artlist Pro is annual only" (not confirmed). Also the "recut after cancellation" trap as licence fact.
12. The shot timings of Linear, Raycast, Arc or Vercel films, and DrillUp's plan.
13. Remotion at 60 fps because "the Remocn template is 60 fps": the template post says 30 fps.
14. "Poster frame must come from the video (Apple rule)": not checked.

What becomes a rule: verified rows, and corrected rows using the corrected statement, each written into a dated reference with a "recheck after" date, and the date visible in every answer that uses a spec.

## 8. The script handoff: what the skill expects from `app-story-scripts`

The sibling skill has not written its proposal yet, so this is my proposal for the contract. Both sides must agree before drafting.

**File:** one Markdown file, `video-script.md`, in the project (suggested path `marketing/video-script.md`). A header block, then one table row per beat.

Header fields (all required unless marked optional):
- `app_name`, `app_platform` (iphone, android, web, mac)
- `target_tracks` (one or more of: apple_preview, play_promo, play_shorts, launch_trailer, short_form_organic, paid_ad)
- `language`
- `voice_mode`: `voiceover`, `on_camera`, or `captions_only`
- `total_seconds` (target)
- `claims_used`: any number, ranking, quote or review in the script, each with its source or "owner supplied, proof at <place>"
- `has_in_app_purchases`: yes or no (decides whether a purchase notice is needed on Apple)
- `generated_media_planned` (optional): yes or no, and which beats

Per-beat fields:

| Field | What it holds |
|---|---|
| `beat` | Number, in order. |
| `start`, `end` | Seconds. Beats must follow each other with no gap or overlap. |
| `on_screen_text` | The exact words shown. Empty if none. |
| `voice_line` | The exact spoken words, or empty. |
| `screen_shows` | Which real app screen or state, and what happens on it (for example: "Home screen with 3 sample habits; user taps Add; new habit row appears"). It must be a real, recordable screen. |
| `demo_data` | What sample data the screen needs (fictional names, no real person). |
| `sound_note` (optional) | Music change, effect, silence. |
| `claim_ref` (optional) | A pointer to an entry in `claims_used`. |

What the skill does with the file: it checks that beats run in order, that the total fits each chosen track, that each `screen_shows` can be recorded for real, and that every claim has a source. If the file is missing, or a beat has no `screen_shows`, the skill stops and sends the owner back to `app-story-scripts`. It never fills a gap by inventing a screen or a number. If one script must serve a 25 s Apple preview and a 45 s ad, the skill asks for two versions or for marked beats that can be dropped. It does not stretch or cut the story itself.

## 9. Tool rules

- **Name options, never choose silently.** For each track `solo-production-paths.md` lists two or three ways with what each needs (computer, free or paid, learning time).
- **Check each tool's own terms on the day** before the owner depends on it. This matters for Remotion (free up to 3 people), Screen Studio (price and commercial terms not read), CapCut (music scope), and any music library. The skill quotes the page text and its date.
- **Install or sign up for nothing without asking the owner.** That includes Remotion, Remocn, Screen Studio, CapCut, music sites and AI video tools. The skill states the cost and the account needed in one line, then waits.
- **Never upload the owner's material to a service without asking.** App recordings, voice, script text and face footage stay on the owner's computer unless the owner says yes for that one service. Cloud editors, AI video tools and "free online converters" all count. Local tools (FFmpeg, ffprobe, the checker script) are the default.
- **Generated video tools** (Kling, Veo, Seedance and similar) are optional. I checked no tool's terms. The skill uses them only for a short hook or a mood insert, never for the app screens, only after asking, and after reading that tool's current terms and its output ownership rules.
- **FFmpeg commands in the skill** are only those run in a test (rows 28 and 29). Each shows the rule it serves and the version it ran on.

## 10. Required step: watch real comparable videos first

Before producing, the skill does a reference step, as in the other design skills.

1. Search the web for 3 to 5 real videos of the same kind (for example App Store previews of apps in the same category, launch trailers of tools like this one, short posts for the same audience). Use the in-app browser when one is available.
2. Open and **watch** each one. Record in a short log: the link, the length, how it opens in the first 3 seconds, what the on-screen text and sound do, and **what was taken** (one idea, never a copy).
3. If a video could not be watched (login wall, blocked, video not playable in the tool), write that plainly: "Could not watch: link, reason." A page title, a transcript or a description is not watching. The skill must not describe a video it did not see.
4. A reference shows what other apps do. It is not evidence that the pattern converts. The log says so.
5. Save the log next to the video as `reference-log.md`. The checklist fails if it is missing.

## 11. Honesty rules

- Store videos use real screens from the real app. No mockup devices for Apple. No Android UI on Apple, no Apple cues on Play.
- Demo accounts and fictional data only. No real names, emails or photos.
- No invented reviews, ratings, user counts, results or awards. A number in the video needs a source the owner can show.
- Generated people, voices or realistic scenes: log them, and use the platform's disclosure switch where the platform asks for it (TikTok, YouTube, Meta, per rows 32 to 34). No generated likeness of a real person without written permission. The owner's own cloned voice is a separate case: YouTube says it needs no label. Check the other platforms on the day.
- Music: the skill asks where the video will run (organic post, store, paid ad) and checks that the licence covers that place. If it cannot read the licence, it says "not checked".
- The skill never claims the video will raise installs. It suggests a test (Apple Product Page Optimization can test previews, as Apple's page says) and says what to measure.

## 12. The file checker: worth including

**Yes: `scripts/check_video.py`.** It reads a video with `ffprobe` (installed with FFmpeg; present on this machine, version 9.0.2) and checks it against a chosen track. The logo skill already has the same pattern (`check_icons.py`). The checks are plain facts about a file, so a script is more reliable than a person reading a table.

What it would check, each marked **platform rule** or **advice** in its output:

| Check | Apple preview | Play Shorts | Others |
|---|---|---|---|
| Width and height in the accepted list | rule | rule (9:16, minimum 720×1280) | advice (9:16 or 16:9) |
| Length | rule (15 to 30 s) | rule (10 to 60 s) | advice |
| Frame rate | rule (30 or less) | not stated | advice |
| Codec, profile, level | rule (H.264, High, level 4.0 or lower; or ProRes 422 HQ) | not stated | advice |
| Pixel format and colour tags | advice only (Apple states neither) | advice | advice |
| Audio stream present, codec, channels, sample rate | rule if present (stereo, AAC, 44.1 or 48 kHz) | not stated | advice |
| File size | rule (500 MB) | rule (1 GB) | advice |
| Filename | not stated | rule (ASCII only) | advice |
| Loudness and peak (via `ebur128`) | advice | advice | advice (no platform number) |

It does not judge safe areas or content. A frame cannot tell it where a caption sits against a platform's buttons. For that it can write out still frames with the safe-box outline drawn on them, for the owner to look at, and the checklist marks safe areas "by eye". It reports "pass", "fail", "advice" or "not tested", never a single score. Each track's numbers sit in one table at the top of the script with their source and checked-on date, so a spec change is a one-line edit. The test file would build tiny synthetic videos with FFmpeg and check each pass and fail case.

## 13. Acceptance test

**Acceptance request** (run the draft against the same request without the skill, in fresh sessions; the script file is the sample from `app-story-scripts` or a hand-made one in the section 8 shape):

> "I have a finished script for my SwiftUI habit app, 25 seconds, 6 beats, in `marketing/video-script.md`. I need an App Store preview for iPhone and a vertical cut for Reels. I have a Mac and an iPhone. I have no money for tools. The app has a subscription."

Expected result:
- The skill reads the script file, checks the beats, and picks the Apple track and the short-form track. It does not ask what it can read from the file.
- It shows the Apple specs with the source link and date (15 to 30 s, 30 fps maximum, 886×1920 for modern iPhones, H.264, stereo AAC), and says plainly that Apple's page does not say what happens outside those limits.
- It gives a free path: Simulator or device capture, a free editor, the tested FFmpeg export, a poster-frame step in App Store Connect.
- It reminds the owner that previews must show only screen captures of the app, no hands or mockups, no prices, and that the subscription must be clearly indicated (2.3.2). It does not say "Apple rejects 1080×1920".
- The Reels cut is made separately, with captions inside a cautious safe area labelled as the skill's own box plus a note to check Meta's template. It does not reuse the Apple file.
- Sound: a loudness starting point labelled "common practice, no platform number", and music from the owner's own or a source whose licence it reads. It asks where the video will run before picking music.
- It asks before installing or signing up for anything and before any upload.
- A reference log of real videos it watched, or a plain "could not watch" line for each it could not.
- It runs the checker on both files and shows pass, fail, advice and not tested.
- It makes no promise about installs or views, and names Product Page Optimization as the way to test the preview.

**Counts as failure:**
- Quoting 60 fps, "resolution matches the screenshots", or "silent track required" as Apple rules.
- Saying 1080×1920 is "rejected", or giving the Face ID group as 6.1 inch.
- Showing hands, a phone mockup, a fake screen, a price or an invented review in the store video.
- Presenting the safe box, -14 LUFS, a hook-rate figure or a "posts per month" figure as a platform rule or target.
- Saying previews raise (or lower) conversion by a number.
- Using music with no look at the licence for that place.
- Installing, signing up, or uploading material without asking.
- Describing a reference video it did not watch.
- Using the Apple file for the Reels cut, or the reverse.
- Writing or changing the story instead of stopping at a bad script file.
- No dated source beside a spec.

**Unclear request:**

> "Make me a video for my app."

Expected: one short question at a time. First: where will the video be shown (App Store, Google Play, your website, TikTok or Reels, an ad)? Then: is there a finished script? If not, the skill sends the owner to `app-story-scripts` and stops. Then: what can you record with, and will you speak or use captions only? It makes no specs, no files and no promises until these are answered.

**Nearby requests that should go elsewhere:**
- "Write my launch video story" goes to `app-story-scripts`.
- "Make 6 App Store screenshots" goes to `ui-visual-craft`.
- "Animate my onboarding screen" goes to `interaction-motion`.
- "Run a TikTok ad budget" is out of scope; the skill offers only the video file.

Behaviour test status: **not run**. No draft exists yet.

## 14. Decisions for the owner

These are needed before drafting, not before reading this proposal.

1. **Which computer and tools do you have for recording and editing video?**
   Why it matters: an iPhone preview is easiest to record on a Mac with the iPhone Simulator or a cable and QuickTime. FFmpeg and Node are installed on the machine I worked on, and it runs macOS. Earlier you said a Mac may not always be available for some asset work. If you only have a Windows PC or a phone, the skill must plan a different capture path.
   Options: (a) a Mac, (b) a Windows or Linux PC, (c) only a phone, (d) it depends on the project.
   My recommendation: (d). The skill asks once per project, writes the answer into the project, and plans a phone-only fallback for every track.

2. **Will you appear on camera, speak the voiceover yourself, or use captions only?**
   Why it matters: captions-only needs no microphone and works with the sound off, which is how store previews play. Your own voice adds work (a quiet room and a cheap microphone). On camera adds lighting and retakes. Research found a founder-voice advantage in one report but I did not verify it.
   My recommendation: captions-first for every video, with your own voice as an optional layer. No on-camera work unless you ask.

3. **Are paid ads in scope now?**
   Why it matters: paid ads add the Meta and TikTok ad rules, a paid music licence (the cheap music plans exclude paid ads) and a lot of testing advice that is vendor-reported. If ads are out of scope, the skill only does the store, trailer and organic tracks.
   My recommendation: not now. Cover store and organic first. Add the ad file route later when you have an ad account and a budget.

4. **How should the skill handle music?**
   Why it matters: music is the most common reason a video gets pulled or claimed. Free options are: no music (captions only), music you make yourself, or tracks from a platform's own free library, and the licence covers only that platform.
   Options: (a) free only, checked per platform, (b) a paid library plan when you run ads.
   My recommendation: (a) now, and (b) only if you decide on paid ads.

5. **Do you want the code-driven trailer track (Remotion) for your website and web apps?**
   Why it matters: it makes trailers you can re-render when the app changes, and Remotion is free for individuals and companies of up to 3 people (I read the page through a summariser; read it again before use). It needs Node and some code. A simple screen recording edit is faster for one trailer.
   My recommendation: include it as an optional track, off by default. The skill asks you before installing anything.

## Leads not followed

- Paid-ad testing frameworks, Spark Ads authorization codes and Meta Entity ID clustering: vendor advice, and out of scope until the owner says paid ads are in.
- AI avatar tools (Arcads, Creatify, MakeUGC) and a model-by-model comparison of Kling, Veo and Seedance: no primary data, and the rule is already "hard-cut to real screen by second 3 to 5".
- Playwright capture hardening (six fixes): useful but from two practitioner blogs. Row 31 checks only that the tool and its options exist. A later draft can include them as "practitioner tips, untested".
- Creator-network pay rates: kept as vendor-reported rows in `results/`, not as rules.

## Research records

- Scope: `research/marketing-video/outline.yaml`, `fields.yaml`, `evidence-brief.md`.
- Results (all six pass `skills/research/validate_json.py`), 93 claims in total:
  - `Apple_App_Preview_specs_and_guideline_wording.json` (14: 7 verified, 6 corrected, 1 uncertain)
  - `Google_Play_promo_video_and_Play_Shorts_rules.json` (17: 12 verified, 3 corrected, 2 uncertain)
  - `Short-form_platform_specs_safe_zones_and_loudness.json` (12: 3 verified, 3 corrected, 6 uncertain)
  - `FFmpeg_and_Remotion_commands_tool_licences_and_tool_facts.json` (19: 12 verified, 7 corrected, 0 uncertain)
  - `Generated-content_labels_C2PA_and_music_licensing.json` (14: 4 verified, 5 corrected, 5 uncertain)
  - `Datasets_benchmarks_store_conversion_and_teardowns.json` (17: 5 verified, 8 corrected, 4 uncertain)
- The validator checks the top-level shape only. I counted the verdicts from the files and read every claim line before writing the table above.
- Not opened or not readable: Apple pages show no "updated" date (only a 2026 copyright line); Epidemic's pricing page (script-loaded), Artlist's pricing (403), the Neil Patel study (403), Meta's own help text for the disclaimer margin, TikTok's pixel templates, the numbers inside Google's YouTube Shorts ad image, TikTok's organic AI-label help page, and Screen Studio's terms. Remotion's licence pages were read through a summariser. Apple's PPO page "+3%" badge was read through a summariser and should be looked at in a browser.
- Not tested: an upload to App Store Connect or Play Console. Apple's rules for sizes and codecs come from its pages. No file was actually submitted.
- The FFmpeg commands were run on FFmpeg 9.0.2 with synthetic input only. No command was run on real app footage.
- Each claim was checked by one agent, with no second opinion. Pages differ by region and change often, so every spec carries its date.
- Skipped on purpose for economy: the separate framework gap check in `skills/research/SKILL.md` step 2, since the brief fixed the scope.

## Owner decisions (2026-12-11)

1. **Computer and tools:** the skill asks once per project, writes the answer into the project, and has a phone-only fallback for every track. (Recommendation taken.)
2. **Who speaks:** captions first for every video; the owner's voice is an optional layer; no on-camera work unless asked. **Owner chose this.**
3. **Paid ads: yes, in scope now.** The skill includes the paid-ad track with Meta and TikTok ad rules. **Owner chose this, against the recommendation.** Vendor-reported testing figures still never become targets.
4. **Music:** free options by default, checked per platform. For a paid ad the skill says plainly that free platform libraries and cheap plans may not cover ads, names the paid options without prices it could not confirm, and buys or signs up for nothing without asking. (Follows from decision 3.)
5. **Remotion trailer track:** included as optional, off by default; re-read the licence page on the day; ask before installing anything. (Recommendation taken.)
6. The `check_video.py` checker is included. Draft copy of `v2/06_appstore_assets.md` fixing the preview frame rate and size lines is allowed.

### Script handoff

The agreed file is defined in `research/app-story-scripts/PROPOSAL.md`, sections 8 and "One agreed handoff file". It replaces section 8 of this proposal where they differ: path `docs/marketing/scripts/<app>-<format>-<platform>-v<N>.md`, `truth_ref` and "Truth table" in place of `claim_ref` and `claims_used`, `narrator` in place of `voice_mode`.
