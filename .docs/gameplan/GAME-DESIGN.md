# Camera Collector: The World Through Another Lens — Master Design and Implementation Plan

> *"Some things cannot be seen. Some memories cannot be forgotten. And some photographs should never have been taken."* — supplied tagline (`FACT-USER`)

## Document control

| Field | Value |
|---|---|
| Game | **Camera Collector — The World Through Another Lens** |
| Slug | `camera-collector` |
| Package version | 1.0.0 (Standard preset; one-go delivery; Checkpoints 1–3 completed in one run) |
| Date | 2026-12-30 |
| Output root | `C:\Work\Game-dev\camera-collector\.docs\gameplan\` |
| Repository | `https://github.com/WaterWheelSite/camera-collector` (public, default branch `main`) |
| Source brief | User brief "Camera Collector — The World Through Another Lens" (`FACT-USER`, 2026-12-30); no other source material |
| Preset | **Standard** (`ASM-001`, `DEC-001`); depth only — features control module activation |
| Status | **Design and implementation-plan package complete; host-side design-data checks pass; prototype/playtest and release verification are `HOLD` (`Gate 4`, `Gate 6`)** |
| Owners | Producer, game/narrative designer, tech lead, art/UI lead, audio lead, QA/accessibility lead, legal reviewer (roles in `release-legal.md` §2.3; names at M1 staffing, `OQ-006`) |

**How to read this master:** this is the single master document for the package. Owning sections hold their rules and tables; this master summarizes them, snapshots the registers, records traceability/self-check and links the owning files instead of duplicating their rules. Where a summary and an owning file ever differ, the owning file and the Conflict Order in `SKILL.md` govern, and the difference is a defect to fix in `DEC`.

**Document map (all deliverables):**

| Area | Owning file(s) |
|---|---|
| Profile, classification, needs, hypothesis | `profile.md` |
| Module activation report | `module-activation.md` |
| Reuse audit | `reuse-register.csv` |
| Core mechanics, controls, objects, tutorial, hints | `mechanics.md` |
| Reward steps, colour combo, DM rows | `reward-map.md` |
| Ethics audit (`ETH-001`–`056`) | `ethics-audit.md` |
| Test cases, coverage, prototype protocol, playtests | `test-notes.md` |
| Screens, navigation, UI tokens, components | `screens-and-ui.md` |
| Content structure, curve, samples, pipeline | `levels.md` + `data/scenes/*.json` + `data/scenes/README.md` |
| Story, cast, mystery boxes, endings | `narrative.md` |
| Progression, Loose Parts, unlocks, simulator | `economy.md` + `tools/economy_sim_result.json` |
| Art direction, 2.5D look, contracts, budgets | `art-assets.md` + `data/asset-register.csv` |
| Animation, audio, music, haptics | `animation-audio.md` |
| Unity architecture, save, performance, build/CI | `technical-plan.md` |
| Accessibility, localisation, settings | `accessibility-localization.md` |
| Release, legal, privacy, licences, production | `release-legal.md` + `registers/policy-register.md` |
| Asset prompt pack | `asset-engine.md` |
| Requirements/IDs/registers/traceability | `registers/` (8 files) |
| Manifest, progress | `deliverable-manifest.md`, `PROGRESS.md` |
| Reproducible host tools | `tools/` (rule model, scene validator, economy simulator, builders, package validator) |

**N/A deliverables (no empty placeholder files):** `simulation.md` (authored puzzle state, not a systemic simulation), `ai-procedural.md` (all content handcrafted; no runtime AI/procedural generation), `monetization.md` (premium purchase; no ads/IAP/live ops), `retention.md` (finite story; no daily/streaks/notifications), `analytics-privacy.md` (no runtime analytics/telemetry/accounts/cloud; local saves only; privacy notice in `release-legal.md`).

## 1. Executive summary

**Camera Collector** is a story-driven **2.5D photography adventure** for PC/Steam (Steam Deck Verified target) about **Nico Voss**, a young camera repairer who inherits his missing grandfather's workshop and discovers that its cameras photograph layers of reality the world has forgotten. Players build cameras from modular parts — Frame, lens core (or a stable spliced pair), Shutter, Film and Filter — enter a live Viewfinder, frame hidden Fixations within a timing window, and develop a **Keeper Print** that resolves a forgotten place while applying an authored **Recoil** change to the present. Every unsealed change is freely reversible; sealed changes become part of the city.

The game is a premium one-time purchase (base USD 19.99 assumption), offline, single-player, family-friendly for ages 10+, with **no ads, IAP, telemetry, daily loop or notifications** (`DEC-004`, `DEC-017`). Launch content is 4 Quarters × 3 handcrafted story Exposures = 12, plus 4 optional Echo Studies, 36 story Fixations, 12 Echo Prints, 40 skippable two-line story beats, 4 mystery boxes, a modular workshop, 16 Album cards (+2 ending cards), 4 optional comfort modules, 6 cosmetic restorations, and two complete endings with replay of the other. The story follows The Last Exposure, The Erasure and Elias's self-erasure, ending in an unhurried choice: **The Keeper's Exposure** (bring Elias back, expose the hidden world to the Erasure) or **The Unfinished Frame** (leave him a beloved print, keep the hidden world veiled).

**Status in one line:** complete design and implementation-plan baseline; **10/10 sample scenes replay KEEPER**; **economy simulator PASS (30,000 runs)**; **asset prompt pack PASS (363 generated + 176 source-only, 0 missing)**; **0 open ethics FIX at design**; **prototype result and release readiness are honestly `HOLD`** because no Unity build or playtest exists in this repository.

## 2. Profile, needs and hypothesis (owner: `profile.md`)

