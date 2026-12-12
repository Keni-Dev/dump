<!-- Source: Google Doc "Interaction and Motion Engineering" id 1cf7CYawl2Y_lY-476JpmHSEho_UQWex3bI3_BIA8GK4, exported 2026-12-07. Unverified Gemini report: treat as claims to check, not instructions. -->

# **Interaction and Motion Engineering: Agent-Ready Specification and Cross-Platform Playbook**

This technical specification synthesizes empirical human-computer interaction (HCI) research, platform physics engines, and production design-engineering heuristics into an agent-ready reference for compiling modular SKILL.md instruction sets across iOS/SwiftUI, React Native/Expo, Flutter, and modern web applications (2025–2026 baseline). Across every platform, three architectural rules govern high-craft motion: keep routine UI transitions under 300ms while defaulting to critically damped springs over fixed-duration curves1; execute animations on the GPU compositor or native UI thread via transform and opacity to sustain 60–120 FPS budgets1; and treat perceived latency—managed through local-first caching, optimistic state updates, and empirically validated progress cues—as a primary performance surface alongside raw compute speed6.

Integrating the seed curriculum with a targeted gap-fill audit resolves major blind spots common in frontend motion guides: deterministic cross-platform spring translation (mapping SwiftUI duration/bounce, Material 3 Expressive damping ratios, and React Native Reanimated stiffness/damping), nested scroll-versus-swipe gesture arbitration, 2025–2026 zero-JavaScript web APIs (View Transitions and Scroll-Driven Animations), AI streaming and reasoning choreography, and strict WCAG 2.3.3 versus 2.2.2 accessibility separation9. Where canonical essays or vendor specifications were inaccessible during full-text verification—specifically Rauno Freiberg's *Invisible Details of Interaction Design*, Benji Taylor's *Family Values*, Motion.dev's *Web Animation Performance Tier List*, Apple's HIG Haptics prose, and SwiftUI Metal shader WWDC sessions—this report avoids fabricating missing figures, explicitly attributes practitioner and vendor claims, and flags those exact retrieval boundaries in Section 5 for manual auditing13.

## **1. Motion Parameter Spec Sheet**

Physics-based springs outperform duration-bound cubic-Bezier curves in interactive interfaces because they compute trajectories from instantaneous velocity rather than wall-clock time2. When a user interrupts a drawer mid-flight, reverses a toggle, or flicks a card across the viewport, a fixed-duration keyframe animation either snaps abruptly or restarts from zero velocity, breaking physical continuity1. A spring preserves live momentum and retargets smoothly toward the new destination, automatically adapting perceived pacing across wearables, phones, and tablets without hand-tuned duration breakpoints19.

### **Component-Level Motion Parameters**

Every UI element requires timing calibrated to its visual mass, travel distance, and frequency of invocation1. Larger surfaces feel physically heavier and appear jarring when animated below 300ms, while exit transitions can run roughly 20% faster than entrances because the user has already decided to dismiss the element—following the principle of asymmetric timing: slow where the user is deciding, fast where the system is responding2. When using CSS easing curves instead of springs, default to custom ease-out curves for entrances so fast initial acceleration signals responsiveness, reserve ease-in-out for elements already onscreen relocating across space, and avoid built-in CSS curves except for simple hover color shifts because default curves lack energy1.

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*UI Element Type\*\* | \*\*Duration Window\*\* | \*\*Default Spring Preset / Parameters\*\* | \*\*Fallback Easing Curve\*\* | \*\*Spatial & Behavioral Guardrails\*\* |
| \*\*Keyboard Shortcuts & Repeated Daily Actions\*\* | \*\*0ms\*\* (No animation)1 | None1 | None | Omit enter and keyframe animations on shortcuts, search overlays, and high-frequency daily actions1. |
| \*\*Buttons & Micro-Interactions\*\* | \*\*100–160ms\*\* (General micro: 100–150ms)2 | SwiftUI .snappy(duration: 0.3) / response: 0.322; M3 Fast Spatial (ζ = 0.6, k = 800)24 | Custom ease-out (or CSS ease for color-only hovers)1 | Trigger press feedback on touch-down where safe; avoid bounce on utilitarian buttons2. |
| \*\*Tooltips & Small Popovers\*\* | \*\*125–200ms\*\*2 | Critically damped (bounce: 0); M3 Effect spring (high damping, zero overshoot)2 | Custom ease-out1 | Scale from the triggering element's edge using origin-aware transforms rather than default viewport center21. |
| \*\*Dropdowns & Selects\*\* | \*\*150–250ms\*\*2 | SwiftUI .snappy or .smooth (zero-bounce default)2 | Custom ease-out21 | Set transform-origin to the trigger anchor (e.g., bottom center, or Radix --radix-popover-content-transform-origin)21. |
| \*\*Toasts & Notifications\*\* | \*\*150–300ms\*\*1 | Interruptible spring (duration: 0.4, bounce: 0.0–0.2)2 | ease (used in Sonner for calm elegance) or custom ease-out1 | Keep strictly interruptible for rapid stacking or swipe-to-dismiss; avoid non-interruptible keyframes1. |
| \*\*Modals & Dialogs\*\* | \*\*200–300ms\*\*2 | SwiftUI .smooth (bounce: 0); M3 Standard Spatial (ζ = 0.9, k = 700)23 | Custom ease-out (exit \\\~20% faster)2 | Pair spatial scale/slide with zero-overshoot backdrop fade; replace spatial travel with opacity-only under Reduce Motion18. |
| \*\*Drawers & Bottom Sheets\*\* | \*\*200–500ms\*\* (Vaul iOS sheet: \*\*500ms\*\*)2 | Velocity-preserving spring; SwiftUI .smooth or .spring(duration: 0.5, bounce: 0.1–0.2)2 | cubic-bezier(0.32, 0.72, 0, 1) (Vaul iOS sheet curve)2 | Support continuous drag tracking, rubberbanding beyond detents, and projected-velocity snap commits2. |
| \*\*Page & Route Transitions\*\* | \*\*200–500ms\*\* (Full-screen surfaces feel jarring sub-300ms; never \\\>1,000ms unless illustrative)2 | SwiftUI .smooth (response: 0.55–0.9 for deliberate transitions); M3 Expressive Spatial (ζ = 0.8, k = 380)9 | Custom ease-in-out for onscreen spatial continuity21 | Prefer shared-element or zoom transitions to preserve spatial context; collapse to cross-fade or instant swap under Reduce Motion27. |
| \*\*Loaders, Skeletons & AI Streams\*\* | State micro-changes: \*\*100–300ms\*\*; continuous loops gated29 | M3 Effect spring (zero overshoot) for color/opacity reveals18 | Constant or speed-up progress function; backward decelerating ribbing7 | Never use a slowing-down loading bar; show indicators past 1.0s and determinate or interactive progress past 10.0s6. |

### **Cross-Platform Spring Math and Parameter Conversion**

Cross-platform design systems frequently drift in feel because toolkits parameterize the same damped harmonic oscillator differently: React Native Reanimated and Flutter accept physical constants (mass, stiffness, damping), Material 3 Expressive specifies damping ratio (ζ) and stiffness (k) at unit mass, Apple's legacy UIKit/SwiftUI API takes damping and response, and iOS 17+ SwiftUI exposes perceptual duration and bounce3. At unit mass (m = 1), any design token translates deterministically across platforms using these verified relationships (when m ≠ 1, substitute natural frequency ω = √(k/m) and critical damping 2√(km))9:

