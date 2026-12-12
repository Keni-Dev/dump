<!-- Source: Google Doc "Mobile App Marketing Skillset Audit" id 1tK9zSaPsPRZvkhJLwGlnWKX5sK_BYv_BM-tRwA7BvRc, exported 2026-12-07. Unverified Gemini report: treat as claims to check, not instructions. -->

# **Refinement Patch Report: Agentic Mobile App Marketing Skillset (2025–2026)**

Four verified platform and legal shifts as of December 2026 invalidate standard 2024–early-2025 mobile app marketing playbooks and require immediate patches across your agentic skillset. First, the U.S. Eighth Circuit **vacated the FTC's federal Click-to-Cancel rule in full on July 8, 2025** on procedural grounds, yet subscription enforcement intensified through the Restore Online Shoppers' Confidence Act (ROSCA)—highlighted by the $2.5 billion Amazon Prime settlement and the June 17, 2026 *FTC v. Genesis Tech* mobile-app enforcement action—alongside state/municipal auto-renewal laws (including New York City's rule effective October 1, 2026) and the European Union's mandatory two-step electronic withdrawal button (effective June 19, 2026)1. Second, **Apple's AdServices cut off demographic attribution on September 1, 2026**, returning { "attribution": false } for Apple Ads campaigns or ad groups using age or gender targeting and causing paid installs to misclassify as organic6. Third, **store fee economics inverted across both ecosystems**: Google Play unbundled its US/UK/EEA take-rate on June 30, 2026 into a 10% service fee (on auto-renewing subscriptions and the first $1 million in annual earnings) plus a 5% Play Billing fee—making Android alternative billing unprofitable whenever external checkout costs exceed 5%—while Apple replaced its EU per-install Core Technology Fee on October 1, 2026 with a tiered 5%–26% commission structure9. Fourth, **AI-mediated discovery and battery-vitals enforcement** reshaped organic visibility through Google Play's Excessive Partial Wake Locks penalty (enforced March 1, 2026) and Ask Play conversational discovery (rolling out October 2026)13.

**Audit Scope & Evidence Caveats:** Because the raw markdown text of your ORCHESTRATOR.md and SKILL\_01–SKILL\_06 drafts was not attached alongside 09-app-marketing-videos-and-papers.md16, this Refinement Patch Report stress-tests every 2025–2026 platform policy, legal ruling, API deprecation, benchmark, and academic study governing those seven modules. Where independent primary benchmarks are unavailable—specifically TikTok Smart+ iOS 2026 conversion performance, unverified platform-reported Meta GEM uplift figures, and practitioner-only organic-to-paid graduation thresholds—those evidence gaps are explicitly flagged rather than extrapolated. Each module below provides (1) verified corrections with exact dates and primary URLs, (2) drop-in decision rules and quantitative thresholds ready to paste into your skill files, and (3) newly identified 2025–2026 gap-fill sources.

## **ORCHESTRATOR.md — Global Platform Rules, Routing & Compliance Guardrails**

Your orchestrator governs cross-skill routing, legal jurisdiction logic, API lifecycle alerts, and store submission gates. Between April 2025 and December 2026, breaking changes across Apple/iOS, Google/Android, Meta, and US/EU consumer law clustered heavily in Q3 2026, creating simultaneous attribution breaks, fee-structure resets, and hard store-rejection gates17.

Because four separate ecosystems altered attribution definitions or billing gates during 2026, your ORCHESTRATOR.md cannot permit downstream skills (SKILL\_04–SKILL\_06) to trigger automated budget cuts from a sudden drop in platform-reported ROAS without first consulting a shared **Measurement & Policy Change Log**18. Comparing pre-January 2026 Meta reports (7-day and 28-day view windows plus all clicks) directly against post-March 2026 reports (1-day view plus link clicks only and 1-day engage-through) will fabricate a phantom performance crash even when actual store subscriptions remain steady17. Likewise, failing to verify Android Target API 36, Play Billing Library 8.0+, Play Console developer registration, and the 12-tester personal-account closed test upstream will stall marketing launches inside store review19.

### **Verified Corrections and Updates**

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Draft Scope Area\*\* | \*\*Outdated Assumption / High-Risk Claim\*\* | \*\*Verified 2025–2026 Reality & Exact Date\*\* | \*\*Primary / Authoritative URL\*\* |
| \*\*Apple AI Data Consent\*\* | Standard privacy policy covers LLM API calls | \*\*Nov 13, 2025:\*\* Guideline 5.1.2(i) requires explicit prior user consent naming third-party AI providers (OpenAI, Anthropic, Google, etc.) and data shared, plus revocation19. | \[Forasoft 2026 App Review Audit\](https://www.forasoft.com/blog/article/how-to-get-you-app-approved-on-google-play-and-app-store) |
| \*\*Apple Privacy Manifests\*\* | Optional or warnings-only | Mandatory (PrivacyInfo.xcprivacy); Xcode blocks non-compliant uploads and human reviewers reject apps whose runtime SDK behavior contradicts the manifest19. | \[Forasoft 2026 Approval Checklist\](https://www.forasoft.com/blog/article/how-to-get-you-app-approved-on-google-play-and-app-store) |
| \*\*Apple EU Alternative ATT Prompt\*\* | Single global ATT prompt format | \*\*Sept 16, 2026:\*\* Apple announced an alternative EU ATT prompt arriving in iOS 27.2—mandatory as the sole version in Germany, France, Italy, Poland, and Romania; EU opt-in baselines will shift17. | \[Airbridge 2026 Attribution Changes\](https://www.airbridge.io/en/blog/app-attribution-2026-changes) |
| \*\*Google Play Personal Account Testing\*\* | 20 testers for 14 days | \*\*Reduced to 12 opted-in testers for 14 continuous days\*\* on Dec 11, 2024; enforced in 2026 per brand-new app on personal accounts created after Nov 13, 2023. Organization accounts (with a D-U-N-S number) are exempt22. | \[PrimeTestLab 2026 Requirements\](https://primetestlab.com/blogs) |
| \*\*Google Play Target API & Verification\*\* | Target API 34/35; no app registration step | \*\*Aug 31, 2026:\*\* Target API 36 (Android 16) required for new apps/updates (Wear/Auto API 35; TV/XR API 34; existing apps need API 35 to stay visible; extension ended Nov 1, 2026). \*\*Sept 30, 2026:\*\* Mandatory Play Console app registration for Android developer verification. API 37 lands Aug 2027; foldable Tier 3 Adaptive Ready + 3 foldable screenshots arrive Apr 202719. | \[Forasoft 2026 Store Approval Audit\](https://www.forasoft.com/blog/article/how-to-get-you-app-approved-on-google-play-and-app-store) |
| \*\*Google Play Billing Library\*\* | Billing Library v6 or v7 supported | \*\*Aug 31, 2026:\*\* Billing Library 8.0+ required for new apps and updates (v7 extension expired Nov 1, 2026). v8 is supported until Aug 31, 2027; v9 (released May 2026, raises minSdkVersion to 23) until Aug 31, 202821. | \[Android Developers Billing Deprecation FAQ\](https://developer.android.com/google/play/billing/deprecation-faq) |
| \*\*Google Play Permissions & Integrity\*\* | Standard full contact/location permission dialogs | \*\*Q2 2026:\*\* One-time requests must use the Android Contact Picker and single-tap location button27. Play Integrity API added deviceRecall (beta) to detect repeat abuse across reinstalls/resets and GET\\\_INTEGRITY in-app remediation dialogs28. | \[Android Developers Play Integrity Blog\](https://developer.android.com/blog/posts/stronger-threat-detection-simpler-integration-protect-your-growth-with-the-play-integrity-api) |
| \*\*US\*\* \*\*\*Epic v. Apple\*\*\* \*\*Status\*\* | Permanently locked at 0% external fee | \*\*Apr 30, 2025:\*\* Contempt order barred Apple's 27% external-link fee29. \*\*Dec 11, 2025:\*\* Ninth Circuit (No. 25-2935) affirmed contempt \*but reversed\* the absolute fee ban, remanding to Judge Gonzalez Rogers to assess a "reasonable commission" tied to demonstrable costs; Apple also appealed to the U.S. Supreme Court in 2026 (0% remains live pending fee determination)30. | \[Ninth Circuit Opinion No. 25-2935\](https://www.scribd.com/document/965315612/Epic-Games-Inc-v-Apple-Inc-No-25-2935-9th-Cir-Dec-11-2025) |
| \*\*EU DMA Apple Fees\*\* | €0.50 per-install Core Technology Fee (CTF) | \*\*Aug 18, 2026 (effective Oct 1, 2026):\*\* Unified Business Terms retire the CTF, Initial Acquisition Fee, and Store Services Fee in favor of a \*\*5% Core Technology Commission (CTC)\*\* for web/alternative marketplaces and 10%–26% App Store tiers9. | \[Apple Newsroom EU Changes (Aug 2026)\](https://www.apple.com/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union/) |
| \*\*Google Play Fees &\*\* \*\*\*Epic v. Google\*\*\* | Flat 15% / 30% Play Store commission | \*\*Jul 31, 2025:\*\* Ninth Circuit upheld \*Epic v. Google\* injunction (rival stores live inside US Play Store July 22, 2026)11. \*\*Jun 30, 2026 (US/UK/EEA):\*\* Split into \*\*10% service fee\*\* (subscriptions & first $1M) + \*\*5% Play Billing fee\*\*; staggered rollout AU/JP Sept 30, 2026, KR/TR/ZA Dec 31, 2026, Rest of World Sept 30, 202710. | \[Google Play Help: Lower Service Fees\](https://support.google.com/googleplay/android-developer/answer/16954621?hl=en) |

### **New Decision Rules and Quantitative Thresholds (Drop-In Patch)**

Paste the following routing and release-gate rules into ORCHESTRATOR.md:

  - **Rule ORCH-01 (Pre-Launch Store Eligibility Gate):** Block all SKILL\_04 paid UA launches until store compliance passes. On iOS, verify StoreKit 2 adoption (StoreKit 1 deprecated at WWDC 2024), valid PrivacyInfo.xcprivacy, and Guideline 5.1.2(i) explicit consent UI whenever sending user data to external AI models19. On Android, verify targetSdkVersion \>= 36, Play Billing Library \>= 8.0.0 (minimum plugin floors: Flutter in\_app\_purchase\_android \>= 0.5.0, react-native-iap \>= 14.0.0, Unity IAP \>= 4.15.1, RevenueCat \>= 9.0.0), Play Console developer verification registration, and—for personal accounts—a **20–25 real-device tester buffer** on the Closed Testing track (never Internal Testing) to guarantee **≥12 continuously opted-in testers for 14 calendar days**19.
  - **Rule ORCH-02 (Measurement Change-Log First Diagnostic):** Before SKILL\_04 or SKILL\_06 cuts spend following a sudden ROAS or install drop, check the global Measurement Change Log and reconcile against Store + Subscription backend revenue17. Prohibit direct year-over-year comparisons between pre-January 12, 2026 Meta data (7d/28d view) or pre-March 2026 Meta click data and late-2026 reports without restating both periods on matching windows17.
  - **Rule ORCH-03 (Jurisdiction-Aware Monetization Routing):** Route legal and billing rules strictly by **consumer location**, not corporate domicile3. For US iOS external checkout links (currently 0% commission), implement external-purchase event logging and a configurable fee flag so any court-approved "reasonable commission" can be activated without binary refactoring32. For EU apps, disable external payment links in the Kids category, enforce parental gates for users under 18, and note that EU payment-option selections carry a 12-month lock-in period9.
  - **Rule ORCH-04 (API Deprecation & SDK Privacy Watchlist):** Flag any Apple Ads script still calling the legacy Campaign Management API as **P0 Critical** to migrate to the **Apple Ads Platform API** before its **January 26, 2027** sunset17. Audit Meta SDK Automatic App Event Logging (updated November 2, 2026) in health, finance, or sensitive apps to prevent default logging of screen titles and deep links17.

### **New Gap-Fill Sources Found**

  - **Official Apple EU Terms (Aug 18, 2026):** [Apple Announces Changes for Apps in the European Union](https://www.apple.com/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union/)9
  - **Official Google Play Fee Schedule (2026):** [Understanding Google Play's Lower Service Fees](https://support.google.com/googleplay/android-developer/answer/16954621?hl=en)10
  - **Official Google Play Billing Deprecation Schedule:** [Google Play Billing Library Version Deprecation FAQ](https://developer.android.com/google/play/billing/deprecation-faq)25
  - **Official Google Play Integrity Updates:** [Stronger Threat Detection with the Play Integrity API](https://developer.android.com/blog/posts/stronger-threat-detection-simpler-integration-protect-your-growth-with-the-play-integrity-api)28
  - **Official Q2 2026 Google Play Policy & Tooling Digest:** [Google Play — The Latest (Q2 2026)](https://google.play/the-latest/2026-q2/)27
  - **2026 Attribution Breaking Changes Log:** [Airbridge — The 2026 App Attribution Timeline](https://www.airbridge.io/en/blog/app-attribution-2026-changes)17

## **SKILL\_01: Market & Competitor Intelligence**

Competitive research in 2026 operates in a maturing market where App Radar's 2026 industry roundup estimates 1.96 million apps on iOS, 1.76 million on Google Play, and global consumer app spend tracking toward $233 billion—rewarding revenue-per-user positioning over raw install volume16. To keep pace with conversational discovery and freemium willingness-to-pay (WTP) dynamics, SKILL\_01 must integrate **Multi-LLM Recommendation Visibility Auditing** and **Expectation-Confirmation Review Text Mining**16.

### **Verified Corrections and Updates**

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Item in Draft / Catalog (09-app-marketing-videos-and-papers.md)\*\* | \*\*Issue Identified\*\* | \*\*Verified Correction & Primary URL\*\* |
| \*\*Motger et al. (arXiv:2510.18364)\*\* | Catalog cites v1 (Oct 21, 2025) and summarizes factors narrowly as ratings, downloads, and review sentiment16. | \*\*Updated Sept 19, 2026 (v2):\*\* Evaluated 5 commercial LLMs × 16 features × 10 runs (k=20, 800 queries), filtering 5,065 raw criteria into \*\*16 generalizable LLM ranking criteria\*\* that align only \*partially\* with 23 standard ASO signals. Top-ranked recommendations remain relatively consistent across runs, but \*\*variability rises sharply with ranking depth and query specificity\*\*, and LLMs risk surfacing hallucinated or obsolete apps38. URL: \[arXiv:2510.18364v2\](https://arxiv.org/abs/2510.18364) |
| \*\*Çelik, Balcıoğlu & Altındağ (64,372-Review Text Mining)\*\* | Catalog lists date as "ResearchGate (Sep 2026)"16. | Peer-reviewed Gold Open Access publication date is \*\*2025\*\* in \*International Journal of E-Services and Mobile Applications (IJESMA)\*, Vol. 17(1), pp. 1–38. Stratified across 50 Google Play apps (5 service sectors × 10 apps), grounded in Expectation-Confirmation Theory (ECT) and Technology Acceptance Model (TAM): positive functionality and UX sentiment associate with higher WTP mentions, trust/security is critical in banking and e-commerce, and technical defects generate negative sentiment that suppresses WTP39. URL: \[IJESMA DOI 10.4018/IJESMA.396957\](https://www.igi-global.com/article/analyzing-global-user-sentiments-on-freemium-mobile-app-subscriptions/396957) |
| \*\*ASO Tool Accuracy\*\* | Treating single-vendor keyword volume scores as ground truth | App Masters' empirical benchmark on a newly launched app comparing MobileAction, AppTweak, App Radar, and Astro revealed meaningful estimation variance; cross-check ASO estimates against Apple Ads Search Match query reports and free-tier signals (Google Trends, AppFollow, FoxData, Google Keyword Planner)16. |
| \*\*Web/Social Signals in AI App Search\*\* | Treating off-store reviews and social channels as irrelevant to app discovery | \*\*Dec 1, 2026:\*\* Google Search Console rolled out click and CTR reporting for AI Overviews and AI Mode alongside verified cross-property reporting for YouTube, Instagram, TikTok, and X—reinforcing that independent reviews and external social properties directly inform how AI search surfaces apps46. |

### **New Decision Rules and Quantitative Thresholds (Drop-In Patch)**

Paste these workflows directly into SKILL\_01:

  - **Rule MKT-01 (Multi-LLM Discovery Visibility Audit — GEO for Apps):** Quarterly and prior to any positioning overhaul, run a standardized conversational prompt audit across 3–5 commercial LLMs (ChatGPT, Claude, Gemini, Perplexity, and Google Play Ask Play) using natural-language, constraint-laden queries (e.g., *"offline PDF editor without subscription"*, *"habit tracker for ADHD"*). Adapt the Motger et al. empirical protocol (k=20 list depth, **10 independent runs per query**—or an operational minimum of 5 runs for rapid checks) to account for stochastic depth variability38. Record (1) top-5 vs. top-20 inclusion share, (2) cited capability or pricing differentiators, and (3) hallucinated or outdated complaints that must be corrected in store descriptions and third-party web reviews15.
  - **Rule MKT-02 (Structured Review-Sentiment WTP Text Mining):** For each target category, sample a stratified corpus across top competitors (benchmarking against Çelik et al.'s \~1,287 reviews per app across 50 apps, or the largest recent 1★–5★ review dump available via store APIs) and classify every review along the five ECT/TAM dimensions: (1) *Core Functionality & Perceived Value*, (2) *UX/Ease of Use*, (3) *Pricing Fairness & Subscription Trust*, (4) *Security/Privacy Trust* (mandatory P0 weight in Finance, Banking, Health, and E-commerce), and (5) *Technical Defects*16. Flag high-revenue incumbents exhibiting concentrated negative-sentiment clusters around pricing fairness or unresolved bugs as primary conquest targets, and export verbatim positive WTP phrasing directly into SKILL\_02 screenshot captions and SKILL\_04 ad briefs16.
  - **Rule MKT-03 (Budget-Tier Intelligence Stack):** When budget\_tier == organic\_zero, execute keyword and VoC discovery exclusively through the verified zero-cost stack (Google Trends, Google Keyword Planner, AppFollow free tier, FoxData) paired with Claude clustering to isolate 6–10 overlooked long-tail keyword wedges16. Prioritize niches with strong revenue-per-install and monetization depth over high-download, low-ARPU categories16.

### **New Gap-Fill Sources Found**

  - **LLM App Recommendation Study (v2, Sept 19, 2026):** Motger, Q., Franch, X., Gervasi, V., & Marco, J. — [Evaluating LLM-Based Mobile App Recommendations: An Empirical Study (arXiv:2510.18364v2)](https://arxiv.org/abs/2510.18364)41
  - **Freemium Review Text Mining (Gold OA, 2025):** Çelik, A. A., Balcıoğlu, Y. S., & Altındağ, E. — [Analyzing Global User Sentiments on Freemium Mobile App Subscriptions (IJESMA)](https://www.igi-global.com/article/analyzing-global-user-sentiments-on-freemium-mobile-app-subscriptions/396957)43
  - **Google Search Console AI Overviews & Cross-Platform Reporting (Dec 1, 2026):** [TechRepublic — Google Reveals AI Overviews and AI Mode Clicks](https://www.techrepublic.com/article/news-google-play-october-2026-update-features/)46

## **SKILL\_02: App Store Optimization & Store CRO**

App Store Optimization in late 2026 has split into two distinct technical disciplines: **precision character budgeting, AI-readable screenshot captions, and 70 intent-matched CPPs on iOS** versus **semantic capability blocks, conversational Ask Play extraction, AI review summaries, and battery/stability vitals hygiene on Google Play**13.

### **Verified Corrections and Updates**

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Draft / Industry Claim\*\* | \*\*Verification Audit (2025–2026)\*\* | \*\*Corrected Specification & Primary URL\*\* |
| \*\*"Apple OCR ranks screenshot captions independently"\*\* | \*\*Overstated.\*\* A controlled 64-phrase test by ConsultMyApp across 8 leading apps (reported by AppScreenshotStudio) found \*\*36 of 64 phrases did not rank\*\*, 27 were explained by existing text metadata, and only 1 was an unexplained anomaly50. | Apple's June 6, 2025 AI-based text detection (Vision minimumTextHeight floor = 5% of image height) \*\*reinforces Phase 1 metadata eligibility\*\* (Title 30 chars, Subtitle 30 chars, Keyword field 100 bytes) rather than rescuing missing metadata45. URL: \[AppScreenshotStudio 2026 Analysis\](https://appscreenshotstudio.com/blog/how-apple-ocr-indexes-app-store-screenshot-text-2026) |
| \*\*Apple Custom Product Pages (CPP) cap = 35; paid-only\*\* | \*\*Outdated.\*\* Expanded \*\*October 28–29, 2025\*\*51. | Up to \*\*70 CPPs per app\*\*, with \*\*organic keyword assignment\*\* enabled on CPPs51. AppTweak's July 2026 benchmark (\\\~2,800 US advertisers) reported CPPs lifted tap-to-install CR by \*\*+3.2 percentage points for apps (58.7% vs. 55.5%)\*\* and \*\*+2.8 percentage points for games (56.8% vs. 54.0%)\*\*, even though 61% of apps and 74% of games run zero CPPs53. In-App Events also expanded to \*\*10 published / 15 approved\*\*51. URL: \[AppTweak 2026 Benchmarks Report\](https://www.apptweak.com/en/aso-blog/aso-app-store-trends-benchmarks-report) |
| \*\*Google Play ASO = keyword repetition in long description\*\* | \*\*Obsolete.\*\* Semantic and conversational AI discovery now dominate15. | Google Play applies skip-gram semantic analysis to descriptions, surfaced \*\*AI Review Summaries\*\* (Oct–Nov 2025), and launched \*\*Ask Play\*\*, \*\*Ask Play Highlights\*\*, \*\*Play in Gemini\*\*, and \*\*side-by-side AI comparison cards\*\* (I/O May 2026; rolled out Oct 13, 2026) comparing capabilities, subscription tiers, offline support, and recurring user review themes14. URL: \[ASOHot — Ask Play ASO Guide (Oct 2026)\](https://www.asohot.com/blog/google-play-ai-search/) |
| \*\*Android Vitals only penalizes Crashes & ANRs\*\* | \*\*Outdated as of March 1, 2026.\*\* | Core vitals impacting Google Play discoverability and triggering public store-listing warnings now include \*\*Excessive Partial Wake Locks\*\* (\\\>2 cumulative non-exempt hours in 24h across \*\*\\\>5% of sessions\*\* over 28 days—enforcement began \*\*March 1, 2026\*\*), \*\*Memory Usage (Anonymous RSS + Swap)\*\*, and \*\*Bitmap Memory Usage\*\*, alongside User-Perceived Crash Rate (\*\*1.09%\*\* overall / \*\*8%\*\* per phone model) and ANR Rate (\*\*0.47%\*\* overall / \*\*8%\*\* per phone model)13. URL: \[Android Developers Blog — Wake Locks\](https://android-developers.googleblog.com/2025/11/raising-bar-on-battery-performance.html) |
| \*\*iOS Review Prompt API = SKStoreReviewController\*\* | \*\*Deprecated in iOS 18\*\*57. | Use StoreKit's AppStore.requestReview(in:) / RequestReviewAction (hard system limit: \*\*3 displays / 365 days\*\*; Apple recommends 1–2 weeks between calls). Google Play uses ReviewManager (unpublished time-bound quota; recent ratings carry higher weight; no manual rating reset)57. Both platforms \*\*strictly ban review gating\*\* (e.g., \*"Do you like the app?"\* pre-prompts) and incentivized reviews45. URL: \[JohnnyBytes Store Rating Rules\](https://www.johnnybytes.com/en/blog/improve-your-app-rating) |
| \*\*Cross-store conversion benchmarking\*\* | Comparing iOS CVR directly to Android CVR | AppTweak's 2025 US cross-category averages are \*\*8.56% on the App Store\*\* vs. \*\*16.15% on Google Play\*\*, largely due to differing page-view definitions (and iOS redownloads allowing \\\>100% conversion); benchmark strictly within each store52. |

### **New Decision Rules and Quantitative Thresholds (Drop-In Patch)**

Paste these specifications into SKILL\_02:

  - **Rule ASO-01 (iOS Screenshot AI Caption Formatting & Zero-Duplicate Metadata):** Render screenshot benefit captions at **≥16pt (ideally 18–24pt and ≥5% of image height)** in high-contrast standard sans-serif fonts (San Francisco, Helvetica, Arial), placed cleanly in the **top or bottom third** outside UI overlays50. Strip all duplicate words across iOS Title (30 chars), Subtitle (30 chars), and Keyword field (100 bytes, comma-separated, zero spaces after commas)45.
  - **Rule ASO-02 (Google Play Ask Play Capability Blocks & Review-Theme Defense):** Structure the top section of the Google Play full description—before narrative marketing copy—into factual **Capability Blocks** explicitly stating target users, core functions, offline support, and free-tier vs. paid limits15. Audit Google Play AI Review Summaries weekly; escalate any recurring defect or cancellation complaint to P0 engineering because Ask Play comparison cards display consensus complaints before users tap your listing15.
  - **Rule ASO-03 (Apple Intelligence OS-Level Discovery):** On iOS 18–26, expose core in-app actions and entities through **App Intents**, the **View Annotations API**, and **Visual Intelligence** integrations so Siri and Apple Intelligence surface your app conversationally across system surfaces58.
  - **Rule ASO-04 (Apple PPO vs. Google Play Store Listing Experiments):** Enforce platform-specific experimentation rules summarized below:

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Experiment Parameter\*\* | \*\*Apple Product Page Optimization (PPO)\*\* | \*\*Google Play Store Listing Experiments\*\* |
| \*\*Max Treatments\*\* | Up to \*\*3\*\* treatments vs. default51 | Multiple variants (isolate 1 variable per test)45 |
| \*\*Duration Limit\*\* | Hard cap of \*\*90 days\*\*60 | No fixed clock; run until statistical significance61 |
| \*\*Rollout Confidence Gate\*\* | \*\*≥90% confidence\*\*60 | \*\*≥90% confidence\*\*61 |
| \*\*Binary Dependency\*\* | Screenshots/previews need review only; \*\*alternate icons must ship in binary\*\*60 | Store-side assets only; no binary update required60 |
| \*\*Intent Segmentation\*\* | Up to \*\*70 CPPs\*\* (organic keywords + Apple Ads)51 | Up to \*\*50 CSLs\*\* (by country, URL, keyword, user state, Google Ads campaign)52 |

  - **Rule ASO-05 ("Win Moment" Review Prompting & Rating Floor):** Treat **4.0★** as a hard survival floor and **4.6★** as an editorial featuring target. AppTweak's 2026 report notes that among top 1,000 US apps, 4-star apps rank for 4.4 top-10 keywords vs. 1.3 for 1-star apps (3.4×—a correlational link that partly reflects app maturity), while **95% of featured iOS apps** (65% at ≥4.6★) and **96% of featured Play apps** sit at ≥4.0★53. Call AppStore.requestReview(in:) or Play ReviewManager **only after a completed user "win moment"** (e.g., finished task, streak milestone, or export)—never on app launch—and never insert an opinion-gating modal ahead of the native prompt16.
  - **Rule ASO-06 (Android Vitals Weekly Visibility Gate):** Monitor the 28-day rolling Android Vitals dashboard weekly (remembering Android Vitals measures per-DAU rates, which read higher than per-session Crashlytics rates)55. Trigger immediate P0 fixes if metrics approach **1.09% overall / 8% per-phone crash rate**, **0.47% overall / 8% per-phone ANR rate**, **\>5% sessions with \>2h non-exempt partial wake locks** (debug any wake lock tag with P90/P99 \>60 minutes), or apps \>10 MB DEX falling below the **25% optimization/obfuscation/shrinking threshold**13.

### **New Gap-Fill Sources Found**

  - **Official Google Play Wake Lock Thresholds (Nov 2025 / Enforced Mar 2026):** [Android Developers Blog — Excessive Partial Wake Locks](https://android-developers.googleblog.com/2025/11/raising-bar-on-battery-performance.html) & [Android Vitals Official Documentation](https://developer.android.com/google/play/vitals)13
  - **Official Apple Intelligence App Intents & Visual Intelligence:** [Apple Developer — Apple Intelligence](https://developer.apple.com/apple-intelligence/)58
  - **Google Play Ask Play & AI Discovery (Oct 2026):** [Google Support Release Notes (Oct 12, 2026)](https://support.google.com/product-documentation/answer/14343500?hl=en), [TechXMedia — Ask Play & Play in Gemini](https://techxmedia.com/en/google-play-adds-personal-apps-and-smarter-discovery/), and [ASOHot — Ask Play ASO Guide](https://www.asohot.com/blog/google-play-ai-search/)14
  - **App Store Product Page 2026 Spec Changes (70 CPPs / In-App Events):** [Blake Crosley — App Store Product Page Marketing 2026](https://blakecrosley.com/blog/app-store-product-page-marketing-2026)51

## **SKILL\_03: Organic Growth Engine**

With 557,000 new iOS apps launched in 2025 alone (per App Radar's 2026 ASO guide)37, zero-budget customer acquisition depends on combining low-competition ASO wedges with repeatable **short-form UGC creator engines** (TikTok, Instagram Reels, YouTube Shorts) that capture Superwall's reported 50%–80% organic profit margins before graduating proven concepts into paid UA16.

### **Verified Corrections and Updates**

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Draft / Industry Assumption\*\* | \*\*Empirical & Practitioner Audit (2025–2026)\*\* | \*\*Corrected Guidance & Source\*\* |
| \*\*"Boost viral organic TikToks directly as paid ads unchanged"\*\* | \*\*Refined by Marcus Burke (Superwall):\*\* Organic virality rewards broad, non-salesy storytelling, whereas paid ads that conceal the product create a jarring App Store click-through and depress install conversion rate48. | Retain the \*\*native visual feel\*\* of winning organic clips, but inject an explicit \*\*App Store priming cue\*\* (\*"we made this app"\* or a brief over-the-shoulder UI demo) before graduating the concept to SKILL\\\_04 paid budgets48. URL: \[Marcus Burke Playbook Summary\](https://usecaddie.app/growth/people/marcus-burke) |
| \*\*"Polished studio brand explainers beat raw UGC on short-form feeds"\*\* | \*\*Contradicted by 2025–2026 empirical literature.\*\* Multiple short-form video studies and a July 2025 Zenodo systematic review (20+ Web of Science/Scopus papers) find that \*\*parasocial relatability, authentic personal narratives, and multisensory emotional storytelling\*\* outperform polished brand ads on trust and purchase intention, though repeated exposure triggers \*\*creative fatigue\*\*16. | Anchor SKILL\\\_03 creative briefs in first-person relatable pain scenarios and authentic creator delivery rather than glossy studio explainers, rotating distinct angles proactively to stay ahead of feed fatigue16. URL: \[Zenodo Systematic Review (Jul 2025)\](https://zenodo.org/records/16732145/files/A%20Study%20of%20Social%20Media%20Reels%20as%20a%20Tool%20for%20Integrated%20Marketing%20Communication.pdf?download=1) |
| \*\*Android organic video confined inside Google Play\*\* | \*\*Expanded October 28, 2026.\*\* | Google Play enabled \*\*Play Shorts sharing outside Android\*\* (playable on iOS and web), and \*\*Ask Play\*\* now embeds \*\*timestamped video answers\*\* directly in AI app discovery results—creating an organic video distribution wedge for Android apps46. URL: \[TechRepublic Oct 2026 Play Update\](https://www.techrepublic.com/article/news-google-play-october-2026-update-features/) |

(Evidence Calibration Note: Peer-reviewed literature strongly supports the psychological mechanisms of parasocial relatability, multisensory trust, and creative fatigue in short-form video16; however, exact organic-to-paid view or engagement graduation cutoffs derive from practitioner frameworks—Superwall and App Masters—rather than controlled peer-reviewed experiments16.)

### **New Decision Rules and Quantitative Thresholds (Drop-In Patch)**

Paste these rules into SKILL\_03:

  - **Rule ORG-01 (Parasocial Relatability & Format-Matched Briefs):** Build every short-form UGC brief around three empirical pillars: (1) **Self-Labeling Pain Hook** in the opening 2 seconds using raw community phrasing from SKILL\_01 Reddit/review mining, (2) **Parasocial Authenticity** (first-person voice, raw handheld framing, relatable persona), and (3) **Multisensory Proof** combining audio narrative with clear visual cues16. Match runtime to destination channel: **\~10s–15s** raw UGC or text-wall story hooks for Reels/Meta feeds, and **30s–60s** problem-to-solution UGC demos when cross-posting to YouTube Shorts and Google UAC48.
  - **Rule ORG-02 (Three-Gate Organic-to-Paid Graduation Protocol):** Because organic view spikes do not guarantee paid conversion, graduate an organic concept to SKILL\_04 only after passing three operational gates (practitioner heuristics): (1) statistically clear outlier organic reach vs. account baseline (or positive signal from a **$10/day micro-budget validation test** per App Masters' 0–10K framework16), (2) high intent-to-action comment density (*"what app is this?"*, *"link?"*) rather than pure entertainment reactions, and (3) creation of a paid-ready variant containing an **explicit App Store priming bridge** (*"we built an app for this"* / brief UI flash)16.
  - **Rule ORG-03 (Proactive Fatigue Rotation):** Counter short-form habituation identified in the 2025 Reels systematic review by shipping genuinely new narrative scenarios, personas, or pain triggers weekly instead of recycling identical visuals with minor caption edits16.
  - **Rule ORG-04 (Zero-Budget Distribution Sequence):** When budget\_tier == organic\_zero, execute channels in order of margin and compounding lift: (1) long-tail ASO + 6–8 core keyword clusters + iPad/secondary-locale wedges (SKILL\_02), (2) creator seeding and founder-led TikTok/Reels UGC, (3) cross-platform shareable Play Shorts and concise YouTube feature demos (feeding Google Ask Play video citations and Search Console AI Overviews), and (4) referral loops wired through post-FDL Universal/App Links (SKILL\_06)16.

### **New Gap-Fill Sources Found**

  - **Multisensory Short-Form Video Trust & Engagement (2025–2026):** [Exploring User Engagement Behavior with Short-Form Video Advertising: A Visual-Audio Perspective (ResearchGate)](https://www.researchgate.net/publication/386378356_Exploring_user_engagement_behavior_with_short-form_video_advertising_on_short-form_video_platforms_a_visual-audio_perspective)65
  - **Parasocial Interaction & Source Credibility in Short-Form Feeds:** [MDPI JTAER — Parasocial Interaction & Source Credibility](https://www.mdpi.com/0718-1876/20/2/94) & [Wageningen University Repository — Parasocial Influencer Mechanics](https://edepot.wur.nl/708477)66
  - **Creator Engine Scaling Playbooks (2026):** [The Superwall Podcast — Marcus Burke & 2026 UGC Scaling Catalog](https://www.listennotes.com/podcasts/the-superwall/marcus-burke-how-to-build-a-fOF7gmGUSy9/)67

## **SKILL\_04: Paid User Acquisition & Creative Testing**

Every major paid acquisition channel shifted architecture in 2025–2026: **Apple Ads** expanded search inventory while stripping demographic attribution6; **Meta** consolidated delivery under Andromeda retrieval, GEM ranking, and Value Rules while eliminating manual ad-set placement exclusions20; **Google App Campaigns (UAC)** enforced stricter conversion-volume floors and full-budget pacing on target bidding75; and **TikTok** pushed Smart+ automated campaigns77.

Because U.S. Apple Ads CPIs span a 20× range across categories—from **$1.33 in Shopping** and **$2.91 in Education** to **$9.65 in Finance** and **$26.70 in Sports** (AppTweak August 2026 benchmark of 2025 campaign data)73—evaluating paid UA on CPI or Day-7 ROAS alone distorts subscription decisions. AppsFlyer's *State of App Monetization 2026* (covering January 2025–March 2026) found that only **52% of Day-60 subscription revenue arrives by Day 7**, leaving 48% to accrue in weeks two through eight78. Planning anchors from Admiral Media's 2026 mobile benchmarks (explicitly labeled as target ranges, not universal observed medians) set subscription ROAS targets at **15%–30% at D7, 40%–70% at D30, and 70%–110% at D90**78. On the structural side, Ruofan Yang's panel study (*Finance & Economics*, December 2025) shows that under ATT constraints, high-retention subscription and freemium/IAP apps convert ad spend into persistent organic ranking and market-share gains, whereas hyper-casual games experience short-lived spikes—with Apple Ads stabilizing baseline market share compared to external paid media79.

### **Verified Corrections and Updates**

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Channel\*\* | \*\*Outdated Rule / Assumption\*\* | \*\*Verified 2025–2026 Reality & Date\*\* | \*\*Primary / Authoritative URL\*\* |
| \*\*Apple Ads (AdServices)\*\* | Age/gender filters refine targeting safely | \*\*CRITICAL BREAKING CHANGE (Sept 1, 2026):\*\* Apple AdServices returns { "attribution": false } for campaigns/ad groups using age or gender targeting (Apple's changelog says campaigns; Apple's help doc and Singular specify ad-group level)—making paid installs appear organic6. Search Engine Land additionally estimates age/gender filters exclude \*\*\\\~78% of iOS 17+ search volume\*\* (users with Personalized Ads OFF)81. | \[Apple AdServices Changelog\](https://developer.apple.com/documentation/adservices/changelog) & \[Qonversion Sept 2026 Audit\](https://qonversion.io/blog/apple-ads-attribution-age-gender-2026) |
| \*\*Apple Ads (Inventory & APIs)\*\* | Single ad slot; Campaign Management API only | \*\*Mar 3, 2026:\*\* Additional search-result ad slots launched automatically (Discovery impressions \*\*+44.9%\*\*, installs \*\*+35.8%\*\* over 28 days)73. \*\*Feb 2026:\*\* Maximize Conversions added (API 5.5). \*\*Aug 2026:\*\* Platform API replaced Campaign Management API (hard sunset \*\*Jan 26, 2027\*\*). \*\*Dec 2026:\*\* Low Volume Search Term Query endpoint added17. | \[AppTweak Search Expansion\](https://www.apptweak.com/en/aso-blog/apple-ads-search-results-are-expanding) & \[Airbridge 2026 Timeline\](https://www.airbridge.io/en/blog/app-attribution-2026-changes) |
| \*\*Meta Ads (Delivery & Controls)\*\* | Manual vs. Advantage+ toggle; 6-ad cap; ad-set placement exclusions | \*\*Feb 2025–Fall 2026:\*\* Advantage+ became a campaign \*state\*, not a toggle; \*\*July 29, 2026\*\* (Marketing API v26.0) locked legacy Advantage+ shopping/app campaigns from edits; \*\*Fall 2026\*\* phased out ad-set placement exclusions for App Promotion/Sales (use account-level blocks + placement Value Rules); the 6-ad cap vanished as \*\*Andromeda + GEM + GenRecs\*\* favor 15–25 distinct concepts20. (Calibration caveat: Meta's claimed +18.9% GEM conversion lift is platform-reported with no independent baseline, while Meta's Q3 2026 average price per ad rose +14% YoY74.) | \[Raay Creative 2026 Meta Playbook\](https://raaycreative.com/insights/meta-ads-playbook-2026) & \[UPP.ai GEM/Andromeda Breakdown\](https://upp.ai/resources/blog/meta-algorithm-update-2026) |
| \*\*Meta Ads (Attribution Windows)\*\* | 7d click / 7d or 28d view standard | \*\*Jan 12, 2026:\*\* 7d and 28d view windows removed from Ads Insights API (1d view remains). \*\*Mar 2026:\*\* Click-through counts \*\*link clicks only\*\*; other interactions moved to \*\*1d engage-through\*\* (new default: 7d click / 1d engage-through / 1d view)17. | \[Airbridge Attribution vs. Performance\](https://www.airbridge.io/en/blog/attribution-change-vs-performance-change) |
| \*\*Meta Value Rules\*\* | Limited beta; edits reset learning | \*\*Sept 30, 2025:\*\* 100% GA across all objectives; bid adjustments from \*\*-90% to +1,000%\*\*, up to \*\*6 rule sets × 10 rules\*\* (2 criteria in Ads Manager; 4 via API), \*\*first-match priority\*\*; attaching/detaching rule sets no longer resets learning75. | \[Wittelsbach Meta Value Rules Spec (Oct 2026)\](https://www.wittelsbach.ai/blog/what-are-meta-value-rules/) |
| \*\*Google UAC Bidding Behavior\*\* | Budget-limited tCPA/tROAS bids conservatively | \*\*Aug 17, 2026:\*\* Google Ads shifted budget-limited tCPA and tROAS campaigns to optimize toward spending the full daily budget instead of bidding conservatively75. | \[CloudAd Google Ads Update Note\](https://cloudad.tech/en/meta-ads-value-rules-guide/) |
| \*\*TikTok Smart+ App Campaigns\*\* | Manual ad-group targeting standard | TikTok Smart+ automates campaign setup and delivery; \*\*Target Cost per Result\*\* and \*\*Value Bidding\*\* are supported and recommended on Android77. \*(Evidence gap: independent 2026 benchmarks for TikTok Smart+ iOS SKAN/AAK ROAS were not available in public sources; validate via holdout testing prior to scaling.)\* | \[TikTok Smart+ Best Practices\](https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-app-campaigns) |
| \*\*Yang ATT Market Share Citation\*\* | Catalog lists "ResearchGate (Nov 2026)"16 | Published \*\*December 19, 2025\*\* in \*Finance & Economics\*, DOI 10.61173/frpe8q7080. | \[Semantic Scholar / Dean & Francis\](https://www.semanticscholar.org/paper/Advertising%2C-Monetization%2C-and-Market-Share-under-Yang/467a8d9df4907631669e42e32156cd8e4d75fe92) |

### **New Decision Rules and Quantitative Thresholds (Drop-In Patch)**

Paste these rules into SKILL\_04:

  - **Rule UA-01 (Apple Ads 4-Campaign + SKAG Hygiene & Sept 2026 Lock):** Structure Apple Ads into 4 campaigns (Brand, Category/Generic, Competitor, and Discovery \[Broad + Search Match\]) with exact-match cross-negatives in Discovery16. For top high-volume keywords, isolate into **Single-Keyword Ad Groups (SKAGs)** with cross-negatives to push installs-per-mille (IPM) past Apple's relevance threshold so impression share scales without bidding up CPT92. **Hard Guardrail:** Leave Age = All and Gender = All on every measurable ad group (recreate any required demographic test inside a dedicated unattributed campaign), verify every audience exceeds the **5,000-customer serving floor**, and pair priority ad groups with intent-matched **CPPs** (+3.2pp CR lift)7.
  - **Rule UA-02 (Ashley Black Google UAC Troubleshooting & Signal Matrix):** Never run Google UAC hands-off—**falling CPMs are a diagnostic red flag** often indicating Google shifted delivery into lower-intent Display placements rather than true efficiency gains93. Enforce the operational parameters below before scaling UAC:

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*UAC Lever\*\* | \*\*Verified Threshold / Rule\*\* | \*\*Operational Fallback / Guardrail\*\* |
| \*\*Event Volume Gate\*\* | \*\*≥10 distinct users/day\*\* (300/30d) minimum for tCPA/tROAS (30–50+/day ideal)76 | If purchases \\\<10/day, step up funnel (trial\\\_started + purchase composite or D1 retention) or merge GDP-similar geos16 |
| \*\*Daily Budget Floor\*\* | \*\*200–\*\*\*\*300/day Android\*\*; \*\*\\\~$500/day iOS\*\* (or \*\*≥50× tCPI\*\*, \*\*≥10× tCPA\*\*, \*\*≥15× engagement tCPA\*\*)62 | Expect noisy, extended learning periods if running below floor; note daily spend can spike up to 2× daily cap76 |
| \*\*Launch Bid & Scaling\*\* | Start tCPI/tCPA \*\*1.2×–1.5× above target\*\*; wait \*\*≥7 days\*\* (2–3 weeks for trend stability)62 | Never change budgets or target bids by \*\*\\\>20% every 48–72 hours\*\* to avoid destabilizing algorithmic bidding93 |
| \*\*Creative & Placement Mix\*\* | Separate distinct concepts into \*\*themed ad groups\*\* (no native A/B test); \*\*80% landscape / 20% portrait-square\*\* images on Android + 30–60s UGC videos across all 3 ratios69 | View-Through Conversion (VTC) bidding is \*\*Android-only\*\*; audit network splits weekly and prune weak asset clusters62 |

  - **Rule UA-03 (Marcus Burke Meta Advantage+ Creative + Reddit/Claude Copy Pipeline):** Consolidate Meta into **1 primary Advantage+ campaign + 1 fixed-budget testing campaign** per platform/country tier, maintaining **15–25 genuinely distinct creative concepts** across motivators, personas, and formats (retaining static images alongside \<15s raw UGC, \~10s text-wall scenario hooks, demos, and carousels, and testing one-sentence vs. long-form copy)48. Before writing briefs, run Burke's **Reddit + Claude research pipeline**: ingest **10–20 high-engagement Reddit threads** plus app reviews into Claude with one context file per sub-audience to extract self-labeling pain language, then include an **explicit App Store priming cue** (*"we made this app"* / UI preview) so clicks convert on the store48. Batch new concepts weekly, judge after **72 hours to 7 days**, and iterate winning concepts with 3–5 fresh hooks (scaling durable winners across hundreds of scene/copy variants)48.
  - **Rule UA-04 (Meta Value Rules for Subscription Trial-to-Paid Gaps):** Activate Meta Value Rules only after reaching **≥50 purchase/subscription events per 7 days** (per vendor implementation guidance) and confirming real cohort LTV or trial-to-paid disparities across age, gender, OS, location, or placement97. **Lead with bid decreases (-20% to -50%)** on low-LTV segments before testing bid increases (+20% to +60%), since increases raise CPM immediately98. Place the most specific rule first (first-match precedence), test one dimension per week, and allow **7–14 days** to evaluate segment ROAS—pausing any rule that inflates overall CPA \>30% without net ROAS gain within 21 days86.
  - **Rule UA-05 (ATT Share-of-Voice Persistence & Payback Alignment):** Per Yang (2025), concentrate sustained paid UA budgets on subscription and high-retention freemium apps, synchronizing spend bursts with product launches, In-App Events, and creator campaigns so paid velocity compounds organic store rank79. Anchor baseline iOS share with Apple Ads and evaluate subscription cohorts across D7/D30/D60 (accounting for the 48% of D60 revenue arriving after D778) to avoid unprofitable "bubble share"79.

### **New Gap-Fill Sources Found**

  - **AppTweak 2026 Apple Ads Category Benchmarks ($1B Spend, Aug 2026):** [Apple Ads Benchmarks 2026: CPT, CPI, CR & TTR](https://www.apptweak.com/en/aso-blog/apple-ads-benchmarks)73
  - **AppsFlyer & Snapchat 2026 Subscription ROAS & Lag Context:** [Snapchat for Business — 2026 App UA & Subscription ROAS Benchmarks](https://forbusiness.snapchat.com/tools/cpi-subscription-roas-benchmarks)78
  - **Google App Campaigns 2026 Technical Reference (Nov 2026):** [Spreadcast — Google App Campaigns Complete 2026 Guide](https://spreadcast.app/blog/google-app-campaigns)76
  - **Apple Ads SKAGs & IPM Invisible Wall (June 2026):** [Business of Apps — The Three Pillars of Apple Search Ads Success](https://www.businessofapps.com/insights/the-three-pillars-of-apple-search-ads-success/)92
  - **Meta Value Rules Technical Reference (Oct 2026):** [Wittelsbach — What Are Meta Value Rules?](https://www.wittelsbach.ai/blog/what-are-meta-value-rules/)86

## **SKILL\_05: Onboarding, Paywalls & Retention Optimization**

Subscription monetization in 2026 is shaped by two structural shifts: **Web2App acquisition funnels have crossed into mainstream adoption**—FunnelFox's *State of Web2App 2026* report estimates **82% of the top-100 grossing apps** run web funnels, up from 30% a year earlier100—while **cross-border consumer regulators now enforce dark-pattern and cancellation-parity rules regardless of where a developer is incorporated**3. Concurrently, Apple's October 2026 EU Unified Business Terms and Google Play's June 2026 fee unbundling overhauled the net-margin math of staying in-app versus routing users to external web checkouts9.

Two decisive unit-economics conclusions follow from these 2026 rates and retention curves. First, **on Google Play in the US, UK, and EEA, alternative in-app billing rarely pays off for small or mid-size subscription apps**: Google charges its 10% service fee on subscriptions and the first $1M whether you use Play Billing or an external processor, waiving only the **5% billing fee**11. Routing Android alt-billing through a 6%–7% Merchant-of-Record yields a 16%–17% all-in fee—higher than native Google Play Billing at 15%—so Android alt-billing only beats Play Billing when paired with raw card processing (\~3%, saving \~$20,000 per $1 million while adding sales-tax remittance overhead) or full off-Play Web2App acquisition11. Second, **Web2App paywalls follow different packaging laws than in-app paywalls**: FunnelFox's 2026 report finds **56.9% of web revenue is generated without a free trial**, with monthly (\~50%) and weekly (\~30%) plans carrying most revenue, while web refund rates sit below in-app medians (0.2% weekly, 1.8% monthly, 3.7% annual vs. Adapty's 2.6% weekly, 3.0%–3.5% monthly, and 4.2% annual in-app)100.

### **Verified Corrections and Updates**

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Draft / Catalog Claim\*\* | \*\*Verification Audit (2025–2026)\*\* | \*\*Verified Correction & Primary URL\*\* |
| \*\*"Comply with the 2025/2026 FTC Click-to-Cancel Rule"\*\* | \*\*INACCURATE — RULE VACATED.\*\* Many circulating 2025–2026 blogs and videos falsely assume the federal rule took effect2. | On \*\*July 8, 2025\*\*, the Eighth Circuit \*\*vacated the FTC's amended Negative Option ("Click-to-Cancel") Rule (16 C.F.R. § 425) in full\*\* on procedural grounds (\*Custom Communications, Inc. v. FTC\*, No. 24-3137)1. The FTC issued a new ANPRM on March 13, 2026 (comments closed April 13, 2026), with no replacement rule finalized105. \*\*However, strict enforcement continues\*\* under \*\*ROSCA\*\* (15 U.S.C. § 8403), \*\*FTC Act Section 5\*\* ($2.5B Amazon Prime settlement Sept 25, 2025; \*FTC v. Genesis Tech\* mobile subscription app action filed June 17, 2026), \*\*\\\~30 state auto-renewal laws\*\* (CA AB 2863 effective July 1, 2025; CO SB25-145; CT & VA effective July 1, 2026), and \*\*NYC's Click-to-Cancel Rule (6 RCNY §5-110, effective Oct 1, 2026, $525+ first-violation fine)\*\*2. URL: \[Mayer Brown Alert\](https://www.mayerbrown.com/en/insights/publications/2025/07/click-to-cancelled-eighth-circuit-vacates-federal-trade-commissions-revised-negative-option-rule) & \[FTC v. Amazon Docket\](https://www.ftc.gov/legal-library/browse/cases-proceedings/2123050-amazoncom-inc-rosca-ftc-v) |
| \*\*EU Subscription Compliance = GDPR + standard refund text\*\* | \*\*Outdated as of June 19, 2026.\*\* | \*\*Directive (EU) 2023/2673\*\* (adding \*\*Article 11a\*\* to Consumer Rights Directive 2011/83/EU) took effect \*\*June 19, 2026\*\* across EU online distance contracts (including web2app subscriptions): requires a continuously visible \*\*two-step electronic withdrawal function\*\* labelled \*"withdraw from contract here"\* → \*"confirm withdrawal"\* plus an automated timestamped confirmation on a durable medium5. URL: \[Weblineo EU Article 11a Spec\](https://weblineo.com/en/blog/eu-withdrawal-button-shopify) |
| \*\*Apple US In-App External Link Mechanics\*\* | Assuming embedded webviews or frictionless parity | External links must launch Safari / the user's default external browser (in-app WKWebView triggers rejection), cannot artificially degrade free functionality, and typically experience a \*\*20%–40% conversion drop\*\* relative to one-tap Apple IAP32. |
| \*\*Deng & Lambrecht (2022) & Homfeldt & Kähler (Oct 2026) Citations\*\* | Incomplete authors / upload dates in catalog16 | Verified journal citations: \*\*Deng, Lambrecht & Liu (2023)\*\*, \*Management Science\* 69(9):5018–5041109; \*\*Homfeldt & Kähler (July 2026)\*\*, \*IJMAT\* 2(2), DOI 10.51137/wrp.ijmat.898110. |

### **New Decision Rules and Quantitative Thresholds (Drop-In Patch)**

Paste these guardrails and economics rules into SKILL\_05:

  - **Rule MON-01 (2026 Cross-Border Dark-Pattern & Cancellation Compliance Matrix — In-App & Web2App):** Block deployment of any paywall, upsell, or web checkout flow that fails any guardrail below (enforced via ROSCA, FTC Section 5, CA AB 2863, NYC 6 RCNY §5-110, and EU Directive 2023/2673):

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Compliance Gate\*\* | \*\*Mandatory Requirement (In-App & Web2App)\*\* | \*\*Prohibited Dark Patterns\*\* |
| \*\*Pre-Billing Disclosure\*\* | Clearly state price, billing frequency, trial conversion deadline/cost, and cancel path \*before\* collecting payment credentials105 | Hidden renewal terms ("sneaking"), pre-checked add-ons, misleading reference pricing, or fake urgency timers16 |
| \*\*Express Informed Consent\*\* | Unambiguous opt-in button specifying the exact recurring commitment112 | Asymmetrical visual obstruction or confirmshaming copy (e.g., \*"No thanks, I like paying full price"\*)112 |
| \*\*Cancellation Parity (US/NYC)\*\* | Online or in-app self-serve cancellation matching sign-up ease; save offers permitted only alongside a direct cancel link2 | Phone-only cancellation, mandatory exit questionnaires, or multi-screen retention mazes3 |
| \*\*EU Withdrawal Button (Web2App)\*\* | Permanently accessible "withdraw from contract here" button → "confirm withdrawal" step + immediate timestamped email receipt during the 14-day withdrawal window5 | Substituting a generic contact form or burying withdrawal behind email support108 |

  - **Rule MON-02 (Web2App vs. In-App Monetization Routing):** Deploy a **Web2App quiz/onboarding funnel** (e.g., RevenueCat Funnels or FunnelFox) when high paid-social CPAs require higher web-level attribution and upfront cash flow (such as Adapty's practitioner case turning a $55 Meta CPA profitable via quiz personalization and Tier-2 geo testing16)—benchmarking against FunnelFox's 2026 industry estimates of \~3% paid-click-to-subscriber conversion (vs. \~1.5% store path) and 1.5×–2× 12-month LTV100. On web checkouts, test **no-trial monthly and weekly introductory plans** first (56.9% of web revenue is non-trial) rather than assuming iOS annual-with-trial defaults transfer100. Retain **native IAP** as primary when annual proceeds sit under $1M (15% Apple SBP / 15% Google Play) and conversion velocity outweighs margin, since diverting existing in-app users to external web checkout typically cuts conversion **20%–40%**11.
  - **Rule MON-03 (Freemium Spillover, Satiation & Power-Law Tiering):** Per Deng, Lambrecht & Liu (2023) and Liu, Au & Choi (2014), free-tier *review quality* drives paid conversion—never cripple the free experience so severely that ratings fall below 4.0★16. Calibrate free-tier gates at the **Sampling-vs.-Satiation boundary**: deliver enough core value to remove product uncertainty while capping depth before satiation sets in16. Capture power-law IAP spenders (arXiv:1701.07411: top 1% of spenders account for 59% of IAP revenue16) via multi-step paywalls (practitioner-reported +20%–40% lift), transaction-abandonment drawers, annual-default anchors, and hybrid subscription + consumable/lifetime SKUs (RevenueCat SOSA 2025–2026 reports \~10% true hybrid adoption and up to 35% mixing subscriptions with consumables/lifetime unlocks)16.
  - **Rule MON-04 (Weekly Paywall & Retention Diagnostic Anchors):** Track weekly RevenueCat/Adapty cohorts against verified medians: **In-App Trial-to-Paid \~38%** (RevenueCat average115; Adapty's benchmark table distinguishes **43% with credit card upfront vs. 14% without CC**116), **Monthly First Renewal 56%**, **Yearly Renewal 27%**, **Year-1 Retention 28% (Annual) / 11% (Monthly) / 3% (Weekly)**, **D60 Median RPI** **0.31overall(****0.63 Health & Fitness)**, and **In-App Refund Rate 2%–5%** (escalate \>5% as a value-mismatch or billing-surprise alert)78. Enable StoreKit 2 **Win-Back Offers** for lapsed iOS subscribers117.
  - **Rule MON-05 (Context-Sensitive Push Trigger Guardrails):** Per Homfeldt & Kähler (July 2026, *IJMAT*), eliminate static time-based notification blasts that drive cognitive burden, alert fatigue, and opt-out reactance16. Restrict retention pushes to **dynamic, context-sensitive, motivation-aligned triggers** (e.g., incomplete onboarding flow, personal streak window, or milestone completion), and pair them with strict operational suppression caps (recommended heuristic: throttle or pause automated pushes for users who ignore or dismiss consecutive prompts)111.

### **New Gap-Fill Sources Found**

  - **FTC ROSCA Mobile App Enforcement (*****FTC v. Genesis Tech*****, June 17, 2026):** [LegalNodes — Cross-Border Subscription Cancellation Laws 2026](https://legalnodes.com/article/subscription-cancellation-laws)3
  - **US State & NYC Click-to-Cancel Tracker (Updated Sept 2026):** [Adaptiv Payments — Automatic Renewal Laws by State](https://adaptivpayments.com/blog/automatic-renewal-laws-by-state) & [Gymdesk — NYC Oct 1, 2026 Rule Guide](https://gymdesk.com/blog/click-to-cancel-gym-compliance)2
  - **EU Article 11a Mandatory Withdrawal Button (June 19, 2026):** [Weblineo Technical Spec](https://weblineo.com/en/blog/eu-withdrawal-button-shopify) & [KPW Law Implementation Guide](https://kpw.law/en/new-withdrawal-button-2026/)5
  - **2026 Web2App & Refund Benchmarks:** [AppFunnel / FunnelFox — State of Web2App 2026](https://appfunnel.net/what-is-web2app), [RevenueCat Glossary / SOSA 2026](https://www.revenuecat.com/glossary), and [Adapty Refund Rate Benchmarks](https://adapty.io/blog/refund-rate-metrics-and-benchmarking/)100
  - **Peer-Reviewed Push Retention Study (July 2026):** Homfeldt, T., & Kähler, P. — [Push Notifications for User Retention in Personal Growth Apps (IJMAT 2(2))](https://www.wr-publishing.org/index.php/ijmat/article/view/898)111

## **SKILL\_06: Attribution, Analytics & Incrementality Stack**

Single-touch platform attribution cannot reliably guide budget allocation at scale: across 15 randomized Facebook experiments analyzed by Gordon et al. (*Marketing Science*, 2019), standard observational attribution missed true causal lift by a factor of 3× in half the studies119. Meanwhile, Firebase Dynamic Links is permanently shut down120, and AdAttributionKit (AAK) v2's technical upgrades outpace ad-network adoption121. SKILL\_06 must enforce a **Triangulated Measurement Architecture**: (1) Store/Subscription backend as non-negotiable revenue ground truth, (2) SKAN 4.0 + AAK v2 + Clean CAPI/MMP for daily bidding signals, and (3) Data-maturity-gated Incrementality Testing and Open-Source MMM for strategic budget shifts17.

Two tooling developments govern SKILL\_06 architecture in late 2026. First, **Meta Robyn has effectively entered maintenance mode** (zero commits on its GitHub main branch since June 27, 2025; last CRAN release v3.12.1 on July 2, 2025), whereas **Google Meridian** (v2.2.0 released November 5, 2026) provides Bayesian geo-hierarchical modeling, Google Query Volume (GQV) baseline controls, and **Meridian GeoX** (v1.0.1, September 2026) for automated experiment calibration, alongside **PyMC-Marketing** (v1.0.0, October 22, 2026) as the leading flexible Bayesian Python option124. Second, **AdAttributionKit v2 (WWDC 2025 / iOS 18.4 & iOS 26)** closes major SKAN operational gaps—overlapping re-engagement windows, conversion tags, custom per-network windows, attribution cooldowns, postback country codes, and Developer Mode testing—but uneven ad-network migration forces apps to maintain dual SKAN 4.0 + AAK configurations in production121.

### **Verified Corrections and Updates**

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Analytics / Attribution Area\*\* | \*\*Outdated Rule / Assumption\*\* | \*\*Verified 2025–2026 Specification & Date\*\* | \*\*Primary / Authoritative URL\*\* |
| \*\*AdAttributionKit (AAK) Capabilities\*\* | Fixed 30d click / 1d view; single re-engagement; no geo in postbacks | \*\*WWDC 2025 (June 2025, iOS 18.4 / iOS 26):\*\* Five core upgrades: (1) \*\*Overlapping re-engagement windows\*\* (EligibleForAdAttributionKitOverlappingConversions = YES) disambiguated via \*\*conversionTag\*\* (reengagementOpen Universal Link parameter); (2) \*\*Configurable per-network attribution windows\*\* (in days, for install click/view ads); (3) \*\*Configurable attribution cooldowns\*\* (in hours, install vs. re-engagement) preventing remarketing credit hijacking; (4) \*\*country-code in postbacks\*\* (Bonus Tier 3 crowd-anonymity threshold); (5) \*\*Developer Mode test postbacks\*\* (Settings → Developer → Ad Attribution Testing)127. | \[Apple AdAttributionKit Release Notes\](https://developer.apple.com/documentation/updates/adattributionkit) & \[AppsFlyer WWDC25 AAK Breakdown\](https://www.appsflyer.com/blog/mobile-marketing/adattributionkit-wwdc25/) |
| \*\*Firebase Dynamic Links (FDL)\*\* | Active or grace-period fallback | \*\*Permanently shut down August 25, 2025.\*\* All .page.link and custom FDL domains return hard 404 errors with no fallback120. | \[Firebase Dynamic Links Official FAQ\](https://firebase.google.com/support/dynamic-links-faq) |
| \*\*Meta CAPI Deduplication & Dataset ID\*\* | Separate Pixel vs. App Events; lenient dedup | Pixel ID is now a unified \*\*Dataset ID\*\* (web/app/offline); Offline Conversions API discontinued May 202520. CAPI deduplicates against Pixel/SDK \*\*only when matching event\\\_id arrives within 48 hours\*\*; PII must be trimmed/lowercased (phones with country code) before SHA-256 hashing85. | \[Raay Creative 2026 CAPI Spec\](https://raaycreative.com/insights/meta-ads-playbook-2026) |
| \*\*Open-Source MMM Landscape\*\* | Google LightweightMMM / Meta Robyn co-equal | \*\*LightweightMMM is archived\*\*; superseded by \*\*Google Meridian\*\* (GA Jan 29, 2025; v2.2.0 Nov 5, 2026 + GeoX v1.0.1 Sept 2026)125. \*\*Meta Robyn is in maintenance mode\*\* (no main-branch commits since June 27, 2025)125. \*\*PyMC-Marketing\*\* reached v1.0.0 Oct 22, 2026125. | \[AboutMartech Nov 2026 MMM Comparison\](https://aboutmartech.com/blog/meridian-vs-robyn-vs-pymc-marketing/) |
| \*\*Apple Ads Incrementality Tooling\*\* | Native lift-test available inside Apple Ads | \*\*No native incrementality or lift-test feature exists in Apple Ads\*\*88. Validate brand cannibalization via manual matched-storefront holdouts45. | \[NoFluffAdvisory 2026 Audit\](https://nofluffadvisory.com/research/mobile-app-growth-2026/) |

### **New Decision Rules and Quantitative Thresholds (Drop-In Patch)**

Paste these specifications into SKILL\_06:

  - **Rule ATT-01 (SKAN 4.0 + AAK v2 Dual-Stack & 6-Bit Conversion-Value Math):** Configure AAK v2 in Info.plist with EligibleForAdAttributionKitOverlappingConversions = YES, per-network custom install attribution windows aligned to real conversion lag, and **attribution cooldowns** (e.g., **6 hours post-install / 1 hour post-re-engagement**) to stop remarketing ads from stealing install credit127. Maintain full SKAN 4.0 compatibility (3 postback windows: 0–48h, 3–7d, 8–35d; fine 0–63 + coarse low/med/high) until all active ad networks adopt AAK, targeting **≥40–50 SKAN installs per campaign ID/day** to minimize NULL conversion values94. Apply the Ayala-Gómez et al. (arXiv:2102.08458v4) cohort revenue attribution estimator rather than naive bucket midpoints:

Here  denotes the privacy-thresholded user count reported for network/campaign  in conversion-value bucket , and  is the empirical mean -day revenue (e.g., ) across all first-party users  assigned to bucket 133. Because AAK provides country-code natively in Bonus Tier 3, stop spending scarce conversion-value bits on geography121. Validate postback pipelines before release via Settings → Developer → Ad Attribution Testing (development.adattributionkit)128.

  - **Rule ATT-02 (Post-FDL 5-Step Deep-Link QA Gate):** Audit codebases, email auth templates, ads, and printed QR codes to verify zero residual .page.link or Firebase Dynamic Link URLs remain131. Use OS-native **iOS Universal Links** (apple-app-site-association) + **Android App Links** (assetlinks.json) for direct installed-app routing, and deploy a dedicated deferred deep-linking provider (**AppsFlyer OneLink, Branch, Tapp, or AppsOnAir**) for post-install deferred onboarding, web2app handoffs, and referral rewards16. Require all five checks on physical iOS and Android devices prior to paid launch:

<!-- end list -->

1.  Verify assetlinks.json and apple-app-site-association return HTTP 200 without redirect chains71.
2.  Verify cold-launch routing when the app is installed71.
3.  Verify warm-background deep-link routing71.
4.  Verify fresh-install deferred parameter persistence across App Store and Google Play install flows71.
5.  Verify web fallback URL behavior on unsupported platforms131.

<!-- end list -->

  - **Rule ATT-03 (Data-Maturity-Gated Incrementality & MMM Ladder):** Route causal measurement strictly by available historical data depth and statistical power—never execute an underpowered geo-test or thin-data MMM:

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Maturity Tier\*\* | \*\*Minimum Data / Power Gate\*\* | \*\*Approved Method & Tooling\*\* | \*\*Experimental Protocol & Decision Rule\*\* |
| \*\*Indie / Early Paid\*\* | \\\<84 days stable daily geo history (or insufficient regional volume for MDE power)135 | \*\*Manual Matched-Storefront Brand Holdout\*\* + Store/RevenueCat Reconciliation17 | Pause Apple Ads brand bids in Storefront A vs. peer Storefront B for an illustrative \*\*14-day window\*\*; measure net total (organic + paid) install change45 |
| \*\*Growth / Scaling Paid\*\* | \*\*≥84 days\*\* daily geo data (\*\*Google Meridian GeoX\*\*) or \*\*≥112–140 days\*\* (\*\*Meta GeoLift\*\*)135 | \*\*Geo-Lift Controlled Experiment\*\* (GeoX or Meta GeoLift; refresh every 6–12 months)136 | Run \*\*6–7 weeks\*\* (2w pre + 4w treatment + 1w wash-out; \\\~5%–10% monthly budget opportunity cost)136. Match design to question: \*\*Go-Dark\*\* (cannibalization), \*\*Holdback\*\* (new channel), or \*\*+100% Heavy-Up\*\* (marginal scaling iROAS—avoid +50%, whose intervals are 1.8×–1.9× wider)119. Act only at \*\*p \\\< 0.05\*\* (p \\\> 0.10 = inconclusive)136 |
| \*\*Multi-Channel Scale\*\* | \*\*≥2 years\*\* weekly geo data (730d) or \*\*≥3 years\*\* national data (1,095d)125 | \*\*Google Meridian v2.2.0+\*\* (Python/GPU) or \*\*PyMC-Marketing v1.0.0+\*\* (do not default to maintenance-mode Meta Robyn)125 | Include \*\*Google Query Volume (GQV)\*\* to stop paid search from stealing organic demand credit, calibrate priors directly against GeoX/GeoLift results, and refit quarterly122 |

### **New Gap-Fill Sources Found**

  - **Official Google Meridian GeoX Documentation (2026):** [Google Developers — Meridian GeoX Implementation](https://developers.google.com/meridian/geox/implementation-of-geo-testing)137
  - **Open-Source MMM Benchmark Audit (Nov 2026):** [AmICited — Google Meridian v2.2 vs. Meta Robyn](https://www.amicited.com/blog/google-meridian-vs-robyn/) & [Smarter Ecommerce — Meridian vs. Robyn & GQV](https://smarter-ecommerce.com/blog/en/platform/google-meridian-vs-meta-robyn/)124
  - **Geo-Lift Experimental Design & Power Math (2026):** [Meta GeoLift Official Walkthrough](https://facebookincubator.github.io/GeoLift/docs/GettingStarted/Walkthrough/), [Nupact — Go-Dark vs. +100% Heavy-Up Simulation (Sept 2026)](https://nupact.ai/guides/geo-lift-test/), and [d-dat — Geo-Lift Testing 2026 Framework](https://d-dat.com/en/guides/geo-lift-testing)119
  - **WWDC25 AdAttributionKit Technical Deep Dives:** [Adjust WWDC25 AAK Guide](https://www.adjust.com/blog/wwdc-adattributionkit-2025/) & [Segwise — AAK v2 Improvements & Network Adoption Catch](https://segwise.ai/blog/wwdc-2025-adattributionkit-update-6-improvements-catch)121
  - **Post-FDL Migration Engineering Playbook:** [AppsFlyer — Firebase Dynamic Links Migration Checklist](https://www.appsflyer.com/blog/measurement-analytics/firebase-migration/)71

#### **Works cited**

1.  Click-to-Cancelled\! Eighth Circuit Vacates Federal Trade, <https://www.mayerbrown.com/en/insights/publications/2025/07/click-to-cancelled-eighth-circuit-vacates-federal-trade-commissions-revised-negative-option-rule>
2.  Gym Membership Cancellation Law: Click-to-Cancel | Gymdesk, <https://gymdesk.com/blog/click-to-cancel-gym-compliance>
3.  Why Cancellation Just Became a Cross-Border Compliance Issue, <https://legalnodes.com/article/subscription-cancellation-laws>
4.  Amazon.com, Inc. (ROSCA), FTC v. | Federal Trade Commission, <https://www.ftc.gov/legal-library/browse/cases-proceedings/2123050-amazoncom-inc-rosca-ftc-v>
5.  EU withdrawal button on Shopify: how to comply | Weblineo, <https://weblineo.com/en/blog/eu-withdrawal-button-shopify>
6.  Changelog | Apple Developer Documentation, <https://developer.apple.com/documentation/adservices/changelog>
7.  Apple Ads spend but no payers? Check age and gender settings, <https://qonversion.io/blog/apple-ads-attribution-age-gender-2026>
8.  Apple Ads (formerly Apple Search Ads) Attribution Integration, <https://support.singular.net/hc/en-us/articles/115003234483-Apple-Ads-formerly-Apple-Search-Ads-Attribution-Integration>
9.  Apple announces changes for apps in the European Union, <https://www.apple.com/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union/>
10. Understanding Google Play's lower service fees - Play Console Help, <https://support.google.com/googleplay/android-developer/answer/16954621?hl=en>
11. Google Play Alternatives for Developers: 2026 Fees & Stores, <https://www.forasoft.com/blog/article/distribute-android-apps-beyond-google-play>
12. How app store commissions work now: what Apple and Google charge, <https://manishkumarsingh.com/insights/how-app-store-commissions-work-apple-google/>
13. Raising the bar on battery performance: excessive partial wake, <https://android-developers.googleblog.com/2025/11/raising-bar-on-battery-performance.html>
14. Google Play Adds Personal Apps and Smarter Discovery, <https://techxmedia.com/en/google-play-adds-personal-apps-and-smarter-discovery/>
15. Google Play AI Search: What Ask Play Means for ASO - AsoHot, <https://www.asohot.com/blog/google-play-ai-search/>
16. 09\_app\_marketing\_videos\_and\_papers.md
17. What Changed in App Attribution in 2026 - Airbridge, <https://www.airbridge.io/en/blog/app-attribution-2026-changes>
18. Attribution Change or Performance Change? - Airbridge, <https://www.airbridge.io/en/blog/attribution-change-vs-performance-change>
19. App Store & Play Store Approval Process: 2026 Checklist - Fora Soft, <https://www.forasoft.com/blog/article/how-to-get-you-app-approved-on-google-play-and-app-store>
20. META Ads Manager – a brief history of time - Big Bang & Whisper, <https://bigbangandwhisper.com/meta-ads-ai-ads-manager/>
21. Google Play Billing Library 8: deadline and migration guide, <https://appranker.net/blog/google-play-billing-library-8>
22. Google Play Console Not Updating Closed Testing Tester Count, <https://12-testers-google-play.github.io/guides/google-play-console-not-updating-closed-testing-tester-count-causes-how-to-fix/>
23. iOS Tracking - ATT, Privacy Manifests, Safari | EdgeAngel, <https://edgeangel.co/en/data-foundations/ios-tracking>
24. Google Play Closed Testing Help Center - PrimeTestLab, <https://primetestlab.com/blogs>
25. Google Play Billing Library version deprecation - Android Developers, <https://developer.android.com/google/play/billing/deprecation-faq>
26. Google Play Billing Library 8: fix your blocked updates, <https://dev.to/extensionbooster/google-play-billing-library-8-fix-your-blocked-updates-3ihn>
27. The Latest from Google Play: Q2 2026, <https://google.play/the-latest/2026-q2/>
28. Protect your growth with the Play Integrity API - Android Developers, <https://developer.android.com/blog/posts/stronger-threat-detection-simpler-integration-protect-your-growth-with-the-play-integrity-api>
29. Redirecting Users to External Payment Mechanism - TerraLex, <https://www.terralex.org/news/apple-guidelines-update-external-payments>
30. Epic Games Wins Reversal of Stay in App Store Fee Legal Battle, <https://www.macrumors.com/2026/04/29/epic-games-wins-reversal-app-store-fee-battle/>
31. Epic Games v. Apple - Wikipedia, <https://en.wikipedia.org/wiki/Epic_Games_v._Apple>
32. How to Legally Avoid the 30% Apple App Store Commission in 2026, <https://forasoft.medium.com/how-to-legally-avoid-the-30-apple-app-store-commission-in-2026-5bc51d9ef1ae>
33. Epic Games v. Apple: Contempt Ruling | PDF | Injunction - Scribd, <https://www.scribd.com/document/965315612/Epic-Games-Inc-v-Apple-Inc-No-25-2935-9th-Cir-Dec-11-2025>
34. Epic Games, Inc. v. Google LLC, <https://cdn.ca9.uscourts.gov/datastore/opinions/2025/07/31/24-6256.pdf>
35. Google Play Service Fees in 2026: What Small Developers Pay, <https://www.getfeedbackkit.com/blog/google-play-service-fee>
36. App Store - StoreKit 1 vs StoreKit 2 - What's Purchasely?, <https://docs.purchasely.com/v5.6/docs/app-store-storekit-1-vs-storekit-2>
37. What is App Store Optimization (ASO)? The Most Actionable Guide, <https://appradar.com/academy/what-is-app-store-optimization-aso>
38. Evaluating LLM-Based Mobile App Recommendations: An Empirical, <https://arxiv.org/html/2510.18364v1>
39. (PDF) Analyzing Global User Sentiments on Freemium Mobile App, <https://www.researchgate.net/publication/398837241_Analyzing_Global_User_Sentiments_on_Freemium_Mobile_App_Subscriptions_A_Text_Mining_Approach>
40. Evaluating LLM-Based Mobile App Recommendations: An Empirical, <https://www.researchgate.net/publication/396748125_Evaluating_LLM-Based_Mobile_App_Recommendations_An_Empirical_Study>
41. Understanding Mobile App Recommendation Dynamics in General, <https://arxiv.org/pdf/2510.18364>
42. Description of LLM ranking criteria and alignment with ASO metrics, <https://www.researchgate.net/figure/Description-of-LLM-ranking-criteria-and-alignment-with-ASO-metrics_tbl2_396748125>
43. Analyzing Global User Sentiments on Freemium Mobile App, <https://www.igi-global.com/article/analyzing-global-user-sentiments-on-freemium-mobile-app-subscriptions/396957>
44. Journal Table of Contents (IJESMA) | IGI Global Scientific Publishing, <https://www.igi-global.com/journals/open-access/table-of-contents/journal-end-user-computing/1114?v=17>
45. App store optimization: Strategy for Apple and Google Play - Netguru, <https://www.netguru.com/blog/app-store-strategy>
46. Google Play October 2026 Update: 5 New Features Explained, <https://www.techrepublic.com/article/news-google-play-october-2026-update-features/>
47. Google Ask Play Brings AI App Discovery to Play Store - NPowerUser, <https://nokiapoweruser.com/google-ask-play-ai-overlay-play-store-search-highlights/>
48. Marcus Burke: lessons on product, growth and strategy - Caddie, <https://usecaddie.app/growth/people/marcus-burke>
49. Evaluating LLM-Based Mobile App Recommendations: An Empirical, <https://www.alphaxiv.org/abs/2510.18364v1>
50. How Apple's OCR Indexes App Store Screenshot Text, <https://appscreenshotstudio.com/blog/how-apple-ocr-indexes-app-store-screenshot-text-2026>
51. The 2026 App Store Product Page: Every Surface, Measured, <https://blakecrosley.com/blog/app-store-product-page-marketing-2026>
52. App Store vs Google Play: Plumbing ASO Data - Web Tonic, <https://www.webtonic.io/blog/plumbing-app-store-optimization-statistics>
53. ASO & Apple Ads trends and benchmarks report 2026 - AppTweak, <https://www.apptweak.com/en/aso-blog/aso-app-store-trends-benchmarks-report>
54. Google Play Store AI Review Summaries Roll Out Now - Android, <https://android.gadgethacks.com/news/google-play-store-ai-review-summaries-roll-out-now/>
55. Android vitals - Android Developers, <https://developer.android.com/google/play/vitals>
56. Monitor your app's technical quality with Android vitals - Google Help, <https://support.google.com/googleplay/android-developer/answer/9844486?hl=en>
57. Improve Your App Rating: More Good Reviews, by the Rules, <https://www.johnnybytes.com/en/blog/improve-your-app-rating>
58. Apple Intelligence - Apple Developer, <https://developer.apple.com/apple-intelligence/>
59. What's New - iOS - Apple Developer, <https://developer.apple.com/ios/whats-new/>
60. A/B testing for organic growth: Google Play & App Store | Adjust, <https://www.adjust.com/blog/google-apple-ab-testing/>
61. A Practical Guide to ASO AB Test Strategy for App Growth, <https://screenshotwhale.com/blog/aso-ab-test>
62. Google Play Ads Agency for iGaming Apps | PPCJuice, <https://www.ppcjuice.com/google-play-store-ads>
63. Google System Services Release Notes - Help, <https://support.google.com/product-documentation/answer/14343500?hl=en>
64. (PDF) Instagram Mega-Influencers' Effect on Generation Z's Intention, <https://www.researchgate.net/publication/391485485_Instagram_Mega-Influencers'_Effect_on_Generation_Z's_Intention_to_Purchase_A_Technology_Acceptance_Model_and_Source_Credibility_Model_Perspective>
65. Exploring user engagement behavior with short-form video, <https://www.researchgate.net/publication/386378356_Exploring_user_engagement_behavior_with_short-form_video_advertising_on_short-form_video_platforms_a_visual-audio_perspective>
66. Beyond the Double Tap - WUR eDepot, <https://edepot.wur.nl/708477>
67. Marcus Burke - How to Build a $2M/Month App (Copy Me), <https://www.listennotes.com/podcasts/the-superwall/marcus-burke-how-to-build-a-fOF7gmGUSy9/>
68. Every Meta Ads Change in 2025-2026 - Dataslayer, <https://www.dataslayer.ai/blog/meta-ads-changes-2025-83-updates-that-changed-facebook-advertising-forever>
69. Common Google App Campaign (UAC) Mistakes and How to Fix, <https://eppcdigital.com/common-google-app-campaign-uac-mistakes-and-how-to-fix-them/>
70. Meta Andromeda: What Changed for Ecommerce Ads - StoreHero, <https://storehero.ai/metas-andromeda-update-explained-what-it-means-for-businesses/>
71. Migrate from Firebase Dynamic Links before it's too late - AppsFlyer, <https://www.appsflyer.com/blog/measurement-analytics/firebase-migration/>
72. Instagram Mega-Influencers' Effect on Generation Z's Intention to, <https://www.mdpi.com/0718-1876/20/2/94>
73. Apple Ads benchmarks 2026: CPT, CPI, CR & TTR by category, <https://www.apptweak.com/en/aso-blog/apple-ads-benchmarks>
74. Meta's 2026 Algorithm Update: GEM and Andromeda Explained, <https://upp.ai/resources/blog/meta-algorithm-update-2026>
75. What are Meta value rules? Adjusting bids by audience and placement, <https://cloudad.tech/en/meta-ads-value-rules-guide/>
76. Google App Campaigns: Cost, Bidding, Setup and Best Practices, <https://spreadcast.app/blog/google-app-campaigns>
77. About Smart+ App Campaigns | TikTok Ads Manager, <https://ads.tiktok.com/resources/help/article/about-smart-plus-app-campaigns>
78. What Does App User Acquisition Cost in 2026? - Snapchat Ads, <https://forbusiness.snapchat.com/tools/cpi-subscription-roas-benchmarks>
79. Advertising, Monetization, and Market Share under Apple's App, <https://www.researchgate.net/publication/398878894_Advertising_Monetization_and_Market_Share_under_Apple's_App_Tracking_Transparency>
80. \[PDF\] Advertising, Monetization, and Market Share under Apple's, <https://www.semanticscholar.org/paper/Advertising%2C-Monetization%2C-and-Market-Share-under-Yang/467a8d9df4907631669e42e32156cd8e4d75fe92>
81. Apple Ads Targeting & Keywords: Match Types 2026, <https://www.mbadv.agency/apple-ads/apple-ads-targeting-and-keywords>
82. Apple Ads search results are expanding: what app marketers should, <https://www.apptweak.com/en/aso-blog/apple-ads-search-results-are-expanding>
83. Apple Receipt Validation: How to Verify In-App Purchases - Adapty, <https://adapty.io/glossary/apple-store-receipts/>
84. Meta Ads for Mobile Apps in 2026: Advantage+, Andromeda and the, <https://www.exponential-growth.co.uk/blog/meta-ads-mobile-apps-2026-advantage-plus>
85. Meta Ads in 2026: The Playbook for Facebook and Instagram, <https://raaycreative.com/insights/meta-ads-playbook-2026>
86. What Are Meta Value Rules and When to Use Them?, <https://www.wittelsbach.ai/blog/what-are-meta-value-rules/>
87. Meta Value Rules for Smarter Conversion Optimization - Birch, <https://bir.ch/blog/meta-value-rules>
88. What the Machines Can See: The State of Mobile App Growth in 2026, <https://nofluffadvisory.com/research/mobile-app-growth-2026/>
89. Best practices for Smart+ App Campaigns - TikTok Ads, <https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-app-campaigns>
90. Vol. 3 No. 6 (2025): Volume 3, Issue 6 | Finance & Economics, <https://www.deanfrancispress.com/index.php/fe/issue/view/85>
91. Campaign Structure - Best Practices - Apple Ads, <https://ads.apple.com/app-store/best-practices/campaign-structure>
92. The three pillars of Apple Search Ads success - Business of Apps, <https://www.businessofapps.com/insights/the-three-pillars-of-apple-search-ads-success/>
93. Why Google App Campaigns is high reward, high maintenance, <https://www.revenuecat.com/blog/growth/ashley-black-sub-club-podcast-2025>
94. Google App Campaigns Playbook 2026 - Adapty, <https://adapty.io/blog/google-app-campaigns-playbook-2025/>
95. The Right (and Wrong) Way to Grow with Google App Campaigns, <https://subclub.com/episode/the-right-and-wrong-way-to-grow-with-google-app-campaigns-ashley-black-candidconsulting-llc>
96. The Right (and Wrong) Way to Grow with Google App Campaigns, <https://www.youtube.com/watch?v=0ZrKNzakTLk>
97. How to Build a $2M/Month App (Copy Me) · Caddie, <https://usecaddie.app/s/how-to-build-a-2mmonth-app-copy-me>
98. Meta Value Rules 2025: Complete Guide & Cost Impact - Dataslayer, <https://www.dataslayer.ai/blog/meta-value-rules-2025-what-they-are-how-they-work-and-why-they-increase-costs>
99. Meta Value Rules 2026: Setup, Multipliers, When to Use, <https://www.1clickreport.com/blog/meta-value-rules-2025-guide>
100. What is a Web2App Funnel? How Web-to-App Funnels Work, <https://appfunnel.net/what-is-web2app>
101. Understanding refund rate benchmarking - Adapty, <https://adapty.io/blog/refund-rate-metrics-and-benchmarking/>
102. Membership Site Platforms: What to Check Before You Commit, <https://www.digistore24.com/blog/membership-site-platforms/>
103. Eighth Circuit Vacates FTC Click-to-Cancel Rule Days Before, <https://www.lw.com/en/insights/eighth-circuit-vacates-ftc-click-to-cancel-rule-days-before-compliance-deadline>
104. FTC's Proposed “Click-to-Cancel” Rule Struck Down by Eighth Circuit, <https://www.ubglaw.com/news-and-media/ftcs-proposed-click-to-cancel-rule-struck-down-by-eighth-circuit>
105. Automatic Renewal Laws by State (2026 Merchant Guide), <https://adaptivpayments.com/blog/automatic-renewal-laws-by-state>
106. How to Reduce Subscription Churn on Shopify - Fracto Solutions, <https://fractosolutions.com/blog/how-to-reduce-subscription-churn-on-shopify/>
107. Dark patterns and the law: fixing sign-ups and cancellations, <https://www.contentbenefit.com/dark-patterns-now-you-pay/>
108. New withdrawal button 2026 - kpw.law, <https://kpw.law/en/new-withdrawal-button-2026/>
109. Freemium Strategy's Impact on App Demand | PDF - Scribd, <https://www.scribd.com/document/894683360/Deng-Et-Al-2022-Spillover-Effects-and-Freemium-Strategy-in-the-Mobile-App-Market>
110. <https://www.wr-publishing.org/index.php/ijmat/citationstylelanguage/get/modern-language-association?submissionId=898&publicationId=902&issueId=41>
111. Push Notifications for User Retention in Personal Growth Apps, <https://www.wr-publishing.org/index.php/ijmat/article/view/898>
112. An Amazonian-Sized Settlement: FTC Secures $2.5 Billion Against, <https://www.dglaw.com/an-amazonian-sized-settlement-ftc-secures-2-5-billion-against-amazon-for-use-of-dark-patterns-in-prime-enrollment-scheme/>
113. Effects of Freemium Strategy in the Mobile App Market - ResearchGate, <https://www.researchgate.net/publication/273898608_Effects_of_Freemium_Strategy_in_the_Mobile_App_Market_An_Empirical_Study_of_Google_Play>
114. Spillover Effects and Freemium Strategy in the Mobile App Market, <https://www.researchgate.net/publication/365886689_Spillover_Effects_and_Freemium_Strategy_in_the_Mobile_App_Market>
115. Subscription App Glossary - RevenueCat, <https://www.revenuecat.com/glossary>
116. How do free apps make money? - Adapty, <https://adapty.io/blog/how-do-free-apps-make-money/>
117. App Store Connect guidelines for app developers and marketers, <https://adapty.io/blog/app-store-connect-guide/>
118. Set up win-back offers - Manage subscriptions - App Store Connect, <https://developer.apple.com/help/app-store-connect/manage-subscriptions/set-up-win-back-offers/>
119. How to Run a Geo Lift Test, with the Power Maths - Nupact, <https://nupact.ai/guides/geo-lift-test/>
120. Dynamic Links Deprecation FAQ | Firebase - Google, <https://firebase.google.com/support/dynamic-links-faq>
121. WWDC 2026 AdAttributionKit Update: 6 Major Improvements, <https://segwise.ai/blog/wwdc-2025-adattributionkit-update-6-improvements-catch>
122. Integrated marketing agencies and digital media buying ... - Leapbuzz, <https://leapbuzz.com/services/media-integration/>
123. Geo Test vs A/B Test vs Lift Test: Which to Use When - Measured, <https://www.measured.com/faq/geo-ab-lift-test/>
124. Meridian vs Robyn: Run Both in smec's Model Builder, <https://smarter-ecommerce.com/blog/en/platform/google-meridian-vs-meta-robyn/>
125. Meridian vs Robyn vs PyMC-Marketing (2026): Open-Source MMM, <https://aboutmartech.com/blog/meridian-vs-robyn-vs-pymc-marketing/>
126. Google Meridian vs Meta Robyn vs Hosted MMM: Which to Use, <https://www.amicited.com/blog/google-meridian-vs-robyn/>
127. What's new in AdAttributionKit (WWDC 2025)? : r/mobilemarketing, <https://www.reddit.com/r/mobilemarketing/comments/1legjyj/whats_new_in_adattributionkit_wwdc_2025/>
128. AdAttributionKit WWDC25 update: what's new - AppsFlyer, <https://www.appsflyer.com/blog/mobile-marketing/adattributionkit-wwdc25/>
129. AdAttributionKit, SKAN, iOS 26, and more - WWDC25 - Adjust, <https://www.adjust.com/blog/wwdc-adattributionkit-2025/>
130. AdAttributionKit Updates | Apple Developer Documentation, <https://developer.apple.com/documentation/updates/adattributionkit>
131. How to Survive: Firebase Dynamic Link Shutting Down - AppsOnAir, <https://www.appsonair.com/blogs/how-to-survive-firebase-dynamic-link-shutting-down>
132. WWDC 2025 - major changes to Apple's AdAttributionKit - Singular, <https://www.singular.net/blog/wwdc-2025-aak/>
133. Show me the Money: Measuring Marketing Performance in Free-to, <https://arxiv.org/html/2102.08458v4>
134. arXiv:2102.08458v4 \[cs.CR\] 24 Jan 2022, <https://arxiv.org/pdf/2102.08458>
135. Geo Lift Test: How to Run One for Ecommerce | LiftSignals, <https://liftsignals.com/learn/geo-lift-test>
136. Geo-Lift Testing 2026: A Practical Incrementality Framework - d-dat, <https://d-dat.com/en/guides/geo-lift-testing>
137. Implementation of geo testing | Meridian - Google for Developers, <https://developers.google.com/meridian/geox/implementation-of-geo-testing>
138. GeoLift Walkthrough, <https://facebookincubator.github.io/GeoLift/docs/GettingStarted/Walkthrough/>