- **Player fantasy:** a young repairer with a dusty workshop, a missing grandfather's tools, and cameras that show what the world has forgotten.
- **Player promise:** *"Build the camera, frame the hidden layer, and decide what your photograph changes in the world you return to."*
- **Core action:** scout a 2.5D diorama -> build/tune a camera -> enter Viewfinder -> frame 2–3 Anchor Tags -> hold focus and release inside a window -> develop Keeper or Soft Print -> Recoil/resolve -> seal the Exposure Plate.
- **Core rule:** `Reach` must cover subject distance, `Clarity` (with film/filter condition bonuses) must meet the Fixation threshold, `ExposureTime` must fit the timing window and every tag must lie inside the ±0.42 safe frame; every release produces a Keeper Print or a non-punitive Soft Print with an exact diagnostic.
- **Win / fail / stop:** an Exposure seals when all required Fixations and the Plate are resolved; **no fail state exists**; every Exposure ends with an autosaved summary and clean stop; Hub/Bench/Album/Journal are safe stops.
- **Session target:** 35–60 minutes (one Exposure + bench/story); main path 8–10 hours; completionist 11–13 hours (`ASM-006`, `ASM-029`; unmeasured).
- **Player Needs Profile:** explorer + builder/tinkerer (primary), mystery narrative player / collector / relaxer (secondary). Top needs: **curiosity & insight**, **autonomy & ownership**, **relatedness & meaning**. Not targeted: competition, social pressure, urgency/FOMO, daily streaks, spending status, gambling-like rewards.
- **Classification axes (separate):** genre mystery adventure / exploration / camera crafting; session = level session by Quarter with workshop hub; content = 4 Quarters, 12 Exposures, 4 studies, 1 Hub; dimension **2.5D** (plane-constrained 3D meshes + FAR/MID/NEAR/FG painted layers + 2.5D-look UI); camera fixed side-view perspective (FOV 32°, 6° tilt, horizontal follow, no free camera); art "rain-warm archival storybook"; interaction move/interact/bench/Viewfinder/focus/expose/switch/rewind/choice; narrative character-led linear with one final binary choice and two endings; complexity layered; platform Windows 10/11 Steam + Steam Deck target, keyboard+mouse and XInput gamepad; business model premium one-time purchase; production scale small team (6–7), 10–12 months; audience 10+ family-friendly.
- **Falsifiable Experience Hypothesis:** *"For curious, creative players aged 10+ who enjoy quiet exploration, tactile making and fair photographic puzzles, Camera Collector delivers the fantasy of a young repairer who builds cameras that reveal forgotten layers of his city while each keeper photograph changes the present, through assembling a Frame, Lens, Shutter, Film and Filter and framing anchor tags in a timing window; and it succeeds if, in a moderated prototype playtest with 5 target players, at least 4 of 5 understand the goal of the first two prototype scenes unaided, at least 4 of 5 can explain unprompted why a camera build succeeded or failed (Reach, Clarity, Exposure Time, or lens layer), at least 4 of 5 want to build another camera or reveal the next Fixation, median enjoyment is at least 4/5, median perceived fairness is at least 4/5, and there are zero crashes or P0 blockers."*
- **The one thing that must be fun:** the **Viewfinder reveal** — composing a camera and frame, watching a hidden layer resolve, and feeling the Recoil make it consequential.
- **Largest design risk:** camera building becomes a stat spreadsheet / icon matching, or Recoil feels like arbitrary punishment (`RSK-001`, `RSK-002`).
- **Largest technical risk:** five layers, five spliced pairs and 25 modular parts stay coherent at 60 FPS on Deck/minimum PC while the Viewfinder composites live layers and Recoil settles without leaks or save corruption (`RSK-003`, `RSK-009`, `RSK-015`).
- **Smallest prototype:** Unity 2.5D greybox of `E-01` + adapted `E-04` (20–30 min) with Bench, Time/Reflection, a Keeper/Soft cycle, Rewind, Recoil, Seal, save stub, settings and 14 `TEMP-ASSET` blockouts; protocol and thresholds in `test-notes.md` §5.
- **Module activation:** 18 ACTIVE, 5 NOT APPLICABLE, 0 BLOCKED (see `module-activation.md`; N/A reasons copied in the manifest and §21).

## 3. Reuse audit summary (owner: `reuse-register.csv`)

Gate 2 inspected the WaterWheel organization repositories, the workspace and Unity's package stack on 2026-12-30. **25 evidence-backed rows: 16 NEW, 8 REUSE, 1 CONFIGURE.**

- `ORG-PIPE-01` WaterWheel `unity-publishing-pipeline` — **CONFIGURE** for build/release orchestration once a Steam/Deck profile exists and ownership/licence is confirmed (no licence file detected; README describes six proven targets, mostly web/Android/Linux).
- `ORG-SKILLS-01` WaterWheel `game-dev-unity-skills` — **REUSE** as reference/conventions only; no runtime dependency.
- **7 Unity/platform rows** (Unity 6 LTS + URP, Input System, TextMeshPro/Unity UI, Unity Localization, Addressables, Cinemachine, Test Framework) — **REUSE** as portfolio-standard packages, pinned in the manifest at project start.
- **11 new runtime systems** (`GAME-001`–`011`: camera build/stat, exposure evaluator, scene state/Recoil/seal, ledger, save, UI/tutorial/hints, feedback director, audio director, Bench/preview, Album/Journal/Map state, dialogue director), **2 art families** (`ASSETS-01/02`), **1 audio family** (`AUDIO-01`) and **2 host tools** (`TOOL-01/02`) — **NEW**, each with a reuse-failure rationale; no Camera Collector code/art/audio existed before this package.

## 4. Core mechanics summary (owner: `mechanics.md`)

**Camera grammar (25 visual module assets; exact values in `tools/game_rules.py`):**

| Family | IDs / count | Effect |
|---|---|---|
| Frames (4) | `FRM-01` Field (Reach +0, Clarity +1, Time +0.0 s), `FRM-02` Rangefinder (+2 m, +0, -0.1 s), `FRM-03` Studio (+4 m, +2, +0.3 s), `FRM-FIRST` First Camera (Reach 18 m, Clarity 6, Time fixed 0.50 s, all layers + LAST) | Reach, Clarity, time |
| Lens cores (5) | `LNS-TIME` Time (12 m), `LNS-REFL` Reflection (11 m), `LNS-SPEC` Spectral (10 m), `LNS-MACRO` Macro (6 m), `LNS-MOTION` Motion (9 m) | Layer ability + base Reach; base time 0.50 s |
| Spliced pairs (5) | `THEN_HERE` Time+Reflection; `SMALL_VISITORS` Spectral+Macro; `TICK_TOCK` Macro+Motion; `MIRROR_MOVE` Reflection+Motion; `AFTERIMAGE` Time+Motion | Supports both constituent single layers or an exact-pair Fixation; Reach = lower lens -1 + frame, Clarity = frame+shutter-1, base time 0.60 s |
| Shutters (3) | `SHT-LEAF` (+0, -0.1 s), `SHT-FOCAL` (+1, 0), `SHT-LONG` (+2, +0.5 s) | Clarity/time trade-off |
| Films (4) | `FILM-SILVER` (low light, reflection); `FILM-COLOR` (backlit, shimmer); `FILM-PAN` (motion, low light); `FILM-ORTHO` (tiny, none) | +1 Clarity per matching condition |
| Filters (4) | `FLT-NEUTRAL` (none), `FLT-AMBER` (low light, backlit), `FLT-CYAN` (reflection, shimmer), `FLT-POLAR` (reflection, motion) | +1 Clarity per matching condition (max +2 film+filter) |