For iOS 17+ SwiftUI springs specified via duration and bounce (ranging from -1.0 to 1.0), Apple's Spring model maps duration to stiffness at m = 1 via k = (2π / duration)² while bounce sets the damping regime: bounce = 0 is critically damped (no overshoot), bounce \> 0 is underdamped (visible overshoot), and bounce \< 0 is overdamped3. Applying the exact conversion formulas to canonical Material 3 Expressive presets—sourced from community extractions of androidx.compose.material3.tokens, as Google's public overview page did not expose the raw numerical table—yields immediately portable presets9:

  

|  |  |  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| \*\*Preset / Scheme Token\*\* | \*\*Mass (m)\*\* | \*\*Stiffness (k)\*\* | \*\*Damping Ratio (ζ)\*\* | \*\*Damping Coeff. (c)\*\* | \*\*SwiftUI response (T)\*\* | \*\*Behavioral Profile\*\* |
| \*\*M3 Standard Spatial (Default)\*\*24 | 1.0 | 700 | 0.90 | 47.62 | 0.237s | Calm, utilitarian, minimal overshoot18 |
| \*\*M3 Expressive Spatial (Default)\*\*9 | 1.0 | 380 | 0.80 | 31.19 (\\\~31.2) | 0.322s | Lively default for hero and spatial moves9 |
| \*\*M3 Expressive Spatial (Fast)\*\*9 | 1.0 | 800 | 0.60 | 33.94 | 0.222s | Energetic micro-spatial snap with clear overshoot24 |
| \*\*SwiftUI .smooth Default\*\*3 | 1.0 | 157.9 | 1.00 (bounce: 0) | 25.13 | 0.500s | Critically damped; zero overshoot for sheets and layout3 |
| \*\*Learn UI Playground Snappy Config\*\*2 | 0.6 | 420 | 0.94 | 30.0 | 0.237s | Crisp, high-responsiveness web control spring2 |
| \*\*Reanimated / Physics Reference Config\*\*2 | 1.0 | 100 | 0.50 | 10.0 | 0.628s | Underdamped documentation baseline; raise stiffness/damping for crisp UI2 |

Bounce guardrails are strict: default to **zero bounce** (bounce = 0 or critically damped) for routine UI, constrain intentional bounce to **0.1–0.3** (bounce \>= 0.4 creates exaggerated wobble suited only for playful toys), and never configure dampingRatio = 0, which produces infinite oscillation (Material 3 guidance sets 0.2 as the practical floor)2. Separate **spatial springs** (position, size, shape—which may overshoot) from **effect springs** (color, opacity—which must be heavily damped with zero overshoot so opacity never clips or flickers)18.

### **Origin-Aware Transforms, Clip-Path Sync, and Gesture Physics Math**

Three micro-engineering techniques separate merely animated interfaces from cohesive physical software:

1.  **Origin-Aware Transforms:** Popovers and dropdowns summoned by a button must emerge from the trigger's geometric edge rather than scaling out of CSS's default center21. Explicitly override transform-origin toward the trigger boundary (for example, bottom center in Emil Kowalski's dropdown guide, or dynamically via Radix UI's var(--radix-popover-content-transform-origin) and shadcn/ui defaults)21.
2.  **Synchronized clip-path Tab Indicators:** Animating a sliding background pill separately from text color transitions creates frame-by-frame visual desynchronization; masking a duplicate active-state layer with CSS clip-path keeps text color inversion locked pixel-for-pixel to the moving highlight boundary21.
3.  **Continuous Gesture Math (Rubberbanding and Velocity Projection):** Direct-manipulation drawers, carousels, and Picture-in-Picture (PiP) windows rely on two equations from Nathan Gitter's Swift reference implementation of Apple's WWDC *Designing Fluid Interfaces*6. Because full-text extraction of Rauno Freiberg's essay on exact swipe-commit distance thresholds was blocked during verification13, agents should rely on velocity projection rather than rigid pixel thresholds. First, **rubberbanding** applies a sub-linear exponent (such as 0.7) to resist dragging past boundaries: 26. Second, **momentum projection** predicts where a released object coasts to rest under UIScrollView.DecelerationRate.normal (d) so the interface commits to the nearest detent or corner based on *projected* resting coordinates rather than raw release position26:

Injecting relativeVelocity into the settling spring eliminates the abrupt speed jump that occurs when a rapid flick hands off to a zero-initial-velocity transition26.

## **2. Platform Implementation Playbook**

Translating consistent motion physics across mobile and web requires matching each runtime's threading model and idiomatic APIs rather than porting parameter names verbatim across platforms9.

### **iOS and SwiftUI (iOS 17–26)**

Since iOS 17, SwiftUI defaults to spring animations via withAnimation(.spring) and ships three semantic presets—.smooth (no bounce), .snappy (slight bounce, quick), and .bouncy (visible bounce)—all customizable via duration: and extraBounce:3. For multi-step choreography, replace nested withAnimation completion callbacks with **PhaseAnimator** (stepping through discrete cyclical or trigger-driven phases via .phaseAnimator(\_:trigger:content:animation:)) and **KeyframeAnimator** (parallel multi-track property curves where SwiftUI preserves velocity continuously across keyframes)35.

For scroll-linked interactions, pair iOS 17+ ScrollView modifiers—contentMargins for carousel peeking, native paging behaviors, and .visualEffect for GPU-friendly, layout-free transforms6. For spatial navigation continuity, adopt **Zoom transitions** in navigation and presentations (extending cleanly into iOS 26 Liquid Glass navigation surfaces, where Liquid Glass Button and ToolbarSpacer components should act strictly as a concentric navigation layer rather than decorating underlying content) instead of fragile manual matchedGeometryEffect overrides6. Whenever a bouncy spring animates a container that holds numeric counters or text, scope a separate smoother animation modifier directly onto the text view so the container bounces while numbers crossfade cleanly without visual jitter38.

### **React Native and Expo (Reanimated 4 and Gesture Handler 2)**

React Native animations must execute off the JavaScript thread on the native UI thread via **react-native-reanimated** (useSharedValue, useAnimatedStyle, withSpring) to sustain 60–120 FPS under React reconciliation load4. **Reanimated 4** adds declarative **CSS Transitions and CSS Animations** style props while retaining backward-compatible worklets: use Reanimated 4 CSS transitions for simple declarative state changes, and keep worklet-driven withSpring plus react-native-gesture-handler for continuous gestures and physics40. Account for two operational rules in Reanimated 4 builds: older spring stopping options were removed in Reanimated 4 (requiring updated withSpring configs on libraries such as @gorhom/react-native-bottom-sheet), and useAnimatedScrollHandler requires scrollEventThrottle={16} on ScrollView for smooth 60 FPS scroll tracking42.

**Nested Scroll + Swipe Gesture Conflict Resolution** is a frequent source of dropped interactions in feeds, carousels, and bottom sheets. Arbitrate competing recognizers explicitly with Gesture Handler 2 composition primitives rather than fighting touch responders39:

  - Pair Animated.ScrollView with custom pan gestures using **simultaneousWith** (or Gesture.Simultaneous) when a drawer, sheet, or pull-to-refresh gesture must track vertical scrolling concurrently39.
  - Use **Gesture.Exclusive** or waitFor / simultaneousHandlers (for FlashList and ScrollView coordination) when horizontal swipe-to-dismiss or ReanimatedSwipeable action rows must arbitrate cleanly against vertical scrolling without diagonal lockups39.
  - Set disableReanimated: true only on legacy gestures intentionally bypassing Reanimated worklets48.

