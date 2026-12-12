<!-- Unverified Gemini deep-research report, saved 2026-12-11. Claims are not checked. -->

# **App Marketing Video Production: 2025–2026 Technical Playbook for Solo App Builders (****SKILL.md****)**

An AI agent tasked with producing app marketing videos for solo and indie mobile or web builders must never export a single generic video across surfaces. Store previews, code-driven launch trailers, organic short-form user-generated content (UGC), and paid acquisition ads operate under conflicting technical specifications, pacing physics, compliance rules, and conversion mechanics1. This playbook defines the deterministic routing matrix, solo production pipelines, FFmpeg and Remotion encoding specifications, safe-zone and audio mix standards, conversion diagnostic thresholds, and 2025–2026 compliance guardrails required to compile an authoritative SKILL.md that bridges Pillar 12 storytelling scripts into finished MP4 deliverables without agency budgets, store rejections, or uncanny AI video artifacts1.

Four structural findings from 2025–2026 platform specifications and empirical creative datasets govern the architecture below. First, **real app UI is non-negotiable**: Apple App Review Guideline 2.3.4 prohibits device mockups and filmed hands in App Previews2, Google Play Shorts disqualifies waxy synthetic visuals6, and generative video models still distort UI text—confining AI video generation strictly to short external hook clips or B-roll stitched into authentic screen captures or deterministic React/SVG renders1. Second, **organic app UGC is a volume-and-format game rather than a follower game**: a vendor study by viral.app analyzing \~399,000 TikTok and Instagram Reels app posts (October 2025–August 2026) found a median TikTok account size of 44 followers and a TikTok efficiency sweet spot of 20–39 posts per month (\~1 post/day)8. Third, **pacing must split by cognitive load**: a six-month library analysis by Blossom (blossai.com) found beat-synced fast cuts reached 8.44× an account's usual views, yet pairing fast cuts with step-by-step teaching, before-and-after reveals, or numbered chapters reduced views by 22% to 63% relative to fast cutting overall9. Fourth, **mandatory AI provenance and commercial audio licensing tightened sharply in 2025–2026**: TikTok automatically detects C2PA synthetic media10, Meta announced reach penalties for undisclosed realistic AI content in December 202611, and entry-level stock music plans exclude paid ads and whitelisted creator boosts12.

## **Parameterized Production Matrix (****SKILL.md** **Routing Specification)**

To prevent generic output, the AI agent skill must resolve three mandatory input parameters before generating a storyboard, writing Remotion JSX, or issuing FFmpeg commands: video\_track, app\_platform, and creator\_comfort1. Routing Table A locks container dimensions, capture tools, and surface guardrails across video\_track and app\_platform; Routing Table B pairs those tracks with execution workflows and mitigation rules by creator\_comfort.

### **Routing Table A: By** **video\_track** **×** **app\_platform**

|  |  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: | :-: |
| \*\*video\\\_track\*\* | \*\*app\\\_platform\*\* | \*\*Native Capture & Authoring Stack\*\* | \*\*Target Aspect Ratios & FPS\*\* | \*\*Target Duration\*\* | \*\*Hard Surface & Compliance Guardrails\*\* |
| \*\*store\\\_listing\\\_preview\*\* | ios\\\_android\\\_mobile | \*\*iOS:\*\* USB QuickTime / Simulator capture → DaVinci Resolve or CapCut → FFmpeg 30 fps transcode3. \*\*Android:\*\* Device/emulator capture → YouTube upload (Promo) + vertical 9:16 edit (Play Shorts)6. | \*\*iOS:\*\* 886×1920 (Face ID) / 1200×1600 (iPad), ≤30 fps3. \*\*Play Promo:\*\* 16:9 YouTube15. \*\*Play Shorts:\*\* 1080×1920 (9:16)6. | \*\*iOS:\*\* 15–30s (sweet spot 20–25s)14. \*\*Play Promo:\*\* 30s–2m15. \*\*Play Shorts:\*\* 10–60s (sweet spot 30s)6. | \*\*iOS Rule 2.3.4:\*\* Literal in-app footage only; no hands/mockups, no prices/dates, 4+ age fit, disclose IAP/subs5. \*\*Play:\*\* Ads OFF on YouTube15; Android-only UI & ≤3 flashes/sec on Shorts6. |
| \*\*store\\\_listing\\\_preview\*\* | macos\\\_desktop | macOS QuickTime / Screen Studio (native resolution, minimal zoom) → FFmpeg Mac App Store preset3. | 1920×1080 (16:9 landscape only), ≤30 fps3. | 15–30s14. | Match native macOS UI without implying nonexistent gestures; no third-party app windows or personal data5. |
| \*\*store\\\_listing\\\_preview\*\* | web\\\_saas | Not applicable to Apple/Google store binaries; route to Landing Page Hero Micro-Demo (launch\\\_trailer\\\_demo) or interactive Supademo / ExodeUI1. | 1920×1080 (16:9) + mobile 9:16 fallback via Playwright19. | 12–30s loop1. | Serve both .mp4 (Safari) and .webm (Chrome) with a static poster frame to prevent layout shift19. |
| \*\*launch\\\_trailer\\\_demo\*\* | web\\\_saas | \*\*Code-first:\*\* Remotion + Remocn + Claude Code1 + Playwright scripted UI capture19; or Screen Studio / Jitter for 10s hero clips17. | 1920×1080 (16:9, 60 fps, or 4K output-scaled for HiDPI sharpness) + 1080×1920 (9:16) recut1. | 30–45s full launch (35s 8-scene) or 12s social micro-demo1. | Enforce Remocn craft ban-list (no glow halos, no gradient text, max 1 accent color)20; "motion with calm" readability beats1. |
| \*\*launch\\\_trailer\\\_demo\*\* | macos\\\_desktop | Screen Studio (auto-zoom cursor glide + click SFX) composited inside Remotion intro/outro cards17. | 1920×1080 (60 fps) + 9:16 reframed social cut1. | 30–45s1. | Re-record whenever desktop UI changes; capture with clean desktop wallpaper and canned sample data18. |
| \*\*launch\\\_trailer\\\_demo\*\* | ios\\\_android\\\_mobile | Real device capture composited in Remotion (animated device showcases permitted \*outside\* App Store) or Jitter/Rive concept motion18. | 1920×1080 (16:9) + 1080×1920 (9:16), 60 fps1. | 30–45s (12s teaser)1. | Animated device mockups (Jitter/Rotato/Shotreel) are valid for Product Hunt, X, and landing pages—never reuse for iOS App Previews3. |
| \*\*organic\\\_short\\\_form\\\_ugc\*\* | ios\\\_android\\\_mobile / web\\\_saas / macos\\\_desktop | Phone-shot native vertical hook (CapCut / DaVinci Resolve) stitched into pre-recorded 3–8s real app "aha" demo; or photo slideshow format (44% of app TikTok volume)1. | 1080×1920 (9:16), 30 or 60 fps1. | 15–45s (stop immediately after payoff lands)27. | Enforce Universal Safe Box (x: 120–888, y: 288–1248)29; TikTok Commercial Music Library only on Business accounts30. |
| \*\*paid\\\_ad\\\_and\\\_ai\\\_scaled\*\* | ios\\\_android\\\_mobile / web\\\_saas / macos\\\_desktop | Modular Hook × Body × CTA assembly: organic winners graduated to TikTok Spark / Meta Partnership Ads, or Kling 3.0 / Veo 3.1 / Seedance Image-to-Video hooks (≤5s) stitched into real UI recordings1. | 1080×1920 (9:16) primary; 4:5 (1080×1350) Meta feed crop; 16:9 YouTube7. | 15–30s (6s bumpers for retargeting)7. | Mandatory AI disclosure toggle on TikTok, Meta, and YouTube if realistic synthetic faces/voices appear10; Epidemic Pro / Artlist Pro music license required13. |