**Formulas:** prime `Reach = lens.baseReach + frame.reach`; `BaseClarity = frame.clarity + shutter.clarity`; `ExposureTime = max(0.3, 0.50 + frame.time + shutter.time)`; compound uses `min(lens reaches) - 1`, `0.60` base time and `-1` Clarity. Optional comfort modules (45 parts each): `MOD-WIDE` +1 m Reach, `MOD-REST` -0.1 s (floor 0.3), `MOD-SOFT` +1 Clarity only when film+filter both miss, `MOD-THIRD` third prepared slot. Story modules unlock by Seal; rebuilding is free; two camera slots default (A/B).

**Capture rule:** Keeper Print at a 60 Hz release tick iff layer/pair support, `distance <= Reach` (distance = hypot(dx, 0.6·dy)), `Clarity(condition) >= min_clarity`, `ExposureTime <= window_s` (+0.30 s with free Focus Assist), all 2–3 Anchor Tags inside `|dx|,|dy| <= 0.42`, reticle within 0.12 of center/any tag, and release inside a repeating 2.0 s window (`window_s` 0.4–1.5 s). Otherwise a **Soft Print** with an exact diagnostic; no fail, no health, no timer, no score/stars. Rewind reverses unsealed captures LIFO; Reset returns to the entrance; Seal requires all required Fixations + Plate, optionally confirms if Echo Print is missing, is idempotent and makes Recoil permanent. **Recoil** is one authored visible present trace per Keeper Print; Soft Prints only apply a reversible 1.5 s ripple. Entering Viewfinder, Bench/Pause, focus loss and dialogue freeze the rule clock. 22 objects (`OBJ-001`–`022`) all have idle/action/resolve states and real `ANM-GP` IDs; physics is `N/A — deterministic rules only`. Hints: free unlimited Read/Focus/Plan from validated solution, quiet offer after 3 Soft Prints or 6 minutes once per Fixation/attempt (disable-able), free Hold-Free and Focus Assist. 15 mechanics `MECH-001`–`015`, each with mastery arc, Psych Rationale/evidence strength and UX risk.

## 5. Content summary (owner: `levels.md`, `data/scenes/`)