### **Flutter (Impeller and 120Hz Baseline)**

By 2026, **Impeller** serves as Flutter's default rendering engine on iOS and modern Android (API 29+), rendering legacy Skia shader warm-up workarounds obsolete and making **120 FPS ProMotion** fluidity the expected baseline on modern hardware5. Map interactions onto Flutter's four animation tiers: implicit widgets (AnimatedContainer, TweenAnimationBuilder) for simple state transitions; explicit AnimationController driven via animateWith and **SpringSimulation** (SpringDescription.withDampingRatio) for velocity-preserving gestures; **Hero** widgets for cross-route shared-element continuity; and Impeller-compiled custom shaders for high-frequency effects5. Because Flutter's core Material 3 library (useMaterial3: true) does not yet ship Material 3 Expressive components such as wavy progress bars or morphing button groups natively, map M3 Expressive spring tokens into SpringDescription.withDampingRatio custom widgets paired with explicit Semantics9.

### **Modern Web (CSS, WAAPI, Motion, GSAP, and AI Streaming Patterns)**

Two native web platform capabilities reached Baseline newly available status and Interop 2026 cross-browser alignment during 2025–2026, eliminating JavaScript bundles for standard page and scroll motion10:

  - **CSS View Transitions API:** Captures old and new document snapshots natively so browsers can cross-fade or morph shared elements across state and route changes without heavy DOM diffing wrappers53.
  - **CSS Scroll-Driven Animations (animation-timeline: scroll() / view(), scroll-timeline, view-timeline):** Ties animation timelines directly to scroll offset or viewport progress off the main thread, replacing scroll-listener JavaScript libraries55.
  - **CSS linear() Springs vs. JS Physics Engines:** Modern browsers support multi-stop linear() easing functions that precompile spring curves (for instance, via Motion's spring() CSS generator or Motion AI Kit) into zero-runtime, compositor-accelerated CSS transitions61. Because plain CSS transitions cannot inspect live gesture velocity or compute real-time stretch/squash deformation, interactive dragging, velocity handoff, and fluid physics still require **Motion** (WAAPI-backed hybrid spring engine) or **GSAP** (multi-stage timelines, WebGL/Three.js, and Spline 3D scroll choreography)6.

**Empty-to-Loaded and AI Streaming Choreography:** Transitioning from empty or loading states to live content requires progressive staging—never abrupt asynchronous layout jumps that shift controls beneath a descending finger6. Pair actionable empty states with skeleton shimmers and staggered reveals6. In **2025–2026 AI interfaces**, hold micro-animations within **100–300ms** as purposeful state indicators: render a directional text-sweeping shimmer during initial thinking/reasoning phases, then stream responses character-by-character or word-by-word with a restrained blinking cursor to maintain context awareness during agent micro-waits without decorative clutter11.

### **Rive vs. Lottie Decision Matrix and Benchmark Caveats**

Selecting between **Rive** (.riv) and **Lottie / dotLottie** (.json / .lottie) requires separating independent production measurements from vendor marketing benchmarks. No independent, peer-reviewed cross-device CPU/GPU benchmark suite comparing Rive and Lottie appeared in the evaluated literature; the most concrete frontend payload figures derive from a 2026 practitioner web build comparison (Yokaify)72, whereas headline 10–15x compression ratios and ThorVG speedup percentages originate from Rive's and LottieFiles' own engineering blogs73.

  

|  |  |  |  |
| :-: | :-: | :-: | :-: |
| \*\*Dimension\*\* | \*\*Rive (.riv)\*\* | \*\*Lottie / dotLottie (.json / .lottie)\*\* | \*\*Engineering Decision Rule\*\* |
| \*\*Core Architecture\*\* | Proprietary binary runtime format with embedded \*\*State Machines\*\*, responsive Layouts, and runtime \*\*Data Binding\*\* via View Models73. | Open JSON or zipped .lottie format; \*\*dotLottie\*\* adds visual State Machines, Lottie slots theming, and Motion Tokens73. | \*\*Choose Rive\*\* for behavior-reactive mascots, multi-state UI controls, and data-bound graphics reacting to pointer, hover, or AI agent state72. |
| \*\*File & Runtime Size\*\* | Yokaify web build: \*\*80–100KB\*\* compressed runtime; \*\*160–250KB\*\* total with complex character72. Rive blog claims .riv is \*\*10–15x smaller\*\* than raw Lottie JSON (citing Duolingo 15x; CARS24 150KB → 15KB)73. | Yokaify web build: \*\*130–150KB\*\* compressed runtime; \*\*250–370KB\*\* total with complex character72. LottieFiles blog claims .lottie cuts raw .json by up to \*\*80%\*\*74. | \*\*Choose Lottie (.lottie)\*\* for decorative timeline illustrations, splash/loading animations, or teams already authoring in After Effects or Figma72. |
| \*\*Rendering & Memory Trade-off\*\* | Custom GPU-accelerated Rive Renderer matching Editor and targets; community summaries report higher FPS and lower system RAM, though \*\*higher graphics memory\*\*73. | LottieFiles reports its \*\*ThorVG\*\* renderer delivers \*\*80% faster rendering and 70% lower memory on iOS\*\*; web defaults to Canvas with WebGL/WebGPU shipping74. | Profile directly on target low-end mobile GPUs; Rive cautions that Lottie CPU work may appear outside the main app process on some platforms73. |
| \*\*Authoring Pipeline & Workflow\*\* | Standalone Rive Editor plus \*\*Rive CLI\*\* (coding-agent friendly); requires managing two separate files (editable project + compiled .riv) and carries a steeper learning curve73. | Direct After Effects (Bodymovin/AEP converter), Figma, and Lottie Creator AI workflows; a single .lottie file is both editable and production-ready72. | Weigh migration cost alongside bundle size: retraining an After Effects team often costs more than the 40–50KB runtime delta72. |
| \*\*Accessibility Fallback\*\* | Evaluate prefers-reduced-motion on mount and render a \*\*static SVG\*\* of the idle frame72. | Evaluate prefers-reduced-motion on mount and render a \*\*static poster image\*\* or frozen first frame72. | Never run looping character animations unconditionally when reduced motion is enabled25. |

## **3. Haptics and Perceived Performance Checklist**

Perceived speed governs user satisfaction more strongly than raw compute latency because human time perception is nonlinear and heavily shaped by visual feedback, motor effort, and tactile confirmation6. Engineering responsive software requires coordinating latency budgets, optimistic state architectures, ergonomic pointing geometry, and restrained haptic/audio cues.

### **Perceived Performance, Optimistic UI, and Forgiving UX Checklist**

  - **Enforce Nielsen's Three Thresholds:** Respond within **0.1s** for direct manipulation feel, keep flow-preserving transitions under **1.0s** without blocking spinners, and display explicit feedback beyond **1.0s**—switching to determinate progress bars or interactive waiting states past **10.0s**6.
  - **Engineer Progress Functions Scientifically:** Carnegie Mellon HCI studies (Harrison et al., UIST 2007 and CHI 2010) and a 2022 eye-tracking evaluation of short \~5–5.5 second loading bars found that **constant** and **speed-up (slow-to-fast)** progress bars are perceived as faster than slow-down, Bezier, or elastic bars (correlating with higher eye-blink rates during faster-perceived bars), whereas an earlier study by Conrad et al. (2010) favored fast-to-slow curves only on much longer 5–7 minute task bars7. For short waits, animated ribbing moving **backward in a decelerating manner** reduced perceived duration by **11%** over solid-color bars in Harrison et al.'s final experiment, and interactive loading animations outperformed both passive animations and standard progress bars on perceived wait time and user satisfaction7.
  - **Adopt Local-First Caching and Optimistic Mutations:** Remove network round-trips from routine interaction feedback by serving reads from versioned local stores (for example, developer case study Ellie achieved a reported 10x responsiveness jump via IndexedDB caching with explicit schema versioning and corruption safeguards) and mutating UI state optimistically ahead of server confirmation6.
  - **Build Forgiving UX Over Friction Dialogs:** Replace repetitive confirmation dialogs with reversible mechanics: timed **undo send** buffers (Gmail pattern), global **Ctrl+Z**, soft deletes, operational transformation for concurrent edits, and graceful AI error recovery6.
  - **Distinguish Touch-Down vs. Tap-Up Triggers:** Trigger low-consequence tactile feedback (button compression, haptic ticks, scrubbing) immediately on touch-down to avoid the \~100ms touch-delay drag on perceived responsiveness, while reserving destructive or navigational commits for touch-up inside the hit area so users can drag off to cancel6.
  - **Respect Fitts's Law and the Accot-Zhai Steering Law:** Pointing movement time grows logarithmically with distance-to-width ratio (), whereas steering through constrained corridors such as cascading menus or narrow sliders grows *linearly* (), making thin paths disproportionately slow and error-prone80. Enforce minimum touch targets of **44 × 44 pt (Apple)** / **48 × 48 dp (Google)** (\~1 × 1 cm), make all surrounding padding clickable, keep multi-step wizard buttons in fixed coordinates, and add **safe triangles or hover-intent closing delays** to nested menus67. A UX Tigers synthesis notes that motor task performance declines roughly **0.8% per year of age**, reinforcing larger primary controls for older audiences, while applying Fitts's Law *in reverse* (smaller, distant targets) protects destructive actions67. Keep Fitts's Law limitations in mind: it models isolated pointing rather than visual search, decision complexity, or sequential multimodal workflows83.

### **Tactile Feedback (Haptics) and Sound Design Mapping**

Physical touchscreens lack mechanical detents, and haptics restore tactile confirmation without triggering the notification fatigue that drove users to silence device audio6. Because Apple's HIG Haptics prose and exact numeric intensity/sharpness tables were inaccessible during verification17, the matrix below synthesizes verified Core Haptics, SwiftUI sensoryFeedback, and Android VibrationEffect.Composition API patterns17.

  

|  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: |
| \*\*Interaction Category\*\* | \*\*iOS / SwiftUI API\*\* | \*\*Core Haptics Event Type & Tuning\*\* | \*\*Android Haptics API\*\* | \*\*Sensory & Audio Craft Rule\*\* |
| \*\*Discrete Selection, Toggles, Picker Ticks\*\* | .sensoryFeedback modifier (iOS 17+, macOS 14+) using semantic SensoryFeedback triggers87 | \*\*Transient\*\* CHHapticEvent configured with low-to-moderate hapticIntensity and crisp hapticSharpness17 | VibrationEffect.Composition click/tick primitives85 | Pair subtle ticks with mechanical detents or scrubbing; keep audio muted by default outside intentionally playful or skeuomorphic tools6. |
| \*\*Outcome Confirmation (Success, Warning, Error)\*\* | .sensoryFeedback modifier mapped to outcome state changes87 | Multi-event CHHapticPattern sequencing distinct transient pulses across relative timestamps17 | Composed multi-primitive VibrationEffect sequences85 | Differentiate confirmation and destructive delete patterns via rhythm and sharpness rather than reusing one generic tap6. |
| \*\*Continuous Drag, Scrubbing, Rubberbanding\*\* | Custom CHHapticEngine player84 | \*\*Continuous\*\* CHHapticEvent modulated in real time via \*\*dynamic parameters\*\* (hapticIntensity, hapticSharpness)17 | Amplitude-scaled VibrationEffect.Composition where hardware supports85 | Scale sharpness with drag tension or velocity; verify hardware haptic capability before playback84. |
| \*\*Brand Delight & Synchronized Audio\*\* | CHHapticPattern combining haptic events with optional synchronized audio17 | Co-authored transient and continuous events aligned to audio cues17 | Coordinated audio cues + VibrationEffect primitives85 | Keep waiting audio sparse: an HCI music-waiting study found 5-second clips with \*\*fewer musical elements, narrower note ranges, and simple rhythms\*\* made waits feel shorter than dense audio91. |

## **4. Anti-Patterns and Frame-Drop Traps**

Frame drops immediately break the physical illusion of direct manipulation: at **60 FPS**, the total layout, paint, and composite budget is **16.67ms per frame**; on modern **120 FPS ProMotion** displays, that budget tightens to **8.33ms**1. On the web, animating geometric CSS properties (margin, padding, width, height) forces the browser through all three rendering stages—**Layout → Paint → Composite**—every frame, choking the CPU main thread during page loads or concurrent script execution1. Restricting transitions to **transform** and **opacity** skips Layout and Paint completely, executing on the GPU compositor via CSS or the Web Animations API (WAAPI) so motion remains smooth even when the main thread drops frames1.

### **Critical Anti-Patterns and "When NOT to Animate" Guardrails**

1.  **Animating Keyboard Shortcuts and High-Frequency Utility Controls:** Adding even a 200–500ms enter animation to command palettes, search triggers, or actions repeated throughout the workday creates immediate perceived lag; keep these at **0ms**1.
2.  **Decorative Physics on Functional Data Visualizations:** Omit spring bounces and delayed easing on banking graphs, operational monitors, or high-density utility dashboards where instant precision outranks delight2. While Heer & Robertson (InfoVis 2007) found that congruent, staged animated transitions can aid perception when morphing between statistical chart types (such as bar, pie, and scatter views), decorative spring motion on live transactional readouts degrades usability21.
3.  **Non-Interruptible CSS Keyframes on Stateful UI:** Applying CSS @keyframes to menus, accordions, drawers, or toasts forces abrupt restarts when toggled rapidly mid-transition; replace them with **CSS transitions** or **velocity-preserving springs**1.
4.  **Main-Thread requestAnimationFrame Loops Under Load:** JavaScript rAF animation loops drop frames whenever the CPU handles hydration, parsing, or heavy DOM updates; offload eligible transitions to **CSS or WAAPI** (including Motion's WAAPI-backed engine)1.
5.  **The "Designer Animation" Trap and Unconstrained Deformation:** Slow theatrical intros, undamped springs (dampingRatio = 0), or applying shape morphing to containers that clip child views introduce visual artifacts and impede task completion2.
6.  **Late-Loading Layout Shifts:** Allowing async content or banners to shift interactive targets beneath a descending finger violates Fitts's Law and triggers accidental taps67.

### **Accessibility and Reduced Motion Architecture (WCAG 2.3.3 and 2.2.2)**

Vestibular disorders (vestibular migraine, Ménière's disease, labyrinthitis, post-concussion syndrome) and sensory sensitivities can trigger dizziness, headaches, and nausea when eyes track large-scale spatial motion (parallax, zooming, sliding panels, spinning) that the inner ear does not experience12. Compliant motion engineering separates three distinct W3C WCAG 2.2 criteria12:

  - **WCAG 2.3.3 (Animation from Interactions — Level AAA):** Non-essential motion triggered by user interaction (scroll parallax, hover movement, route slides) must be disableable via OS preferences or a site control. Under W3C sufficient techniques (C39/SCR40), apply an **essential-or-suppressed** test: decoration and brand polish are *never* essential, and merely shortening a panel's slide distance still counts as spatial motion28. Opacity fades, color transitions, and blurs fall outside WCAG's definition of motion animation and provide safe replacements that communicate state changes without vestibular triggers25.
  - **WCAG 2.2.2 (Pause, Stop, Hide — Level A):** Governs *autoplaying* or looping motion (carousels, tickers, background video). Honoring prefers-reduced-motion alone does **not** satisfy 2.2.2; autoplaying motion still requires explicit pause, stop, or hide controls12.
  - **WCAG 2.3.1 / 2.3.2 (Flashing):** Regulates seizure-risk flashing independently of motion preferences28.

  

|  |  |  |
| :-: | :-: | :-: |
| \*\*Platform\*\* | \*\*Reduced Motion Detection API\*\* | \*\*Required Fallback Pattern & Edge-Case Trap\*\* |
| \*\*Web (CSS)\*\* | @media (prefers-reduced-motion: reduce) plus wrapping smooth scrolling inside no-preference1 | Replace spatial transform/slide/zoom/parallax with short opacity fades (0.2s) or instant state swaps. When forcing instant global transitions, set 0.01ms \\\!important rather than 0ms so JavaScript transitionend listeners still fire and state machines do not stall1. |
| \*\*Web (JS / Motion / GSAP)\*\* | window.matchMedia('(prefers-reduced-motion: reduce)') (with live change listener) or Motion's useReducedMotion()1 | Zero out x/y/scale translations while keeping opacity transitions; combine OS preference with an optional in-app localStorage toggle using logical \*\*OR\*\* so users on shared devices can reduce motion without overriding OS settings1. |
| \*\*iOS / SwiftUI\*\* | @Environment(\\\\.accessibilityReduceMotion)9 | Swap zoom, slide, and spring route flights for cross-fades or immediate state updates, verifying that live OS toggles update active views9. |
| \*\*React Native / Expo\*\* | AccessibilityInfo.isReduceMotionEnabled()9 | Bypass Reanimated spatial withSpring offsets and layout flights in favor of direct opacity fades or instant commits9. |
| \*\*Android / Material 3 Expressive\*\* | OS reduced-motion signal (M3 Expressive web/theme) and system animation settings34 | M3 Expressive's web engine automatically collapses spring durations to 0 and disables fluid jelly deformation under reduced motion; native Android Animator Duration Scale integration was not detailed in the retrieved sources and must be verified per Compose version34. |

## **5. Gap-Fill Discoveries**

The seed catalog covered interaction psychology, Figma/Framer workflows, Apple's 2018 Fluid Interfaces, and Emil Kowalski's motion essays well, but lacked **2025–2026 cross-platform runtime specs, peer-reviewed motor and time-perception papers, nested gesture arbitration docs, Flutter Impeller baselines, AI streaming UX standards, and WCAG 2.3.3 compliance diagnostics**. The verified external sources below close those blind spots for direct ingestion into a modular SKILL.md, with retrieval boundaries noted explicitly.

### **Canonical Engineering Blogs and Motion Systems**

  - **Josh W. Comeau — Spring Physics, CSS linear(), Squash & Stretch, and Scroll-Driven Animations** ([A Friendly Introduction to Spring Physics](https://www.joshwcomeau.com/animation/a-friendly-introduction-to-spring-physics/), [CSS linear() Timing Function](https://www.joshwcomeau.com/animation/linear-timing-function/), [Squash and Stretch](https://www.joshwcomeau.com/animation/squash-and-stretch/), [Animation Archive](https://www.joshwcomeau.com/animation/)): Foundational web motion essays bridging JS spring models, native CSS linear() springs, and Disney deformation principles97. (Manual audit needed: full prose of linear-timing-function was inaccessible during browsing; verify exact browser compatibility notes and curve presets before codifying into SKILL.md98.)
  - **Matt Perry / Motion.dev — Hybrid WAAPI, Precompiled CSS Springs, and Performance Tier List** ([Motion.dev](https://motion.dev/), [WAAPI DX Improvements](https://motion.dev/docs/improvements-to-the-web-animations-api-dx), [CSS Spring Generation](https://motion.dev/docs/css), [Motion AI Kit CSS Generator](https://motion.dev/docs/ai-kit-generate-css), [Web Animation Performance Tier List](https://motion.dev/magazine/web-animation-performance-tier-list)): Establishes the modern web architecture for WAAPI hardware acceleration and precompiled CSS linear() spring skills14. (Manual audit needed: the Performance Tier List returned an access restriction; verify its exact S-to-F property rankings—especially clip-path and filter compositor tiers—before finalizing CSS performance rules14.)
  - **Rauno Freiberg, Benji Taylor & Paco Coursey — Tactile Web Craft & Fluid Drawers** ([Rauno Freiberg — Invisible Details](https://rauno.me/craft/interaction-design), [Benji Taylor — Family Values](https://benji.org/family-values), [Liveline Live Chart](https://github.com/benjitaylor/liveline), [Paco Coursey](https://paco.me/)): Canonical practitioner references for learned gestures, Family Drawer height-morphing continuity, and zero-latency command menus (cmdk)16. (Manual audit needed: full-text browsing of rauno.me/craft/interaction-design, every.to, and benji.org/family-values was blocked; manually ingest Rauno's exact swipe-commit thresholds and Family Drawer height-morph timing13.)
  - **Google Material 3 Expressive Motion System (2025–2026)** ([M3 Expressive Motion Theming Blog](https://m3.material.io/blog/m3-expressive-motion-theming), [Google Research Behind M3 Expressive](https://design.google/library/expressive-material-design-google-research), [M3 Expressive Platform Spring Conversion Docs](https://dinoyraj.com/material-3-expressive-skill/docs/platforms), [Compose M3 Expressive Agent Skill](https://github.com/abhixv/google-m3-expressive-design-skill)): Replaces duration-based Material motion with Spatial vs. Effect spring schemes and reports Google's user-study finding that M3 Expressive interfaces eliminated age-related fixation-time gaps for 45+ users across 10 tested apps9.

### **Peer-Reviewed HCI and Perception Research**

  - **Fitts's Law & Target Acquisition Ergonomics** ([Textbook of Usability — Motor Control & Fitts's Law](https://www.textbookofusability.com/chapter/motor-control-and-fitts-law.html), [UX Tigers — 12 Fitts-Based Design Guidelines](https://www.uxtigers.com/post/fitts-law)): Documents logarithmic pointing dynamics, ballistic vs. closed-loop corrective phases, 44pt/48dp touch floors, desktop screen-edge targeting, and age-related motor decline67.
  - **Accot & Zhai (CHI 1997) — The Steering Law** ([Nielsen Norman Group — Steering Law](https://www.nngroup.com/articles/steering-law/), [Steering Law Mathematical Formulation](https://en.wikipedia.org/wiki/Steering_law), [Science of Apps — Safe Triangles & Sliders](https://scienceofapps.com/laws-of-ux/steering-law/)): Demonstrates that constrained-tunnel navigation scales *linearly* rather than logarithmically, justifying hover-intent delays, safe triangles, and generous slider tracks80.
  - **Chris Harrison et al. (UIST 2007 & CHI 2010) & Wait-Time Perception** ([Faster Progress Bars — CHI 2010 PDF](https://www.chrisharrison.net/projects/progressbars2/ProgressBarsHarrison.pdf), [Rethinking the Progress Bar — CMU KiltHub](https://kilthub.cmu.edu/articles/journal_contribution/Rethinking_the_Progress_Bar/6470396), [Evaluating Time Perception of Progress Bars — arXiv 2022](https://arxiv.org/pdf/2211.13909), [Hohenstein — Shorter Wait Times with Interactive Loading Screens](https://www.researchgate.net/publication/302073992_Shorter_Wait_Times_The_Effects_of_Various_Loading_Screens_on_Perceived_Performance)): Empirical evidence for backward-decelerating ribbed progress bars (-11% perceived duration), constant/speed-up loading curves, and interactive waiting states7.
  - **Heer & Robertson (IEEE InfoVis 2007) — Animated Transitions in Statistical Data Graphics** ([UW Interactive Data Lab PDF](https://idl.cs.washington.edu/files/2007-AnimatedTransitions-InfoVis.pdf), [PubMed Record](https://pubmed.ncbi.nlm.nih.gov/17968070/)): Empirical framework distinguishing comprehension-enhancing statistical transitions from distracting decorative motion92. (Evidence gap: peer-reviewed quantitative studies specifically measuring kinetic typography comprehension and tactile haptic time perception—beyond a 2026 tactile-time abstract indexed on ResearchGate and variable-font guidance in M3 Expressive—were sparse in the retrieved corpus and merit targeted academic follow-up18.)

### **Platform Documentation and 2025–2026 Runtime Specs**

  - **Apple SwiftUI & Core Haptics (WWDC 2019–2026)** ([Controlling Timing & Movements — PhaseAnimator & KeyframeAnimator](https://developer.apple.com/documentation/swiftui/controlling-the-timing-and-movements-of-your-animations), [SwiftUI Updates — Liquid Glass](https://developer.apple.com/documentation/updates/swiftui), [WWDC23 Advanced Animations Notes](https://wwdcnotes.com/documentation/wwdc23-10157-wind-your-way-through-advanced-animations-in-swiftui/), [SwiftUI Spring Formula Reference](https://github.com/GetStream/swiftui-spring-animations), [Core Haptics Framework](https://developer.apple.com/documentation/corehaptics), [WWDC19 Designing Audio-Haptic Experiences](https://developer.apple.com/videos/play/wwdc2019/223/), [SwiftUI Haptics Guide](https://swiftpieces.com/docs/guides/swiftui-haptics)): Covers SwiftUI's spring presets, Phase/Keyframe animators, Liquid Glass updates, and synchronized audio-haptic patterns3. (Manual audit needed: primary WWDC 2023–2026 SwiftUI Metal shader session transcripts and Apple HIG Haptics prose were not captured in full and should be added directly to the iOS skill module17.)
  - **React Native Reanimated 4 & Gesture Handler 2** ([Reanimated Docs](https://docs.swmansion.com/react-native-reanimated/), [Reanimated withSpring](https://docs.swmansion.com/react-native-reanimated/docs/animations/withSpring/), [Reanimated 4 CSS Animations Guide](https://www.freecodecamp.org/news/how-to-create-fluid-animations-with-react-native-reanimated-v4/), [Gesture Handler — Gestures & ScrollView](https://docs.swmansion.com/react-native-gesture-handler/docs/guides/gestures-and-scrollview/), [Gesture Composition (simultaneousWith)](https://docs.swmansion.com/react-native-gesture-handler/docs/composition/simultaneous-with/), [ReanimatedSwipeable](https://docs.swmansion.com/react-native-gesture-handler/docs/2.x/components/reanimated_swipeable/), [Software Mansion — iOS vs. Android Haptics](https://swmansion.com/blog/what-is-the-difference-between-i-os-and-android-haptics/)): Authoritative patterns for UI-thread worklets, Reanimated 4 CSS transitions, nested scroll arbitration, and mobile haptics4.
  - **Flutter Impeller & Android Haptics** ([Flutter Physics Simulation Cookbook](https://docs.flutter.dev/cookbook/animation/physics-simulation), [SpringDescription API Update](https://docs.flutter.dev/release/breaking-changes/spring-description-underdamped), [Flutter Impeller Production Performance](https://www.codetrade.io/blog/flutter-performance-production/), [Android Haptics APIs — VibrationEffect.Composition](https://developer.android.com/develop/ui/views/haptics/haptics-apis)): Establishes Impeller 120Hz baselines, SpringSimulation velocity handoff, and Android haptic primitive composition50.
  - **Modern Web Standards & AI UX Motion (2025–2026)** ([MDN — CSS View Transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/View_transitions), [Web Platform Tests — Interop 2026](https://github.com/web-platform-tests/interop/blob/main/2026/README.md), [View Transitions & Scroll-Driven Animations Guide](https://blog.codercops.com/blog/css-view-transitions-scroll-animations-2026), [AI Loading States Pattern Guide](https://uxpatterns.dev/patterns/ai-intelligence/ai-loading-states), [AI SDK Shimmer Component](https://elements.ai-sdk.dev/components/shimmer), [AI Streaming Text Pattern](https://tryelements.dev/docs/ai-elements/chat/streaming-text)): Documents zero-JS web motion specs and 2026 AI shimmer and streaming choreography11.

### **Tooling Benchmarks and Accessibility Standards**

  - **Rive vs. Lottie Comparative Analysis** ([Yokaify 2026 Web Bundle Comparison](https://yokaify.com/blog/rive-vs-lottie), [Rive Official Comparison](https://rive.app/blog/rive-as-a-lottie-alternative), [LottieFiles Official Comparison — ThorVG & dotLottie](https://lottiefiles.com/blog/lottie-animations/lottiefiles-or-rive)): Grounds compressed runtime vs. asset payload trade-offs, state machine ownership, and vendor benchmark claims72.
  - **WCAG 2.2 Reduced Motion Compliance** ([W3C Understanding SC 2.3.3 Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html), [Accessibility.build — WCAG 2.3.3 Walkthrough](https://accessibility.build/wcag/2-3-3), [OpenReplay — prefers-reduced-motion Engineering Guide (2026)](https://blog.openreplay.com/prefers-reduced-motion-accessible-animation/), [Robert Penner — Essential-or-Suppressed Audit Checklist](https://gist.github.com/robertpenner/19812c7c6e51cdefee8e55c231090ed6)): Provides diagnostic criteria separating WCAG 2.3.3 from 2.2.2, the 0.01ms transitionend safeguard, and live OS preference verification steps12.

#### **Works cited**

1.  <https://emilkowal.ski/ui/great-animations>
2.  <https://learn-ui.com/chapters/motion/springs>
3.  GetStream/swiftui-spring-animations: This repository serves ... - GitHub, <https://github.com/GetStream/swiftui-spring-animations>
4.  React Native Reanimated - Software Mansion, <https://docs.swmansion.com/react-native-reanimated/>
5.  Mastering Impeller Custom Shaders for 120fps Flutter Apps, <https://dev.to/devin-rosario/mastering-impeller-custom-shaders-for-120fps-flutter-apps-2020>
6.  04\_interaction\_motion\_engineering.md
7.  Faster Progress Bars: Manipulating Perceived Duration with Visual, <https://www.chrisharrison.net/projects/progressbars2/ProgressBarsHarrison.pdf>
8.  Evaluating Time Perception of Progress Bar - arXiv, <https://arxiv.org/pdf/2211.13909>
9.  Material 3 Expressive on Compose, Flutter, React Native and SwiftUI, <https://dinoyraj.com/material-3-expressive-skill/docs/platforms>
10. View Transitions API & Scroll-Driven Animations - Frontend Horizon, <https://www.frontendhorizon.com/blog/view-transitions-api-and-css-scroll-driven-animations-the-browser-wins-of-2026>
11. AI Loading States - UX Patterns, <https://uxpatterns.dev/patterns/ai-intelligence/ai-loading-states>
12. Understanding Success Criterion 2.3.3: Animation from Interactions, <https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html>
13. <https://every.to/p/invisible-details-of-interaction-design>
14. The Web Animation Performance Tier List | Motion Magazine, <https://motion.dev/magazine/web-animation-performance-tier-list>
15. <https://rauno.me/craft/interaction-design>
16. Family Values, <https://benji.org/family-values>
17. Playing haptics | Apple Developer Documentation, <https://developer.apple.com/design/human-interface-guidelines/playing-haptics>
18. Compose Material 3 Expressive - YLabZ, <https://zoewave.medium.com/compose-material-3-expressive-89f4147df5b8>
19. SwiftUI Spring Animations Explained (duration, bounce, presets), <https://www.exodeui.com/questions/how-do-spring-animations-work-in-swiftui/>
20. Adding Motion Physics with Jetpack Compose - Material Design, <https://m3.material.io/blog/m3-expressive-motion-theming>
21. <https://emilkowal.ski/ui/good-vs-great-animations>
22. Understanding Spring Animations in SwiftUI - Create with Swift, <https://www.createwithswift.com/understanding-spring-animations-in-swiftui/>
23. SwiftUI Animations: A Practical Guide with Examples - SwiftPieces, <https://swiftpieces.com/docs/guides/swiftui-animations>
24. abhixv/google-m3-expressive-design-skill - GitHub, <https://github.com/abhixv/google-m3-expressive-design-skill>
25. Using prefers-reduced-motion for Accessible Animation, <https://blog.openreplay.com/prefers-reduced-motion-accessible-animation/>
26. <https://medium.com/@nathangitter/building-fluid-interfaces-ios-swift-9732bb934bf5>
27. WWDC24: Enhance your UI animations and transitions | Apple, <https://www.youtube.com/watch?v=UDaNFV1Ll3E>
28. What is "reduced motion" in prefers-reduced-motion? - GitHub Gist, <https://gist.github.com/robertpenner/19812c7c6e51cdefee8e55c231090ed6>
29. 12 UI/UX Design Trends for AI Apps (2026 + Examples) - Groovy Web, <https://www.groovyweb.co/blog/ui-ux-design-trends-ai-apps-2026>
30. Speed and feedback: why 0.1 seconds matters more than you think, <https://vantle.studio/playbook/speed-and-feedback>
31. Customizing animations | React Native Reanimated, <https://docs.swmansion.com/react-native-reanimated/docs/fundamentals/customizing-animation/>
32. <https://m3.material.io/styles/motion/overview/how-it-works>
33. M3 Expressive (Grade A) - Claude Skill - Skills Directory, <https://www.skillsdirectory.com/skills/ahmed3elshaer-m3-expressive>
34. Material 3 Expressive motion and spring physics, <https://expressive.grenishrai.pro/docs/motion>
35. Controlling the timing and movements of your animations, <https://developer.apple.com/documentation/swiftui/controlling-the-timing-and-movements-of-your-animations>
36. Fluid Zoom Transition with Liquid Glass - iOS 26 - SwiftUI - YouTube, <https://www.youtube.com/watch?v=DM0w25Ko4p4>
37. SwiftUI updates | Apple Developer Documentation, <https://developer.apple.com/documentation/updates/swiftui>
38. SwiftUI in motion | Meet with Apple - daily.dev, <https://daily.dev/posts/swiftui-in-motion-meet-with-apple-hmxtgm8fz>
39. Gesture composition & interactions | React Native Gesture Handler, <https://docs.swmansion.com/react-native-gesture-handler/docs/2.x/fundamentals/gesture-composition/>
40. Reanimated 4 = CSS for React Native | by Satyyam Das - Medium, <https://medium.com/@subham11/reanimated-4-css-for-react-native-756e6d036383>
41. How to Create Fluid Animations with React Native Reanimated v4, <https://www.freecodecamp.org/news/how-to-create-fluid-animations-with-react-native-reanimated-v4/>
42. Default spring keeps running \~200 ms after the sheet has settled on, <https://github.com/gorhom/react-native-bottom-sheet/issues/2799>
43. Reanimated Animations — React Native skill for AI agents - SkillDB, <https://skilldb.dev/skills/react-native-skills/animations>
44. Nested scrollable issue on react native - Stack Overflow, <https://stackoverflow.com/questions/79535840/nested-scrollable-issue-on-react-native>
45. Gestures and ScrollView | React Native Gesture Handler, <https://docs.swmansion.com/react-native-gesture-handler/docs/guides/gestures-and-scrollview/>
46. simultaneousWith | React Native Gesture Handler - Software Mansion, <https://docs.swmansion.com/react-native-gesture-handler/docs/composition/simultaneous-with/>
47. Reanimated Swipeable | React Native Gesture Handler, <https://docs.swmansion.com/react-native-gesture-handler/docs/2.x/components/reanimated_swipeable/>
48. Integration with Reanimated | React Native Gesture Handler, <https://docs.swmansion.com/react-native-gesture-handler/docs/fundamentals/reanimated-interactions/>
49. Flutter + Impeller: How to Achieve Native 120fps Performance in 2026, <https://shindekalpesharun.medium.com/flutter-impeller-how-to-achieve-native-120fps-performance-in-2026-68ec28cc71e5>
50. Flutter Performance in Production: Impeller, Jank and 120fps, <https://www.codetrade.io/blog/flutter-performance-production/>
51. Introduction to animations - Flutter documentation, <https://docs.flutter.dev/ui/animations>
52. Make animations feel alive with springs - Flutter Pro Design, <https://flutterpro.design/details/spring-physics>
53. CSS View Transitions and Scroll-Driven Animations - codercops, <https://blog.codercops.com/blog/css-view-transitions-scroll-animations-2026>
54. Scroll-Driven, Scroll-Triggered, Scroll States, and View Transitions, <https://css-tricks.com/scroll-driven-scroll-triggered-scroll-states-and-view-transitions/>
55. interop/2026/README.md at main · web-platform-tests ... - GitHub, <https://github.com/web-platform-tests/interop/blob/main/2026/README.md>
56. Interop 2026: Focus Areas and Browser Scores | modern.css, <https://modern-css.com/reference/interop-2026/>
57. CSS view transitions - MDN Web Docs - Mozilla, <https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/View_transitions>
58. View Transitions & Scroll Animations in 2026 | OBC Studio, <https://obcstudio.com/blog/view-transitions-scroll-animations>
59. Motion Without JavaScript: View Transitions and Scroll-Driven, <https://uiarchives.com/blog/view-transitions-scroll-animations-guide>
60. Complete Guide to Modern CSS in 2026: Container Queries, <https://cssawwwards.com/blog/complete-guide-modern-css-2026>
61. Springs and bounces in native CSS - Hacker News, <https://news.ycombinator.com/item?id=45736461>
62. Generate CSS springs with your LLM | Motion for AI, <https://motion.dev/docs/ai-kit-generate-css>
63. Mini animate() doesn't support type: "spring", <https://motion.dev/troubleshooting/mini-spring>
64. CSS spring animations for React, Astro and Vue - Motion.dev, <https://motion.dev/docs/css>
65. Improvements to Web Animations API - Motion.dev, <https://motion.dev/docs/improvements-to-the-web-animations-api-dx>
66. Motion (prev Framer Motion): JavaScript & React animation library, <https://motion.dev/>
67. Fitts's Law: Big and Near Beats Small and Far - UX Tigers, <https://www.uxtigers.com/post/fitts-law>
68. Loading State Patterns - Claude Code Skill for UI/UX - MCP Market, <https://mcpmarket.com/tools/skills/loading-state-patterns>
69. Shimmer - AI Elements, <https://elements.ai-sdk.dev/components/shimmer>
70. Faster Progress Bars: Manipulating Perceived Duration with Visual, <https://www.researchgate.net/publication/221519543_Faster_Progress_Bars_Manipulating_Perceived_Duration_with_Visual_Augmentations>
71. AI Streaming Text - Elements, <https://tryelements.dev/docs/ai-elements/chat/streaming-text>
72. Rive vs Lottie (2026): Performance, File Size & When to Use Each, <https://yokaify.com/blog/rive-vs-lottie>
73. Rive vs Lottie: A Lottie Alternative for Interactive UI, <https://rive.app/blog/rive-as-a-lottie-alternative>
74. LottieFiles or Rive: Which One Fits Your Needs Better?, <https://lottiefiles.com/blog/lottie-animations/lottiefiles-or-rive>
75. Lottie vs. Rive: Optimizing Mobile App Animation | daily.dev, <https://daily.dev/posts/k1ohx0htn>
76. Rethinking the progress bar - Arizona State University, <https://asu.elsevierpure.com/en/publications/rethinking-the-progress-bar/>
77. The Effects of Various Loading Screens on Perceived Performance, <https://www.researchgate.net/publication/302073992_Shorter_Wait_Times_The_Effects_of_Various_Loading_Screens_on_Perceived_Performance>
78. Chris Harrison - Consumer psychology, <https://www.thewhyweproject.com/people/chris-harrison>
79. Comparison of Perceived Waiting Time Between Two Lengths of, <https://www.semanticscholar.org/paper/Comparison-of-Perceived-Waiting-Time-Between-Two-of-Kurusathianpong-Tangmanee/dc3abcb28969756ef86bac9e0c776a3c4519fad2>
80. Steering law - Wikipedia, <https://en.wikipedia.org/wiki/Steering_law>
81. Motor Control and Fitts's Law - Textbook of Usability, <https://www.textbookofusability.com/chapter/motor-control-and-fitts-law.html>
82. Steering Law in UX: Definition & Examples | Science of Apps, <https://scienceofapps.com/laws-of-ux/steering-law/>
83. Fitts' Law in Human-Computer Interaction | by Om Shukla | Medium, <https://medium.com/@omforux25/fitts-law-in-human-computer-interaction-fc35b4f43587>
84. Core Haptics | Apple Developer Documentation, <https://developer.apple.com/documentation/corehaptics>
85. Android haptics API reference | Views - Android Developers, <https://developer.android.com/develop/ui/views/haptics/haptics-apis>
86. SwiftUI Haptics: sensoryFeedback and Haptic Feedback - SwiftPieces, <https://swiftpieces.com/docs/guides/swiftui-haptics>
87. Enabling Haptic Feedback with sensoryFeedback in SwiftUI, <https://serialcoder.dev/swiftui/enabling-haptic-feedback-with-sensoryfeedback-in-swiftui/>
88. Add Haptic Feedback: The Permission and the Hardware - Newly AI, <https://newly.app/how-to/add-haptics>
89. Capacitor Haptics Plugin for Android, iOS & Web - Capawesome, <https://capawesome.io/docs/sdks/capacitor/haptics/>
90. Expanding the Sensory Experience with Core Haptics - WWDC19, <https://developer.apple.com/videos/play/wwdc2019/223/>
91. exploring how 5-second-long music causes waiting time to be, <https://repository.gatech.edu/bitstreams/83bd4520-34a6-4c1a-9000-d94892ead867/download>
92. Animated Transitions in Statistical Data Graphics, <https://idl.cs.washington.edu/files/2007-AnimatedTransitions-InfoVis.pdf>
93. Animated Transitions in Statistical Data Graphics, <https://idl.uw.edu/papers/animated-transitions>
94. WCAG 2.3.3 Animation from Interactions — Reduce Motion, <https://accessibility.build/wcag/2-3-3>
95. What is Reduced Motion Preference? · Rocket Validator Glossary, <https://rocketvalidator.com/glossary/reduced-motion-preference>
96. The 2025 TestParty Guide to WCAG 2.3.3 – Animation from, <https://testparty.ai/blog/wcag-2-3-3-animation-from-interactions-2025-guide>
97. A Friendly Introduction to Spring Physics Animation in JavaScript, <https://www.joshwcomeau.com/animation/a-friendly-introduction-to-spring-physics/>
98. Springs and Bounces in Native CSS • Josh W. Comeau, <https://www.joshwcomeau.com/animation/linear-timing-function/>
99. Animation articles • Josh W. Comeau, <https://www.joshwcomeau.com/animation/>
100. Squash and Stretch • Josh W. Comeau - Animation, <https://www.joshwcomeau.com/animation/squash-and-stretch/>
101. Invisible Details of Interaction Design | David Witt, <https://davidwitt.me/resources/invisible-details-of-interaction-design/>
102. Chat And Messaging (Grade A) - Claude Skill | Skills Directory, <https://www.skillsdirectory.com/skills/heyimjames-chat-and-messaging>
103. llms.txt - Matthieu Duchatellier, <https://matthieu.pm/llms.txt>
104. design.md - meirlabs, <https://meirlabs.com/design-md>
105. Expressive Design: Google's UX Research, <https://design.google/library/expressive-material-design-google-research>
106. Accot-Zhai Steering Law: Implications for UI Design - NN/G, <https://www.nngroup.com/articles/steering-law/>
107. Rethinking the Progress Bar - Carnegie Mellon University - Figshare, <https://kilthub.cmu.edu/articles/journal_contribution/Rethinking_the_Progress_Bar/6470396>
108. Animated transitions in statistical data graphics - PubMed, <https://pubmed.ncbi.nlm.nih.gov/17968070/>
109. Animated Transitions in Statistical Data Graphics - ResearchGate, <https://www.researchgate.net/publication/5878335_Animated_Transitions_in_Statistical_Data_Graphics>
110. Wind your way through advanced animations in SwiftUI - WWDCNotes, <https://wwdcnotes.com/documentation/wwdc23-10157-wind-your-way-through-advanced-animations-in-swiftui/>
111. SwiftUI Animation Techniques (2026 Update for iOS 27), <https://nathanfennel.com/blog/swiftui-animation-techniques-2026>
112. withSpring | React Native Reanimated - Software Mansion, <https://docs.swmansion.com/react-native-reanimated/docs/animations/withSpring/>
113. iOS vs Android Haptics: Why the Gap Exists - Software Mansion, <https://swmansion.com/blog/what-is-the-difference-between-i-os-and-android-haptics/>
114. Underdamped spring formula changed - Flutter documentation, <https://docs.flutter.dev/release/breaking-changes/spring-description-underdamped>
115. Animate a widget using a physics simulation - Flutter documentation, <https://docs.flutter.dev/cookbook/animation/physics-simulation>