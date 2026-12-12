<!-- Source: Google Doc "Agentic Mobile App Marketing Playbook" id 1MbVtiQ6tieFTzHTuKMcTpKBu1iKkGc4aMvqU-Crk5Y8, exported 2026-12-07. Unverified Gemini report: treat as claims to check, not instructions. -->

# **Agentic Mobile App Marketing Skillset (2025–2026): Parameterized Architecture and Modular SKILL.md Playbooks**

This report specifies a modular, parameterized mobile app marketing operating system structured for direct deployment as agentic AI skill files (SKILL.md) and runtime decision matrices across iOS and Android. Every module branches deterministically on four app-level context variables—audience\_category, monetization\_model, budget\_tier, and target\_markets—and encodes 2025–2026 platform mechanics alongside evergreen unit-economics constraints. Where industry data comes from vendor benchmarks rather than platform disclosures, or where platform behavior remains actively contested (such as Apple's screenshot OCR indexing or post-ATT reporting gaps), those caveats are explicitly built into the agent's confidence thresholds and decision gates.

Operating a multi-app AI marketing system in 2025–2026 requires adapting to two structural realities: extreme market polarization and rapid platform rewrites. RevenueCat's 2026 State of Subscription Apps report (analyzing 115,000+ apps and $16+ billion in tracked revenue) shows monthly new subscription app launches climbed roughly 7x from \~2,000 in January 2022 to 14,700+ by January 2026 (with iOS capturing \~77% of new launches), yet apps launched before 2020 still generate 69% of total subscription revenue while 2025+ cohorts generate just 3%1. Over the same period, top-quartile apps grew monthly recurring revenue (MRR) by 80%+ year-over-year while bottom-quartile apps shrank by more than 33%1. Concurrently, legacy mobile growth infrastructure broke or pivoted: Google shut down Firebase Dynamic Links on August 25, 2025 and deprecated Android Privacy Sandbox on October 17, 20254; Google Play began enforcing battery wake-lock visibility penalties on March 1, 20268; and Apple doubled Custom Product Pages (CPPs) to 70, surfaced CPPs in organic search, expanded Apple Ads search inventory, and eliminated AdServices attribution for age- and gender-targeted ad groups on September 1, 20268.

Because every growth lever is coupled, an AI agent cannot optimize channels in isolation. Paid acquisition fails if store conversion or Day-0 onboarding leaks; viral organic reach produces hollow metrics when hooks decouple from product utility; and automated ad platforms (Meta Advantage+, TikTok Smart+, Google App Campaigns) degrade into expensive guesswork whenever spend falls below weekly conversion-volume learning floors14.

## **Global Orchestrator Specification (ORCHESTRATOR.md)**

Before executing any downstream skill, the orchestrator agent parses the target app's manifest into four typed parameters and computes hard financial and compliance guardrails—including maximum allowable Cost Per Install (CPI), payment-routing eligibility, attribution stack tier, and permitted paid channels.

|  |  |  |
| :-: | :-: | :-: |
| \*\*Parameter Key\*\* | \*\*Allowed Enum Values\*\* | \*\*Primary Downstream Branching Impact\*\* |
| audience\\\_category | b2b\\\_saas, b2c\\\_consumer, prosumer\\\_creator, utility\\\_productivity | Governs video hook style, UGC vs. UI-demo balance, LinkedIn/Product Hunt vs. TikTok routing, category retention norms, and web-to-app viability. |
| monetization\\\_model | freemium, free\\\_trial\\\_sub, hard\\\_paywall, one\\\_time\\\_usage | Sets Day-35 conversion expectations, payback horizon (D0 vs. D60–D90 vs. 6–18 mo), allowable CPI ceiling, and ad-platform optimization event. |
| budget\\\_tier | organic\\\_zero (0/mo),lean(100–1,000/mo),scaling(1,000+/mo) | Gates paid channel eligibility, ASO/MMP vendor tiering, and whether campaign budgets clear algorithmic learning-phase minimums. |
| target\\\_markets | single\\\_local, global\\\_multi\\\_lang | Controls iOS cross-localization keyword expansion, Tier-1 vs. emerging localization waves, regional LTV weighting, and US vs. EU DMA checkout rules. |

This closed-loop design prevents the most common failure mode of autonomous marketing agents: optimizing local vanity metrics (such as cheap CPIs or viral views) while breaking global unit economics. Every paid scaling action in Skill 4 requires a green health signal from Skill 2 (store CVR and Android Vitals), Skill 5 (onboarding activation and D1/D7/D30 retention), and Skill 6 (verified server-side attribution).

### **Critical 2025–2026 Platform Shifts Encoded Across All Skills**

An agent trained on pre-2025 playbooks will ship broken links, fail store review, or misread attribution telemetry. The orchestrator enforces the following 2025–2026 platform rules across every skill invocation.

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Platform / Domain\*\* | \*\*2025–2026 Structural Change\*\* | \*\*Effective Date / Status\*\* | \*\*Mandatory Agent Adaptation\*\* |
| \*\*Apple App Store (CPPs)\*\* | Custom Product Pages doubled from 35 to 70 and became eligible to appear in \*\*organic search\*\* for assigned keyword-field terms10. | Jul 2025 (organic), Oct 2025 (70 limit) | Launch 3–5 intent-clustered CPPs early; map distinct approved keyword-field clusters to each CPP19. |
| \*\*Apple App Store (AI & OCR)\*\* | AI Review Summaries (iOS 18.4), AI App Store Tags (iOS 26), LLM-augmented search relevance, and WWDC26 Creative Assets8. Direct screenshot OCR indexing was hypothesized by ASO vendors in Jun 2025 but denied by Apple and AppTweak18. | Mar 2025 – Oct 2026 | Keep Title, Subtitle, Keyword Field, and screenshot captions semantically aligned for AI tags and conversion; never omit priority keywords from text metadata assuming OCR will index them20. |
| \*\*Google Play (Android Vitals)\*\* | \*\*Excessive Partial Wake Locks\*\* (\\\>2 cumulative hours of non-exempt background wake locks in 24h across \\\>5% of 28-day sessions) triggers listing warnings and discovery exclusion8. | Enforced Mar 1, 2026 | Gate paid UA scaling and ASO sprints on Android Vitals health: Crash \\\<1.09%, ANR \\\<0.47%, Wake Locks \\\<5%28. |
| \*\*Google Play (Discovery)\*\* | Launched \*\*Play Shorts\*\* (short-form video in Apps tab), \*\*Ask Play\*\* AI assistant, Gemini-assisted Custom Store Listing (CSL) drafting, and buyer-state CSL targeting8. | Mar – Sep 2026 | Repurpose winning vertical UGC/demo videos to Play Shorts; write clear use-case descriptions for NLP/AI discovery8. |
| \*\*Apple Ads (formerly ASA)\*\* | Expanded Search Results ad inventory (Mar 25, 2026); replaced manual CPA caps with \*\*Maximize Conversions\*\*; retired Custom Reports for \*\*Insights\*\*; launched Apple Maps ads (US/CA)8. | Mar – Sep 2026 | Cap Discovery budgets tightly after the Mar 2026 reach surge (+44.9% impressions); update reporting connectors to Insights31. |
| \*\*Apple Ads Attribution\*\* | AdServices returns touchpoint timestamps regardless of ATT status, \*\*but ad groups using age or gender filters return zero attribution\*\*12. | Effective Sep 1, 2026 | Hard-forbid age and gender demographic refinements in Apple Ads to preserve keyword-level attribution and \\\~78% of search reach13. |
| \*\*iOS Attribution (SKAN → AAK)\*\* | \*\*AdAttributionKit (AAK)\*\* operates alongside SKAN 4.0, adding click-only re-engagement (iOS 18+), overlapping conversion tags (iOS 18.4), and per-network windows, cooldowns, and country codes (iOS 26)35. | 2024 – 2026 (iOS 26.2+ critical) | Configure AAK in parallel with SKAN 4.0 (Branch documentation warns Apple Ads attribution interrupts on iOS 26.2+ without AAK); separate re-engagement postbacks from installs35. |
| \*\*Android Attribution\*\* | \*\*Android Privacy Sandbox deprecated\*\* (Google announced retirement of Attribution Reporting API, Topics, and Protected Audience on Chrome and Android)4. | Announced Oct 17, 2025 | Standardize Android measurement on \*\*GAID + Google Play Install Referrer API\*\* (90-day window) rather than retired Privacy Sandbox APIs7. |
| \*\*Deep Linking\*\* | \*\*Firebase Dynamic Links (FDL) shut down\*\*; legacy \\\*.page.link URLs stop resolving / return 404 errors6. | Shut down Aug 25, 2025 | Ban FDL link generation; deploy native Universal/App Links, lightweight link platforms (ChottuLink, Smler, LinkForty), or MMP links6. |
| \*\*External Payments / Web2App\*\* | Post-April 2025 \*Epic v. Apple\* contempt ruling allows US iOS apps to link to external web checkout at \*\*0% Apple commission\*\* (Supreme Court No. 25-1311 review pending on contempt standard)45. EU DMA terms simplified to 26%/15% IAP vs. 15%/10% link-out (Oct 1, 2026)48. | Apr 2025 – Oct 2026 | Architect payment layers to toggle between native IAP and Stripe/web checkout; evaluate web-to-app on net LTV and cash flow rather than headline fee spread alone3. |
| \*\*Meta & TikTok Automation\*\* | Meta Advantage+ is default (50 weekly conversions/ad set floor; practitioner analyses note Andromeda favors 6–10 distinct creative concepts and stricter learning resets since Apr 2026)15. TikTok Smart+ App Campaigns automate delivery (VBO Android-only)16. | 2025 – 2026 | Consolidate ad sets to clear 50 optimization events/week; batch edits once weekly; supply genuinely distinct creative concepts15. |

## **Skill 1: Market and Competitor Intelligence (SKILL\_01\_MARKET\_INTEL.md)**

This module automates competitive reconnaissance prior to metadata authoring, creative scripting, or paid bidding. It converts public store endpoints, written review feeds, regulatory ad libraries, and paywall catalogs into structured positioning gaps, keyword backlogs, pricing anchors, and creative swipe files14.

### **Decision Rules**

The agent selects intelligence sources and refresh cadence strictly from budget\_tier, audience\_category, and target\_markets so zero-budget apps rely exclusively on free endpoints while scaling apps ingest commercial keyword-volume and ad-intelligence APIs.

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Variable Condition\*\* | \*\*Selected Tooling & Intelligence Scope\*\* | \*\*Cadence\*\* |
| budget\\\_tier == organic\\\_zero | Apple iTunes Search/Lookup API (free, \\\~20 calls/min/IP)57, Apple public RSS Customer Reviews JSON feed59, open-source google-play-scraper59, Meta Ad Library (free)61, Google Ads Transparency Center (free)62, TikTok Creative Center Top Ads & EEA/UK Commercial Content Library (free)55, Apple Ads Search Popularity (free inside Apple Ads console)64, and public paywall libraries (e.g., Adapty's 11,400+ screen catalog)56. | Full audit pre-launch; lightweight diff every 30 days |
| budget\\\_tier == lean | Add one budget ASO keyword tracker: Applyra ($9.99/mo unlimited keywords)65, Astro ($9/mo billed yearly)66, MobileAction Lite ($15/mo)66, or Appfigures Monitor ($44.99/mo; $35.99/mo yearly)66. Keep ad-library scraping free. | Full audit pre-launch; weekly automated rank & review diffs |
| budget\\\_tier == scaling | Upgrade to AppTweak Essential ($99/mo monthly; 79/moannualfor500keywords+100MCPcredits)orGrow(299–$359/mo for organic installs per keyword)65, Appfigures Boost ($399.99/mo for competitor download/revenue estimates)66, or unified ad-spy APIs (e.g., AdLibrary.com at $179/mo)62. | Continuous daily rank, share-of-voice, and creative tracking |
| audience\\\_category == b2b\\\_saas | Extend reconnaissance to LinkedIn Ad Library61, web SEO SERPs (\\\[competitor\\\] alternative and comparison pages), and desktop SaaS pricing pages (since mobile often serves as a companion app). | Bi-weekly creative & web-positioning sweep |
| audience\\\_category IN \\\[b2c\\\_consumer, prosumer\\\_creator\\\] | Prioritize TikTok Creative Center Top Ads (second-by-second retention/CTR graphs)55, organic TikTok/Reels competitor profiles sorted by views68, and onboarding/paywall teardowns56. | Weekly hook & format sweep |
| target\\\_markets == global\\\_multi\\\_lang | Run isolated storefront queries (\\\&country=xx) per priority market; ratings, pricing, and incumbents vary sharply by country (e.g., an app may have 53,261 US ratings versus 4,723 UK ratings)11. | Dedicated localized audit prior to each market rollout |

### **Step-by-Step Execution Workflow**

1.  **Define Competitive Cohort and Scope**: Lock the target country, language, and a watch list of 5–10 apps divided between direct competitors (identical job-to-be-done) and adjacent category leaders (best-in-class creative or paywall execution)23.
2.  **Pull Store Metadata and Pricing Snapshots**: Query https://itunes.apple.com/search?term={query}\&country={cc}\&entity=software\&limit=50 for competitor discovery, then batch app IDs into https://itunes.apple.com/lookup?id={id1,id2,...}\&country={cc} (throttled to \<=18 calls/min with 3-second spacing and 30s/60s/120s backoff on HTTP 403/429) to collect titles, descriptions, ratings, rating counts, version history, and screenshot URLs57. Run google-play-scraper in parallel to extract Android titles, short/long descriptions, and IAP price ranges59.
3.  **Mine Voice-of-Customer (VoC) Review Sentiment**: Ingest recent 1-star to 3-star and 5-star reviews via Apple's paginated public RSS feed (itunes.apple.com/{cc}/rss/customerreviews/page={n}/id={id}/sortby=mostrecent/json, subject to Apple's page-depth ceiling) and Android review scrapers59. Cluster recurring language into four buckets: missing features (screenshot and roadmap differentiators), paywall frustration (pricing/trial positioning), technical crashes or battery drain (trust hooks), and exact colloquial problem phrasing (seed ASO keywords and video hooks)20.
4.  **Execute Keyword Gap and Competition Audit**: Extract keywords from competitor titles, subtitles, screenshot captions, and Android short/long descriptions, then expand via App Store/Play autocomplete and Apple Ads Search Popularity23. Estimate ranking difficulty by examining the total rating counts and recent rating velocity of the top-5 results, flagging high-intent long-tail clusters where incumbents have weak metadata alignment19.
5.  **Filter Winning Ad Creatives by Longevity**: Query Meta Ad Library (facebook.com/ads/library, All Ads, active status)61, Google Ads Transparency Center62, LinkedIn Ad Library (for B2B)61, and TikTok's dual repositories—Commercial Content Library (library.tiktok.com for EEA/UK/Switzerland run dates and reach ranges) and Creative Center Top Ads (global opt-in showcase with retention drop-off curves)55. Separate active creatives into **Long-Runners (live 90+ days, signaling sustained profitability)** versus **Fresh Tests (\<30 days, showing current experiments)**63. Log each winner's opening 3 seconds (visual, audio, and text hook), format, CTA, and destination URL (store listing vs. web-to-app quiz/checkout)68.
6.  **Audit Competitor Onboarding and Paywall Mechanics**: Inspect live onboarding flows and public paywall galleries (such as Adapty's 11,400+ paywall library) to log paywall type (hard vs. freemium), trial duration (3-day vs. 7-day vs. 14+ day), plan mix (weekly/monthly/annual), default pre-selected tier, annual discount framing, and external web-checkout presence3.

### **Required Inputs and Outputs**

|  |  |  |
| :-: | :-: | :-: |
| \*\*Direction\*\* | \*\*Artifact / Schema\*\* | \*\*Mandatory Fields\*\* |
| \*\*Inputs\*\* | app\\\_manifest.json | 4 branching parameters, value proposition, core features, 3–5 seed pain phrases, target ISO-2 storefront codes. |
| \*\*Output 1\*\* | competitor\\\_matrix.json | 5–10 competitors with store IDs, titles, subtitles/short descriptions, star ratings, rating counts, IAP price ranges, paywall type, trial length, and web-funnel URLs. |
| \*\*Output 2\*\* | voc\\\_pain\\\_clusters.json | Ranked complaint themes with frequency share, verbatim user quotes, and mapped positioning/hook angles. |
| \*\*Output 3\*\* | keyword\\\_gap\\\_backlog.csv | Candidate keywords with user-intent cluster, search popularity proxy, competitor coverage gap, and iOS/Android difficulty tier. |
| \*\*Output 4\*\* | creative\\\_swipe\\\_ledger.json | Verified competitor ads tagged by active longevity days, platform, opening 3-second hook pattern, format, CTA, and landing destination. |

### **Success Metrics and Stop/Scale Thresholds**

  - **Completion Gate**: At least 5 direct competitors profiled per target storefront, \>=200 recent written reviews analyzed (or 100% of available reviews in nascent niches), \>=30 validated seed keywords organized into 3–5 distinct user-intent groups14, and \>=10 long-running competitor ad patterns (\>=30–90 days active) cataloged63.
  - **Freshness Cadence**: Re-run lightweight snapshot diffs every 14–30 days; trigger an ad-hoc teardown whenever a top-3 competitor ships a major update, falls below 4.0 stars, or introduces a new CPP or creative angle10.
  - **Rate-Limit & Cache Stop Rule**: Halt scraping if HTTP 403/429 persists after 30s/60s/120s exponential backoff71; confirm any version or rating change across two consecutive daily snapshots before alerting downstream skills due to Apple CDN caching57.

### **Common Failure Modes to Avoid**

  - **Treating iTunes Search API Order as Live ASO Rank**: Apple's iTunes Search API returns fuzzy, CDN-cached snapshots suitable for metadata discovery and lookup, *not* exact daily App Store keyword ranking positions57.
  - **Assuming TikTok's Commercial Content Library Covers the US**: library.tiktok.com archives only ads shown in the EEA, Switzerland, and the UK; US-only advertisers return zero rows63. Cross-check US competitors via TikTok Creative Center Top Ads, organic profile view sorting, and Meta Ad Library63.
  - **Copying Competitor Executions Verbatim**: Replicating an incumbent's exact creative places a challenger in an auction lane the incumbent already dominates; extract the underlying structural pattern (e.g., "30-second problem-reveal screen demo") and apply your own differentiator73.
  - **Extrapolating US Storefront Data Globally**: Storefront ratings, local search slang, and pricing anchors differ markedly across countries; always pass explicit \&country= parameters19.

## **Skill 2: App Store Optimization and Store CRO (SKILL\_02\_ASO\_CRO.md)**

Every organic impression and paid ad tap terminates on the app store product page, making ASO and Store CRO the primary efficiency multiplier across the entire acquisition stack10. A conservative ASO ROI model cited by vendor App Radar estimates $18,000 in revenue on $5,000 in ASO investment10. On baseline conversion, AppTweak's 2025 US benchmark study (measured as first-time downloads divided by product page views) places the all-category average at **8.56% on the iOS App Store** (ranging from 5.2% in Trivia Games to 52.8% in Food & Drink, alongside a **3.8% average Install Rate** from impressions) versus **16.15% on Google Play** (ranging from 6.6% in Strategy Games to 62.3% in Auto & Vehicles)75.

### **Decision Rules**

  

|  |  |
| :-: | :-: |
| \*\*Variable Condition\*\* | \*\*ASO & Store CRO Branching Rule\*\* |
| audience\\\_category == b2b\\\_saas | Lead title with Brand + workflow job (Brand: CRM & Pipeline); design clean, workflow-focused screenshots emphasizing integrations, security, and team ROI; prioritize high-intent functional queries over broad volume; A/B test preview videos cautiously because B2B evaluators often scan static benefit frames faster. |
| audience\\\_category == b2c\\\_consumer | Lead the first three screenshots with emotional outcomes and visual transformations; test UGC-style preview videos (one vendor analysis cites up to +25% install CVR lift for real-person + screen previews over static screenshots76, though Apple's documented Simply Piano PPO case demonstrated that a preview video can also \*underperform\* screenshots—always validate via A/B test77). On Google Play, publish vertical video clips to \*\*Play Shorts\*\*8. |
| audience\\\_category IN \\\[prosumer\\\_creator, utility\\\_productivity\\\] | Lead with instant before/after outputs or time-saved proof; organize keywords into 3–5 specific job-to-be-done clusters and deploy matching iOS CPPs so organic searchers land on query-specific visuals19. |
| monetization\\\_model == hard\\\_paywall | Communicate clear outcome value on screenshots to pre-qualify high-intent users without writing price claims ("Free", "$0", "No subscription") in titles, subtitles, or screenshots, which trigger Apple Guideline 2.3.7 rejections78. |
| monetization\\\_model == freemium | Optimize for broad semantic search reach and top-of-funnel store CVR; where eligible on Google Play, test September 2026 \*\*buyer-state Custom Store Listings\*\* targeting non-buyers and lapsed buyers8. |
| budget\\\_tier == organic\\\_zero | Target long-tail, lower-competition intent clusters where top-5 results show modest recent rating velocity19; defer native PPO / Play Experiments until monthly page views meet statistical sample floors. |
| budget\\\_tier IN \\\[lean, scaling\\\] | Feed converting search terms from Apple Ads Search Terms reports directly back into iOS metadata and CPP keyword assignments; pre-test visual hooks in paid ads before rolling them into the default store listing19. |
| target\\\_markets == single\\\_local | Leverage \*\*iOS Cross-Localization\*\*: in the US storefront, Apple indexes EN\\\_US alongside nine secondary locales (ES\\\_MX, ZH\\\_HANS, ZH\\\_HANT, AR, FR, KO, PT\\\_BR, RU, VI, plus EN\\\_CA when used as a non-target primary locale), expanding indexed keyword capacity far beyond 160 characters while keeping multi-word phrases inside the same locale81. |
| target\\\_markets == global\\\_multi\\\_lang | Localize in prioritized waves (3–7 markets first): Tier-1 high-LTV markets (\*\*Japan, South Korea, Germany, Australia, Nordics\*\*) for subscription apps11, and high-volume growth markets (\*\*Brazil, Mexico, India, Indonesia\*\*) for freemium scale11. Agency estimates (Fora Soft) report 50–150% organic lift over 3–6 months from full localization (reusing English screenshots sacrifices 20–40% of that conversion lift)11, while Play Store localization into Portuguese, Spanish, and Hindi can lift discovery substantially28. |

### **Platform-Specific Indexing and Compliance Matrix (iOS vs. Android)**

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Surface / Signal\*\* | \*\*Apple App Store (iOS 2026)\*\* | \*\*Google Play Store (Android 2026)\*\* |
| \*\*App Name / Title\*\* | \*\*30 chars\*\* — Strongest keyword weight; left-most words carry highest weight (lead with primary keyword if brand is unknown, or Brand: Descriptor)10. Requires new version submission to edit11. | \*\*30 chars\*\* — Highest search weight. Apps with 1M+ installs use a median of 26/30 chars, and 38.24% use \\\[Brand\\\]: \\\[what it does\\\]30. Ban promotional words ("Free", "\\\#1", "Best"), emojis, and ALL CAPS30. |
| \*\*Subtitle / Short Desc\*\* | \*\*Subtitle (30 chars)\*\* — High search weight. Secondary keyword phrase + outcome benefit; never repeat words from Title10. | \*\*Short Description (80 chars)\*\* — Very high search and conversion weight. Formula: \\\[Core Action Verb\\\] + \\\[Primary Keyword\\\] + \\\[Key Value Prop\\\]28. Avoid verbatim repetition in Full Description30. |
| \*\*Hidden Keyword Field\*\* | \*\*100 chars\*\* (100 bytes) — Medium weight, hidden. Comma-separated, \*\*no spaces after commas\*\*, singular forms, zero duplicates with Title/Subtitle/Category/Developer name, zero competitor trademarks10. Earlier terms carry slightly greater weight10. | \*\*None\*\* — Google Play does not provide a hidden keyword field83. |
| \*\*Long Description\*\* | \*\*4,000 chars\*\* — \*\*Not indexed for App Store search\*\*10; drives page conversion and informs AI categorization8. | \*\*4,000 chars\*\* — \*\*Fully indexed by NLP/semantic models\*\*28. Write natural, scannable use-case copy (practitioners target \\\~2–3% natural density on core clusters); repetitive keyword lists violate Metadata Policy and risk suspension28. |
| \*\*Promo Text / IAPs / Events\*\* | Promotional Text (170 chars, unindexed, editable anytime without review—ideal for offers/accolades)11. IAP display names and In-App Event names (30 chars) are indexed10. | Promotional Content / LiveOps events boost browse visibility; up to 5 store tags refine category placement30. |
| \*\*Screenshot Captions & AI Tags\*\* | \*\*Nuanced 2025–2026 Rule\*\*: Although several ASO blogs claimed Apple began OCR-indexing screenshot text in Jun 202510, Apple denied direct OCR ranking, AppTweak agreed18, and ConsultMyApp's 64-phrase test found only 1 unexplained ranking25. Still, captions feed iOS 26 AI App Store Tags and lift conversion11—render 16pt+ high-contrast standard fonts in top/bottom zones echoing metadata terms23. | Visuals govern 3-second conversion; Gemini and Ask Play evaluate cross-asset clarity, but descriptions remain the primary text-indexing surface8. |
| \*\*Custom Pages / Listings\*\* | Up to \*\*70 Custom Product Pages (CPPs)\*\*; eligible for \*\*organic search\*\* via assigned keyword-field terms (since Jul 2025) and paid Apple Ads11. | Custom Store Listings targeted by country, Google Ads campaign, search keyword (with May 2026 Gemini drafting), or \*\*buyer state\*\* (non-buyers, one-time, repeat, lapsed — Sep 2026)8. |
| \*\*Native A/B Testing\*\* | \*\*Product Page Optimization (PPO)\*\*: Visuals only (icon, screenshots, previews, plus Oct 2026 header/search assets); up to 3 treatments; 1 test at a time; max 90 days; \*\*\\\>=90% Bayesian confidence\*\* required; alternate icons must ship inside the app binary11. | \*\*Store Listing Experiments\*\*: Tests visuals \*and\* Short/Long descriptions (not Title); global or up to 5 locales; optimize for \*\*"Retained first-time installers"\*\* (kept \\\>=1 day) over raw installs; unlimited runtime30. |
| \*\*Technical & Trust Ranking Gates\*\* | Rating \\\<4.0 reduces conversion by up to \\\~50%; target \*\*4.4–4.5+\*\* steady rating velocity10. iOS 18.4+ AI review summaries surface recurring bugs20. Use StoreKit RequestReviewAction / AppStore.requestReview(in:) (max 3x/365 days; SKStoreReviewController deprecated in iOS 18)90. | \*\*Android Vitals hard limits\*\*: User-perceived crash rate \*\*\\\<1.09%\*\* (\\\<8%/model), ANR \*\*\\\<0.47%\*\* (\\\<8%/model), \*\*Excessive Partial Wake Locks \\\<5%\*\* of 28-day sessions (\\\>2h/24h), enforced Mar 1, 202626. Use Play In-App Review API (ReviewManager); never pre-filter with opinion prompts92. |

A critical operational constraint in Store CRO is statistical power. As the compound visualization below illustrates, trying to detect an incremental +10% relative conversion lift on an average iOS listing (8.56% baseline CVR) demands **13,804 page views per variant (27,608 total)** at Apple's 90% confidence threshold and **17,524 per variant (35,048 total)** at 95% confidence93. Low-traffic apps that test minor button colors or timid copy tweaks burn their entire 90-day PPO window without reaching significance; instead, they must test bold positioning or visual-hierarchy hypotheses capable of delivering +20% relative lift (cutting required traffic by roughly 74% to 3,598–4,568 views per variant)87.

### **Step-by-Step Execution Workflow**

1.  **Build Semantic Intent Clusters**: Group the Skill 1 keyword backlog into one core semantic cluster (anchored across Title, Subtitle/Short Description, and default screenshots) plus 3–5 secondary intent clusters mapped to iOS CPPs and Google Play Custom Store Listings19.
2.  **Draft Platform-Specific Metadata Packages**: For **iOS**, place the primary searchable term on the left of the 30-character Title (or Brand: Primary Term), put the secondary keyword + user benefit in the 30-character Subtitle, and fill the 100-character Keyword Field with comma-separated, space-free, singular, non-duplicate terms; on US-focused apps, populate ES\_MX and additional cross-localized locales with unique keyword sets while keeping multi-word phrases inside the same locale11. For **Android**, draft a 26–30 character Title (\[Brand\]: \[Primary Job\]), an 80-character action-verb Short Description, and a structured 2,000–4,000 character Long Description integrating core semantic clusters naturally at \~2–3% density28.
3.  **Run Pre-Submission Policy Linter**: Automatically block any metadata string containing price words (free, $0, discount), unverifiable ranking claims (\#1, best, top), competitor trademarks, status labels (beta, demo), or cross-platform references (Android on iOS) to avoid Apple Guideline 2.3.7/2.3.10 and Google Metadata Policy rejections30.
4.  **Architect a 5-Frame Conversion Screenshot Storyboard**: Structure the visual gallery around the 3-second conversion window, giving each frame one clear job using 16–24pt high-contrast standard-font captions placed in clean top or bottom thirds19. **Frame 1** delivers the core outcome hook over real app UI (never a pure marketing poster or login screen, which triggers Apple Guideline 2.3.3 rejections)19; **Frame 2** illustrates the 1–3 step workflow mechanism; **Frame 3** highlights the primary differentiator mined from competitor 1-star reviews; **Frame 4** addresses the second highest-intent use case; and **Frame 5+** reinforces trust (privacy, sync, integrations, or offline support).
5.  **Deploy Organic CPPs and CSLs**: Configure 3–5 iOS CPPs tied to distinct intent clusters and assign matching approved keyword-field terms so organic App Store searchers see intent-matched visuals19. Mirror these intent groups on Google Play via keyword-targeted or buyer-state Custom Store Listings8.
6.  **Execute Statistically Gated A/B Tests**: Confirm monthly traffic clears the sample-size threshold (practitioners generally require \>=1,000 monthly downloads and sufficient page views to reach significance within 90 days)11. Isolate one bold visual hypothesis per test, run for \>=7–14 days, apply a winner only upon hitting \>=90% confidence in Apple PPO or retained-installer significance in Google Play, and immediately copy winning assets into CPPs28.
7.  **Automate Rating Velocity and AI Review Summary Hygiene**: Trigger RequestReviewAction (iOS) or Play ReviewManager (Android) strictly after a validated user delight milestone (such as completing 3–4 core tasks, with a brief pause to avoid interrupting active flows)90. Audit App Store Connect's AI review summary weekly and reply to every 1–3 star review within 48 hours11.

### **Required Inputs and Outputs**

|  |  |  |
| :-: | :-: | :-: |
| \*\*Direction\*\* | \*\*Artifact / Schema\*\* | \*\*Mandatory Fields\*\* |
| \*\*Inputs\*\* | Outputs from SKILL\\\_01 + product\\\_assets | keyword\\\_gap\\\_backlog.csv, voc\\\_pain\\\_clusters.json, clean UI captures, target locale list, baseline store CVR and daily page views. |
| \*\*Output 1\*\* | metadata\\\_package\\\_{os}\\\_{locale}.json | Policy-linted Title, Subtitle/Short Desc, Keyword Field/Long Desc, Promo Text, IAP names, and cross-localization map. |
| \*\*Output 2\*\* | screenshot\\\_brief\\\_{intent\\\_cluster}.json | Frame-by-frame captions, real UI mapping, typography/contrast specs, and CPP keyword assignments. |
| \*\*Output 3\*\* | cro\\\_experiment\\\_spec.json | Single-variable hypothesis, traffic split, minimum per-variant sample size, and test duration guardrails. |

### **Success Metrics and Stop/Scale Thresholds**

  - **Store Conversion Benchmarks**: Benchmark strictly by category—AppTweak 2025 US averages sit at 8.56% CVR (3.8% Install Rate) on iOS and 16.15% CVR on Google Play, whereas AppTweak characterizes strong US store listings as \~25% on iOS and \~27.3% on Google Play75. High-intent search-result taps convert far higher (AppTweak Oct 2025 median \~56% tap-to-install CR; SplitMetrics 2025 top-category average 66.2%)31.
  - **Rating Floor**: Maintain **\>=4.4 stars** (scale threshold \>=4.5; P0 remediation trigger below **4.0 stars**, where App Radar notes conversion can drop up to \~50%)10.
  - **Android Vitals Stop-Gate**: Halt paid UA scaling immediately and escalate to engineering if Crash Rate \>1.09%, ANR \>0.47%, or Excessive Partial Wake Locks \>5.0%26.
  - **Experiment & Refresh Cadence**: Apply A/B winners only at \>=90% confidence (Apple PPO) / retained-installer significance (Google Play) after \>=7–14 days; stop early if Apple flags "Likely to be Inconclusive" or "Performing Worse" at 90% confidence28. Evaluate keyword rank/impression impact 14–28 days post-release on a 30–90 day refresh cadence10.

### **Common Failure Modes to Avoid**

  - **Shipping an iOS Binary Update Mid-PPO Test**: Releasing a new app version automatically stops a live Apple PPO experiment; align test windows with the release calendar96.
  - **Testing Micro-Changes on Low Traffic**: Testing for a +5–10% lift at average iOS CVR requires 27,600–35,000+ total page views, leaving indie tests permanently inconclusive87.
  - **Pre-Filtering Google Play Review Prompts**: Displaying a custom "Do you like this app?" screen before launching the Google Play In-App Review flow directly violates Play policy92.
  - **Duplicating Keywords or Splitting Phrases Across iOS Locales**: Repeating terms across Title, Subtitle, and Keyword Field wastes Apple's 160-character budget, while splitting a two-word phrase across EN\_US and ES\_MX fails because Apple forms multi-word phrases only within a single localization11.

## **Skill 3: Organic Growth Engine — Zero-Budget (SKILL\_03\_ORGANIC\_ENGINE.md)**

The organic growth engine drives zero-CAC installs when budget\_tier == organic\_zero and acts as a capital-efficient messaging lab to validate hooks, search intent, and positioning before paid scaling14. It orchestrates three distinct sub-engines—Short-Form Video & UGC, Programmatic Web SEO & Free Mini-Tools, and Community/Launch/B2B Outreach—prioritized by audience type.

### **Decision Rules**

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*audience\\\_category\*\* | \*\*Sub-Engine 1: Short-Form Video & UGC\*\* | \*\*Sub-Engine 2: Programmatic SEO & Free Mini-Tools\*\* | \*\*Sub-Engine 3: Community, Launch & B2B Outreach\*\* |
| \*\*b2c\\\_consumer\*\* | \*\*P1 Primary\*\*. High-cadence TikTok/Reels/Shorts (1–2x/day); creator-led UGC, POV storytelling, visual transformations, and slideshows17. | \*\*P2 Secondary\*\*. How-to problem guides, interactive quizzes, or calculators bridging to mobile app. | \*\*P3 Supporting\*\*. Niche hobby/lifestyle subreddits (value-first) and referral loops. Skip LinkedIn; skip Product Hunt unless audience is early-adopter tech100. |
| \*\*prosumer\\\_creator\*\* | \*\*P1 Co-Primary\*\*. Fast screen-recorded workflow demos, "This replaced X", and visual before/after output reveals (following Photoroom/Lensa/Turbo AI patterns)17. | \*\*P1 Co-Primary\*\*. Free single-purpose web mini-tools (e.g., background remover, converter, AI preview) funneling into the mobile app3. | \*\*P2 Supporting\*\*. Product Hunt (high maker/prosumer affinity), Show HN, X build-in-public, creator Discord/Reddit hubs100. |
| \*\*utility\\\_productivity\*\* | \*\*P1 Co-Primary\*\*. Tutorial-style how-to videos (TikTok users consistently favor tutorials over reviews for productivity tools) and relatable workflow frustration hooks17. | \*\*P1 Co-Primary\*\*. Programmatic comparison pages (App A vs App B), template libraries, and lightweight web utilities3. | \*\*P2 Supporting\*\*. Niche productivity subreddits, Product Hunt (for social-proof badge and branded SEO), Indie Hackers14. |
| \*\*b2b\\\_saas\*\* | \*\*P2 Secondary\*\*. Founder-led vertical explainers on LinkedIn video and YouTube Shorts; skip youth-oriented TikTok trends unless targeting SMB/prosumer roles101. | \*\*P1 Co-Primary\*\*. Bottom-of-funnel SEO (\\\[Competitor\\\] alternative, ROI calculators, workflow templates) with mobile companion CTAs14. | \*\*P1 Co-Primary\*\*. LinkedIn founder content + disciplined outbound cadence, Show HN (for technical tools), targeted B2B communities100. |

At budget\_tier == organic\_zero, founders or internal operators film and post from warmed physical devices98. At lean or scaling, the agent recruits micro-creators—2026 marketplace/agency guides (Vicomma, Collabstr, Agniverse) place per-video rates at 50–150 for beginners, 150–400 for intermediate creators delivering 2–3 hook variants, and 400–1,000+ for experienced ad-ready creators, while organic posting retainers combine a monthly base plus view bonuses targeting **0.50–****3.00 per 1,000 organic views** (versus Agniverse's internal benchmark of 30–50 per 1,000 paid Meta impressions)105. For global\_multi\_lang, replicate winning script structures with native local creators and localized web tools rather than auto-translating captions.

### **Step-by-Step Execution Workflows**

#### **Workflow 3A: Short-Form Video and UGC Engine (TikTok, Reels, YouTube Shorts)**

1.  **Warm Accounts on Real Devices (Days 1–14)**: Create accounts strictly on physical phones—never emulators or bulk automation bots, which trigger 2026 platform enforcement bans98. Spend 5–7 days (DIY) up to 14–21 days (agency standard) browsing, watching to completion, liking, and commenting organically inside the target niche until the For You feed reflects the buyer category98. Publish 3–5 value-only posts with zero hard CTAs before adding link-in-bio or store-search CTAs104. Note that TikTok requires 1,000 followers or a Verified Business Account to activate a clickable profile link106.
2.  **Script Using Audience-Adapted Structures**: Select video duration to match intent—5–7s for visual tips/transformations, **25–35s for problem-solution app demos** (agency testing indicates 25–35s UGC videos generate stronger install and post-install event intent than ultra-short clips), and 55–60s+ for deep tutorials or TikTok Creator Rewards eligibility99. Follow the four-part UGC arc: **0–2s Scroll-Stop Hook** (B2C: *"POV: you finally stopped \[pain\]..."* or Frame-1 visual payoff; Prosumer/Utility: *"This replaced \[clunky tool\]..."* or *"Stop doing \[task\] manually..."*; B2B: *"How \[role\] saves 4 hours/week from mobile..."*), **3–8s Relatable Pain**, **9–25s Real Phone-Shot Screen Demo** (sound-on with captions inside platform safe zones), and **26–30s Human CTA** (e.g., searching the app name on the store)55.
3.  **Embed TikTok SEO Signals**: Assign one buyer search query per post; speak the exact phrase aloud in the opening 3 seconds (for TikTok audio transcription), reinforce it in on-screen text, and mirror it in the caption110.
4.  **Score Daily and Prune Weekly**: Maintain \~1 post/day per warmed account (or 3–4+ weekly per creator)98. Score drafts 1–5 across Hook, Clarity, Brand Fit, Energy, and Download Likelihood, rejecting drafts below 397. Every Friday, audit top-5 and bottom-5 posts by hook retention, completion rate, and attributed installs; expand winning formats (for instance, consumer app Flamme scaled to 53M organic views and 200K users across 4,228 videos by systematically iterating 9 angles and 34 hooks)17. Lock paid ad usage rights into creator agreements upfront (+30–50% for 30-day usage or +100–500/mo for Spark Ads whitelisting) so organic hits graduate immediately to Skill 497.

#### **Workflow 3B: Programmatic Web SEO and Free Mini-Tool Funnels**

1.  **Select High-Intent Web Entry Templates**: Convert Skill 1 keyword clusters into three scalable web funnels: free single-purpose web mini-tools (calculators, converters, AI previews modeled on Photoroom's web-to-app acquisition loop), high-intent comparison/alternative pages (\[Competitor\] vs \[Your App\]), and programmatic template/use-case pages3.
2.  **Wire Post-FDL Web-to-App Handoff**: Inject Apple's native \<meta name="apple-itunes-app" content="app-id=YOUR\_ID, app-argument=CANONICAL\_URL"\> tag site-wide for iOS Safari Smart App Banners111. Deploy a cross-browser JS banner (e.g., smartbanner.js) for Android and in-app browsers pointing to a **post-FDL deferred deep link** (ChottuLink, Smler, WarpLink, LinkForty, or MMP link—never retired Firebase Dynamic Links)44. On desktop mini-tools, surface a dynamic QR code prompting users to "Save / Continue in Mobile App" after one free output, carrying deep-link context directly to the relevant in-app screen42.
3.  **Format for Search and AI Assistants**: Structure comparison and guide pages with explicit use-case definitions, clean comparison tables, and transparent factual copy so both search engines and AI assistants accurately cite and recommend the app8.

#### **Workflow 3C: Community, Launch Platforms, and B2B Outreach (Anti-Spam Rules)**

1.  **Gate and Execute Product Hunt Launches**: Launch on Product Hunt *only* for B2B, prosumer, developer, or early-adopter utility apps—skip it for non-technical consumer/enterprise audiences or without an existing community to seed early activity100. Account for 2025–2026 mechanics: Product Hunt hides vote counts during a mandatory **first 4-hour window** (early velocity heavily drives placement), limits the homepage to the **top 20 launches** afterward, and flags engagement from brand-new accounts as spam113. Mobilize aged community accounts 2–4 weeks prior, publish an authentic Maker's Comment without soliciting upvotes, and monetize the listing primarily via the "Featured" landing-page badge and permanent branded search indexing100.
2.  **Enforce Reddit Anti-Spam Locks**: Treat niche subreddits as compounding trust and Google-SEO assets100. Complete a **30-day organic warm-up** contributing non-promotional advice before any mention100. Hard-code subreddit cooldowns into the agent—for example, r/SaaS strictly limits self-promotion (posts, comment plugs, links, and brand mentions, with alt accounts tracked as one user) to **once every 60 days**, enforcing permanent URL blacklists via automated moderation116.
3.  **Run Safe LinkedIn B2B Outbound and Content**: Verify the operator profile is \>=60 days old, has \>=150 connections, uses 2FA, and completes 2–4 weeks of manual warm-up (2 posts/week, 10–15 real comments/day, 3–5 personal invites/day)103. Enforce strict 2026 safety limits across all agentic outreach: cap connection requests at **18–22/day** (5 days/week, staying below the **100/week rolling cap**; start newer accounts at 10–15/day and ramp +5/week), withdraw pending invites older than 14–21 days to keep the pending queue **under 500**, pause automatically if acceptance drops **below 25%**, cap 1st-degree follow-up messages at 30–40/day and profile views at 80–100/day (\<=100–150 total daily actions), and pair outbound with 1–2 weekly posts (LinkedIn leads B2B SaaS organic engagement at \~2.8% per industry benchmarks)102.
4.  **Target Show HN and Indie Hackers Selectively**: Reserve Show HN for deeply technical or developer-facing apps with an accessible live demo and zero marketing fluff; use Indie Hackers for transparent build-in-public growth logs aimed at prosumers and founders14.

### **Required Inputs and Outputs**

|  |  |  |
| :-: | :-: | :-: |
| \*\*Direction\*\* | \*\*Artifact / Schema\*\* | \*\*Mandatory Fields\*\* |
| \*\*Inputs\*\* | Outputs from SKILL\\\_01 & SKILL\\\_02 + deferred\\\_deep\\\_links | voc\\\_pain\\\_clusters.json, keyword\\\_gap\\\_backlog.csv, creative\\\_swipe\\\_ledger.json, post-FDL deep-link URLs, warmed account IDs. |
| \*\*Output 1\*\* | ugc\\\_script\\\_batch.json | 10–15 scripts tagged by hook\\\_id, angle, format, target\\\_length\\\_sec, tiktok\\\_seo\\\_keyword, and cta\\\_type. |
| \*\*Output 2\*\* | web\\\_seo\\\_funnel\\\_specs.json | Target URLs, keyword intent, mini-tool UX spec, Smart App Banner & QR deferred deep-link setup. |
| \*\*Output 3\*\* | community\\\_outreach\\\_queue.json | Scheduled community posts, LinkedIn sequences, and hard anti-spam quota/cooldown counters per account. |

### **Success Metrics and Stop/Scale Thresholds**

  - **Organic UGC Distribution Baseline**: Practitioner playbooks (Superapp.dev) define healthy UGC distribution as **4,000–5,000 median views** per video, regular 10,000+ hits, and occasional 100,000+ breakouts97. **Stop/Fix Rule**: If median views remain **\<1,000** across 15–20 videos, *freeze creator hiring* and overhaul the first 2-second hook and format97.
  - **Engagement and Completion**: Marketing benchmarks (WebFX) cite **3.85–4.90% TikTok engagement** (\~4.2% for accounts \<5K followers) and **40–60% video completion rate** as competitive baselines118.
  - **View-to-Install Reality Check**: No independent cross-category benchmark exists for organic view-to-install conversion; documented 2025–2026 case studies show extreme variance based on product-hook fit. Flamme converted 53M organic views into 200K users (**\~0.38% view-to-user**), whereas Cluely generated 49M views on a single viral UGC clip that yielded **\<100 downloads (\<0.0002%)**17. At creator costs of 1.00–3.00 per 1,000 views, a 0.25%–0.38% view-to-install rate yields an effective CPI of **0.26–****1.20**; below 0.10% (1.00–3.00 effective CPI), the hook is entertainment rather than user acquisition93.
  - **Organic-to-Paid Graduation Trigger**: Promote an organic post into Paid UA (Skill 4) once it clears \>=3x account median views, generates high-intent comments ("what app is this?"), and correlates with measurable store-install lift14.
  - **Anti-Spam Circuit Breakers**: Auto-pause LinkedIn outreach if acceptance drops \<25% or weekly invites hit 95103; hard-lock Reddit promotional mentions per subreddit for 60 days116.

### **Common Failure Modes to Avoid**

  - **Optimizing for Viral Views Without Product Pull**: The Cluely case (49M views, \<100 installs) demonstrates that shocking entertainment hooks without a visual app-UI payoff waste creator spend17.
  - **Skipping Warm-Up or Bulk-Reposting Identical Edits**: Posting promo links on cold handles or recycling identical video hashes triggers 2026 spam suppression104.
  - **Omitting Paid-Usage Rights in Creator Briefs**: Failing to contract 30–90 day paid usage / Spark Ads whitelisting upfront stalls paid graduation when an organic video breaks out97.
  - **Shipping Broken Firebase Dynamic Links**: Embedding legacy \*.page.link URLs in SEO pages or QR codes breaks mobile routing post-August 202541.

## **Skill 4: Paid User Acquisition and Creative Testing (SKILL\_04\_PAID\_UA.md)**

Paid UA scales proven unit economics only after store CRO (Skill 2), activation/paywall performance (Skill 5), and server-side attribution (Skill 6) are validated14. Two mathematical constraints govern every paid decision in 2025–2026: **allowable CPI/CAC ceilings** set by monetization model and regional LTV, and **algorithmic learning-phase conversion floors** (\~50 events/week per ad set on Meta and TikTok; 30–50 daily events or 10x–50x daily bid budgets on Google App Campaigns)15.

### **Decision Rules: Channel Selection Matrix**

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*budget\\\_tier\*\* | \*\*b2b\\\_saas\*\* | \*\*b2c\\\_consumer\*\* | \*\*prosumer\\\_creator\*\* | \*\*utility\\\_productivity\*\* |
| \*\*organic\\\_zero\*\* | Paid UA \*\*LOCKED\*\* (route 100% to Skills 2 & 3). | Paid UA \*\*LOCKED\*\*. | Paid UA \*\*LOCKED\*\*. | Paid UA \*\*LOCKED\*\*. |
| \*\*lean (\*\*\*\*100–\*\*\*\*1,000/mo)\*\* | \*\*1. Apple Ads Exact Match\*\* (US/UK/CA/AU high-intent queries—no learning-phase spend floor)122. \*\*2. Google Web Search\*\* (bottom-of-funnel web trial). Skip LinkedIn Ads (SaaS CPCs 8–15 and CPLs 193–346 starve \\\<$1K budgets)123. | \*\*1. Apple Ads\*\* (Exact Category + low-cap Discovery at 10–30/day)122. \*\*2. Meta App Install (tCPI)\*\* \*only if\* CPI \\\<=2.50clears\\\~50installs/wk(\\\~536/mo floor)93. Avoid Google UAC (50× tCPI floor = \\\~3,750/mo)andTikTokSmart+(50–$100/day floor)93. | \*\*1. Apple Ads\*\* (feature-intent Exact Match + matching CPPs)19. \*\*2. Spark Ads micro-boosts\*\* strictly on validated organic winners (20–50/day bursts)108. | \*\*1. Apple Ads\*\* (Search Results Exact Match—Utilities TTR 11.3%95, CPT \\\~1.80–2.20126; Productivity median CPT $1.74, CPI $3.5832). \*\*2. Meta Install test\*\* only if economics clear $18+/day floor93. |
| \*\*scaling ($1,000+/mo)\*\* | \*\*1. Apple Ads\*\* (4-campaign + CPPs). \*\*2. Google Search + Web to App Connect\*\*. \*\*3. LinkedIn Ads\*\* (Thought Leader Ads \\\~$2.29 CPC and Document/Lead Gen Forms → web signup → mobile app; avoid $15.61 CPC video ads; plan for 281–320 day sales cycles and \\\~19.88% platform IVT per Lunio/ZenABM studies)123. | \*\*1. Meta Advantage+ App / Web2App\*\* (Trial-optimized once \\\>=$2,571/mo funds 50 trials/wk)93. \*\*2. TikTok Smart+ App + Spark Ads\*\* ($100+/day per campaign)124. \*\*3. Apple Ads\*\* (Search + Search Tab). \*\*4. Google UAC\*\* ($120+/day per OS/geo)93. | \*\*1. Meta Advantage+\*\* (UGC + workflow demos, Web2App test). \*\*2. TikTok Smart+ / Spark Ads\*\*. \*\*3. Apple Ads\*\* (Search + Competitor CPPs). \*\*4. Google UAC\*\* (YouTube Shorts creator partnerships)53. | \*\*1. Apple Ads\*\* (Search Results + Competitor conquesting). \*\*2. Google UAC\*\* (Android priority + iOS once \\\>=40–50 daily SKAN installs achievable)119. \*\*3. Meta Advantage+\*\* (feature-demo creative). |

Monetization and geography strongly constrain channel feasibility. Hard paywall and high-LTV B2B apps can absorb Tier-1 US auctions (where median Year-1 realized LTV reaches $32 vs. $25 in Western Europe and $14 in India/Southeast Asia)1. Conversely, freemium apps (median Day-60 RPI of $0.38)3 are mathematically priced out of standard US Apple Ads auctions (US median CPIs: Photo & Video $2.79, Productivity $3.58, Business $6.86, Finance $9.65)32 unless viral referral loops or ad monetization subsidize acquisition, or initial learning runs in lower-CPT English markets (UK $1.35, Canada $1.17, Australia $1.15 vs. US $1.91 median CPT)32. One-time and usage-based apps require immediate Day-0 payback (CPA \<= 50%–70% of net gross margin per sale) due to the absence of recurring LTV128.

As the cost breakdown confirms, Lean budgets (100–1,000/mo) should concentrate on Apple Ads Search Results (where keyword intent carries no algorithmic weekly conversion floor) and avoid deep-event bidding on Meta or Google UAC until monthly budgets comfortably exceed 2,500–3,600 per campaign/ad set93.

### **Exact Campaign Structures, Bidding, and Event-Optimization Workflows**

#### **Workflow 4A: Apple Ads (4-Campaign Semantic Architecture)**

1.  **Separate Four Semantic Search Results Campaigns**: Never mix match types in one ad group—Apple does not allow editing a keyword's match type after creation, and supports only Broad and Exact (no phrase match; Exact still serves on close variants, plurals, and misspellings)34. Configure **Brand** (app/company names, Exact Match, Search Match OFF; AppTweak US median 73.5% CR, 25.3% TTR, $2.84 CPI—verify incrementality via 1–2 week holdout tests to compute Cost Per Protected Install)32; **Category/Generic** (non-branded job keywords, Exact Match, Search Match OFF; main scaling engine at $5.31 median US CPI, paired with intent-matched CPPs to lift TTR and lower effective bids)32; **Competitor** (rival names, Exact Match, Search Match OFF, one rival per ad group paired with an "alternative" CPP; isolate with lower starter bids due to $6.78 median US CPI)32; and **Discovery** (two ad groups—Broad Match containing all keywords from the first three campaigns with Search Match OFF, plus a zero-keyword ad group with Search Match ON)130.
2.  **Enforce Exact-Match Negatives and Caps in Discovery**: Add *every* exact-match keyword from Brand, Category, and Competitor as an **Exact Match Negative** in Discovery so Discovery mines strictly new queries without self-competition80. Cap Discovery at a modest share of spend—after Apple expanded Search Results ad inventory on March 25, 2026, AppTweak observed Discovery impressions surge +44.9% and installs +35.8% while CPI rose +4.3%, whereas Brand/Generic/Competitor CPTs fell 4.4%–5.6%32.
3.  **Lock Out Age and Gender Refinements**: Always select **"Reach All Eligible Users"**133. Never apply age or gender filters—they exclude \~78% of search volume and, effective September 1, 2026, cause Apple's AdServices API to return zero attribution for those ad groups12.
4.  **Run Weekly Bid, SOV, and Graduation Loops**: Start on manual Max CPT bids (or test Apple's 2026 **Maximize Conversions** automated bidding once CPA baselines stabilize, noting it locks Search Match ON)8. Apply Share-of-Voice (SOV) rules: at \>=90% SOV on a profitable keyword, stop raising bids and test lower bids or expand terms; at low SOV with unspent budget, raise Max CPT; at low SOV with capped budget, raise daily budget129. Weekly, mine Discovery Search Terms, graduate profitable queries to Exact Match in Brand/Category/Competitor, add them as Exact Negatives in Discovery, and sync winning terms back into Skill 2 ASO metadata80. Factor in Q4 auction seasonality (AppTweak 2025 US data shows Generic CPTs dip 8.4%–10.3% below annual average in Jan–Mar and climb 5.9%–8.8% in Oct–Dec)32.

#### **Workflow 4B: Google App Campaigns (UAC)**

1.  **Isolate Platforms, Goals, and Geographies**: Maintain strictly separate campaigns for Android versus iOS, separate optimization goals (Installs vs. In-App Actions vs. Engagement), and group geos by language and LTV; never run two campaigns in the same geo targeting the same event119. Restrict each ad group to a single creative theme119.
2.  **Fill Every Asset Slot to Spec**: Populate 5 standalone Headlines (\<=30 chars) and 5 standalone Descriptions (\<=90 chars) matching the exact target language (Google does not translate); up to 20 JPG/PNG images (\<=5MB) spanning 1.91:1 (1200×628), 1:1 (1200×1200), and 4:5 (1200×1500) with \<20% text and **no superimposed "Download" or "Install" words** (causes disapproval); and up to 20 YouTube-hosted videos (10–60s across 9:16, 16:9, and 1:1) to prevent weak auto-generated videos135. For YouTube Shorts, display the app logo and UI within the first 3 seconds, build sound-on with captions, and test creator partnership ads119.
3.  **Progress Bidding Strictly by Daily Event Volume**: Launch on **tCPI** when target conversion volume is **\<30/day** (daily budget floor = **50× target CPI**; initial bid +20–30% above target, then taper)119. Graduate to **tCPA** once hitting **30–50+ daily conversions** on trial\_started or purchase (daily budget floor = **10× target CPA**, 20× optimal)119. Move to **tROAS** only with sustained purchase-value volume (accounting for Google's August 17, 2026 budget-limited bid-target consistency update)119. On iOS, maintain **\>=40–50 daily SKAN installs per campaign ID** to minimize NULL conversion values, keeping in mind that Google SKAN modeling uses only Postback 1 fine values36.
4.  **Respect Learning and Refresh Guardrails**: Allow 1–2 weeks for learning without structural edits; never adjust tCPI/tCPA bids by **\>20% in 24 hours**; scale budgets max **20% every 48–72 hours** after 5–7 stable days119. Refresh high-volume asset groups every 2–3 weeks by adding new challengers rather than deleting "Good" assets119. Pair with **Web to App Connect** if running web Search/YouTube/Demand Gen (Google reports 2x higher CVR on YouTube)119.

#### **Workflow 4C: Meta Advantage+ App Campaigns (Andromeda Era)**

1.  **Consolidate to Clear the 50-Event Weekly Floor**: Consolidate spend into the fewest viable Advantage+ App (or Advantage+ Sales for web-to-app) campaigns15. Enforce Meta's learning-phase math before launch (Minimum Daily Budget = Target CPA × 50 ÷ 7, \~7.14× target CPA)—Meta's October 2026 analysis (note: unpublished sample/methodology) reported ad sets below \~50 weekly conversions paid \~28% more per purchase15. If budget cannot fund 50 purchases/week, optimize temporarily for StartTrial or AppInstall15.
2.  **Feed Concept Diversity and Batch Edits**: Because Advantage+ App Campaigns restrict manual targeting to OS, country, and language, creative drives audience discovery39. Upload **6–10 genuinely distinct creative concepts** simultaneously (varied hooks, personas, UGC vs. screen demos—per 2026 practitioner analyses of Meta's Andromeda update) rather than minor edits50. Enforce a **7-day no-touch window** post-launch/edit, batch all creative swaps into one weekly edit day, and scale budgets \<=20% every 3–4 days51. Reconcile platform CPA against blended revenue, as practitioner guides note post-iOS Meta reporting can undercount conversions by 15–30%140.

#### **Workflow 4D: TikTok Smart+ App Campaigns and Spark Ads**

1.  **Separate OS and Select Event Ladder**: Keep iOS and Android campaigns separate16. Deploy **Smart+ App Campaigns** with 5–10 native vertical 9:16 videos (or Manual campaigns when isolating narrow concepts on small budgets)124. Progress from **MAI (Mobile App Install)** for cold launch volume → **AEO (Once for subscriptions; Every is Android-only for repeat purchases)** once in-app events stabilize → **VBO (Value-Based Optimization, Android-only in Smart+ App Campaigns)** at scale16.
2.  **Fund Learning and Prioritize Spark Ads**: Set minimum budgets at 50–100/day ($500+/day for high-velocity launches; platform minimum is $50/day campaign, $20/day ad group) or 20–50× target CPA, and hold untouched for **\>=7 days / \~50 conversion events**108. Boost proven organic creator posts via **Spark Ads** (one large industry analysis cited 2.6× higher CVR than standard formats) and test TikTok's September 2025 Smart+ Paid & Organic optimization where supported125.

#### **Workflow 4E: Creative Graduation, Diagnostic Metrics, and Pause/Scale Rules**

Neither Meta nor TikTok publishes official hook-rate or hold-rate standards; the operational bands below synthesize third-party 2025–2026 creative analytics datasets (Billo, Benly, Motion, Skaler, Triple Whale) and **must never be compared directly across platforms** because Meta counts a hook at **3 seconds** while TikTok counts at **2 seconds** (naturally pushing TikTok rates \~5–10 percentage points higher)145. Configure both as custom columns in Ads Manager on day one148.

  

|  |  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: | :-: |
| \*\*Creative Metric\*\* | \*\*Platform Formula\*\* | \*\*Fix-It / Pause Zone\*\* | \*\*Competitive / Solid\*\* | \*\*Elite / Scale Zone\*\* | \*\*Diagnostic Meaning\*\* |
| \*\*Hook Rate (Meta)\*\* | 3s plays ÷ Impressions145 | \\\<20% (B2B \\\<18%)148 | 24%–35% (Consumer App median 24%; B2B 21%)148 | \\\>=32%–35%+ (B2B 28%+)148 | Measures whether the opening 3s frame stops scrolling145. |
| \*\*Hook Rate (TikTok)\*\* | 2s views ÷ Impressions145 | \\\<25%148 | 30%–40% (vendor medians \\\~31–33%)146 | \\\>=40%–45%+148 | Measures 2s scroll-stop in sound-on For You feed109. |
| \*\*Hold Rate (Meta)\*\* | ThruPlays (15s/complete) ÷ 3s plays145 | \\\<25%–30%146 | 35%–50% (varies by ad length; Jetfuel ThruPlay median \\\~22%)146 | \\\>=45%–60%+148 | Measures whether the body demo holds hooked attention149. |
| \*\*Link CTR\*\* | Link Clicks ÷ Impressions145 | Meta \\\<1.0%; TikTok overall \\\<0.5% (Apps \\\<1.5%)144 | Meta \\\~1.5%–2.2%; TikTok Apps 1.5%–3.2%144 | Meta \\\>2.5%; TikTok \\\>3.0%144 | High Hook + Low Link CTR = entertaining opener, weak offer/CTA144. |
| \*\*Fatigue Signal\*\* | Rolling 7-day trend | Frequency rises + Hook Rate falls 3–7 days before CTR/CPA spikes145 | Stable CPA/Hook over 14–21 days | Sustained below-target CPA | \*\*Refresh Cadence\*\*: Swap hooks every \*\*5–7 days on TikTok\*\* and \*\*2–3 weeks on Meta/UAC\*\*, or immediately if CTR drops \\\>20% from baseline108. |

Apply four deterministic creative rules post-learning: (1) evaluate variants only after \>=7 days and a minimum spend floor of **100–****200 per creative variant** (or \~2× target CPA)108; (2) pause any variant spending \>=2× target CPA with zero target conversions, or stuck in the Fix-It Hook Rate zone (\<20% Meta / \<25% TikTok) where delivery algorithms withhold impressions148; (3) if Hook Rate (\>=30%) and Link CTR (\>=2.0%) are strong while store CVR/installs lag, **stop filming ads and fix the store page/CPP in Skill 2**144; and (4) when a creative clears Hook (\>=30% Meta / \>=35% TikTok), Hold (\>=45%), and target CPA, promote it to scaling campaigns, shoot 4–5 new opening hooks for the winning body, and step budgets up \<=20% every 3–4 days51.

### **Required Inputs and Outputs**

|  |  |  |
| :-: | :-: | :-: |
| \*\*Direction\*\* | \*\*Artifact / Schema\*\* | \*\*Mandatory Fields\*\* |
| \*\*Inputs\*\* | unit\\\_economics\\\_guardrails.json, organic winners (SKILL\\\_03), CPPs (SKILL\\\_02), event IDs (SKILL\\\_06) | Max allowable CPI, max payer CAC, payback window, verified SDK/MMP/SKAN events, Spark Ad auth codes. |
| \*\*Output 1\*\* | paid\\\_campaign\\\_blueprint.json | Channel budget splits, 4-campaign Apple Ads CSV, UAC asset packs, Meta/TikTok campaign specs, and weekly spend floors. |
| \*\*Output 2\*\* | creative\\\_test\\\_ledger.json | Per-creative Hook Rate, Hold Rate, Link CTR, CPI, Trial CPA, Blended ROAS, and automated action (Learning/Scale/Iterate Hook/Pause). |

### **Common Failure Modes to Avoid**

  - **Applying Age or Gender Filters in Apple Ads**: Cuts \~78% of impressions and eliminates AdServices attribution effective September 1, 202613.
  - **Splitting Lean Spend Across Too Many Ad Sets**: Starving Meta ad sets below 50 weekly conversions triggers Learning Limited status and an estimated \~28% CPA premium15.
  - **Leaving Campaigns Permanently on Install Optimization**: Cheap installs from non-payers ruin ROAS; graduate to trial or purchase optimization once daily volume clears platform thresholds16.
  - **Ignoring Creative Burn Rate**: Hook rate decays days before ROAS collapses; running static creative libraries without weekly/bi-weekly hook iteration stalls paid social scale109.

## **Skill 5: Onboarding, Paywall, and Retention Optimization (SKILL\_05\_FUNNEL\_RETENTION.md)**

Retention and Day-0 monetization dictate whether acquisition compounds or collapses. AppsFlyer's Q3 2026 global dataset across 25 categories puts the category median at **21.6% Day 1, 8.6% Day 7, and 3.2% Day 30 retention**—with Day-30 retention declining year-over-year across *all 25 categories* and iOS outperforming Android on Day 1 in 24 of 25 categories153. (Note that vendor sample definitions vary: UXCam's April 2026 synthesis cites medians of 25% D1 / 8% D7 / 4% D30154, while Adjust's 2026 global averages sit near 26% D1 / 13% D7 / 7% D3049—always benchmark against the same methodology and category.) Simultaneously, RevenueCat's 2026 dataset proves monetization hinges on **Day 0**: **80–89% of all trials start on Day 0** (89.9% in Business, 82.1% in Health & Fitness, 78.5% in Education), and **55.4% of all 3-day trial cancellations occur on Day 0** (84% by Day 1)3.

### **Decision Rules: Paywall, Trial Length, Plan Mix, and External Checkout**

  

|  |  |
| :-: | :-: |
| \*\*Variable Condition\*\* | \*\*Onboarding, Paywall & Monetization Policy\*\* |
| \*\*monetization\\\_model == hard\\\_paywall\*\* | Surface the paywall immediately after a focused 3–5 screen personalization/value onboarding flow on Day 0. RevenueCat 2026 shows hard paywalls convert \*\*5x higher\*\* than freemium by Day 35 (\*\*10.7% vs. 2.1%\*\* download-to-paid; top performers reach 38.7%) and generate \*\*8x higher Day-60 RPI ($3.09 vs. $0.38)\*\* with virtually identical 1-year yearly-plan retention (\*\*27% vs. 28%\*\*)1. |
| \*\*monetization\\\_model == freemium\*\* | Deploy \*only\* when free users generate compounding distribution value—word-of-mouth referrals, user-generated content sharing, network effects, or B2B team expansion1. Trigger contextual upgrade walls at moments of highest feature need. |
| \*\*monetization\\\_model == free\\\_trial\\\_sub\*\* | \*\*Trial Length Rule\*\*: Although 46.5% of apps shortened trials to \\\<=4 days in 2026, RevenueCat reports \*\*17–32 day trials convert at 42.5% median\*\* versus \*\*37.4% for 5–9 day trials\*\* and \*\*25.5% for \\\<=4 day trials\*\* (\\\~67% higher conversion on long trials, cited by RevenueCat as \\\~70%)1. Reserve \*\*3-day trials\*\* strictly for instant-value utilities; test \*\*7–14+ day trials\*\* for habit-forming fitness, education, finance, and B2B apps74. |
| \*\*monetization\\\_model == one\\\_time\\\_usage\*\* | Deliver an immediate free sample output before requesting payment; anchor consumable packs or lifetime unlocks cleanly and enforce immediate Day-0 payback (CPA \\\<= 50–70% net margin)128. |
| \*\*Plan Duration & Pricing Anchor (audience\\\_category)\*\* | Offer Monthly + Annual and \*\*pre-select Annual\*\* framed as a 40–50% discount (agency benchmarks from BuiltByFoundry report 60–70% annual selection; RevenueCat 2026 shows annual plans generate \*\*2x higher RPI than monthly and \\\~5x higher than weekly\*\*, retaining a \*\*27%–28% median\*\* at 12 months—20%–40% across categories—versus \*\*9.5% non-AI / 6.1% AI\*\* for monthly plans)2. Category plan preferences: Health/Fitness/Travel/Shopping skew \*\*Yearly (65–68%)\*\*; Productivity skews \*\*Monthly (59–68%)\*\*; Education/Photo & Video split \*\*Yearly (51–59%)\*\* + Monthly/Weekly; Gaming skews \*\*Weekly (82%)\*\*2. Anchor monthly prices near category norms (9.99–14.99/mo for Fitness/Finance/Education/Creator; 4.99–7.99/mo for Utilities)74. |
| \*\*AI-Powered Apps Override\*\* | AI apps command a \*\*+41% Year-1 realized LTV premium\*\* ($30.16 vs. $21.37 median) and higher median trial-to-paid (8.5% vs. 5.6%), \*\*but churn 30–36% faster\*\* (annual 1-yr retention 21.1% vs. 30.7%; monthly 6.1% vs. 9.5%; Generative AI Day-30 active retention averages just \*\*0.9%\*\*)1. Enforce unit inference-cost tracking per active user, prioritize annual lock-in, and engineer repeatable daily workflows beyond novelty49. |
| \*\*External Web Checkout / Web-to-App (target\\\_markets & budget\\\_tier)\*\* | \*\*US Storefront (2025–2026)\*\*: Post-April 2025 \*Epic v. Apple\* contempt ruling permits US iOS external payment links at \*\*0% Apple fee\*\* (Supreme Court No. 25-1311 review pending; Apple's Aug 2026 proposed 15%/10%/5% fees remain unapproved)45. \*\*EU Storefront (Oct 1, 2026 DMA terms)\*\*: Native IAP is 26% (15% Small Business Program / Year 2+); link-out is 15% (10% SBP), which effectively costs \*\*18–20%\*\* after Stripe, global tax, fraud, and browser conversion friction48. \*\*Agent Policy\*\*: Keep payment routing abstracted49; deploy web-to-app funnels primarily for \*\*Scaling\*\* B2C/B2B apps (RevenueCat reports 41% of top-tier apps generate web revenue vs. 1.3% of hobby apps1) to capture faster payouts (vs. 45–60 day App Store holds), cleaner web attribution, employer-paid B2B billing, and stickier renewals—replacing standard free trials on web with \*\*$1 low-cost trials or money-back guarantees\*\* to defeat empty-card abuse3. |

### **Funnel Leak Diagnostic Matrix and Execution Workflow**

The agent inspects cohort telemetry sequentially from top to bottom—never tuning a downstream paywall while an upstream crash or onboarding drop-off discards most installs, and never authorizing paid scaling until retention flattens49.

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Funnel Stage\*\* | \*\*Benchmark Target (2025–2026)\*\* | \*\*Leak Trigger Threshold\*\* | \*\*Automated Root-Cause Check & Remediation SOP\*\* |
| \*\*1. Impressions → Installs\*\* | US Avg: iOS 8.56% CVR (3.8% Install Rate); Play 16.15% CVR; Apple Ads Search \\\~56% median / 66.2% avg31 | Below category median or \\\<50% of Apple Ads TTR/CR norm126 | Dispatch SKILL\\\_02: audit icon, first 3 screenshots, star rating (\\\<4.0?), CPP keyword-visual alignment, or Play battery warning banner8. |
| \*\*2. Install → Activation\*\* | Perspective 2026 medians: B2B SaaS 38%, Fintech 44%, Vertical SaaS 35%, E-comm 62%156 | Operational flag: \\\<25%–30% completing Session-1 core action | Review PostHog/UXCam session replays; eliminate forced sign-up before value preview; compress time-to-value to \*\*\\\<60 seconds\*\*; defer OS prompts (push, ATT) until after value proof14. |
| \*\*3. Activation → Trial Start\*\* | 80–89% of trials start on Day 0; median trial conv: Business 9.1%, Gaming 4.4%3 | Operational flag: paywall reached by \\\<70% of installs OR trial conv below category median | Surface paywall inside Day-0 onboarding; test hard vs. soft paywall; insert 2–3 personalization questions before paywall; pre-select Annual with clear savings framing3. |
| \*\*4. Trial → Paid\*\* | \\\<=4d trial: 25.5%; 5–9d: 37.4%; 17–32d: 42.5%; Hard paywall D35 D2P: 10.7% (top quartile 10%+)3 | \\\<20% on short trial OR Day-0 cancellations \\\>60%3 | Engineer a first-60-minute "aha" habit loop3; display a transparent billing-reminder timeline on the paywall; A/B test 7–14 day vs. 3-day trials; trigger onboarding push/email milestones3. |
| \*\*5. Paid → Renewal / Billing\*\* | Annual 1-yr retention: 27–28% (23% high-priced vs. 36% low-priced; 21.1% AI vs. 30.7% non-AI); \\\~72% cancel auto-renew in Year 13 | Month-1 annual cancel \\\>40% OR Android billing failures \\\>25%3 | \*\*Android Dunning Priority\*\*: Involuntary billing failures drive \*\*31% of Google Play cancellations\*\* (vs. 14% App Store); configure Play Billing grace periods, account hold, and payment-retry nudges to recover \*\*15–20% of lost Android revenue\*\*3. Deploy in-app cancel-flow retention offers160. |
| \*\*6. D1 / D7 / D30 Retention\*\* | AppsFlyer Q3 2026 medians: \*\*21.6% D1 / 8.6% D7 / 3.2% D30\*\* (Business 5.1% D30; Finance 4.8%; Health 3.3%; Utility 2.5%; Gen AI 0.9%)153 | Below category median OR retention curve slides toward 0% at D3049 | \*\*D1 leak\*\*: fix Session-1 friction/crashes. \*\*D7 leak\*\*: build behavior-triggered push notifications (\*\*14.4% avg open rate\*\* vs. \*\*4.19%\*\* generic broadcasts159) using pre-permission soft prompts (Airship 2026 median opt-in converged to \*\*53.3% Android / 48.85% iOS\*\* post-Android 13+161). \*\*D30 leak\*\*: validate PMF via Sean Ellis 40% survey before scaling ads49. |

### **Step-by-Step Execution Workflow**

1.  **Instrument Canonical Funnel Events**: Confirm server-verified tracking of app\_open, onboarding\_started, onboarding\_completed, aha\_action\_completed, paywall\_viewed, trial\_started, subscription\_purchased, trial\_cancelled, billing\_issue\_detected, and subscription\_renewed, sliced by OS, country, acquisition source, and app version14.
2.  **Sequence Day-0 Value and OS Permissions**: Enforce the strict order Value Preview / Personalization → Core Aha Action → Push Pre-Permission Screen (vendor guides report 30–50% opt-in lift) → ATT Pre-Prompt (only if buying paid social on iOS; Adjust Q2 2025 industry ATT opt-in averages 35%, ranging from 14% Education to 50% Sports Gaming and up to \~50% with trust-first flows) → Paywall157. Never trigger system permission dialogs on cold app open157.
3.  **Run Quarterly Remote Paywall Experiments**: Use remote paywall tooling (RevenueCat Paywalls v2 or Superwall) to test one lever per cycle without binary releases: hard vs. soft paywall, trial length (3d vs. 7d vs. 14d), pricing tier, and visual proof/timeline design74. Judge every test on **Day-35 Revenue Per Install / Realized LTV**, never raw Day-0 trial starts3.
4.  **Automate Behavior-Triggered Lifecycle and Dunning Loops**: Replace generic blasts with action-triggered pushes (\<=10 words, \<=40-character title, user local timezone, rich media where appropriate—keeping in mind a vendor guide from Reteno warns noisy pushes trigger 71% of uninstalls)158, paired with Google Play Billing grace-period and account-hold dunning recovery3.

### **Required Inputs and Outputs**

|  |  |  |
| :-: | :-: | :-: |
| \*\*Direction\*\* | \*\*Artifact / Schema\*\* | \*\*Mandatory Fields\*\* |
| \*\*Inputs\*\* | Cohort analytics exports (SKILL\\\_06), app\\\_manifest.json | Daily install cohorts by OS/channel, onboarding step drop-offs, strict D1/D7/D30 retention, D0 cancel rate, D35 D2P, billing failure share. |
| \*\*Output 1\*\* | funnel\\\_leak\\\_diagnosis.json | Primary bottleneck stage, gap vs. category median, severity flag (P0\\\_STOP\\\_UA / P1\\\_OPTIMIZE / HEALTHY), and prescribed fix. |
| \*\*Output 2\*\* | paywall\\\_experiment\\\_plan.json | Control vs. treatment pricing, trial length, layout hypothesis, sample size, and primary KPI (D35 RPI / RLTV). |
| \*\*Output 3\*\* | lifecycle\\\_trigger\\\_rules.json | Behavior-triggered push/email sequences and Android involuntary-churn recovery flows. |

### **Success Metrics and Stop/Scale Thresholds**

  - **Paid UA Readiness Gate (GO / NO-GO)**: Unlock scaling Paid UA only when: (1) strict retention flattens above category D30 median (or D1 clears category median alongside a \~40% Sean Ellis PMF score)49; and (2) cohort unit economics clear **LTV:CAC \>= 3:1** within target payback horizons—**60–90 days** for consumer subscription apps, **30–45 days** for gaming, **D0 immediate** for one-time purchases, and **6–18 months** (median \~16 mo) for B2B SaaS128.
  - **Monetization Conversion Targets**: Hard paywall D35 download-to-paid \>=10.7% (top-tier 20–38%); trial-to-paid \>=35–42% on 7–30 day trials; Day-0 3-day trial cancellations pushed below 50%3.

### **Common Failure Modes to Avoid**

  - **Optimizing Paywalls for Trial Starts Instead of Realized Revenue**: Aggressive 3-day trials or hidden pricing can lift Day-0 trial starts while driving \>55% Day-0 cancellations and lower net LTV3.
  - **Neglecting Google Play Involuntary Billing Churn**: Leaving 31% of Android cancellations unaddressed forfeits 15–20% recoverable subscription revenue3.
  - **Mistaking AI Curiosity for Durable Retention**: Scaling paid ads on an AI app's Month-1 revenue without solving its 30–36% faster churn leads to rapid Month-2/3 cohort decay1.
  - **Sending Generic Broadcast Pushes**: Untargeted broadcasts yield \~4.2% opens and drive lock-screen silencing or uninstalls compared with behavior-triggered pushes at 14.4%158.

## **Skill 6: Attribution and Analytics Stack (SKILL\_06\_ATTRIBUTION\_STACK.md)**

Measurement infrastructure must be verified *before* launching any campaign because iOS conversion-value schemas cannot be applied retroactively and Apple AdServices tokens expire after 24 hours14. At the same time, tooling spend must scale proportionally with media budgets so fixed enterprise minimums do not cannibalize lean acquisition tests42.

### **Decision Rules: Privacy-Compliant Stack by Budget Tier**

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Stack Layer\*\* | \*\*$0 (Organic-Only)\*\* | \*\*Lean (\*\*\*\*100–\*\*\*\*1,000/mo)\*\* | \*\*Scaling ($1,000+/mo)\*\* |
| \*\*Product & Funnel Analytics\*\* | \*\*Firebase Analytics\*\* ($0) OR \*\*PostHog Free\*\* ($0/mo: 1M events, 5K session recordings, 1M feature flags, 1,500 surveys, 100K exceptions, $0 seat fees)14. | \*\*PostHog Free/PAYG\*\* ($0 under 1M events; use session replays to diagnose D1 churn)172 + \*\*Firebase Analytics\*\* (for Google Ads linking). | \*\*PostHog PAYG\*\* (\\\~$487/mo at 5M events + 20K replays)172 OR Amplitude/Mixpanel + cloud warehouse sync (BigQuery/Snowflake). |
| \*\*Subscription & Paywall Infra\*\* | \*\*RevenueCat Free\*\* ($0 up to $2,500 MTR; native SDKs + Paywalls v2) OR \*\*Superwall Indie\*\* ($0 infra at any scale + $0 paywalls up to $10K paywall-attributed MAR; confirm current threshold terms at signup)160. | \*\*RevenueCat\*\* (0\\\<2.5K MTR, then 1%) OR \*\*Superwall Indie\*\* ($0 up to $10K MAR, then 1%—cheaper between 2.5K–10K/mo)166. Alternatives: Adapty (5Kfree),Qonversion(7K free, then 0.8%), Apphud ($10K free, then 0.99% / $49 min)174. | \*\*RevenueCat\*\* (1% MTR; widest MMP/BI ecosystem) OR \*\*Superwall\*\* (1% paywall-attributed MAR only, $0 on non-paywall/web revenue + direct ClickHouse SQL)173. |
| \*\*Deep Linking (Post-FDL Shutdown)\*\* | \*\*Native Universal Links (iOS) + App Links (Android)\*\* ($0, installed users only) OR \*\*ChottuLink Free\*\* ($0 up to 25K MAU, deferred deep links included) / \*\*Smler Free\*\* (25K installs/mo) / \*\*LinkForty Core\*\* (open-source self-hosted)42. | \*\*ChottuLink Free/Growth\*\* (0–39/mo up to 150K MAU) OR bundled inside \*\*Singular Free\*\* / \*\*Linkrunner Free\*\*42. | Bundled into full MMP (\*\*Singular Links\*\*, \*\*AppsFlyer OneLink\*\*, \*\*Adjust Links\*\*, \*\*Airbridge\*\*, or \*\*Branch\*\* for complex web-to-app journeys)6. |
| \*\*Paid Attribution & MMP\*\* | \*\*No MMP required\*\*. Native App Store Connect Analytics + Google Play Console + Play Install Referrer API ($0)40. | \*\*Apple Ads Only\*\*: Native \*\*AdServices API\*\* via RevenueCat/Superwall ($0 MMP)122. \*\*Multi-Channel (Apple + Meta/Google)\*\*: \*\*Singular Free\*\* (15K paid conversions free, includes SKAN, fraud, cost aggregation, creative reporting; then $0.05/conv) OR \*\*Linkrunner Free\*\* (25K one-time installs) OR \*\*Adjust Base\*\* (1.5K/mo for 12 mo)175. | \*\*Singular Growth\*\* ($0.05/conv; cost aggregation + fraud included; 2.0% of spend at $2.50 CPI) OR \*\*AppsFlyer Growth\*\* (12K Yr-1 Welcome Package, then $0.07/conv; 2.8% of spend; largest partner ecosystem—note AppsFlyer Zero is \*not\* for paid ads) OR \*\*Adjust Core / Branch\*\* (500+/mocommercialfloor;rationaloncespend\\\>=10K–$25K/mo)42. |

For **b2b\_saas** web-assisted funnels, add **Meta CAPI**, **LinkedIn CAPI + CRM pipeline sync** (essential for attributing 281–320 day buying cycles)123, and server-side Stripe webhook joins into PostHog/RevenueCat. For US/EU external web-checkout flows, pass web click IDs (fbclid, gclid, ttclid) and first-party user IDs through checkout into deferred deep links so web revenue reconciles with mobile retention cohorts3.

These unit-economics ceilings directly explain why tooling discipline matters: on a $1,000/month ad budget, a $500/month enterprise MMP contract consumes 50% of media capital, whereas usage-based MMPs (Singular at $0 for the first 15,000 paid conversions and $0.05 thereafter, or AppsFlyer at $0.07 post-12,000 Welcome Package) keep attribution overhead at or below 2.0%–2.8% of spend93.

### **Step-by-Step Execution Workflow**

1.  **Configure Parallel iOS Attribution (SKAN 4.0 + AdAttributionKit)**: Declare compatible .skadnetwork and .adattributionkit network IDs in Info.plist and ingest both frameworks through one unified MMP reporting schema so installs deduplicate cleanly and Apple Ads measurement remains intact on iOS 26.2+35. Map **Postback 1 (Days 0–2)** fine values 0–63 to activation, trial start, and revenue tiers (remembering Google SKAN modeling reads only Postback 1 fine values), and assign **Coarse Values** deliberately (low = activated, medium = trial\_started, high = paid\_subscription) for Postbacks 2 (Days 3–7), 3 (Days 8–35), and Tier-1 crowd-anonymity fallback36. Enable AAK iOS 18+ click-only re-engagement (strictly separated from new-install CPI counts), configure iOS 26 attribution cooldowns and country codes, and validate postbacks immediately using AAK Developer Mode in iOS Settings35.
2.  **Wire Apple Ads AdServices Token Capture**: Invoke AAAttribution.attributionToken() on first launch on a real iOS device (simulators fail), send it server-side or via SDK well within its **24-hour TTL**, build **3 retries at 5-second intervals** to handle Apple's documented transient 404 response, and attach campaignId, adGroupId, and keywordId to the user profile *before* trial or paywall events fire38. Flag Search Match installs appropriately since Apple omits keywordId when Search Match is active38.
3.  **Enable Meta App AEM and AMM (When Buying Meta iOS)**: Confirm App Aggregated Event Measurement (AEM) eligibility in Meta Events Manager, set your MMP as Preferred Connection Method, verify iOS deep-link routing, and accept Meta's Advanced Mobile Measurement (AMM) terms (updated June 18, 2025) if user-level Android/self-attributed reporting is needed183.
4.  **Implement Deterministic Android Attribution**: Bypass deprecated Android Privacy Sandbox APIs (retired October 17, 2025)4. Integrate the **Google Play Install Referrer Library**, invoke getInstallReferrer() **once on first launch** (data remains cached for 90 days unless reinstalled), store click timestamps and UTM parameters, and pair with GAID + Firebase/MMP SDK39.
5.  **Connect Server-Side Subscription Revenue Webhooks**: Route App Store Server Notifications V2, Google Play Real-Time Developer Notifications (RTDN), and Stripe webhooks through RevenueCat or Superwall directly into your MMP and product analytics stack so ad networks optimize on verified net subscription revenue rather than noisy client-side events160.
6.  **Reconcile Cross-Dashboard Variances Weekly**: Calibrate expected discrepancies rather than reacting to false alarms—Apple Ads counts Store-verified downloads (30-day tap / 1-day view) while MMPs count first app opens (align MMP lookback windows to 30 days before comparing)38; SKAN postbacks arrive delayed 24–48 hours (Postback 1) and 24–144 hours (Postbacks 2–3)180; and Meta Ads Manager can underreport iOS conversions by 15–30%141. Anchor executive budget decisions on **Blended MER (verified net revenue from RevenueCat/Superwall ÷ total ad spend)**53.

### **Required Inputs and Outputs**

|  |  |  |
| :-: | :-: | :-: |
| \*\*Direction\*\* | \*\*Artifact / Schema\*\* | \*\*Mandatory Fields\*\* |
| \*\*Inputs\*\* | app\\\_manifest.json, App Store Connect / Play Console IDs, active channels (SKILL\\\_04) | budget\\\_tier, Bundle ID, Android Package Name, target conversion events, price tiers. |
| \*\*Output 1\*\* | attribution\\\_stack\\\_spec.json | Selected analytics, subscription backend, deep-link provider, and MMP tier with projected SaaS overhead (\\\<=5% of ad spend). |
| \*\*Output 2\*\* | skan\\\_aak\\\_cv\\\_schema.json | 64-value fine schema (Window 1), coarse values (Windows 1–3), lock windows, AAK cooldown hours, and re-engagement mapping. |
| \*\*Output 3\*\* | qa\\\_verification\\\_report.json | Device-verified pass/fail log for AdServices token exchange, Play Install Referrer, AAK Developer Mode postbacks, deferred deep links, and server-side revenue webhooks. |

### **Success Metrics and Stop/Scale Thresholds**

  - **Attribution Match Integrity Gate**: Attributed install match rates against store downloads typically fall between **62% and 88%** (SplitMetrics 2026 benchmarks report medians of 81.6% for Singular, 79.5% for Branch, and 78.1% for Adjust); falling **below 50%–60%** signals an SDK or lookback misconfiguration—pause paid UA immediately178.
  - **SKAN Crowd-Anonymity Threshold**: Sustain **\>=40–50 daily SKAN installs per iOS campaign ID** to minimize NULL conversion values119.
  - **Tooling Cost Ceiling**: Keep combined attribution, analytics, and deep-link SaaS spend **\<=5% of monthly paid media** (stay on free tiers below \~2,500–3,000/mo spend)93.
  - **MMP Switching Restraint**: Avoid migrating MMPs mid-scale unless core attribution is broken; switching re-baselines historical cohorts and consumes roughly one quarter of engineering capacity186.

### **Common Failure Modes to Avoid**

  - **Launching Apple Ads Before Shipping AdServices Token Collection**: Early paid installs acquired without AAAttribution.attributionToken() in production can never be tied back to keywords13.
  - **Omitting AdServices 404 Retry Logic**: Calling Apple's endpoint once without 5-second retries drops valid attribution payloads on transient 404s38.
  - **Integrating Deprecated 2025 Frameworks**: Referencing Firebase Dynamic Links (shut down Aug 25, 2025), Android Privacy Sandbox Attribution Reporting (deprecated Oct 17, 2025), or legacy SKStoreReviewController / iAd APIs causes silent tracking failures or build rejections4.
  - **Mixing AAK Re-Engagement Postbacks into Acquisition CPI**: Failing to label and isolate AdAttributionKit re-engagement conversions inflates install counts and distorts prospecting ROAS35.

## **Master Launch Sequence and Closed-Loop Agent Cadence**

When onboarding a new app, the orchestrator advances through four gated operational phases, unlocking capital only as upstream thresholds pass14:

1.  **Phase 0 — Foundation and Instrumentation (Pre-Launch / Week 0)**: Execute SKILL\_01 (competitor, review, keyword, and ad longevity teardown) → SKILL\_06 (wire Firebase/PostHog, RevenueCat/Superwall, post-FDL deep links, AdServices with 404 retries, Play Install Referrer, SKAN/AAK schema, and real-device QA) → SKILL\_02 (ship policy-linted iOS/Android metadata, 5-frame outcome screenshots, and 3–5 organic CPPs). *Exit Gate*: All canonical events verify on real hardware and Android Vitals clear thresholds14.
2.  **Phase 1 — Organic Validation and Funnel Calibration (Weeks 1–3)**: Execute SKILL\_03 (warm physical-device accounts, publish 15–30 short-form UGC/demo hooks, deploy 5–10 high-intent SEO/mini-tool pages, execute anti-spam-compliant community/launch plays) paired with SKILL\_05 (audit Session-1 activation, Day-0 trial starts/cancellations, and D1/D7 retention). *Exit Gate*: Organic hooks clear 4,000+ median views (or SEO/community delivers steady installs), activation stabilizes, and Day-0 paywall metrics approach category benchmarks14.
3.  **Phase 2 — High-Intent Paid Validation (Weeks 4–6, lean or scaling only)**: Unlock SKILL\_04 starting with **Apple Ads** (4-campaign structure, zero age/gender filters, 20–50/day) and, where Android share and budget support learning floors, a controlled Google UAC or Meta install test using proven organic winners13. Pipe converting Apple Ads search terms back into SKILL\_02 metadata and CPPs, and launch bold PPO / Play visual tests once page-view floors are met19. *Exit Gate*: Verified blended unit economics clearing **LTV:CAC \>= 3:1** and payback within runway167.
4.  **Phase 3 — Compounding Scale and Multi-Market Expansion (Month 2+, scaling)**: Graduate top organic UGC winners into Meta Advantage+ and TikTok Smart+/Spark Ads funded above 50-event weekly learning floors; transition UAC, Meta, and TikTok from Install (tCPI/MAI) to Trial/Purchase (tCPA/AEO) optimization; roll out Tier-1 localizations (Japan, South Korea, Germany, Australia, Nordics) and US/EU web-to-app checkout tests where LTV and cash-flow math justify operational complexity3. Maintain an automated closed loop: Friday UGC and creative-fatigue audits, weekly Apple Ads negative/exact graduations, monthly ASO/CPP refreshes, and quarterly remote paywall/pricing experiments20.

#### **Works cited**

1.  State of Subscription Apps 2026 - RevenueCat, <https://www.revenuecat.com/state-of-subscription-apps>
2.  Key findings from RevenueCat's State of Subscription Apps 2026, <https://www.reddit.com/r/SaaS/comments/1s8vpy7/key_findings_from_revenuecats_state_of/>
3.  The State of Subscription Apps in 10 minutes - RevenueCat, <https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026>
4.  Privacy Sandbox | Android - Google for Developers, <https://developers.google.com/admob/android/privacy/sandbox>
5.  Privacy Sandbox on Android: what happened, and GAID, <https://www.rocketshiphq.com/privacy-sandbox-android-changes/>
6.  7 Best Firebase Dynamic Links Alternatives for Mobile Teams, <https://aboutmartech.com/blog/firebase-dynamic-links-alternatives/>
7.  AppsFlyer, Adjust & How They Work With the Meta SDK - Bolder Apps, <https://www.bolderapps.com/blog-posts/mobile-measurement-partner>
8.  ASO news & app store updates 2026 - AppTweak, <https://www.apptweak.com/en/aso-blog/app-store-optimization-news-app-store-updates>
9.  excessive partial wake locks metric is now out of beta, <https://developer.android.com/blog/posts/raising-the-bar-on-battery-performance-excessive-partial-wake-locks-metric-is-now-out-of-beta>
10. What is App Store Optimization (ASO)? The Most Actionable Guide, <https://appradar.com/academy/what-is-app-store-optimization-aso>
11. iOS App Store Optimization in 2026: A Buyer's Playbook - Fora Soft, <https://www.forasoft.com/blog/article/ios-app-store-optimization>
12. Apple Ads (formerly Apple Search Ads) Attribution Integration, <https://support.singular.net/hc/en-us/articles/115003234483-Apple-Ads-formerly-Apple-Search-Ads-Attribution-Integration>
13. Apple Ads spend but no payers? Check age and gender settings, <https://qonversion.io/blog/apple-ads-attribution-age-gender-2026>
14. Mobile\_App\_Marketing\_Guide.md
15. Meta Ads Learning Phase: The 50-Conversion Rule | Gradezilla, <https://gradezilla.org/meta-ads-learning-phase/>
16. TikTok App Install Ads: MAI, AEO and VBO Explained 2026, <https://tikadsuite.com/blog/tiktok-ads-for-app-promotion/>
17. <https://agniverse.co/apps-that-grew-from-tiktok-ugc>
18. App Store Algorithm Changes: What to Know | Moburst, <https://www.moburst.com/blog/app-store-algorithm-changes-what-changed-and-how-to-adapt/>
19. App Store Optimisation (ASO) in 2026: What Actually Moves Rankings, <https://webconsulting.ie/blog/aso-2026-what-actually-moves-rankings/>
20. App Store Ranking Factors 2026: Complete ASO Guide, <https://asoworld.com/insight/app-store-ranking-in-2026-why-retention-and-engagement-now-matter-more-than-keywords/>
21. The App Store's new AI-generated tags are live in the beta, <https://techcrunch.com/2025/06/14/the-app-stores-new-ai-generated-tags-are-live-in-the-beta/>
22. Apple explains how App Store reviews are summarized with AI, <https://appleinsider.com/articles/25/04/24/apple-explains-how-app-store-reviews-are-summarized-with-ai>
23. The Biggest App Store Algorithm Change is Here - This is What You, <https://appfigures.com/resources/guides/app-store-algorithm-update-2025>
24. App Store Optimization (ASO): The Complete Guide for 2026, <https://appfigures.com/resources/guides/app-store-optimization>
25. How Apple's OCR Indexes App Store Screenshot Text, <https://appscreenshotstudio.com/blog/how-apple-ocr-indexes-app-store-screenshot-text-2026>
26. Excessive partial wake locks | Android vitals, <https://developer.android.com/google/play/vitals/excessive-wakelock>
27. Google Play Will Soon Warn You About Apps That Consume Too, <https://www.pcmag.com/news/google-play-will-soon-warn-you-about-apps-that-consume-too-much-battery>
28. Top 10 Google Play Store Optimization Tips for 2026 (Proven ASO, <https://www.vectorviral.com/blog-details?slug=top-10-aso-strategies-google-play-2026>
29. Google Play to flag apps with excessive wake locks and battery drain, <https://www.fonearena.com/blog/468180/google-play-flag-apps-excessive-wake-locks-battery-drain.html>
30. Google Play ASO Guide 2026: Real Benchmarks | GetAppNiche, <https://getappniche.com/guides/google-play-aso>
31. Apple Ads Metrics & Reporting: TTR, CVR & Installs, <https://www.mbadv.agency/apple-ads/apple-ads-performance-metrics-and-reporting>
32. Apple Ads benchmarks 2026: CPT, CPI, CR & TTR by category, <https://www.apptweak.com/en/aso-blog/apple-ads-benchmarks>
33. Apple deleted the ATT gate from its ad attribution payload - Intent+, <https://intentplus.io/blog/apple-ads-att-payload-change-2026>
34. Apple Ads Targeting & Keywords: Match Types 2026, <https://www.mbadv.agency/apple-ads/apple-ads-targeting-and-keywords>
35. AdAttributionKit vs SKAN: iOS Attribution and Re-engagement, <https://adshift.com/en/blog/adattributionkit-and-skan-ios-measurement>
36. From SKAdNetwork to AdAttributionKit: A 2026 Guide to iOS, <https://blog.playio.co/skadnetwork-adattributionkit-games>
37. AdAttributionKit, SKAN, iOS 26, and more - WWDC25 - Adjust, <https://www.adjust.com/blog/wwdc-adattributionkit-2025/>
38. Apple search ads attribution: AdServices, MMPs, windows, <https://appmarketingassassins.com/blog/apple-search-ads-attribution>
39. What the Machines Can See: The State of Mobile App Growth in 2026, <https://nofluffadvisory.com/research/mobile-app-growth-2026/>
40. Play Install Referrer Library | Other Play guides - Android Developers, <https://developer.android.com/google/play/installreferrer/library>
41. Firebase Dynamic Links Alternatives After the Deprecation, <https://insertaffiliate.com/blog/firebase-dynamic-links-deprecated-alternatives/>
42. Firebase Dynamic Links Alternatives 2026: 5 Best Replacements, <https://chottulink.com/blog/is-firebase-dynamic-links-the-best-top-alternatives-for-deep-linking/>
43. Firebase Dynamic Links Alternative: What to Use Now That It's Shut, <https://linkforty.com/blog/firebase-dynamic-links-alternative/>
44. Firebase Dynamic Links Alternative: 7 Free Options (2026) - Smler, <https://app.smler.io/blogs/deep-linking/firebase-shutdown/7-free-firebase-dynamic-links-alternatives-2025-tier-list->
45. How to Legally Avoid the 30% Apple App Store Commission in 2026, <https://forasoft.medium.com/how-to-legally-avoid-the-30-apple-app-store-commission-in-2026-5bc51d9ef1ae>
46. Apple Inc. v. Epic Games, Inc. - Oyez, <https://www.oyez.org/cases/2026/25-1311>
47. Apple Challenges Epic Contempt Ruling at Supreme Court, <https://www.opoinstall.com/blog/apple-epic-supreme-court-contempt-payment-routing>
48. <https://blog.funnelfox.com/apple-app-store-fees-2026-eu-dma/>
49. How to Build a Consumer App in 2026 - Squarify Studio, <https://www.squarifystudio.com/blog/how-to-build-a-consumer-app-in-2026>
50. Meta Advantage+ Campaigns Explained (2026): Sales, Leads and, <https://www.engagereel.com/resources/articles/meta-advantage-plus>
51. Meta Ads Learning Phase — Complete 2026 Guide, <https://growwithsakib.com/meta-ads-learning-phase/>
52. Meta Ads Learning Phase: 50 Results, 6 Edits That Always Reset It, <https://www.apogee.ad/en/blog/meta-ads-learning-phase/>
53. TikTok Smart+ best practices: how to run it well in 2026 | Brightpace, <https://brightpace.co.uk/blog/tiktok-smart-plus-best-practices/>
54. App Store Reviews & App Search Scraper – Apple iTunes API - Apify, <https://apify.com/chris_elder/itunes-app-store-search/api>
55. TikTok Ad Library & Creative Center, <https://admanage.ai/tiktok-ad-library>
56. Mobile Paywall Library: Best Screens & Designs - Adapty, <https://adapty.io/paywall-library/>
57. iTunes Search API: Look Up Any App's ID, Ratings and Metadata, <https://funnelhound.app/guides/itunes-search-api-lookup-any-app>
58. iTunes Search API - Apple Services Performance Partners, <https://performance-partners.apple.com/search-api>
59. How to Scrape App Store and Google Play Data | SparkProxy, <https://www.sparkproxy.io/blog/scrape-app-store-and-google-play-data>
60. Is there an easy way to track and download all competitor's app, <https://www.quora.com/Is-there-an-easy-way-to-track-and-download-all-competitors-app-store-ratings-and-reviews>
61. Every Ad Library Explained (Meta, Google, TikTok, LinkedIn and More), <https://adsaify.com/en/blog/ads-library>
62. Ad library Search & save ads from any social media (Meta & Co), <https://adlibrary.com/>
63. TikTok Ads Library: How to Access and Use It For Your Campaigns, <https://topgrowthmarketing.com/tiktok-ads-library/>
64. App Store optimization (ASO): the complete 2026 guide - Spreadcast, <https://spreadcast.app/blog/app-store-optimization>
65. AppTweak Pricing and Alternatives in 2026: What You Pay ... - Applyra, <https://www.applyra.io/blog/apptweak-alternative-applyra-comparison>
66. AppTweak Pricing 2026: Plans, Limits & Is It Worth It - ASOitis, <https://asoitis.com/reviews/apptweak>
67. Flexible Plans and pricing to grow your apps and games - AppTweak, <https://www.apptweak.com/en/pricing>
68. TikTok Ad Library and Creative Center: how to find winning TikTok, <https://hermoso.ai/blog/how-to-use-tiktok-ad-library/>
69. iTunes Search API: get App Store ratings and versions - Extenify, <https://extenify.app/blog/itunes-search-api>
70. Best Ad Libraries: Meta, Google & TikTok Guide 2026 - Creatify AI, <https://creatify.ai/blog/meta-google-tiktok-ad-libraries-explained-how-to-search-every-platform-s-ad-database-in-2026>
71. iTunes Search API examples in Python: save an iOS app's price, <https://github.com/smallhourstools/itunes-search-api-examples>
72. iTunes Search API — free music, film & tv data, <https://endtime-instruments.org/free-datasets/d/itunes-search-api>
73. Meta Ads Library Search: New Ads vs Proven Ads | Wilow, <https://trywilow.com/meta-ads-library>
74. How to Price a Creator Subscription App in 2026 - built by foundry, <https://www.builtbyfoundry.io/blog/how-to-price-a-creator-subscription-app>
75. Average App Conversion Rate per Category \[2025\] - AppTweak, <https://www.apptweak.com/en/aso-blog/average-app-conversion-rate-per-category>
76. UGC vs Professional App Demo Videos: Which Converts Better in, <https://collabonly.com/blog/posts/ugc-vs-professional-app-demo-video/>
77. Product Page Optimization - App Store - Apple Developer, <https://developer.apple.com/app-store/product-page-optimization/>
78. Guideline 2.3.7 Rejection: App Name, Subtitle and Keywords, <https://www.webviewgold.com/vibe-coding/app-store-rejection-guideline-2-3-7-app-name-subtitle-keywords/>
79. Guideline 2.3 Accurate Metadata Rejection: Fixes (2026) - ASOitis, <https://asoitis.com/app-review/guideline-2-3-accurate-metadata>
80. Apple Ads Keyword Strategy: Themes, Match Types, Negatives, <https://asomehdi.com/apple-ads-keyword-strategy/>
81. App Store Cross-Localization Guide: Double Your Keywords, <https://aso.dev/metadata/cross-localization/>
82. App Store Screenshots and Metadata: Sizes and Rules | jocapps, <https://www.jocapps.com/solutions/app-store-screenshots-and-metadata/>
83. App Store SEO: How to Boost Your App's Visibility in 2026, <https://seosherpa.com/app-store-seo/>
84. Google Play Store Optimization & ASO Guide 2026 - AppLaunchFlow, <https://www.applaunchflow.com/blog/google-play-store-optimization-2026>
85. ASO Trends in 2026: What's Changing in App Store Optimization?, <https://phiture.com/asostack/aso-trends-in-2026/>
86. App Store Product Page Optimization: How Apple's A/B Tests Work, <https://www.zeevron.com/insights/app-store-product-page-optimization>
87. Product Page Optimization - Acquisition - App Store Connect Analytics, <https://developer.apple.com/help/app-store-connect-analytics/acquisition/product-page-optimization/>
88. A/B testing for organic growth: Google Play & App Store | Adjust, <https://www.adjust.com/blog/google-apple-ab-testing/>
89. Product Page Optimization (PPO): Tips & Best Practices - AppTweak, <https://www.apptweak.com/en/aso-blog/product-page-optimization-a-guide-to-app-store-a-b-testing>
90. Improve Your App Rating: More Good Reviews, by the Rules, <https://www.johnnybytes.com/en/blog/improve-your-app-rating>
91. Requesting App Store reviews | Apple Developer Documentation, <https://developer.apple.com/documentation/storekit/requesting-app-store-reviews>
92. Google Play In-App Reviews API | Other Play guides, <https://developer.android.com/guide/playcore/in-app-review>
93. [unknown\_url](http://docs.google.com/unknown_url)
94. How to increase your app store conversion rate in 2026 - AppTweak, <https://www.apptweak.com/en/aso-blog/app-store-conversion-rate>
95. Apple Ads Cost: How to Evaluate CPT, CPA, CR, TTR - SplitMetrics, <https://splitmetrics.com/blog/apple-search-ads-cost/>
96. A/B testing in App Store: Full guide to Product Page Optimization, <https://appradar.com/blog/app-ab-testing-with-product-page-optimization-in-apple-app-store>
97. <https://superapp.dev/blog/how-to-scale-your-mobile-app-to-10k-with-ugc-everything-you-need-to-know-in-a-single-playbook>
98. How to Warm Up a TikTok Account in 2026 - Amplify, <https://withamplify.ai/alternatives/how-to-warm-up-a-tiktok-account>
99. How To Build a Scalable TikTok UGC Engine for Mobile Apps, <https://www.rplg.io/resources/how-to-build-a-scalable-tiktok-ugc-engine-for-mobile-apps>
100. Product Hunt vs Reddit vs HN vs X for launching a startup in 2026, <https://www.setproduct.com/blog/where-to-launch-startup-2026>
101. TikTok UGC Strategy & Algorithm: How Apps Go Viral with UGC, <https://superscale.ai/learn/tiktok-ugc-strategy-how-to-go-viral-for-your-app-in-2025>
102. Social Media Benchmarks by Industry 2026 | TikTok, Instagram, <https://improvado.io/blog/social-media-benchmarking>
103. LinkedIn Automation Limits and Rules 2026 - yalc.ai, <https://www.yalc.ai/blog/linkedin-automation-limits-and-rules/>
104. TikTok Account Warm-Up Service: Course Creators 2026, <https://socialreelfarm.com/tiktok-account-warm-up-service-course-creators-2026/>
105. UGC Creator Rates for Apps (2026): What to Pay Per Video, <https://agniverse.co/ugc-creator-rates>
106. TikTok Revenue for Creators: How Monetization Works (2026), <https://mysocial.io/blog/how-to-monetize-tiktok/>
107. TikTok Creator Rewards: Pay per 1,000 Views in 2026 - Mubert, <https://mubert.com/blog/tiktok-creator-rewards-pay-per-1000-views>
108. TikTok Ads Best Practices: A Practical Guide to Running Campaigns, <https://store.hollyland.com/blogs/creator-hub/tiktok-ads-best-practices>
109. TikTok Performance Marketing for Apps: What Works Differently from, <https://linkrunner.io/blog/tiktok-performance-marketing-for-apps-what-works-differently-from-meta-and-google>
110. TikTok Marketing Strategy 2026: The Organic Growth Playbook - Vidlo, <https://vidlo.video/blog/tiktok-marketing-strategies/>
111. Smart App Banners: The 2026 Guide to Web-to-App Conversion, <https://u2l.ai/blog/smart-app-banner-guide>
112. Source: Subscription app trends and benchmarks 2026 (State of, <https://marketinque.com/wiki/source/revenuecat-subscription-benchmarks-2026>
113. 10 Product Hunt Launch Examples for Founders (What Worked in, <https://dowhatmatter.com/guides/product-hunt-launch-for-founders-examples>
114. What we learned from our underwhelming ProductHunt launch, <https://www.reddit.com/r/SaaS/comments/1tjjuiv/what_we_learned_from_our_underwhelming/>
115. Decoding the Product Hunt Algorithm: 7 Strategies to Hit \#1 (2026, <https://evandsouza.com/articles/producthunt-success-launch-strategies/>
116. New Rule against Self-Promo : r/SaaS - Reddit, <https://www.reddit.com/r/SaaS/comments/1slno92/new_rule_against_selfpromo/>
117. LinkedIn Automation Limits 2026: Safe Daily & - Linked Helper, <https://www.linkedhelper.com/blog/linkedin-automation-limits>
118. 2026 TikTok Marketing Benchmarks (Real Data + Strategies) - WebFX, <https://www.webfx.com/blog/social-media/tiktok-benchmarks/>
119. <https://adapty.io/blog/google-app-campaigns-playbook-2025/>
120. Meta Ads Learning Phase: The 50-Event Rule and Budget Math, <https://www.theoryroad.com/insights/meta-ads-learning-phase>
121. Best practices for Smart+ App Campaigns - TikTok Ads, <https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-app-campaigns>
122. The Complete Apple Ads Framework: From Setup to Attribution, <https://medium.com/@gauravharkhani01/the-complete-apple-ads-framework-from-setup-to-attribution-5f749a12f852>
123. LinkedIn Ads Benchmarks for B2B SaaS: CTR, CPC, CPL - Aimers, <https://aimers.io/blog/linkedin-ads-benchmarks>
124. TikTok Smart+ Campaign: Boost ROAS with Less Effort in 2026, <https://megadigital.ai/en/blog/tiktok-smart-campaign/>
125. TikTok Ads Best Practices and Tips: The 2026 Playbook - TikAdTools, <https://tikadtools.com/blog/tiktok-ads-best-practices/>
126. Apple Search Ads Analytics: Metrics and Benchmarks - Prooflytics, <https://prooflytics.io/blog/apple-search-ads-marketing-analytics>
127. B2B SaaS LinkedIn Ads Benchmarks 2026 - Lunio.ai, <https://www.lunio.ai/ad-benchmarks/linkedin-ads-b2b-saas>
128. Subscription vs One-Time Purchase: How Paid Acquisition Metrics, <https://rockpapermarketing.io/blog/subscription-vs-one-time-purchase-paid-acquisition-metrics>
129. How to analyze and optimize Apple Search Ads in 2026? - Adapty, <https://adapty.io/blog/how-to-analyze-and-optimize-apple-ads/>
130. Campaign Structure - Best Practices - Apple Ads, <https://ads.apple.com/app-store/best-practices/campaign-structure>
131. Structure Campaigns - Help - Apple Ads, <https://ads.apple.com/app-store/help/campaigns/0056-structure-campaigns>
132. Apple Ads Campaign Structure: The 4-Campaign Blueprint (2026), <https://intentplus.io/blog/apple-ads-campaign-structure>
133. Ad Placements - Best Practices - Apple Ads, <https://ads.apple.com/app-store/best-practices/ad-placements>
134. Apple Ads Keyword Management: How to Discover, Organize and, <https://splitmetrics.com/blog/apple-ads-keyword-management/>
135. Google App campaign specs for text, image, video and HTML5 assets, <https://admiral.media/resources/google-app-campaigns/>
136. Google App campaign creative specs: which assets, sizes and ratios?, <https://www.rocketshiphq.com/creative-assets-google-app-campaigns/>
137. Google App Campaigns Creative Assets: Specs and Reporting, <https://segwise.ai/blog/google-app-campaigns-creative-assets>
138. Warning: Google will no longer necessarily get you max conversions, <https://www.reddit.com/r/googleads/comments/1ulpncz/warning_google_will_no_longer_necessarily_get_you/>
139. Meta Ads Learning Phase Explained: Exit in 7–14 Days (2026), <https://www.growthpulsemedia.co.za/meta-ads-learning-phase-explained/>
140. Facebook Ads Agency: Meta Ads for Apps and Ecommerce, <https://admiral.media/facebook-ads-agency/>
141. Cost Per Acquisition Formula: How to Calculate Your Ad CPA, <https://www.hellyeahai.com/blog/cost-per-acquisition-formula>
142. TikTok Smart+ Explained: How It Works & When to Use It - Ecomdy, <https://ecomdymedia.com/blog/tiktok-smart-plus>
143. Smart+ Paid and Organic Optimization | TikTok Ads Manager, <https://ads.tiktok.com/resources/help/article/about-smart-plus-paid-and-organic-optimization?lang=hr-HR>
144. UGC Ad Benchmarks for 2026: What Good Looks Like, <https://instant-ugc.com/blog/ugc-ad-benchmarks/>
145. Hook Rate and Hold Rate: Formulas for Meta and TikTok | Wevion, <https://wevion.ai/en/blog/creative-metrics-hook-rate-hold-rate/>
146. Video Ad Hook & Hold Rate Benchmarks 2026: Meta vs TikTok, <https://www.dreamaspect.co/insights/video-ad-hook-rate-hold-rate-benchmarks-2026>
147. Hook Rate Formula in Meta Ads, <https://adtek.agency/en/glossary/hook-rate/>
148. Hook Rate Benchmarks 2026: What Good Looks Like on Meta and, <https://skaler.app/blog/hook-rate-benchmarks-2026>
149. Hook Rate Calculator: Meta & TikTok Benchmarks 2026, <https://topgrowthmarketing.com/tools/hook-rate-calculator/>
150. Hook Rate Benchmarks 2026: Meta and TikTok | Sepia, <https://sepia-lab.com/en/blog/hook-rate-benchmarks>
151. TikTok Ads Benchmarks 2026: CPA, CPM, CTR, ROAS, and CVR by, <https://influee.co/blog/tiktok-ads-benchmarks>
152. TikTok Ads Benchmarks 2026: The Ultimate Guide for High-Growth, <https://agrowth.io/blogs/tiktok-ads/tiktok-ads-benchmarks>
153. App Retention Rate Benchmarks 2026 by Category and Platform, <https://spreadcast.app/resources/app-retention-benchmarks>
154. App Retention Benchmarks by Category: Day 1, 7, 30 - ApsteQ, <https://apsteq.com/blog/app-retention-benchmarks/>
155. Mobile App Retention Benchmarks by Industry (2026) - UXCam, <https://uxcam.com/blog/mobile-app-retention-benchmarks/>
156. The 2026 Customer Onboarding Benchmark Report - Perspective AI, <https://getperspective.ai/blog/2026-customer-onboarding-benchmark-activation-rates-by-industry>
157. Apple ATT in 2026: EU Ruling, Attribution & Ad Spend Impacts, <https://pandectes.io/blog/apple-app-tracking-transparency-att-in-2026-key-business-impacts/>
158. Push Notifications for Apps: Complete Guide 2026 - Newly AI, <https://newly.app/guides/push-notifications>
159. 31 Impactful Push Notification Statistics (New data) - WiserNotify, [https://wisernotify.com/blog/push-notification-stats/?ref=onesignal.com\&utm\_source=\\\\\\\\\\\\\\\\\\\\%22https:/jobalert.ie\\\\\\\\\\\\\\\\\\\\%22](https://wisernotify.com/blog/push-notification-stats/?ref=onesignal.com&utm_source=%5C%5C%5C%5C%5C%5C%5C%5C%5C%5C%22https:/jobalert.ie%5C%5C%5C%5C%5C%5C%5C%5C%5C%5C%22)
160. Pricing & Plans - RevenueCat, <https://www.revenuecat.com/pricing>
161. Push Notification Statistics 2026: Opt-In, Open Rates and Volume, <https://techrt.com/push-notification-statistics/>
162. What is a good push notification open rate? | Airship, <https://www.airship.com/blog/what-is-a-good-push-notification-open-rate/>
163. Mobile App Retention Rates: Day 1, 7 & 30 Benchmarks - Fyresite, <https://www.fyresite.com/mobile-app-retention-rate-benchmarks-by-category-day/>
164. IDFA in 2026: What Changed Since ATT Launched - Moburst, <https://www.moburst.com/blog/idfa-att-update/>
165. <https://www.adjust.com/blog/att-opt-in-rates-2025/>
166. RevenueCat vs Superwall (2026): Fees, Paywalls, Verdict - ASOitis, <https://asoitis.com/compare/revenuecat-vs-superwall>
167. B2B SaaS CAC & Payback Benchmarks (2026) - Digital Astronauts, <https://digital-astronauts.com/blog/b2b-saas-cac-benchmarks/>
168. Good Payback Period for B2B: The Benchmark - Advize, <https://getadvize.ai/blogs/good-cac-payback-period-b2b-saas>
169. How to calculate customer acquisition cost (CAC) - Adapty, <https://adapty.io/blog/customer-acquisition-cost/>
170. What is a conversion value (SKAN)? - Singular, <https://www.singular.net/glossary/conversion-value/>
171. Apple Ads Attribution With the AdServices API - Airbridge, <https://www.airbridge.io/tips/apple-ads-attribution-with-the-adservices-api-how-it-works-and-common-6419cb>
172. PostHog Pricing 2026: Free Tiers, Usage and Team Totals - Gleap, <https://www.gleap.ai/blog/posthog-pricing>
173. Pricing - Superwall, <https://superwall.com/pricing>
174. Best RevenueCat Alternatives in 2026: 6 Options Compared, <https://superapp.dev/blog/best-revenuecat-alternatives>
175. Free MMP Plans and Trials Compared (2026) - Linkrunner, <https://linkrunner.io/blog/free-mmp-plans-compared>
176. Best Mobile Attribution Tools and Platforms (2026): 8 MMPs Compared, <https://aboutmartech.com/blog/mobile-attribution-tools/>
177. Singular MMP Review 2026: Pricing, Features & Verdict, <https://marketnocode.com/en/tools/singular>
178. 8 Best Mobile Measurement Partners (MMPs) in 2026 - SplitMetrics, <https://splitmetrics.com/blog/best-mobile-measurement-partners-mmps/>
179. How Much Does AppsFlyer Cost for a Small Subscription App?, <https://www.airbridge.io/en/blog/appsflyer-pricing-small-apps>
180. AdAttributionKit for Advertisers: The App Sets the Rules - Edge226, <https://www.edge226.com/blog/blog-adattributionkit-for-advertisers>
181. AdAttributionKit vs SKAN: What Changes in 2026 - Linkrunner, <https://linkrunner.io/blog/adattributionkit-vs-skan>
182. SKAdNetwork (SKAN): What It Is and How It Works, <https://adtek.agency/en/glossary/skadnetwork/>
183. Facebook (Meta) Ads Attribution Integration - Singular Help Center, <https://support.singular.net/hc/en-us/articles/115003252706-Facebook-Meta-Ads-Attribution-Integration>
184. Play Install Referrer API | Other Play guides - Android Developers, <https://developer.android.com/google/play/installreferrer/igetinstallreferrerservice>
185. Request Google Play Developer API Quota Increase | Adapty Docs, <https://adapty.io/docs/google-play-quota-increase>
186. Singular vs Adjust: Which MMP Fits a Mobile App Team in 2026?, <https://roasy.ai/blog/singular-vs-adjust>