- **4 Quarters:** Q1 Lantern Row (Time; bakery that was), Q2 Tideglass Baths (Reflection, Spectral, Then/Here; Lamplighter), Q3 Pocket Foundry (Macro, Small Visitors, Tick-Tock, Motion; tiny sanctuary and First Camera crystal), Q4 Meridian Station (Motion, Mirror Move, Afterimage, First Camera; Elias's disappearance and choice).
- **12 story Exposures** (3 required Fixations each, 36 total; 1 optional Echo Print each, 12 total; 3 beats each, 36 beats): `E-01` The Street That Wasn't (Tutorial), `E-02` Bakery at Half-Past (Easy), `E-03` The Lantern Keeper's Round (Easy), `E-04` The Drowned Gallery (Medium), `E-05` Guests in the Chlorine (Medium), `E-06` Mirror Bath (Hard), `E-07` The Sixty-Second City (Easy relief), `E-08` Loom of Small Hands (Medium), `E-09` The Grand Escapement (Expert), `E-10` The Train That Left at Nine (Medium), `E-11` Two Clocks, One Platform (Hard), `E-12` The Last Exposure (Expert/story).
- **4 optional Echo Studies** (no story gates, 15 parts each): `X-01` Pigeon Post (Relax, 2 Fixations), `X-02` Bathhouse Echo (Bonus, 3), `X-03` Tiny Parade (Relax, 2), `X-04` Terminus Rehearsal (Bonus, 3).
- **10 fully specified samples** in `data/scenes/`: `E-01`, `E-02`, `E-04`, `E-05`, `E-06`, `E-07`, `E-09`, `E-12`, `X-01`, `X-02`, with full geometry, tags, Recoil, resolves text, hints, beats and solutions. **Host validation/replay: 10/10 scenes PASS; negative fixtures PASS; 40 required + 10 optional captures replay KEEPER.**
- **Unlock schedule:** start Field/Time/Leaf/Silver/Neutral; after `E-01` Rangefinder/Amber/Long; after `E-02` Polar; after `E-03` Reflection/Focal/Color/Cyan; after `E-04` Spectral/Pan; after `E-05` Studio/Then/Here; after `E-06` Macro/Ortho; after `E-07` Small Visitors; after `E-08` Motion/Tick-Tock; after `E-09` Mirror Move; after `E-10` Afterimage; after `E-11` First Camera; after `E-12` post-game choice replay. Story modules never cost currency.
- **Difficulty curve:** sawtooth ramps with relief (`E-07` Easy after `E-06` Hard; `E-10` Medium after `E-09` Expert; optional Relax studies), one new module/pair every 1–2 story units; targets `ASM-023` (tutorial >=95%, Easy >=85–90%, Medium 70–75%, Hard 55–60%, Expert 45–50% first-try; unvalidated).
- **Content pipeline:** `exposure-scene/1` JSON -> `SceneSchemaValidator` -> rule replay/negative fixtures -> Review -> human play check -> Round 2 -> release; `tools/build_scene_data.py` + `tools/validate_scenes.py` reproduce sample data/check; rollback via previous bundle/local manifest; no post-launch content committed (`ASM-026`).

## 6. Narrative summary (owner: `narrative.md`)

- **Premise/world rules:** Elias Voss disappeared after founding/working with **The Last Exposure**; its cameras photograph forgotten layers; **The Erasure** removes unnoticed places/people/events; every Keeper Print lifts a present trace (the **Recoil**); sealed Recoil is permanent; the **First Camera** photographs the truth behind reality and can restore what was erased, at the cost of making it visible to the Erasure and everyone.
- **Cast (`CH-01`–`CH-05`):** `CH-01` Nico Voss (player; wants to find Grandpa/fix the street; flaw: treats mystery as repair job to finish/collect; change: learns to witness and care for what a photo changes); `CH-02` Elias Voss (missing grandfather; wants protect city; flaw: carries every cost alone/chooses for others; change: trusts Nico with the choice in his last print); `CH-03` Mira Okonkwo (archivist, last active Last Exposure; wants keep memories safe; flaw: withholds truths to protect; change: shares burden and stands beside Nico); `CH-04` Pell (tiny Pocket Foundry mapmaker; wants map Giant World; flaw: reckless curiosity; change: learns being seen is not being conquered); `CH-05` The Lamplighter (erased lamplighter in reflection; wants be remembered; flaw: clings to one pool/night; change: lets water remember him and says goodbye). All appear in `ANM-CH-*`, `SFX-CH-*`, portraits.
- **40 beats `STB-001`–`STB-040`:** exactly two lines each (<=72 characters), skippable, replayable in Journal, mapped to scenes/screens; warm, family-friendly 10+ tone. Midpoint/Quarter arc: Q1 questions the camera/Recoil; Q2 meets the Lamplighter/guests and spliced optics; Q3 discovers Elias's tiny sanctuary and First Camera crystal; Q4 learns he photographed himself out; finale offers the two endings.
- **Mystery boxes:** Q1 why the old camera shows a vanished street (planted `E-01`, recalled `E-02`, answered `E-03`); Q2 who the Lamplighter is and why only Reflection/Spectral see him (planted `E-04`, recalled `E-05`, answered `E-06`); Q3 what the tiny city keeps (planted `E-07`, recalled `E-08`, answered `E-09`); Q4 where Elias went (planted `E-10`, recalled `E-11`, answered `E-11`/solved `E-12`). All answers in the main path; none requires optional content.
- **Endings:** `CHOICE-A` **The Keeper's Exposure** — restore Elias, every hidden layer becomes visible to the city, the Erasure is exposed and the city organizes to attend to forgotten places; hopeful/awake/risky. `CHOICE-B` **The Unfinished Frame** — Elias remains a beloved developed print, First Camera is kept dark/shared, the hidden world stays veiled; quiet/protective/bittersweet. Both are complete, equal, no "best" label, flagged in save, grant an Album card, and can both be seen from one purchase by revisiting the finale from the Hub.
- **World changes:** Hub/bulbs/photo wall/boiler gauge/window and city cards update at each Quarter and ending; six cosmetic restorations add purely visual fixtures. Narrative state: `beat_seen`, `mystery_answered`, `ending_seen`, `active_ending`, `postgame`, `album_cards`, `recoil_flags`. Text is keyed (`STB-NNN.L1/L2`) and never baked.

## 7. Progression and economy summary (owner: `economy.md`)

- **Only currency:** `CUR-01` **Loose Parts** (start 0; cap 9999; never sold, never random, no timer). **Maximum obtainable 480** = first clears 12×20 = 240 + story Fixations 36×3 = 108 + optional Echo Prints 12×6 = 72 + studies 4×15 = 60. **Guaranteed story earn 348.**
- **Optional sinks 480** = 4 comfort modules ×45 = 180 (`MOD-WIDE` +1 m Reach; `MOD-REST` -0.1 s exposure floor 0.3; `MOD-SOFT` +1 Clarity only when film+filter miss; `MOD-THIRD` third prepared slot) + 6 cosmetic restorations ×50 = 300 (`COS-01` Darkroom Lamp, `COS-02` Plant Shelf, `COS-03` Photo Wall, `COS-04` Kettle Corner, `COS-05` Window Awning, `COS-06` Gramophone Shelf). All optional; zero game effect from cosmetics; no gameplay upgrade is required.
- **Zero-spend completion:** story, all fixed unlock modules, First Camera and both endings need 0 parts; all story modules unlock by Seal. Unlock schedule is illustrative by elapsed play, not time-gated (Day 1 first Q1 units/modules; Day 7 Q1–Q2; Day 30 post-game/collector 10/10 items and 0 balance).
- **Integrity:** idempotency keys per grant/purchase; negative balance rejected; no timer/daily/offline earnings so device clock is irrelevant; atomic ledger + save; no repeatable income; no dominance or inflation; duplicated claims protected.
- **Simulator (`tools/economy_sim.py`, 10,000 runs per cohort, seeds 20261230–20261232): PASS.** Saver: 100% story, 0 negative, 0 blocked, spent 0, ends 348/399/462 (min/median/max). Comfort-first: 100% story, 0 negative, 0 blocked, owns 7–10 items (median 9), ends 0/23/49. Collector: 100% story, 0 negative, 0 blocked, owns 10/10, spends 480, ends 0. Host-side only; Unity ledger tests/pacing playtest remain HOLD.

## 8. Screens and UI summary (owner: `screens-and-ui.md`)

- **28 screens/overlays:** `SCR-BOOT-01`, `SCR-MENU-01`, `SCR-SAVE-01`, `SCR-INTRO-01`, `SCR-HUB-01`, `SCR-BENCH-01`, `SCR-LOADOUT-01`, `SCR-MAP-01`, `SCR-BRIEF-01`, `SCR-GAME-01`, `SCR-VIEW-01`, `SCR-PRINT-01`, `SCR-PAUSE-01`, `SCR-HINT-01`, `SCR-COMPLETE-01`, `SCR-COMPLETE-02`, `SCR-DIALOGUE-01`, `SCR-ALBUM-01`, `SCR-JOURNAL-01`, `SCR-RESTORE-01`, `SCR-FINALE-01`, `SCR-ENDING-01`, `SCR-CREDITS-01`, `SCR-SETTINGS-01`, `SCR-CONTROLS-01`, `SCR-A11Y-01`, `SCR-ERROR-01`, `SCR-CONFIRM-01`. Omitted with reasons: shop/purchase/restore, ad offers, consent/privacy, daily reward/puzzle, notifications, rate prompt, parent gate, language screen, online/offline error, web fullscreen.
- **Rules:** Back (`Esc`/`B`) closes top popup then parent; in Explore Back opens Pause; in Finale Back only shows help (never selects); in Dialogue Back skips and saves beat to Journal. 300 ms navigation/confirm debounce (200 ms Bench selection last-wins); focus loss auto-pauses/freezes tick/mutes and saves; focus restored to invoker after popups. Main menu max 4 primary actions, largest Continue/Play, honest next-Exposure card (max +35 / 29 guaranteed), no daily.
- **2.5D UI look:** 45° top-left light, 8 px button/6 px card/10 px modal bevels, highlight `#FFF1C9`, shadow `#0D151A` (0 6 12 px 35%; modals 0 12 24 px 42%), 3–4 layers, 2–3 stop gradients, 4 px ink outline, pressed travel 8 px (70 ms press / 180 ms spring), elevation 0–3, 9-slice rules; no flat unshaded final rectangles.
- **Colour tokens (measured ratios in screens-and-ui.md §5):** `bg-deep` #101A21, `bg-base` #17222B, `bg-raised` #23343F, `surface` #F3E6CC, `surface-alt` #E7D6B5, `primary` #2E7D73, `primary-hover` #3A9588, `primary-pressed` #1F5F58, `secondary` #C9903A, `secondary-pressed` #A8712B, `accent` #E45C3A, `text-primary` #17222B, `text-secondary` #46555C, `text-on-dark` #F3E6CC, `text-on-dark-secondary` #C7D3D6, `success` #23704A, `warning` #8A5A12, `error` #9E3329, `disabled-surface` #D8D0BD, `disabled-content` #5F6A6D, `focus` #FFE28A, `selected` #2E7D73, `pressed` #A8712B; layer colours time #F2B65A / reflection #7FD8CC / spectral #C9B8FF / macro #A6B85A / motion #E45C3A / first-last #FFE7A8, each with a unique sigil/pattern. Text pairs pass 4.5:1/3:1; full table in §5 there.
- **Typography:** Fraunces (display, OFL 1.1) + Atkinson Hyperlegible (body, OFL 1.1), fallbacks Georgia/system sans; title 64, heading 44, subheading 32, body 26/36 (min 24), caption 22, button 28, numeric 32; 150% scaling; 40% expansion; keyed strings only.
- **Layout:** 1920x1080 reference, 16:10–21:9 + 4:3 clamped; CanvasScaler match 0.5; 8 px spacing grid; safe-area 5%; six-resolution test matrix (1280x800, 1280x720, 1920x1080, 2560x1440, 3440x1440, 1024x768). **UI assets:** 8 panels, 27 button states, 26 icons, 10 HUD, 15 map, 16 Album prints, 12 FX, 10 store assets; complete rows in `data/asset-register.csv` and prompts in `asset-engine.md`. Scene/prefab/Canvas sorting/folder plan in §9 there.

## 9. Art direction summary (owner: `art-assets.md`)

- **Pillars/adjectives:** luminous, tactile, nostalgic, curious, handcrafted; "rain-warm archival storybook"; six described mood images; calm teal/ink/cream base with brass/amber and violet/lilac hidden-layer glows, coral reserved for reward Step 4. No horror, gore, neon cyberpunk, gambling imagery, existing IP or baked text.
- **2.5D definition:** 3D meshes constrained to X–Y plane at Z=0 + painted FAR/MID/NEAR/FG layers (parallax 0.15/0.40/0.80/1.20) + 2.5D-look UI; fixed side-view camera FOV 32°, 6° tilt, horizontal follow; contact shadows from top-left.
- **Asset register (`data/asset-register.csv`): 203 rows** = 201 generated visual/store/FX assets + 2 source-only OFL fonts, all 23 contract columns populated. Breakdown: 20 environment layers (5 envs ×4), 5 character meshes + 5 portraits, 25 camera modules, 22 world objects, 71 UI (8 panels + 27 button states + 26 icons + 10 HUD), 15 map, 16 Album prints, 12 FX sheets, 10 store/launch, 2 fonts. 3D rows include mesh/rig/LOD/collision/materials; 2D rows include pivot/import/9-slice/atlas/sorting.
- **Quarter looks:** Q1 teal/amber rainy cobbles, bakery awning, lamps; Q2 cyan/cream/verdic art-deco pool, mirror gallery, sea glass; Q3 amber/violet boiler-room with giant gears + tiny brass-roofed city; Q4 violet/gold hill station, twin clocks, platform nine, timetable pages; Hub cream/teal workbench, rainy window, photo line, red safelight. Visible restoration per Quarter and ending as listed in `art-assets.md` §1 and `narrative.md` §6.
- **Budgets/naming/atlas:** UI atlases <=2048 max (4 px padding, no mipmaps), env 3840x2160 master/2560x1440 runtime, character atlas 2048, FX sheets 1024x512 (4x2 cells of 256), Album 768x1024 runtime, store exact sizes verified at submission; build <=3.0 GB, env texture <=650 MB, audio <=120 MB (`ASM`). Placeholders `TEMP-ASSET-001`–`014` prototype-only; zero in release. Generated concepts require human finish and in-engine review.

## 10. Animation and audio summary (owner: `animation-audio.md`)

- **178 ANM IDs:** 20 UI/button states, 12 screen transitions, 7 map, 41 character (Nico 12, Mira 8, Elias 6, Pell 8, Lamplighter 7), 66 gameplay-object (22 objects ×3 states), 20 ambient layer loops (5 envs ×4), 12 generated FX sheets. Every row has target, trigger, duration, easing, loop flag, layers, interrupt, reduced-motion alternative, sound/haptic and priority. Buttons have full state set with 8 px travel, 70 ms press, 180 ms spring-back, focus ring, locked/success/error; no colour-only changes.
- **Audio:** 76 SFX bases -> **148 variant files** across UI (12 bases/24), camera (17/35), world (12/24), characters (20/40), ambience (5 loops), reward (10/20); **9 MUS IDs -> 14 files/stems** (Workshop A/B, Q1 A/B, Q2 A/B, Q3 A/B, Q4 A/B, Viewfinder, Seal stinger, Ending A, Ending B); **8 HAP patterns**. Mixer Master 0/Music -4/SFX -2/UI -4/Characters -3/Ambience -8 dB; full mix about -16 LUFS, stems -18 LUFS, peak <-1 dBTP; 200 ms quiet dip before Step 4/5; music duck -6 dB (attack 80 ms/release 250 ms); 32-voice cap (24 SFX + 8 UI); 2–4% pitch variation; 1.5–2.5 s crossfades; focus-loss mute/duck; sound-off substitutes by group; captions default On; reduced-motion rules; photosensitivity <=3 flashes/s and no full-screen white flash. All SFX/MUS are original; no third-party library assumed.

## 11. Technical plan summary (owner: `technical-plan.md`)

- **Baseline:** Unity 6 LTS `6000.0.x` (exact patch pinned at project start) + URP 17.x 3D renderer, IL2CPP Windows x64, Windows 10/11 + Steam Deck SteamOS 3 target, Input System 1.11.x, TextMeshPro/Unity UI, Unity Localization 1.5.x, Addressables 2.x, Cinemachine 3.x, Test Framework 1.4.x, Git+LFS. No web/mobile/console target. All versions pinned in manifest at project start.
- **Architecture:** `CC.Domain` (pure C# rule model; no UnityEngine), `CC.Application`, `CC.Infrastructure`, `CC.Content`, `CC.Presentation`, `CC.Tools` (Editor), `CC.Tests.EditMode/PlayMode`; Boot/MainMenu/Hub/Map/shared Exposure + additive overlay prefabs; Addressable per-Quarter groups. `SYS-001`–`018` (InputRouter, SceneLoader/ContentLoader, CameraRuleService, ExposureEvaluator, SceneStateService, ProgressionLedger, SaveService, AudioDirector, FeedbackDirector, ScreenStack/UIManager, TutorialHintService, LocalizationService, SettingsAccessibility, AlbumJournalState, CharacterDialogueDirector, QAReplayHarness, ContentValidator/BuildPipeline, ErrorRecovery/Logging); ads/IAP/analytics/consent/notifications are `N/A` with no SDK/network.
- **Determinism:** no physics-dependent outcomes (`N/A`); 60 Hz fixed rule tick; integer-tick window checks; state hash; 100-run repeatability on 2 device classes; Bench/Viewfinder/Hints/host replay share one rule model; presentation RNG seeded and excluded from state.
- **Save:** 3 local slots + global settings; JSON v1 <=512 KB; atomic `.tmp` write, `.bak`, CRC32, schema version/migration chain; autosave at Seal, capture/checkpoint, beat seen, unlock, purchase, ending, setting (250 ms debounce); corrupt primary -> backup with notice; both corrupt -> Error, no overwrite; newer save refused; local only, no cloud/reinstall restore; device clock irrelevant (no timers).
- **Performance budgets (`ASM`, PC/Deck):** 60 FPS target / 30 floor; draw calls <=250 min/Deck, <=300 recommended/high; working memory <=2.2 GB min PC, <=2.8 GB Deck/recommended, <=3.2 GB high; texture <=520–750 MB; audio <=90–120 MB; build <=2.6 GB min/Deck, <=3.0 GB recommended/high; cold start <=8 s PC / <=9 s Deck; Exposure load <=4 s; Reset <=0.8 s; GC <=1 KB/frame; 30-minute soak required. 30-min soak/Deck verification HOLD.
- **Build/CI/rollback:** semantic version + build; reproducible steps (builders, validators, Unity batch, EditMode, PlayMode, content validation, Windows x64 build, size/dependency scan, artifact+SHA-256); `unity-publishing-pipeline` CONFIGURE later; previous Steam depot build is rollback; local content manifest can disable a bad scene ID preserving flags. Debug/cheat overlay QA-only under `DEVELOPMENT_BUILD || UNITY_EDITOR`, stripped in release by CI metadata scan + manual F1 check.

## 12. Accessibility and localisation summary (owner: `accessibility-localization.md`)

- **20 measurable requirements `A11Y-01`–`20`**, each linked to tests: contrast (4.5:1/3:1, measured tokens; High Contrast 7:1+), colourblind palette + icon/pattern/text backups (protanopia/deuteranopia/tritanopia/greyscale), full sound-off play via visual cues and captions default On, reduced-motion full playthrough, 150% text + six-resolution matrix, keyboard-only/gamepad-only/remap/focus restoration, 48 px pointer targets, screen-reader labels/announcements, <=3 flashes/s and no full-screen white flash, accessible tutorials, free Focus Assist (+0.30 s = 18 ticks), Hold-Free two-tap focus, reticle sensitivity 0.5x–2.0x, haptics toggle off by default, safe pause/exit.
- **Localisation:** English-only launch (`en`), every user-facing string keyed; no baked UI text (store wordmark overlay exception); 40% expansion allowance; 140% pseudo-localisation pass; Fraunces + Atkinson Hyperlegible OFL 1.1 with Latin Extended coverage/fallback; integer/plural formatting; RTL `N/A — not launch scope`; content tone check per language in future; font licences in `release-legal.md`.
- **Status:** specs complete; contrast/colourblind/150%/pseudo-locale/screen reader/flash/external review are **HOLD** until build (`OQ-011`, `OQ-014`).

## 13. QA, prototype and Gate 4 status (owner: `test-notes.md`)

- **30 requirements (`REQ-001`–`030`), all Specified with linked tests; 106 actual test cases**, steps/expected/priority/platform; coverage: UI 15, CORE 18, CONT 8, ECO 6, SAVE 6, NAR 6, ANM 4, AUD 7, A11Y 16, PERF 5, ASSET 4, REL 4, ETH 4, PT 3. Requirement coverage 30/30; traceability 136 rows (`registers/traceability.csv`).
- **Prototype (Gate 4, `TC-PT-001`):** E-01 + adapted E-04, 20–30 min, 14 `TEMP-ASSET` placeholders, full minimal flow; 5 target players (guardian consent for minors, adult consent otherwise), tasks/measures/privacy/iteration rules in `test-notes.md` §5. **Current outcome: `HOLD — awaiting prototype test results` (`OQ-004`). No prototype build or playtest exists; no PASS is claimed.** Pass thresholds: goal understanding >=4/5, build reasoning >=4/5, want-next >=4/5, median enjoyment/fairness >=4, Bench-to-rebuild <=90 s, >=4/5 say building/tuning, zero crashes/P0, <=100 ms feedback.
- **Playtest rounds:** Round 1 prototype (M1), Round 2 vertical slice/content (M3/M5, 5–8 players incl. >=2 accessibility/low-skill), soft launch/beta (M6, 20–40 testers, opt-in survey/store aggregates since no in-game telemetry). **15-case regression smoke list** in `test-notes.md` §7. Device matrix: Minimum PC, Steam Deck, Recommended PC, accessibility review.
- **Host-side design-data evidence (not runtime tests):** scene validator 10/10 + negative fixtures PASS; economy simulator 30,000 runs PASS; package validator PASS; asset-engine coverage PASS (363 generated, 176 source-only, 0 missing); saved in `tools/validation_result.txt`/`economy_sim_result.json`.

## 14. Release, legal and production summary (owner: `release-legal.md`, `registers/policy-register.md`)

- **Policy register:** `POL-001`–`POL-012` checked 2026-12-30 (Steam assets/page/Deck/refunds/AI disclosure, ESRB/PEGI/IARC, GDPR/COPPA/CCPA, WCAG 2.2 AA), next review 2027-03-31; IARC/CCPA URLs returned no response and FTC returned 403 to automated check — browser/legal verification required; all consuming sections say "verify current platform policy".
- **MVP scope:** E-01 + adapted E-04 + Bench + 2 slots + Save/Settings/accessibility toggles + 14 placeholders. **Launch scope:** full 12 Exposures + 4 studies + both endings + Album/Journal + 4 comfort modules + 6 restorations + full accessibility + 3 local save slots. **Cut list (in order):** `X-03`, `X-04`; `COS-05`, `COS-06`; `MOD-SOFT`, `MOD-THIRD`; preview storyboard polish; Hub ornament; extra store lifestyle art. **Never cut:** main 12-Exposure path, both endings, Rewind/hints, Bench/stat parity, save integrity, accessibility baseline, Recoil/Seal contract, ethics/legal checks.
- **Production:** RACI for producer/designer/tech lead/Unity dev/art/UI/audio/QA-a11y/legal; milestones M0 paper (2 days) -> M1 greybox prototype (weeks 1–4) -> M2 design baseline (week 5) -> M3 vertical slice (weeks 6–10) -> M4 content (weeks 11–28) -> M5 beta/Round 2 (weeks 29–34) -> M6 soft launch (weeks 35–38) -> M7 launch (weeks 39–40) -> M8 90-day post-launch; all durations `ASM`. Budget USD 220k–300k cash assumption (`ASM-014`, `ASM-025`).
- **Store/launch:** Steam checklist, 10 store generated assets (`AST-STORE-001`–`010`), exact-size verification in Steamworks at submission, factual short/long copy and bullets, 20–25 s preview storyboard, 5 real-gameplay screenshot plan, target ESRB E10+/PEGI 7 (questionnaire at beta; HOLD). **No misleading, guaranteed-retention/revenue/addiction or best-ending claims.**
- **Soft launch (2–4 weeks):** no in-game telemetry; evidence from moderated playtests, opt-in surveys, store aggregates, reviews and support; gates (>=99% crash-free, tutorial >=4/5, median enjoyment/fairness >=4, review sentiment >=70%, accessibility critical all pass, plus the remaining gates in `release-legal.md` §4, `ASM`); failed gate delays launch and requires fix/re-test with >=3 testers.
- **90-day plan:** weeks 1–2 stabilise/hotfix; 3–4 tune from evidence; 5–8 first patch; 9–12 second patch/retrospective; previous Steam build is rollback; no live events/FOMO/paid content; review response within 3 business days (`ASM`).
- **Legal/privacy:** no personal data collected by developer; local save/settings only; no accounts/ads/IAP/telemetry/cloud; no consent/parent gate triggered inside game; privacy notice outline/data inventory in `release-legal.md` §5.3; terms follow Steam standard; licence register `LIC-001`–`015` (2 OFL fonts, Unity packages, Git LFS, org repo caveat, original art/audio with commission assignment pending, Python stdlib); formal trademark/IP search **HOLD** (`OQ-001`); licence/commission ownership **HOLD** (`OQ-009`); age-rating final **HOLD** (`OQ-010`); sign-off table all HOLD.

## 15. Asset prompt pack summary (owner: `asset-engine.md`)

- Generated by `tools/asset_specs.py` -> `tools/build_assets.py`; **363 generated prompts**: 201 visual/store/FX assets (179 non-animation/non-store + 12 generated FX sheets + 10 store), 148 SFX variant files, 14 music files/stems. **176 source-only rows**: 2 OFL fonts, 166 authored ANM clips, 8 haptic patterns. **Missing 0; prompt check failures 0; coverage PASS — zero missing prompts.**
- Every visual prompt repeats style adjectives, exact palette hexes, composition/subject count, output size/format/pivot/alpha/9-slice, 2.5D-look rules for UI, and a negative list; every FX sheet defines 4x2 cells of 256 px/8 frames/333 ms; every audio prompt states type, mood, instruments/timbre, length, BPM/key (music), loop points/flag, mix group, loudness and avoid list; each row has a concrete acceptance check. No `TEMP-ASSET` final prompt row; no existing IP/watermark/gambling/misleading imagery.
- Prompts are production inputs requiring human finish, in-engine import review and Steam AI-content disclosure answered truthfully (`POL-005`).

## 16. Ethics summary (owner: `ethics-audit.md`)

**Full Standard audit: 56 rows `ETH-001`–`ETH-056`, 21/21 `EQ-01`–`EQ-21` covered, 56 PASS at design, 0 open FIX, RC re-audit HOLD.** No paid randomness, gambling look-alike, fake urgency/scarcity, pay-to-win, paywall, guilt/shame copy, purchase prompt, ads, manipulative notifications or unconsented data collection exists. Absent systems (daily/streaks, ads, rewarded continue, paid hints, notifications, analytics/consent) are explicitly documented with reasons. Thank You Test answered YES by design for core reveal, workshop/economy, story/endings and full product; playtest validation and RC re-audit remain HOLD.

## 17. Register snapshots

| Register | Count / current state |
|---|---|
| Requirements | 30 (`REQ-001`–`030`: P0 18, P1 12); 30/30 linked to tests; all Specified — execution HOLD |
| Assumptions | 31 (`ASM-001`–`031`); all Open — starting values/planning estimates |
| Decision log | 26 (`DEC-001`–`026`); all recorded 2026-12-30; working baselines (not user-approved after brief) |
| Open questions | 14 (`OQ-001`–`014`); all Open with owner/needed-by |
| Risk register | 18 active (`RSK-001`–`018`); owner/early warning/mitigation each |
| Policy register | 12 (`POL-001`–`012`); checked 2026-12-30; next review 2027-03-31; three URL caveats noted |
| Ethics audit | 56 (`ETH-001`–`056`); 56 PASS at design; 0 open FIX; RC re-audit HOLD |
| Reward map | 32 (`DM-001`–`032`) + 5-step colour combo |
| ID registry | 1,285 unique IDs across 36 families (`registers/id-registry.md`); auto-extracted from every package markdown/CSV/JSON file |
| Traceability | 136 rows (`registers/traceability.csv`: 30 requirement + 106 test anchors) |
| Test cases | 106 (`TC-*`), actual steps/expected; 0 executed in Unity |
| Content samples | 10 JSON (`data/scenes/`), 10/10 replay KEEPER, negative fixtures PASS |
| Asset register | 203 rows (201 generated + 2 fonts), 23 columns |
| Asset prompt pack | 363 generated prompts, 176 source-only, Missing 0 |
| Economy simulator | 10,000 runs × 3 cohorts = 30,000; PASS |

**Highest-consequence assumptions/open questions:** `ASM-001` Standard, `ASM-002` PC/Steam/Deck, `ASM-003` USD 19.99 premium no ads/IAP, `ASM-005` 12+4 content, `ASM-009` camera math, `ASM-017` 480/480 economy, `ASM-019` PC/Deck budgets, `ASM-020` accessibility baseline, `ASM-024` human-final generated art, `ASM-025` budget. **OQ-001** name/trademark, OQ-002 price/markets, OQ-003 Unity bootstrap, OQ-004 Gate 4 result, OQ-006 team/budget, OQ-009 legal/commission assignments, OQ-010 ratings, OQ-011 external accessibility review, OQ-014 Gate 6 release evidence. Full lists in `registers/assumptions.md` and `open-questions.md`.

## 18. Traceability summary

- `registers/traceability.csv` links **requirement → design/section → system → component → asset/data → test** for all 30 requirements and all 106 test cases (136 rows). Every requirement has at least one linked test; every test has at least one requirement.
- Example chain: `REQ-003` (Keeper/Soft boundary) → `MECH-003..005; mechanics.md §3.2` → `SYS-004; SYS-016` → `GAME-002` → `data/scenes/*.json, FIX-*, ECH-*, OBJ-002/003` → `TC-CORE-006`–`011`. Another: `REQ-014` (Loose Parts economy) → `economy.md §2–§6; CUR-01` → `SYS-006; SYS-007` → `GAME-004` → `CUR-01, MOD-*, COS-*, tools/economy_sim.py` → `TC-ECO-001`–`006`.
- Missing links are defects: `tools/validate_package.py` checks requirement coverage, test ID uniqueness/references, counts, file manifest, prompt coverage, N/A absence, narrative line lengths, and ID registry presence. Host traceability depth meets Standard (core requirements + tests); no requirement is claimed runtime-tested.

## 19. Deliverable manifest status

**31 manifest rows (`DEL-001`–`DEL-031`): all `Written` or `N/A — reason`; no open deliverable.** Five N/A modules intentionally absent (`simulation.md`, `ai-procedural.md`, `monetization.md`, `retention.md`, `analytics-privacy.md`) with reasons recorded in manifest/module activation/master. Written includes master, progress, profile, module activation, reuse register, mechanics, reward map, ethics audit, test notes, screens/UI, levels, narrative, economy, art, animation/audio, technical plan, accessibility/localization, release/legal, asset engine, registers, manifest, scene data, asset register, tools, policy register, README/.gitignore.

## 20. Gate record

| Gate / checkpoint | Status | Evidence / note |
|---|---|---|
| Gate 1 — Understand (Checkpoint 1: Profile) | **Complete** | `profile.md`, `module-activation.md`, registers/Master §2; one-go mode, no stop |
| Gate 2 — Reuse audit | **Complete** | `reuse-register.csv` 25 rows (16 NEW / 8 REUSE / 1 CONFIGURE); org/workspace evidence 2026-12-30 |
| Gate 3 — Design (Batches A–D; Checkpoint 2) | **Complete** | All active module files written, acceptance checklists included, test cases, economy simulator, 10 sample scene data files, asset prompt pack |
| Gate 5 — Production plan & traceability | **Complete** | `release-legal.md` M0–M8/RACI/MVP/cut/90-day, 136 traceability rows, requirements 30/30 linked |
| Gate 4 — Prototype result (Checkpoint 3) | **HOLD — awaiting prototype test results** | No Unity prototype build/playtest exists; `OQ-004`; protocol in `test-notes.md` §5; no PASS invented |
| Gate 6 — Release readiness (Checkpoint 3) | **HOLD — verification pending** | Design package complete + host checks pass; no build, hardware, external a11y, legal/IP/rating or RC ethics audit; `OQ-014` |

## 21. Final self-check

- [x] Output root defaulted to `.docs/gameplan/` under the new repo and recorded in `PROGRESS.md`/master; no save-location question asked; outer `.docs/gameplan` belongs to another game and was not overwritten.
- [x] Gates handled in at most three checkpoints in one-go mode: Checkpoints 1–3 covered; Gate 4/6 explicitly `HOLD` with owners/next actions; no `"continue"` waits.
- [x] Every Deliverable Manifest row is `Written` or `N/A — reason`; five N/A files absent, no empty placeholder files.
- [x] Every linked skill reference/template/schema exists and was read before use; every active module has its file and acceptance checklist; no rule/number intentionally duplicated without referencing the owner (counts repeated only as snapshots/consistency checks).
- [x] Registers current: 30 REQ, 31 ASM, 26 DEC, 14 OQ, 18 RSK, 12 POL, 56 ETH, 32 DM, 106 TC, 136 traceability rows, 25 reuse rows, 203 asset-register rows, id registry rebuilt from package files.
- [x] Traceability meets Standard depth: every requirement → design/system/component/asset/test; every requirement and test linked; 0 missing.
- [x] Ethics audit complete per Standard rule at design: 56 PASS, 21/21 EQ, 0 open FIX; RC re-audit and playtest Thank You Test honestly HOLD.
- [x] `GAME-DESIGN.md` rebuilt as the complete current master; `asset-engine.md` exists with coverage **PASS — zero missing prompts**, 363 generated + 176 source-only, no `TEMP-ASSET` final row; `TEMP-ASSET-001`–`014` tracked only for the prototype.
- [x] Host-side design checks pass and are reproducible: scene validator 10/10 + negative fixtures; economy simulator 30,000 runs PASS; package validator PASS (saved `tools/validation_result.txt`); builders regenerate docs deterministically.
- [x] N/A decisions (`simulation`, `ai-procedural`, `monetization`, `retention`, `analytics-privacy`) have explicit reasons in module activation, manifest and master; no unsupported feature was invented.
- [x] No production/playtest/hardware/legal/rating/accessibility result is fabricated; `HOLD` items are explicit with owners and next actions.
- [x] Repo hygiene: package, data, registers and tools under `camera-collector`; README and `.gitignore`; commits use user's git identity only, no Claude attribution/branding (`DEC-018`); repository created under `WaterWheelSite` and pushed to `main` (see `PROGRESS.md`/git log).

## 22. Final handoff

- **Output path:** `C:\Work\Game-dev\camera-collector\.docs\gameplan\` (repository `.docs/gameplan/`).
- **Repository:** `https://github.com/WaterWheelSite/camera-collector` (public, `main`); design package and tools pushed as the handoff commit (see `git log`).
- **Prototype summary / Gate 4:** protocol and two-scene slice defined (`E-01` + adapted `E-04`, 14 `TEMP-ASSET`); outcome **`HOLD — awaiting prototype test results` (`OQ-004`)**.
- **Release readiness / Gate 6:** design baseline complete, host checks pass; outcome **`HOLD — verification pending` (`OQ-014`)** until build, Unity/hardware/save/accessibility evidence, legal/IP/rating sign-off and RC ethics re-audit exist.
- **Open counts:** `REQ` 30; `ASM` 31; `DEC` 26; `OQ` 14; `RSK` 18; `POL` 12; `ETH` 56 (0 open FIX at design; RC HOLD); `DM` 32; `TC` 106 (0 runtime-executed).
- **Exact next actions and owners:**
  1. **Producer:** confirm `OQ-001` title/trademark (before M2/beta), `OQ-002` price/markets, `OQ-006` team/budget, `OQ-009` legal/commission templates; schedule M1.
  2. **Tech lead:** bootstrap Unity 6 LTS project (`OQ-003`, `OQ-013`), pin patch/packages, implement `CC.Domain` rule service against `tools/game_rules.py`, set up CI and host check wrappers.
  3. **Game designer + QA lead:** build the two-scene Unity greybox prototype with 14 placeholders and run the 5-player Round 1 protocol (`test-notes.md` §5, `TC-PT-001`); record outcome and fixes; convert Gate 4 from HOLD.
  4. **Art/audio leads:** human-finish M2 kits/assets from `asset-engine.md` batches; review generated outputs in target camera/Canvas; confirm `OQ-007`/`OQ-008`; loudness/loop QA.
  5. **Accessibility lead:** schedule external accessibility review (`OQ-011`) and run the A11Y/UI test matrix on builds.
  6. **Producer/legal reviewer:** complete policy re-checks, final ESRB/PEGI questionnaires (`OQ-010`), privacy notice, licence/commission ownership, IP clearance and release sign-off; then RC ethics re-audit and Gate 6 evidence.

*End of master document. Owning section files remain authoritative for their rules; registers and `PROGRESS.md` track current counts and HOLD items.*