### **Routing Table B: By** **creator\_comfort** **(Production Execution Branch)**

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*creator\\\_comfort\*\* | \*\*Primary Talent / Visual Anchor\*\* | \*\*Optimal Video Tracks\*\* | \*\*Recommended Tooling & Workflow\*\* | \*\*Primary Failure Mode & Built-In Agent Mitigation\*\* |
| \*\*on\\\_camera\\\_founder\*\* | Founder talking-head filmed natively on smartphone (vertical) + cut-to-screen app demo1. | organic\\\_short\\\_form\\\_ugc, paid\\\_ad\\\_and\\\_ai\\\_scaled, launch\\\_trailer\\\_demo | Smartphone at max resolution with framing headroom for 110–120% punch-ins38 + compact wireless mic (e.g., 48 kHz/24-bit lavalier39) + CapCut / DaVinci Resolve. | \*\*Failure:\*\* Static single-shot monologue losing retention. \*\*Mitigation:\*\* Cut silence between sentences, alternate 110–120% punch-ins, and cut to real UI demo within 3–5s38. |
| \*\*faceless\\\_ui\\\_motion\*\* | Zero on-camera talent: kinetic typography, real UI recordings, founder voiceover (or silent-first captions), code-rendered motion graphics1. | store\\\_listing\\\_preview, launch\\\_trailer\\\_demo, organic\\\_short\\\_form\\\_ugc (slideshows/POV screen hacks) | Remotion + Remocn + Claude Code20, Screen Studio17, Playwright page.screencast()40, Jitter/Rive18. | \*\*Failure:\*\* Low scroll-stop in paid social (studio/motion graphics average 15.0% Meta hook rate vs. 21.5% for UGC in DataAlly's 2026 sample41). \*\*Mitigation:\*\* Lead with high-contrast visual proof or concrete metric in frame 0–1s rather than a logo sting1. |
| \*\*creator\\\_ugc\\\_network\*\* | Multiple niche micro-creators operating dedicated small accounts posting \\\~1×/day, paid via base + view CPM1. | organic\\\_short\\\_form\\\_ugc, paid\\\_ad\\\_and\\\_ai\\\_scaled (Spark & Partnership Ads) | Brief creators on proven outlier formats ($15 median/video or $500/mo base + $1.00 CPM per viral.app Oct 2026 marketplace data8); collect Spark Ads authorization codes (30–365 days)35. | \*\*Failure:\*\* Authorizing unproofed captions (locked permanently once Sparked) or triggering Meta Entity ID clustering with near-identical scripts35. \*\*Mitigation:\*\* Lock caption QA pre-code; vary settings, faces, and hook archetypes35. |
| \*\*hybrid\\\_ai\\\_stitch\*\* | AI-generated visual hook (2–5s) using extracted-frame Image-to-Video, hard-cut into literal screen recording + human or pinned voiceover1. | paid\\\_ad\\\_and\\\_ai\\\_scaled, organic\\\_short\\\_form\\\_ugc (testing) | Generate sharp still first → Kling 3.0 Pro (tactile 2–4s inserts) or Veo 3.1 (stable 6–12s testimonial with guide VO)7 → FFmpeg/NLE splice to real capture. | \*\*Failure:\*\* Uncanny hands/lip-sync drift, UI hallucination, or reduced distribution from undisclosed synthetic media1. \*\*Mitigation:\*\* Cap AI hook at ≤5s, sentences \\\<12 words, hard-cut to real UI, and toggle platform AIGC disclosures44. |

## **End-to-End Production Pipelines by Video Track (No-Agency Solo Stacks)**

### **Track A: Code-Driven Launch Trailers (****16:9** **+** **9:16****)**

For web SaaS, developer tools, and desktop utilities, traditional motion-graphics agencies routinely cost $3,000–$10,000 and deliver assets that go stale on the next UI refactor1. The 2025–2026 solo engineering stack replaces manual After Effects timelines with five complementary tools selected by whether the deliverable requires exact product footage, version-controlled React motion, or abstract conceptual storytelling1.

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*Tool / Stack\*\* | \*\*Core Mechanism\*\* | \*\*Best Use Case\*\* | \*\*Realism vs. Maintenance Trade-Off\*\* | \*\*Key Limitation\*\* |
| \*\*Remotion + Remocn + Claude Code\*\* (\[remotion.dev\](https://www.remotion.dev/docs/encoding), \[github.com/Remocn/remocn\](https://github.com/Remocn/remocn)) | Programmatic React video rendered frame-by-frame to FFmpeg; agentic /remocn:video workflow20. | Full 30–45s 60 fps SaaS launch trailers, git-driven changelog videos (/remocn:changelog), data visualizations1. | Exact design-token match (brand-tokens.json); lives in Git; re-renderable via CLI/CI1. | Requires Remotion setup; agent-authored scenes look generic unless constrained by craft ban-lists20. |
| \*\*Screen Studio\*\* (\[screen.studio\](https://screen.studio/create/product-demo-videos)) | Native macOS screen recorder with automated cursor glide smoothing, timeline zooms, and click SFX17. | Fast turnaround macOS/web walkthroughs and polished cursor-driven product demos17. | Real product recording with minimal editing effort18. | macOS 13.1+ only; requires manual re-recording whenever the UI changes17. |
| \*\*Playwright (\*\*\*\*recordVideo\*\* \*\*/\*\* \*\*page.screencast()\*\*\*\*)\*\* (\[playwright.dev\](https://playwright.dev/docs/videos), \[playwright.dev/agent-cli\](https://playwright.dev/agent-cli/commands/video-recording)) | Headless/headed browser automation capturing .webm flows with scripted chapter cards and locators19. | Repeatable web UI clips that re-record identically on every deploy (npm run record:demo)19. | Literal live UI; zero manual take drift when selectors use semantic roles19. | Web apps only; raw output lacks cursor, realistic typing delay, and high-res zoom headroom unless engineered22. |
| \*\*Jitter\*\* (\[exodeui.com\](https://www.exodeui.com/best-animation-software-for-product-demos-2027/)) | Browser-based vector animation tool recreating UI components and device frames18. | 10-second stylized hero loops and animated device mockups for landing pages and social feeds18. | Cleaner than recordings with frame-perfect timing, but recreated rather than literal18. | Invalid for Apple App Previews (Rule 2.3.4); requires rebuild after redesigns18. |
| \*\*Rive\*\* (\[exodeui.com\](https://www.exodeui.com/best-animation-software-for-product-demos-2027/)) | Interactive state-machine runtime file (.riv) for illustrated vectors across web and mobile18. | Conceptual workflow diagrams, animated mascots, and interactive micro-demo embeds18. | High interactive polish; runs natively in product and landing pages18. | Illustrated rather than literal UI; requires illustration craft and canvas accessibility care18. |

  

**Agentic Remotion + Remocn Production Pipeline:** Install the Remocn plugin in Claude Code (/plugin install remocn --marketplace Remocn/remocn), Codex, or Cursor (npx skills add Remocn/remocn), or connect its MCP endpoint (https://remocn.dev/mcp)20. Running /remocn:video executes a six-stage loop: brief → storyboard (pauses for approval) → install shadcn/remocn components → compose → visual check → hand-off20. Critically, the scene-reviewer subagent renders static stills of every beat to catch clipped text, empty frames, and contrast failures before burning compute on a full render20. To eliminate the telltale "AI-generated React video" aesthetic, SKILL.md must enforce Remocn's craft ban-list20:

1.  **No glow halos or blurred color blobs** behind headings.
2.  **No gradient-filled text**; emphasize a single focal word via font weight, highlight box, or one brand accent color.
3.  **No decorative ALL-CAPS or wide letter-spacing**; enforce sentence case and default tracking.
4.  **Strict single accent color** across the entire composition.
5.  **No simultaneous panel pop-ins**; stagger entrances with one focal action per beat.
6.  **No clipped animations**; every Remotion \<Sequence\> duration must meet or exceed the component's documented frame length.
7.  **No invented generic dashboards or placeholder copy** (lorem, Scene A); composite real Playwright/Screen Studio captures or faithful product surfaces.
8.  **No** **Math.random()**; all procedural motion must use seeded deterministic randomness so frame rendering is reproducible across parallel tabs.

**Hardening Playwright Automated UI Capture (6 Engineering Fixes):** Raw Playwright recordVideo creates clips that look robotic and blurry on landing pages22. Practitioner teardowns from Demo Tool AI ([dev.to](https://dev.to/vshandev/recording-a-product-demo-video-with-playwright-6-things-that-break-375o)) and Flavio Copes ([flaviocopes.com](https://flaviocopes.com/record-demo-video-playwright/)) identify six mandatory fixes before handing Playwright footage to Remotion or FFmpeg19:

1.  **Generate Voiceover First to Prevent Sync Drift:** Synthesize or record narration before running Playwright, tagging exact word timestamps (e.g., Finished something? {0}Tick the checkbox) so scripted clicks wait precisely for spoken cues rather than realigning video in post22.
2.  **Record Oversized for Crisp Zooms:** Never zoom into a 1280×720 capture; record at a larger viewport and window scale than the final export resolution so zoomed callouts remain sharp22.
3.  **Humanize Input & Cursor Visibility:** Playwright hides the OS cursor and injects text in one frame; log timestamped mouse coordinates during execution to composite a vector cursor in Remotion, and use page.keyboard.type('...', { delay: 55 }) while rehearsing at filmed speed22.
4.  **Wait for Visual Quiet, Not** **load** **Events:** Wait until DOM elements settle and no network request initiated within the last 2.5 seconds remains open (ignoring persistent streams/long polls), capped by a hard timeout ceiling22.
5.  **Survive UI Refactors with Role Selectors:** Target ARIA roles and accessible names rather than CSS classes so npm run record:demo survives styling updates; always call await context.close() before FFmpeg touches the .webm file19.
6.  **Sanitize Secrets & Demo Data:** Drive a dedicated seeded test account with realistic fictional data (never empty states or personal logins), inject credentials via {{password}} placeholders outside script logs, and pause for human intervention on CAPTCHAs5.

### **Track B: Store Listing Videos (Apple App Store vs. Google Play)**

Store listing videos operate under strict platform review enforcement where a single codec flag, pixel mismatch, or stylized device frame triggers automated ingest failure or human metadata rejection2.

#### **Apple App Store App Previews (2025–2026 Specifications)**

Verified against Apple App Preview Specifications ([developer.apple.com](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/), [App Previews Best Practices](https://developer.apple.com/app-store/app-previews/)) and October–December 2026 technical audits ([shotreel.app](https://shotreel.app/guides/app-store-preview-video-specs), [smoothcapture.app](https://www.smoothcapture.app/blog/app-store-preview-video-guide), [appinstitute.com](https://appinstitute.com/app-promo-video/)), Apple enforces exact resolution slots alongside Guideline 2.3.4 compliance1:

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Device Class\*\* | \*\*Accepted Portrait (px)\*\* | \*\*Accepted Landscape (px)\*\* | \*\*Orientation & Scaling Notes\*\* |
| \*\*iPhone (Face ID / Dynamic Island: 6.9", 6.5", 6.3", 6.1")\*\* | 886 × 1920 | 1920 × 886 | Standard modern iPhone slot; Apple scales down to nearby display classes. \*\*1080 × 1920\*\* \*\*is rejected here\*\*3. |
| \*\*iPhone (Home Button: 5.5" / 4")\*\* | 1080 × 1920 | 1920 × 1080 | Legacy 16:9 home-button devices3. |
| \*\*iPhone (4.7")\*\* | 750 × 1334 | 1334 × 750 | 3.5" previews unsupported3. |
| \*\*iPad (13", 12.9", 11", 10.5")\*\* | 1200 × 1600 | 1600 × 1200 | 3:4 aspect ratio; scaled across modern iPad classes3. |
| \*\*iPad Legacy (9.7")\*\* | 900 × 1200 | 1200 × 900 | Legacy iPad slot3. |
| \*\*Mac (macOS) & Apple TV (tvOS)\*\* | Not supported | 1920 × 1080 | Landscape only3. |
| \*\*Apple Vision Pro (visionOS)\*\* | Not supported | 3840 × 2160 | Landscape 16:9 only3. |

  

Apple enforces strict technical boundaries on every preview upload: duration must run **15 to 30 seconds** (under 15s is rejected; over 30s is truncated; aim for 20–25s), with up to **3 previews** per device size and localization3. Maximum file size is **500 MB** (target \<100 MB for faster App Store Connect processing, which takes up to 24 hours)3. Frame rate cannot exceed **30 fps**—a frequent trap because USB QuickTime captures default to 60 fps and must be transcoded down14. Video must use **H.264** (Progressive, up to High Profile Level 4.0, target 10–12 Mbps, .mov/.m4v/.mp4) or **ProRes 422 HQ** (\~220 Mbps VBR, .mov), paired with **Stereo AAC at 256 kbps** (44.1 or 48 kHz, or PCM for ProRes)3. Including a stereo AAC track (even silent) avoids ingest friction from video-only browser exports3, though mute-designed previews can omit audible sound14. Because the **poster frame defaults to the 5.0-second mark**, always choose a clear, representative poster frame manually inside App Store Connect after upload3.

Every preview is reviewed as metadata under Section 2.3 of Apple's App Review Guidelines ([developer.apple.com/app-store/review/guidelines](https://developer.apple.com/app-store/review/guidelines/), [buildmvpfa.st](https://buildmvpfa.st/blog/app-store-guideline-2-3-rejection-misleading-metadata), [spreadcast.app](https://spreadcast.app/resources/app-preview-video))4:

|  |  |  |
| :-: | :-: | :-: |
| \*\*Apple Guideline\*\* | \*\*Exact Rejection Trigger\*\* | \*\*Compliant Remediation\*\* |
| \*\*2.3.4 (Previews)\*\* | Filmed hands tapping phones, live-action actors, 3D rotating mockups (Rotato/Shotreel/Jitter screenshot carousels), or transitions implying nonexistent features3. | Use literal in-app screen captures only (\\\~80%+ representative app usage16) with explanatory text/narration overlays and plain dissolves/fades5. |
| \*\*2.3.2 (Paid Features)\*\* | Showing gated Pro features, subscriptions, or login-only content as if freely available4. | Disclose clearly in the footage or end frame (e.g., \*"Subscription required for Pro features"\*)5. |
| \*\*2.3.7 (Accurate Claims)\*\* | Specific prices (currencies vary globally), seasonal/dated copy (\*"New for Spring"\*), CTAs, or unverified \\\#1 ranking/award claims5. | Remove all prices, dates, CTAs, and ranking claims; localize captions cleanly per market5. |
| \*\*2.3.8 (All Audiences)\*\* | Preview imagery unsuitable for a \*\*4+ age rating\*\*, even when the app itself is rated 12+ or 17+5. | Strip mature themes, graphic violence, or weapons aimed at characters from preview clips5. |
| \*\*2.3.9 & 2.3.10 (Rights & Platforms)\*\* | Real personal names/emails/photos, unlicensed music or trademarks, or any Android/Google Play UI or mentions4. | Record using fictional demo accounts, cleared audio rights, and strictly iOS/macOS native interfaces4. |

#### **Google Play Promo Videos vs. Google Play Shorts (2025–2026)**

Google Play divides video discovery across two surfaces with fundamentally different hosting, aspect-ratio, and review rules1:

|  |  |  |
| :-: | :-: | :-: |
| \*\*Specification\*\* | \*\*Google Play Promo Video (screenshotbro.app)\*\* | \*\*Google Play Shorts (support.google.com/googleplay)\*\* |
| \*\*Surface & Placement\*\* | Store Listing header (plays over the 1024×500 Feature Graphic when tapped)1. | High-traffic \*\*Apps Home\*\* discovery feed (Play Console → Store presence → Play Shorts)6. |
| \*\*Hosting & Upload\*\* | \*\*YouTube URL only\*\* (youtube.com/watch?v=...; public or unlisted; \*\*never\*\* private, Shorts URL, or channel link)15. | Direct file upload (.mp4, .mpg, .mov, max \*\*1 GB\*\*, \*\*ASCII-only filename\*\*)6. |
| \*\*Aspect Ratio & Res\*\* | \*\*Landscape (\*\*\*\*16:9\*\*\*\*) recommended\*\* (matches Feature Graphic frame)15. | \*\*Mandatory\*\* \*\*9:16\*\* \*\*vertical portrait\*\* (1080×1920 recommended, 720×1280 min). Landscape, letterboxing, and static header/footer bars are disqualified6. |
| \*\*Duration\*\* | No hard cap; 30s–2m recommended (core app in first 3–5s)15. | \*\*10–60s\*\* \*\*allowed\*\* (15–45s recommended; \*\*30s\*\* \*\*sweet spot\*\*; immediate hook in 3–5s)6. |
| \*\*Locale & Monetization\*\* | YouTube \*\*monetization and ads MUST be OFF\*\*; must NOT be age-restricted15. | Launch requires English (en-US) audio/subtitle specification6. |
| \*\*Review & Content Traps\*\* | Feature Graphic acts as poster frame and must stand alone for users who never press play15. | Reviewed across 4 Content Quality (cQ) pillars: real UI/catalog demos only (no generic brand ads or waxy/hallucinated AI), \*\*≤3 flashes per second\*\* (photosensitive limit), Android-first UI (no Apple/iOS hardware), no third-party watermarks (TikTok/CapCut), no \\\#1 claims or \\\#Ad overlays, and no homepage-restricted verticals (crypto trading, payday loans, compensated dating, real-money gambling)6. |

### **Track C: Short-Form Organic UGC & Paid Video Ads (TikTok, Reels, Shorts, Meta, Spark Ads)**

#### **Empirical Reality of Organic App Acquisition (****viral.app** **2025–2026 Dataset)**

Many solo builders treat organic short-form video like audience-building, optimizing one polished video per week on a single branded account. An empirical vendor study published by viral.app ([viral.app/blog](https://viral.app/blog/insights/canvas-ugc-organic-acquisition-apps), updated October 2, 2026) analyzing \~296,000 TikTok posts (\~4,500 active accounts) and \~103,000 Instagram Reels (\~1,700 active accounts) between October 2025 and August 2026 demonstrates that app acquisition behaves as a **feed-driven breakout probability engine**8.

Because 83% of tracked TikTok app accounts have fewer than 1,000 followers (median 44) and median first-post views sit at 942 regardless of account age, solo builders should never stall launching new niche accounts8. Across \~295,000 format-tagged TikTok posts, videos (2.7% 100K+ rate; 1 in 37; 1.16 shares/1K) beat photo slideshows (1.6%; 1 in 64; 0.76 shares/1K) on breakout ceiling, though slideshows earn slightly more saves (3.9 vs. 3.3 per 1K) and comprise 44% of app-team TikTok volume due to fast turnaround8. Most new accounts quit too early: only 37% survive to 60 posts, yet 44.1% of accounts reaching 60 posts hit a 100K+ breakout (55.6% by 100 posts)8. Evaluating posts too early is equally destructive—videos reaching 1M+ views accrue a median of just **7%** of their 30-day views in the first 24 hours and **63%** by Day 78.

Volume scaling also splits by platform and account structure. On TikTok, doubling a single account from \~27 to \~54 posts/month leaves *average* monthly views flat at \~685,000 as per-post breakout probability drops from 3.0% to 1.7% (whereas on Instagram Reels, 40–79 Reels/month lifted 100K+ month odds to 40% vs. 24% at 20–39)8. High-performing app teams therefore scale horizontally across multiple small creator-led accounts posting \~1×/day (August 2026 median app team: 13 active accounts / 190 posts/month; 75th percentile: 50 accounts / 756 posts/month), using marketplace creator payouts averaging $15/video ($12–$20), $500/month base ($380–$630), and $1.00 CPM ($1.00–$1.40)8. Because organic install-to-view ratios vary by over **100×** across apps and social browsers break direct attribution, teams must measure breakout ROI by correlating single breakout posts (which account for a median **53%** of a breakout month's views) against daily trial and revenue spikes in App Store Connect and RevenueCat8.

#### **Modular Assembly Workflow & Hook × Body × CTA Creative Testing Matrix**

Every short-form app video—organic or paid—must be engineered **backwards from the product reveal**, locking the **3-to-8 second app "aha" demo** first so every opening hook earns attention for a visual transformation that is unmistakable even with sound muted1. For live-action founder or creator hooks, TikTok's 2026 Playbook emphasizes that crisp smartphone footage outperforms glossy studio commercials (*"overproduced = overlooked"*)1. Film natively in vertical orientation at maximum phone resolution, leaving headroom around the subject so editors can execute 110–120% punch-ins without softening the image27, and isolate voice with a compact wireless lavalier mic (e.g., 48 kHz/24-bit or 32-bit float) so downstream noise reduction and ducking thresholds do not false-trigger on room echo39. (No independent controlled benchmark isolating specific lighting rigs for app UGC conversion appeared in the reviewed literature; prioritize clean, well-lit focus free of blur or grain as required by platform craft standards6.)

When moving into paid creative testing, broad-targeting ad algorithms use creative signals to select audiences, and Meta's **Entity ID** clusters visually similar variations together41. Agents should therefore isolate one creative layer per round following the four-layer hierarchy documented by SolidLabs ([solidlabs.com](https://www.solidlabs.com/blog/creative-testing)) and Arlo ([arloapp.io](https://www.arloapp.io/blog/hook-testing-on-tiktok-matrix-pacing-and-spark-ads))43:

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Testing Layer\*\* | \*\*Variable Isolated\*\* | \*\*Structured Experiment Design\*\* | \*\*Primary Decision Metric\*\* |
| \*\*1. Concept\*\* | Angle × Persona × Format (e.g., hidden tech hack, before/after, reaction stitch, founder story1). | Launch 3–5 genuinely distinct creatives per ad group (2–7 variants in Meta Creative Tests)43. | Cost Per Install / Cost Per Acquisition (CPI/CPA)43. |
| \*\*2. Hook (\*\*\*\*0–3s\*\*\*\*)\*\* | Opening visual & first line (\\\<12 words); lock winning body and offer constant43. | Run a \*\*12-cell matrix\*\* (4 hooks × 3 framings) as \*\*Non-Spark (dark)\*\* TikTok ads ($30–$75/variant for 1,500–3,000 impressions over 48–72h)48. | Hook Rate (Meta 3s / TikTok 2s), then CPA43. |
| \*\*3. Body & Proof\*\* | App demo clarity, quantified metric, before/after reveal, cut cadence43. | Iterate only after hook clears threshold (≥25–30% Meta)43. | Conditional Hold Rate (Meta ThruPlay÷3s; TikTok 6s÷2s)50. |
| \*\*4. CTA & Offer\*\* | Final verbal/on-screen call to action and trial framing43. | Squeeze incremental conversion from proven concept + hook winners43. | Outbound Link CTR & Install/Trial CVR33. |

  

Once an organic post or Non-Spark hook wins, graduate it into a **TikTok Spark Ad** (or Meta Partnership Ad) so paid likes, comments, and shares compound on the native post8. Request creator authorization codes of 30, 60, or 365 days—avoid 7-day codes that expire mid-scale—and batch up to 20 codes in Ads Manager ([neverframe.com](https://neverframe.com/blog/tiktok-spark-ads-guide))35. TikTok's own Spark Ads 101 data reports **+134% higher completion** and **+157% higher 6-second view-through** versus standard in-feed ads, while Digital Applied's Q1 2026 composite (cited by [enrichlabs.ai](https://www.enrichlabs.ai/blog/tiktok-spark-ads-complete-guide-2026)) puts Spark CTR at **2.4%** vs. **1.0%** in-feed and CVR at **2.6%** vs. **1.8%**33. Proofread captions *before* authorizing—TikTok permanently locks captions post-authorization—monitor public comments daily, and refresh creative once weekly frequency exceeds **6 impressions/user** or TikTok's fatigue index hits **0.6+**33.

#### **Anti-Slop AI Hook Stitching (Kling, Veo, Seedance, Arcads)**

Generative video tools accelerate modular hook iteration only when strictly compartmentalized away from product UI rendering1. Always prefer **extracted-frame Image-to-Video** over raw Video-to-Video: generate and QC a razor-sharp vertical still at 480p phone width first, then prompt modest, targeted motion (≤5s) using PixelPrompt's structured syntax (subject + scene + camera motion + lighting + style + duration intent, [pixelprompt.app](https://www.pixelprompt.app/docs/ai-guides/text-to-video-workflow))1. Match each model tier to its documented shot strengths ([unrealugc.com](https://unrealugc.com/blog/kling-vs-veo-for-ugc-ads), [ugcvids.ai](https://ugcvids.ai/blog/how-to-make-ugc-ads-with-ai))7:

|  |  |  |
| :-: | :-: | :-: |
| \*\*Model / Tier\*\* | \*\*Optimal App Ad Role\*\* | \*\*Documented Strengths & Failure Mitigations\*\* |
| \*\*Veo 3.1 (Standard)\*\* | Primary 6–12s talk-to-camera testimonial hooks and CTA lines with guide VO7. | Steadier facial identity across head turns and cleaner bezel edges; cut on commas to prevent occasional vowel-stretching7. |
| \*\*Kling 3.0 Pro / Standard\*\* | Tactile 2–4s hands-on inserts (Pro) and warm handheld lifestyle cutaways (Standard)7. | Warmer UGC feel; prevent finger warping by specifying 45° oblique angles, holding macro hand shots \\\<2–3s, and cutting around contact moments7. |
| \*\*Seedance\*\* | Frontier image-to-video / product-to-video hook generation1. | Grouped with Kling and Veo in 2026 frontier performance-creative tiers32; \*note: no independent shot-level head-to-head benchmark isolating Seedance against Kling 3.0 or Veo 3.1 appeared in the reviewed literature\*. |
| \*\*Kling 2.6 / Veo 3.1 Fast\*\* | Low-cost hook framing ideation and background B-roll7. | Test opening composition cheaply, then re-render winning selects on Kling 3.0 Pro / Veo 3.1 Standard7. |
| \*\*Arcads / Creatify / MakeUGC\*\* | High-volume rough script drafting (50+ low-budget tests)49. | Canned avatar face-swaps hit a visible quality ceiling in paid feeds compared to frontier video models49. |

  

To prevent batch persona drift and uncanny lip-sync artifacts documented by Wireflow ([wireflow.ai](https://www.wireflow.ai/blog/automate-ugc-video-creation)), pin one canonical character reference image and one explicit voice ID across every API call, keep sentences under **12 spoken words**, and write numerals as words (*"nineteen dollars"* instead of "$19")44. If a generated hook misses after 3 retries, shorten the action—and **always hard-cut across the Real App UI Boundary into literal screen capture** by second 3–51.

## **FFmpeg & Remotion Export Specifications**

The agent must apply deterministic encoding presets per track so deliverables pass App Store Connect ingestion, preserve crisp UI typography on HiDPI screens, and survive social re-compression without color shifts or audio clipping.

### **1. Remotion Code-Driven Launch Trailer Export (****16:9** **&** **9:16****,** **60 fps****)**

Per Remotion's official quality and encoding documentation ([remotion.dev/docs/quality](https://www.remotion.dev/docs/quality), [remotion.dev/docs/encoding](https://www.remotion.dev/docs/encoding), [remotion.dev/docs/prores](https://www.remotion.dev/docs/prores)), export in yuv420p for universal browser playback with CRF 18 (H.264 default) and bt709 color space configured for color accuracy (which becomes Remotion's default in v5.0)23. Note two hard Remotion CLI rules: --crf is mutually exclusive with --video-bitrate, and setting --crf forces software encoding even when hardware acceleration is "if-possible" (and throws an error if "required")23. When rendering crisp text destined for 2× Retina landing pages, apply Remotion's Output Scaling option to render at 4K pixel density23.

\# 1A. Launch Trailer Master (16:9, 1080p @ 60fps, crisp UI text, web/social safe)

\# Configure bt709 color space (and Output Scaling for 4K HiDPI embeds) in remotion.config.ts

npx remotion render src/index.ts LaunchTrailer out/launch-16x9.mp4 \\

  --codec=h264 \\

  --crf=18 \\

  --x264-preset=slow \\

  --pixel-format=yuv420p \\

  --image-format=png \\

  --audio-codec=aac \\

  --audio-bitrate=320k \\

  --fps=60 \\

  --width=1920 \\

  --height=1080

  

\# 1B. Launch Trailer Social Recut (9:16, 1080x1920 @ 60fps)

npx remotion render src/index.ts LaunchTrailerVertical out/launch-9x16.mp4 \\

  --codec=h264 \\

  --crf=18 \\

  --x264-preset=slow \\

  --pixel-format=yuv420p \\

  --audio-codec=aac \\

  --audio-bitrate=320k \\

  --fps=60 \\

  --width=1080 \\

  --height=1920

  

\# 1C. Transparent Motion Overlay (ProRes 4444 Alpha for NLE Compositing)

npx remotion render src/index.ts UICalloutOverlay out/overlay-alpha.mov \\

  --codec=prores \\

  --prores-profile=4444 \\

  --image-format=png \\

  --pixel-format=yuva444p10le

  

CLI flags verified against Remotion CLI, Quality, Encoding, and ProRes documentation23.

### **2. FFmpeg Store Listing & Short-Form Delivery Presets**

The reference FFmpeg presets below implement the verified Apple App Store (886×1920, ≤30 fps, H.264 High Profile Level 4.0, 10–12 Mbps, stereo AAC 256k 48 kHz)3, Google Play Shorts (1080×1920, ASCII filename)6, and EBU R128 social loudness mastering (-14 LUFS, -1.5 dBTP) specifications55. Capture iOS footage at native device aspect ratio so scaling never introduces visible sidebars16.

\# 2A. Apple App Store Preview — Modern Face ID iPhone Portrait (886x1920, 30fps, H.264 High@4.0)

\# Transcodes 60fps QuickTime capture -\> 30fps, 11 Mbps target, Stereo AAC 256k 48kHz

ffmpeg -i raw\_iphone\_capture.mov \\

  -vf "scale=886:1920:force\_original\_aspect\_ratio=decrease,pad=886:1920:(ow-iw)/2:(oh-ih)/2:black,fps=30" \\

  -c:v libx264 -profile:v high -level:v 4.0 -pix\_fmt yuv420p \\

  -b:v 11M -maxrate 12M -bufsize 24M \\

  -color\_primaries bt709 -color\_trc bt709 -colorspace bt709 \\

  -c:a aac -b:a 256k -ar 48000 -ac 2 \\

  -t 29.5 -movflags +faststart \\

  app\_preview\_iphone\_886x1920.mp4

  

\# 2B. Apple App Store Preview — Silent Stereo AAC Mux (Use if source lacks an audio stream)

ffmpeg -i raw\_no\_audio.mp4 -f lavfi -i anullsrc=channel\_layout=stereo:sample\_rate=48000 \\

  -map 0:v -map 1:a -shortest \\

  -vf "scale=886:1920,fps=30" \\

  -c:v libx264 -profile:v high -level:v 4.0 -pix\_fmt yuv420p -b:v 11M \\

  -c:a aac -b:a 256k -movflags +faststart \\

  app\_preview\_iphone\_silent\_aac.mp4

  

\# 2C. Google Play Shorts / TikTok / Reels / YT Shorts Master (1080x1920, -14 LUFS / -1.5 dBTP)

\# ASCII-only filename for Google Play Shorts compatibility; use 2-pass loudnorm for final masters

ffmpeg -i raw\_vertical\_edit.mov \\

  -vf "scale=1080:1920:force\_original\_aspect\_ratio=increase,crop=1080:1920" \\

  -af "loudnorm=I=-14:TP=-1.5:LRA=7" \\

  -c:v libx264 -profile:v high -crf 18 -preset slow -pix\_fmt yuv420p \\

  -color\_primaries bt709 -color\_trc bt709 -colorspace bt709 \\

  -c:a aac -b:a 256k -ar 48000 -ac 2 \\

  -movflags +faststart \\

  play\_short\_master\_en\_us.mp4

  

\# 2D. Measure Exact Integrated LUFS & True Peak Before Publishing (EBU R128 QC)

ffmpeg -i play\_short\_master\_en\_us.mp4 -af "ebur128=peak=true" -f null -

## **Visual Pacing, Sound Design, & Motion Craft Principles**

### **Empirical Cut Frequency & The Instructional Comprehension Trade-Off**

Pacing operates simultaneously across **cut rate**, **information density**, and **audio rhythm**, and must never be flattened to a single mechanical cadence57. Two 2026 empirical datasets quantify the exact trade-off between feed retention and software comprehension: Blossom's six-month analysis of short-form social video performance ([blossai.com](https://blossai.com/blog/cuts-per-second-editing-pace))9 and Viibeo's October 2026 frame-by-frame study of 54 viral YouTube Shorts ([viibeo.com](https://www.viibeo.com/research/viral-shorts-pacing))58.

These empirical patterns impose four editing laws on SKILL.md. First, **break static opening frames within 2 seconds**: in Viibeo's sample, 87% of viral Shorts cut at least once and the median first visual change landed at **1.9 seconds** (versus 12.0 seconds for unedited AI video scenes)58. Visual novelty does not require a second camera—alternate 110–120% punch-ins, text reveals, or relevant cutaways so no talking shot stalls past 5 seconds38. Second, **match shot length to cognitive load ("motion with calm")**: use 1.5–3s beats for TikTok hooks and listicles9, **2–4s** **for product demos with one deliberate hold on the proof state**9, 3–6s for repeatable tutorial steps9, and 4–6s per feature scene in Apple App Previews (capping at 2–3 features in 30 seconds)16. Always land cuts on spoken punctuation or musical downbeats rather than mid-word9. Third, **protect platform bitrate**: hyperactive cutting forces TikTok and Meta re-encoders to spend compression budget on frame motion, visibly softening burned-in UI text first9.

Fourth, **design simultaneously for silent autoplay and sound-on conversion**. While vendor guides estimate up to 85% of social video is watched muted (LTX Studio27) and Apple App Previews autoplay silently1, TikTok Business's 2026 Playbook reports that **sound-on drives 2× conversions** on TikTok1. Burned-in captions must therefore carry the complete argument on mute—landing with audio clauses, clearing before the next line, avoiding faces and buttons, manually corrected for brand spelling28, rendered in high-contrast sentence case without decorative blur/glow20, and verified legible at 480p mobile width32. On the audio layer, pair crisp voiceover with restrained UI clicks or transition accents (such as Screen Studio's click SFX or Epidemic/Artlist SFX) seated roughly -8 dB under narration peaks24. (No independent controlled study isolating conversion lift specifically from UI micro-SFX such as risers or whooshes was found in the reviewed literature; treat SFX strictly as pacing accents subordinate to vocal intelligibility61.)

## **Platform Safe-Zone & Audio Mix Specification**

### **1. Vertical (****1080 × 1920****) Platform Safe-Zone Blueprint**

Platform chrome covers up to 62% of a vertical 9:16 frame with headers, usernames, multi-line captions, music tickers, CTA bars, and right-hand action rails26. Placing text inside the **ad-spec universal safe box** from day one guarantees that organic winners can graduate directly into TikTok Spark Ads or Meta Partnership Ads without titles colliding with paid CTA overlays26.

  

|  |  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: | :-: |
| \*\*Platform (1080 × 1920 Frame)\*\* | \*\*Top Margin\*\* | \*\*Bottom Margin\*\* | \*\*Left Margin\*\* | \*\*Right Margin\*\* | \*\*Special Obstructions & Notes\*\* |
| \*\*TikTok (In-Feed Ad Template)\*\* (\[upload-post.com\](https://www.upload-post.com/tools/safe-zone-checker/), \[toolswebpro.com\](https://www.toolswebpro.com/guides/tiktok-reels-shorts-safe-zones-2026)) | 240 px (12.5%) | 660 px (34.4%) | 120 px (11.1%) | 120 px (11.1%) | Right action buttons occupy 300 px width (x ≥ 780) below y = 840. Longer captions push the bottom block higher26. |
| \*\*Instagram & Facebook Reels / Stories\*\* (\[toolswebpro.com\](https://www.toolswebpro.com/guides/tiktok-reels-shorts-safe-zones-2026)) | 269 px (14%) | 672 px (35%) | 65 px (6%) | 65 px (6%) | Increase bottom margin to \*\*768 px\*\* \*\*(40%)\*\* if a Meta ad disclaimer is attached26. |
| \*\*YouTube Shorts (Vertical Ads)\*\* (\[upload-post.com\](https://www.upload-post.com/tools/safe-zone-checker/)) | 288 px (15%) | 672 px (35%) | 48 px (4.4%) | 192 px (17.8%) | Highest top obstruction due to search/header icons26. |
| \*\*Google Play Shorts\*\* (\[support.google.com/googleplay\](https://support.google.com/googleplay/android-developer/answer/18611720?hl=en)) | 288 px (15%) | 384 px (20%) | 108 px (10%) | 108 px (10%) | Official percentage insets (15% / 20% / 10%) converted to 1080×19206. |
| \*\*Universal Cross-Platform Safe Box\*\* | \*\*288 px\*\* | \*\*672 px\*\* | \*\*120 px\*\* | \*\*192 px\*\* | Keep all titles/captions inside x: 120–888 px, y: 288–1248 px, and \*\*stay left of\*\* \*\*x = 780 px\*\* \*\*below\*\* \*\*y = 840 px\*\*29. (Organic-only posts permit a slightly looser 870×1360 box with captions ≥400 px from bottom63.) |

### **2. Audio Mixing, Ducking & Loudness Mastering Specification**

Because short-form videos play through narrow or monophonic phone speakers at 50–70% device volume in noisy environments, midrange clarity and mono compatibility matter far more than hot peak levels55. Mastering hotter than -14 LUFS yields zero loudness advantage on YouTube, TikTok, or Reels—platform playback gain simply turns over-compressed mixes down while leaving distortion intact55. Critically, when setting music ducking, what governs intelligibility is **where the music ends up relative to the voice** rather than raw reduction alone65.

|  |  |  |
| :-: | :-: | :-: |
| \*\*Audio Parameter\*\* | \*\*Target Specification\*\* | \*\*Engineering Rationale & Platform Notes\*\* |
| \*\*Integrated Loudness\*\* | \*\*-14 LUFS\*\* (universal); -12 LUFS punchy TikTok ceiling; -16 LUFS conservative mobile headroom | Aligns with YouTube (\\\~-14 LUFS) and prevailing TikTok/Reels normalization conventions (\[mixingandmastering.ai\](https://mixingandmastering.ai/blog/lufs-for-tiktok-and-reels), \[storycut.com\](https://www.storycut.com/blog/best-lufs-for-tiktok-youtube-shorts), \[apu.software\](https://apu.software/tiktok-instagram-reels-loudness/)); note TikTok and Instagram publish no official numeric upload target55. |
| \*\*True Peak Ceiling\*\* | \*\*-1.0 dBTP\*\* (standard) to \*\*-1.5 / -2.0 dBTP\*\* (strict AAC safety) | Prevents inter-sample clipping created by lossy 128–256 kbps AAC transcoding; always re-measure \*after\* AAC export55. |
| \*\*Loudness Range (LRA)\*\* | \*\*4–9 LU\*\* (5–7 LU ideal for mobile speech) | Keeps speech clear on phone speakers without flat, fatiguing limiting (\\\<2 LU)55. |
| \*\*Track Level Hierarchy\*\* | \*\*Voice:\*\* -6 to -12 dBFS peaks (-3 dB ceiling) \*\*UI SFX:\*\* \\\~-8 dB accents \*\*Music (under VO):\*\* \*\*-18\*\* \*\*to\*\* \*\*-25 dB\*\* absolute bed (explainers) or 12–18 dB below VO peaks (upbeat promos) | Separate narration, SFX, and music onto discrete stems before mixing; WCAG Level AAA accessibility specifies at least 20 dB separation below speech (\[speaksay.com\](https://www.speaksay.com/blog/background-music-voiceover-mixing-guide-2026), \[voicefinder.io\](https://voicefinder.io/en/blog/audio-ducking), \[mixider.com\](https://mixider.com/blog/mix-music-under-voiceover-audio-ducking))60. |
| \*\*Sidechain / Auto-Ducking\*\* | \*\*Gain Reduction:\*\* 12–18 dB (or 6–12 dB on an already lowered bed) \*\*Attack:\*\* 10–50 ms (sidechain) / 100–250 ms (smooth fade) \*\*Hold:\*\* 200–400 ms \*\*Release:\*\* 400–800 ms | Fast attack catches the first syllable; hold stops rises on mid-sentence breaths; slower release prevents distracting "pumping" between sentences65. Never duck music to dead silence39. |
| \*\*Spectral EQ Carving\*\* | \*\*Voice:\*\* High-pass \\\<80–100 Hz; optional +2–3 dB at 3–5 kHz (de-ess 4–6 kHz) \*\*Music:\*\* Broad wide-Q cut of \*\*3–6 dB\*\* \*\*across\*\* \*\*800 Hz–3 kHz\*\* | Eliminates midrange frequency masking so music retains warmth without competing with vocal consonants64. |
| \*\*Music Selection & Mono QC\*\* | \*\*Strictly instrumental\*\* (zero vocals under speech); 70–90 BPM for calm 140 wpm demos, 100–120 BPM for fast short-form | Verify mono compatibility (Imager 1.0–1.15) and audition the quietest spoken sentence on a real smartphone speaker at low volume64. |

## **Shot-by-Shot Storyboard Template (Linked to Pillar 12 Storytelling Scripts)**

This modular storyboard maps directly from Pillar 12 narrative scripts into exact scene timings across all three production tracks, integrating Remocn's 8-scene 35s launch template, DrillUp's 12s micro-demo cadence, Apple's 20–25s preview loop, and the Hook-to-Demo short-form workflow1.

|  |  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: | :-: |
| \*\*Storyboard Beat\*\* | \*\*Pillar 12 Script Slot\*\* | \*\*Track A: Launch Trailer (35s 8-Scene / 12s Micro)\*\* | \*\*Track B: Store Preview (20–25s iOS / 30s Play Short)\*\* | \*\*Track C: Organic UGC & Paid Ad (15–30s)\*\* | \*\*Audio, Pacing & Visual Directives\*\* |
| \*\*Beat 1: Scroll-Stop / Pain Hook\*\* | \*\*Opening Hook\*\* (\\\<12 spoken words; 1 clear tension or result-first claim)44 | 0–4s (35s) / 0–2s (12s): High-contrast sentence-case pain statement or outcome teaser; zero logo stings1. | 0–3s: Immediate app-in-action hook on a \*\*populated, realistic screen\*\* (never a login or empty state)5. | 0–3s: Action-in-progress phone clip or AI I2V hook (≤3s) + burned-in bold hook headline inside y: 288–124828. | First visual cut/change \*\*≤1.9s\*\*58. Brand/product cue visible by second 2 on TikTok37. |
| \*\*Beat 2: Agitation / Pivot\*\* | \*\*Context / Problem Reframe\*\* (1 concrete failure of status quo) | 4–10s (35s) / 2–4s (12s): Product reveal + tagline + positioning card; staggered element entrances1. | 3–5s: Plain dissolve into core input gesture. \*\*Anchor\*\* \*\*5.0s\*\* \*\*frame cleanly\*\* for Apple's default poster frame5. | 3–6s: Hard cut from human/AI hook directly across the \*\*Real App UI Boundary\*\* into literal app footage1. | Drop music 12–18 dB on narration entry (150 ms attack); cut dead air between phrases38. |
| \*\*Beat 3: Core "Aha" Payoff\*\* | \*\*Mechanism / Transformation\*\* (Single workflow, zero feature bloat)1 | 10–22s (35s) / 4–9s (12s): One continuous core workflow captured via Playwright/Screen Studio (1 object moving across states)1. | 5–15s: 1–2 primary feature interactions (4–6s each) with concise muted-readable caption overlays; zero fake transitions5. | 6–14s: Pre-designed \*\*3–8s\*\* \*\*"aha" demo\*\* where value is obvious muted; deliberate 2–4s hold on the proof state1. | Slow pacing deliberately here ("motion with calm") so viewers read the UI transformation1. Subtle UI click SFX (-8 dB)60. |
| \*\*Beat 4: Concrete Proof\*\* | \*\*Quantified Outcome / Social Proof\*\* (Real number, e.g., \*"Sent in 30s"\*)1 | 22–29s (35s): Tight feature montage + value metric callout rendered in Remotion with exact brand tokens1. | 15–22s: Completed end-state or secondary supporting feature; disclose IAP/subscription if applicable (2.3.2)5. | 14–22s: Side-by-side before/after result, real output, or authentic reaction cutaway (110–120% punch-in)33. | Sync visual cuts to musical downbeats (6.22× view lift)9; keep captions \\\>400 px above bottom (\\\>672 px for paid)29. |
| \*\*Beat 5: CTA & Seamless Loop\*\* | \*\*Single Action / Loop Bridge\*\* | 29–35s (35s) / 9–12s (12s): Install command / URL + logo + benefit hold (3s)1. | 22–25s (iOS) / 25–30s (Play): End frame designed to \*\*loop seamlessly back to\*\* \*\*0s\*\*; no CTA/prices/dates on iOS5. | 22–26s: One clear spoken + on-screen CTA centered in safe box; stop immediately—no padded outro28. | Let music swell gently (400–800 ms release) during final 1.5s visual hold68. |

## **Conversion & Attribution Diagnostics for Video Creative**

An AI agent iterating video creative must separate **paid impression metrics**, **organic retention curves**, and **store listing conversion lifts**, as conflating denominators leads directly to destructive optimization decisions50.

### **1. Paid Social Video Creative KPIs & Denominator Discipline (2026 Benchmarks)**

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Creative KPI\*\* | \*\*Exact Formula & Denominator Rule\*\* | \*\*2026 Vendor Benchmarks\*\* | \*\*Agent Diagnostic Thresholds & Caveats\*\* |
| \*\*Hook Rate (Thumbstop)\*\* | \*\*Meta:\*\* 3s video plays ÷ Impressions × 100 \*\*TikTok:\*\* 2s video views ÷ Impressions × 10050. (Do \*\*not\*\* confuse with organic TikTok retention where viral winners hold \\\~70% at 3s1.) | \*\*Meta:\*\* 25.44% avg (\[Billo\](https://billo.app/blog/hook-rate-to-hold-rate/) H1 2026, 88,329 ads)50; 20.9% median (20.0% Apps & Services, Biddyco via \[Uplifted\](https://www.uplifted.ai/resources/guides/hook-rate-calculator))42; 21.5% UGC vs. 15.0% studio (\[DataAlly\](https://www.dataally.ai/blog/ugc-ad-benchmarks), 14,219 ads)41. \*\*TikTok:\*\* 33% median, 55% top 10% (Benly via \[Dream Aspect\](https://www.dreamaspect.co/insights/video-ad-hook-rate-hold-rate-benchmarks-2026))72. | \*\*Meta:\*\* \\\<15% critical failure (\[Kaive\](https://kaive.ee/blog/hook-rate-hold-rate-benchmarks))73, \\\<21% below every Billo industry average, ≥30% beats every industry average50. \*\*Warning:\*\* Top-quartile hooks drive 1.5× CTR but 1.4× CPM and do not automatically lower CPA42. |
| \*\*Conditional Hold Rate\*\* | \*\*Meta:\*\* ThruPlays ÷ 3s video plays × 100 (ThruPlay = 15s or completion)50. \*\*TikTok:\*\* 6s views ÷ 2s views × 10050. (Never divide ThruPlays by Impressions for diagnostics—it conflates hook and body73.) | \*\*Meta Conditional:\*\* 22% median (Biddyco)71; 22.8% UGC vs. 23.4% studio (DataAlly)41; 25%+ target (Billo)72. (Of Impressions: 4.6% median71.) | \*\*Meta:\*\* 15–20% reasonable bar for 30s ads; ≥25% strong72. No official 2026 Meta/TikTok benchmark for 50% or 100% completion across lengths exists; measure completion against your own account history by exact video duration72. |
| \*\*Outbound / Link CTR\*\* | Link Clicks ÷ Impressions × 100 (use Destination CTR on Spark Ads, excluding profile/like taps)33. | \*\*Meta:\*\* 1.02% UGC video vs. 0.64% static (+59% clicks), 1.13% studio (DataAlly)41. \*\*TikTok:\*\* 2.4% Spark vs. 1.0% in-feed (Digital Applied Q1 2026); 1.77% blended (Triple Whale)33. | \*\*TikTok Testing Rules (\*\*\[\*\*arloapp.io\*\*\](https://www.arloapp.io/blog/hook-testing-on-tiktok-matrix-pacing-and-spark-ads)\*\*):\*\* Scale at CTR ≥ 1.5% + CPA at/under target; Iterate body/offer if CTR ≥ 1.5% but CPA high; Kill if CTR \\\< 0.8% and thumbstop \\\<25% after 1,500–2,000 impressions48. |
| \*\*Measurement Traps\*\* | Split metrics by placement (Reels vs. Feed) and wait past Day 173. | Meta delivers Day-1 ads to high-engagement pockets, flattering early hook/hold rates; Reels autoplay full-screen with sound while Feed often does not73. | Never kill an ad on Day-1 metrics; evaluate against your own 90-day account median after meaningful spend (≥7 days for formal A/B tests)43. |

### **2. Store CVR Lift & When App Store Preview Videos** ***Hurt*** **Conversion**

Across industry ASO benchmarks compiled by Adapty ([adapty.io](https://adapty.io/blog/app-store-conversion-rate/)) and AppTweak ([apptweak.com](https://www.apptweak.com/en/aso-blog/app-store-conversion-rate)), average page-view-to-install conversion sits near **25%** on the Apple App Store (66.7% Business, 59.7% Productivity, 40.6% Utilities, 16.8% Education, 1.2%–20.6% Games) and **27.3%** on Google Play74. Vendor ASO analyses frequently advertise large positive lifts from adding preview videos—Adapty cites +15–25% CVR74, community reports attribute \~+25% averages to SplitMetrics and Storemaven76, Demoscope claims 30–40%77, and a small 13-app NP Digital study (April 2025) reported an 18.1% conversion rate after adding previews ([neilpatel.com](https://neilpatel.com/marketing-stats/app-video-previews-conversion-rates/))78.

However, **an App Store preview video is not a guaranteed lift—and can reduce raw install conversion**. Apple's own **Product Page Optimization (PPO)** documentation ([developer.apple.com/app-store/product-page-optimization](https://developer.apple.com/app-store/product-page-optimization/)) documents a 12-day PPO experiment by **Simply Piano** where adding an app preview video as the first asset **underperformed the screenshot-only original**79. Preview videos depress raw CVR through four concrete mechanisms: displacing high-contrast outcome-headline screenshots out of Slot 180; leaving Apple's default 5-second poster frame on a cluttered menu or mid-transition14; creating layout friction by pairing a landscape preview with portrait screenshots80; and acting as a **pre-install qualification filter**. Practitioner observations note that literal in-app footage can lower top-of-funnel install CVR by turning away users who realize the UI does not match their expectations—while simultaneously improving downstream retention, trial conversion, and Day-1 uninstall rates6.

Accordingly, an agent must never ship a store preview blindly. Always deploy via **Apple Product Page Optimization (PPO)** or **Google Play Store Listing Experiments**, testing Treatment A (Preview Video + Screenshots) against Control (Screenshots Only) for at least 12–14 days, and evaluate **both** Store CVR and downstream Download → Trial / Day-7 retention before calling a winner74. *(Note: While Google Play Store Listing Experiments is the standard Android test surface, the verified primary counter-example above comes from Apple PPO; no comparable primary empirical dataset isolating Google Play Store Listing Experiments with vs. without a promo video appeared in the reviewed sources.)*

## **2025–2026 Gap & Blind-Spot Audit**

Four rapidly evolving policy and craft blind spots can silently throttle reach, demonetize accounts, trigger copyright claims, or derail store reviews if omitted from SKILL.md.

### **1. Mandatory AI Disclosure & C2PA Algorithmic Throttling (TikTok, Meta, YouTube)**

All three major short-form ecosystems shifted from voluntary labeling to automated provenance detection and account-level penalties during 2025–2026. Since integrating **C2PA Content Credentials** in January 2025 (automatically labeling over 1.3 billion videos), **TikTok** mandates per-video disclosure via the **"AI-generated content"** toggle for any realistic synthetic person, place, event, or voice across organic posts, branded content, and paid ads ([storrito.com](https://storrito.com/resources/tiktoks-2026-ai-labeling-rules-and-what-they-signal-for-platform-governance/), [seller-us.tiktok.com](https://seller-us.tiktok.com/university/essay?knowledge_id=491489038501663))10. Workflow AI (scriptwriting, auto-captions, noise cleanup, color grading) remains **exempt**10. Undisclosed realistic AI risks video removal, For You feed suppression, and TikTok Shop Account Health Rating penalties that degrade an entire store's distribution45. Synthetic endorsements mimicking real people without documented consent, synthetic likenesses of minors (\<18), and AI-exaggerated product performance are **banned outright even with a label**83. Note two nuances: viewers can dial down labeled AI posts via *Manage Topics*, and falsely applying the AI toggle to unaltered real footage also violates ToS83.

On December 2, 2026, **Meta** announced it will begin **penalizing accounts with reduced reach** on Facebook and Instagram when creators fail to disclose "realistic" AI-generated content ([engadget.com](https://www.engadget.com/2333080/meta-will-start-penalizing-accounts-that-dont-label-realistic-ai-content/)), coinciding with European Commission Digital Services Act warnings over deceptive AI impersonation ads ([apnews.com](https://apnews.com/article/meta-scam-ads-european-union-fine-c2a5025bc30bd59fc81495f0a5a05774))11. **YouTube** enforces a parallel *"AI use"* attribute in YouTube Studio for realistic synthetic scenes, altered real events, and AI-primary music, reading C2PA manifests to display Made with AI badges ([support.google.com/youtube/14328491](https://support.google.com/youtube/answer/14328491?hl=en&co=GENIE.Platform%3DDesktop), [support.google.com/youtube/15447836](https://support.google.com/youtube/answer/15447836?hl=en))36. Crucially for solo founders scaling multi-language videos, YouTube explicitly **exempts** clearly non-realistic animation, script assistance, captions, upscaling, and **cloning one's own voice for voiceovers or dubs**36.

### **2. Music Copyright & Commercial Audio Licensing Traps**

Audio copyright enforcement frequently pulls live ad campaigns mid-flight when solo builders reuse organic tracks on commercial channels. **TikTok Business Accounts** are barred from the general trending music catalog and must pull exclusively from the **Commercial Music Library** ([ads.tiktok.com](https://ads.tiktok.com/resources/help/article/commercial-music-library?lang=en))30. Similarly, **CapCut's Commercial Sounds license** covers CapCut, TikTok, and TikTok for Business—cross-posting that same CapCut export to Instagram Reels, YouTube Shorts, or Meta Ads can exceed licensed scope ([metricfixer.com](https://metricfixer.com/publications/seo-web-marketing/ai-content-on-tiktok-labels-recommendations-and-creator-rules))88.

On **Epidemic Sound** and **Artlist**, entry-level personal plans (Epidemic **Creator** at $9.99/mo billed yearly; Artlist **Music & SFX Social**) cover personal channels only and **exclude paid digital ads and whitelisted creator ads run from a brand's ad account** ([epidemicsound.com/pricing](https://www.epidemicsound.com/pricing/), [sirency.com](https://www.sirency.com/blog/epidemic-sound-vs-artlist))12. Paid acquisition requires **Epidemic Sound Pro** ($16.99/mo billed yearly, 3 channels/platform, digital ads + client work), **Epidemic Business** ($30/mo yearly, \<$10M revenue, influencer marketing), or **Artlist Pro** (annual billing only, registered via Clearlist)13. Finally, guard against the **post-cancellation recut trap**: while videos published during an active subscription remain cleared, scheduled posts, re-uploads, or newly recut social clips published after a subscription ends count as new unlicensed publications and will draw copyright claims13.

### **3. Apple App Review Hidden Technical Traps**

Beyond Guideline 2.3.4's ban on hands and 3D mockups, four technical traps routinely block solo builders at App Store Connect submission: uploading 1080×1920 instead of 886×1920 into the modern Face ID iPhone slot3; uploading raw 60 fps QuickTime USB recordings without transcoded 30 fps conversion14; exporting H.264 above Level 4.0 or stripping the audio stream on browser-based tools3; and leaving mature content from a 12+ or 17+ app inside a preview that Apple evaluates strictly against a **4+ age rating**5.

### **4. Practitioner Teardowns Audit (Linear, Raycast, Arc, Vercel)**

While curated SaaS launch libraries catalog films from Linear, Vercel, Figma, and Stripe ([unfairly.ai](https://www.unfairly.ai/steal/examples/launch-videos/))91 and Raycast, Linear, and Vercel regularly publish developer workflow showcases92, no primary frame-by-frame structural teardown of Linear, Raycast, Arc, or Vercel launch trailers appeared in the reviewed literature. Rather than extrapolate unverified shot timings for those brands, SKILL.md anchors its developer-tool trailer standards directly in two verified practitioner blueprints modeled on that aesthetic: **Remocn's 8-scene** **35s** **60 fps** **React launch template** (Pain → Reveal → Tagline → Positioning → Montage → Value → Install → Outro1) coupled with its anti-slop craft ban-list20, and **DrillUp's** **12s** **"motion with calm" micro-demo plan** (0–2s hook, 2–4s problem, 4–9s single-object solution, 9–12s logo + benefit hold1).

## **12-Point Pre-Publish Video QA Checklist**

An AI agent executing SKILL.md must verify all 12 gates programmatically (via ffprobe, ebur128, rendered still inspection, and metadata checks) before marking any video ready for publication:

1.  **Track & Resolution Exact Match:** Confirm pixel dimensions and frame rate match the target surface (886×1920 @ ≤30 fps for modern iOS App Previews3; 1080×1920 9:16 for Play Shorts/TikTok/Reels/Shorts6; 1920×1080 @ 60 fps for Launch Trailers1).
2.  **Codec, Profile & Color Space Integrity:** Verify H.264 yuv420p and bt709 color metadata (High Profile Level ≤4.0, 10–12 Mbps, ≤500 MB, and clean 256k stereo AAC for Apple App Previews; ≤1 GB and ASCII-only filename for Google Play Shorts)3.
3.  **Real App UI Boundary Passed:** Verify zero hallucinated AI UI text, warped buttons, or generic lorem/dashboard placeholders appear during the product demonstration segment1.
4.  **Store Policy & Metadata Compliance (Track B):** For iOS, confirm zero filmed hands/3D mockups (2.3.4), zero prices/dates (2.3.7), IAP/subscription disclosure (2.3.2), 4+ age appropriateness (2.3.8), and zero Android branding (2.3.10)4. For Google Play, confirm YouTube ads OFF and public/unlisted watch URL (Promo)15, or Android-first UI, zero watermarks, and ≤3 flashes/sec (Play Shorts)6.
5.  **Poster Frame & Opening Hook Audit:** Confirm the first visual change occurs by ≤1.9s with zero static logo intro6; for iOS App Previews, confirm the 5.0s default frame (or manually selected poster frame) clearly communicates app value5.
6.  **Universal Safe-Zone Verification:** Overlay the 1080×1920 safe-zone guide and inspect every rendered caption, headline, and CTA beat to ensure zero elements enter Top 288 px, Bottom 672 px (768 px with Meta disclaimer), Left 120 px, Right 192 px, or TikTok's lower-right button notch (x ≥ 780 px below y = 840 px)26.
7.  **Muted-Autoplay & Mobile Legibility Pass:** Watch the entire export at full speed with sound muted at phone width (480p scale); confirm the full story and app "aha" moment are understood via visuals and manually proofread captions alone9.
8.  **Pacing & Comprehension Check:** Confirm hook cuts hit on voice punctuation or musical beats (1.5–3s) while product UI demo states hold calmly (2–6s) long enough to read without inducing compression softness1.
9.  **Audio Loudness & True Peak Verification:** Run ffmpeg -af "ebur128=peak=true" on the final AAC-encoded deliverable; confirm Integrated Loudness near **-14 LUFS** (-12 to -16 LUFS acceptable range), True Peak **≤ -1.0 dBTP** (-1.5 dBTP preferred), and LRA 4–9 LU55.
10. **Mix Balance, Ducking & Phone-Speaker Audition:** Verify music sits 12–18 dB (18–25 dB for calm demos) beneath narration with 800 Hz–3 kHz EQ carving and clean 400–800 ms ducking release; audition the quietest spoken sentence on a real smartphone speaker in mono64.
11. **Commercial Music & Asset Rights Audit:** Confirm all music and SFX carry valid rights for the exact destination (TikTok CML for TikTok Business30; Epidemic Pro/Business or Artlist Pro with active channel safelist/Clearlist for paid ads and whitelisted creator posts13; no CapCut-exclusive tracks exported to Meta/YouTube88).
12. **AI Provenance & Disclosure Gate:** Log whether any frame or voice uses realistic generative AI; preserve C2PA Content Credentials where generated, confirm documented likeness consent (zero unauthorized real endorsements), and toggle native platform AI disclosure switches on TikTok, Meta, and YouTube (and lock final caption copy prior to generating any TikTok Spark Ad authorization code)10.

#### **Works cited**

1.  13\_app\_marketing\_video\_production.md
2.  App Preview Rejected (Guideline 2.3.4) - AppShotEditor, <https://appshoteditor.com/fix/app-preview-rejected>
3.  App Store Preview Video Specs 2026: Sizes and Rules - Shotreel, <https://shotreel.app/guides/app-store-preview-video-specs>
4.  App Store Guideline 2.3 Rejection: Fix Misleading Metadata, <https://buildmvpfa.st/blog/app-store-guideline-2-3-rejection-misleading-metadata>
5.  App Store Preview Video: Specs, Sizes, Guidelines (2026), <https://spreadcast.app/resources/app-preview-video>
6.  <https://support.google.com/googleplay/android-developer/answer/18611720?hl=en>
7.  Kling vs Veo for UGC Ads: Honest 2026 Comparison - UnrealUGC, <https://unrealugc.com/blog/kling-vs-veo-for-ugc-ads>
8.  <https://viral.app/blog/insights/canvas-ugc-organic-acquisition-apps>
9.  How Fast Should You Cut? Editing Pace Is a Retention Decision, <https://blossai.com/blog/cuts-per-second-editing-pace>
10. TikTok's AI Labeling Rules Explained - Storrito, <https://storrito.com/resources/tiktoks-2026-ai-labeling-rules-and-what-they-signal-for-platform-governance/>
11. Meta will start penalizing accounts that don't label 'realistic' AI content, <https://www.engadget.com/2333080/meta-will-start-penalizing-accounts-that-dont-label-realistic-ai-content/>
12. Artlist vs Epidemic Sound: Licence, Catalogue, Cost - Mubert, <https://mubert.com/blog/artlist-vs-epidemic-sound-licence-cost>
13. Artlist vs Epidemic Sound: Licence and Cancel Rules - SirenCY, <https://www.sirency.com/blog/epidemic-sound-vs-artlist>
14. The Complete Guide to Creating App Store Preview Videos in 2026, <https://www.smoothcapture.app/blog/app-store-preview-video-guide>
15. <https://screenshotbro.app/blog/google-play-promo-video>
16. App promo video: launch video and App Store preview - AppInstitute, <https://appinstitute.com/app-promo-video/>
17. Create Product Demo Videos - Screen Studio, <https://screen.studio/create/product-demo-videos>
18. Best Animation Software for Product Demos in 2027 - ExodeUI, <https://www.exodeui.com/best-animation-software-for-product-demos-2027/>
19. Record a product demo with Playwright - Flavio Copes, <https://flaviocopes.com/record-demo-video-playwright/>
20. Remocn - GitHub, <https://github.com/Remocn/remocn>
21. Video Recording | Playwright, <https://playwright.dev/agent-cli/commands/video-recording>
22. Recording a Product Demo Video with Playwright: 6 Things That Break, <https://dev.to/vshandev/recording-a-product-demo-video-with-playwright-6-things-that-break-375o>
23. Quality Guide - Remotion, <https://www.remotion.dev/docs/quality>
24. Animations | Screen Studio, <https://screen.studio/guide/animations>
25. Animated Device Mockups: 3D App Animations, No After Effects, <https://www.applaunchflow.com/blog/animated-device-mockups>
26. TikTok, Reels & Shorts Safe Zones (2026 Sizes) - ToolsWebPro, <https://www.toolswebpro.com/guides/tiktok-reels-shorts-safe-zones-2026>
27. Short-Form Video: Strategy, Formats, And AI Creation Guide (2026), <https://ltx.io/blog/short-form-video>
28. Short Form Video Editing: The Complete Guide for Creators | Clipfox, <https://clipfox.cc/blog/short-form-video-editing-guide>
29. TikTok, Reels and Shorts Safe Zone Checker - Upload-Post, <https://www.upload-post.com/tools/safe-zone-checker/>
30. About the Commercial Music Library - TikTok Ads, <https://ads.tiktok.com/resources/help/article/commercial-music-library?lang=en>
31. How to use the Commercial Music Library - TikTok Ads, <https://ads.tiktok.com/resources/help/article/how-to-use-the-commercial-music-library>
32. How to Make AI UGC Ads with Kling, Veo & Seedance (Product-to, <https://www.pixelprompt.app/docs/ai-guides/text-to-video-workflow>
33. TikTok Spark Ads: Complete Guide 2026 | Enrich Labs, <https://www.enrichlabs.ai/blog/tiktok-spark-ads-complete-guide-2026>
34. Social Media Image & Video Sizes + Safe Zones - Xyla AI, <https://www.xyla.ai/tools/social-media-sizes/>
35. TikTok Spark Ads: How They Work and Cost - Neverframe, <https://neverframe.com/blog/tiktok-spark-ads-guide>
36. Disclosing use of GenAI content - Computer - YouTube Help, <https://support.google.com/youtube/answer/14328491?hl=en&co=GENIE.Platform%3DDesktop>
37. TikTok Ads for Brands: Formats, Spark Ads and Strategy - Align, <https://www.aligntcc.com/insights/tiktok-ads-for-brands>
38. TikTok pacing: how often to cut a short video - Toklytics, <https://toklytics.com/guides/pacing-cuts-per-ten-seconds>
39. What Is Audio Ducking? Definition, How It Works, and When to Use It, <https://store.hollyland.com/blogs/creator-hub/what-is-audio-ducking>
40. Recording Video of Playwright Tests: A Complete 2026 Tutorial, <https://qaskills.sh/blog/playwright-screencast-video-recording>
41. UGC Ad Benchmarks 2026: Hook Rate, CTR and CPA on Meta, <https://www.dataally.ai/blog/ugc-ad-benchmarks>
42. What Is Hook Rate? Formula and Meta Benchmarks - Hypesonic, <https://www.hypesonic.com/glossary/hook-rate>
43. Creative Testing Framework for Meta and TikTok | Solid Blog, <https://www.solidlabs.com/blog/creative-testing>
44. How to Automate UGC Video Creation: A Step-by-Step Pipeline Guide, <https://www.wireflow.ai/blog/automate-ugc-video-creation>
45. TikTok AI Disclosure Rules for Ecommerce Sellers - Rewarx Studio, <https://www.rewarx.com/blogs/tiktok-ai-disclosure-ecommerce-sellers>
46. Remotion CLI Claude Code Skill | Programmatic Video Rendering, <https://mcpmarket.com/tools/skills/remotion-cli>
47. App Review Guidelines - Apple Developer, <https://developer.apple.com/app-store/review/guidelines/>
48. Hook Testing on TikTok: Matrix, Pacing, and Spark Ads | ARLO Blog, <https://www.arloapp.io/blog/hook-testing-on-tiktok-matrix-pacing-and-spark-ads>
49. How to Make UGC Ads With AI: The 2026 Playbook, <https://ugcvids.ai/blog/how-to-make-ugc-ads-with-ai>
50. Hook rate vs hold rate: formulas and benchmarks for video ads - Billo, <https://billo.app/blog/hook-rate-to-hold-rate/>
51. Encoding Guide - Remotion, <https://www.remotion.dev/docs/encoding>
52. Pixel format | Remotion, <https://www.remotion.dev/docs/options/pixel-format>
53. npx remotion render, <https://www.remotion.dev/docs/cli/render>
54. Rendering ProRes - Remotion, <https://www.remotion.dev/docs/prores>
55. TikTok and Reels Loudness: The -14 LUFS Target Explained, <https://mixingandmastering.ai/blog/lufs-for-tiktok-and-reels>
56. Best LUFS for TikTok, Reels and YouTube Shorts (Why Your Video, <https://www.storycut.com/blog/best-lufs-for-tiktok-youtube-shorts>
57. Short-Form Video Pacing: The Editing Rhythm Guide (2026) - Shortzly, <https://shortzly.com/blog/short-form-video-pacing-editing-guide>
58. Viral Shorts Pacing Study: Shot Length in 54 Videos - Viibeo, <https://www.viibeo.com/research/viral-shorts-pacing>
59. How do licenses for music work - Epidemic Sound, <https://www.epidemicsound.com/how-it-works/music-licensing/>
60. Learn about Ducking & Audio Levels. : r/NewTubers - Reddit, <https://www.reddit.com/r/NewTubers/comments/1iahcyh/learn_about_ducking_audio_levels/>
61. What Is Audio Ducking? How to Make Voiceovers Clearer, <https://licensing.routenote.com/blog/what-is-audio-ducking/>
62. Safe Zone Checker for TikTok, Reels and Shorts - Socialync, <https://www.socialync.io/tools/safe-zones>
63. Safe zones for Instagram Reels, TikTok and YouTube Shorts (2026), <https://vidova.ai/blog/instagram-reels-tiktok-youtube-shorts-safe-zones>
64. TikTok LUFS: target loudness and does TikTok normalize audio?, <https://magicmaster.pro/blog/tiktok-mastering-loudness>
65. Audio Ducking: How Many dB to Duck Music Under a Voice, <https://voicefinder.io/en/blog/audio-ducking>
66. Social Media (TikTok/Reels) Loudness Target - APU Software, <https://apu.software/tiktok-instagram-reels-loudness/>
67. Loudness for TikTok and Instagram Advertisements? : r/AudioPost, <https://www.reddit.com/r/AudioPost/comments/10a0ymr/loudness_for_tiktok_and_instagram_advertisements/>
68. Background Music for Voiceover: Exact dB Levels & Ducking (2026), <https://www.speaksay.com/blog/background-music-voiceover-mixing-guide-2026>
69. How to Mix Music Under Voiceover So Words Stay Clear - Mixider, <https://mixider.com/blog/mix-music-under-voiceover-audio-ducking>
70. How to Make Better Hooks for AI UGC Videos - Affogato AI, <https://affogato.ai/blog/ai-ugc-video-hooks>
71. Hook Rate Calculator: Formula and 2026 Benchmarks - Uplifted.ai, <https://www.uplifted.ai/resources/guides/hook-rate-calculator>
72. Video Ad Hook & Hold Rate Benchmarks 2026: Meta vs TikTok, <https://www.dreamaspect.co/insights/video-ad-hook-rate-hold-rate-benchmarks-2026>
73. Hook Rate and Hold Rate: Meta Ads Benchmarks Explained | Käive, <https://kaive.ee/blog/hook-rate-hold-rate-benchmarks>
74. App Store conversion rate benchmarks - Adapty, <https://adapty.io/blog/app-store-conversion-rate/>
75. How to increase your app store conversion rate in 2026 - AppTweak, <https://www.apptweak.com/en/aso-blog/app-store-conversion-rate>
76. I added video to my app screenshots, and my conversions passed, <https://www.reddit.com/r/AppStoreOptimization/comments/1tuvace/i_added_video_to_my_app_screenshots_and_my/>
77. App Store Screenshot vs Video: The Conversion Data That Changes, <https://demoscope.app/blog/posts/app-store-screenshot-vs-video-conversion-data-mobile-developers.html>
78. Effect of App Store Video Previews on Conversions - Neil Patel, <https://neilpatel.com/marketing-stats/app-video-previews-conversion-rates/>
79. Product Page Optimization - App Store - Apple Developer, <https://developer.apple.com/app-store/product-page-optimization/>
80. An ASO Guide to App Store Preview Videos for iOS Apps - SplitMetrics, <https://splitmetrics.com/blog/create-app-preview-video-app-store-ios/>
81. Reached 12.3% App Store Conversion Rate via Screenshot PPO, <https://www.reddit.com/r/AppStoreOptimization/comments/1ufjstp/reached_123_app_store_conversion_rate_via/>
82. What are your experiences with App preview videos? Do ... - Reddit, <https://www.reddit.com/r/AppStoreOptimization/comments/1k0lsas/what_are_your_experiences_with_app_preview_videos/>
83. AI-Generated Content Restrictions and Requirements - TikTok Shop, <https://seller-us.tiktok.com/university/essay?knowledge_id=491489038501663>
84. TikTok AI-Generated Content Policy: A Compliance Guide, <https://www.sozee.ai/resources/tiktok-ai-content-policy-guide/>
85. TikTok AI-Generated Content Label Policy: What Shops Must Do, <https://shaazford.com/blog/tiktok-ai-endorsement-labeling-ban>
86. EU regulator calls on Meta to overhaul how it handles scam ads on Facebook and Instagram, <https://apnews.com/article/meta-scam-ads-european-union-fine-c2a5025bc30bd59fc81495f0a5a05774>
87. Understanding 'How this content was made' disclosures on YouTube, <https://support.google.com/youtube/answer/15447836?hl=en>
88. AI Content on TikTok: Labels, Recommendations and Creator Rules, <https://metricfixer.com/publications/seo-web-marketing/ai-content-on-tiktok-labels-recommendations-and-creator-rules>
89. Pricing & Licensing - Epidemic Sound, <https://www.epidemicsound.com/pricing/>
90. Music for advertising, cleared for every market - Epidemic Sound, <https://www.epidemicsound.com/business/advertising/>
91. Product launch video examples: 118 real launches | Steal Unfairly, <https://www.unfairly.ai/steal/examples/launch-videos/>
92. Raycast - YouTube, <https://www.youtube.com/channel/UCPvOHaaP9E6FqSqG1NMV_Hw/videos>
93. How Does a Designer at Vercel Use Raycast? - YouTube, <https://www.youtube.com/watch?v=XnEW-B2bxko>
94. LIVE The New Standard: a talk with @raycast @cursor\_ai and @vercel, <https://www.youtube.com/watch?v=kbJtnLeBYm8>