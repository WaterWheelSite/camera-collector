# Game Profile — Camera Collector: The World Through Another Lens

Schema: `schemas/game-profile.schema.json`
Profile version: 1.0 (Gate 1) · Date: 2026-12-30
Output root: `C:\Work\Game-dev\camera-collector\.docs\gameplan\`

## Identity
- Working title: **Camera Collector — The World Through Another Lens**
- Slug: `camera-collector`
- One-line concept: A story-driven 2.5D photography adventure in which **Nico**, a young camera repairer, builds modular cameras from inherited components and photographs hidden layers of his city — revealing forgotten places, tiny civilizations and erased people while each keeper print permanently changes the present.
- Source material / reference: User brief "Camera Collector — The World Through Another Lens" (`FACT-USER`, 2026-12-30). No other source material supplied.
- Repository: `WaterWheelSite/camera-collector` (public, created 2026-12-30 — `DEC-002`, `DEC-003`). The literal `waterwheel` GitHub organization returned HTTP 404 for membership and is unrelated; `WaterWheelSite` is the accessible WaterWheel organization used by the portfolio (`FACT-PROJECT`).
- Status: Gate 1 profile complete; Gates 2–6 assessed in this one-go package; prototype build pending (`OQ-004`).

## Experience

### Player Needs Profile (owner: `references/player-experience-principles.md`)
- Primary player types: **explorer** (walk into a rich, quiet place and find what is hidden in it) and **builder/tinkerer** (assemble a camera from mechanical parts and watch its statistics open a photographic solution).
- Secondary player types: **mystery narrative player** (follow The Last Exposure, Elias's disappearance and the meaning of the Recoil), **collector** (complete the Album, restore the workshop), **relaxer** (no fail state, no combat, no timers in exploration, free rewinds).
- Top three needs served:
  1. **Curiosity and insight** — every scene hides a second, visible-through-the-lens reality; composing the right build and framing turns an apparently ordinary wall, pool or boiler into a readable hidden place (Research: curiosity/competence; Heuristic: flow and insight).
  2. **Autonomy and ownership** — the workshop is a safe laboratory; every owned module can be rebuilt freely, two camera slots let the player choose a loadout, and six workshop restorations plus the Album make progress visibly theirs (Research: self-determination; Heuristic: ownership).
  3. **Relatedness and meaning** — Nico, Mira, Pell and the Lamplighter make each revealed layer a relationship rather than a collectible, and the final choice asks what remembering costs (Limited/Heuristic: narrative transportation; Heuristic: peak-end).
- Needs intentionally not targeted: competitive comparison, leaderboards, social pressure, urgency or FOMO, daily streaks, spending-driven status, gambling-style variable rewards.
- Why this player chooses this game: the brief's central hook — *the camera changes what you are able to see, and sometimes what exists* — becomes a craft grammar the player can hold, tune and point at a world that answers by visibly changing.
- Thank You Test sentence: *"The player will be glad tomorrow that they played because they built a camera that showed them a hidden city, the places they revealed felt worth the price the present paid, the world changed in ways they can still see, and they could stop at a clean save without being hurried, shamed or sold anything."* (Re-checked in `ethics-audit.md`.)

### Core experience
- Player fantasy: You are Nico, a young repairer who inherits a dusty camera workshop, a missing grandfather's tools and the ability to photograph what the world has forgotten.
- Player promise: *"Build the camera, frame the hidden layer, and decide what your photograph changes in the world you return to."*
- Tagline: *"Some things cannot be seen. Some memories cannot be forgotten. And some photographs should never have been taken."* (`FACT-USER`)
- Core action: In a side-view 2.5D diorama, **scout** a place, **build or adjust** a camera at the bench, enter the **Viewfinder**, frame all anchor tags on a Fixation, hold to focus through its timing window, expose, and **develop** a Keeper Print that resolves the Fixation and applies an authored Recoil change to the present.
- Core rule: A camera is one **Frame** + one **lens core** (or a stable spliced pair) + one **Shutter** + one **Film** + one **Filter**. Its **Reach** must cover the subject distance, its **Clarity** must meet the Fixation threshold (film and filter add +1 for matching condition tags), and its **Exposure Time** must fit inside the Fixation's timing window. Every unsealed exposure is fully reversible with Rewind; a sealed Keeper Print's Recoil becomes permanent in the city (`DEC-007`, `ASM-009`).
- Core loop: **Enter a location** -> read the objective strip and visible Fixations -> **scout** for good sight lines and conditions -> **open the bench** if a new build is needed -> **enter Viewfinder** -> pan/zoom and frame every Anchor Tag -> **hold to focus**, time the window and **release** -> **develop** the print (the hidden layer emerges; a present trace changes) -> **traverse or interact** with what resolved -> repeat for all Fixations -> **seal the Exposure Plate** -> watch the Quarter map and workshop update -> **afterglow** (Exposure Complete, Loose Parts, story beat, next choice).
- Win condition: **Exposure** — resolve every required Fixation in the scene, then interact with the Exposure Plate (3 required Fixations; 36 in the campaign). **Quarter** — complete its three Exposures and the story sequence. **Game** — reach Meridian Station, build the First Camera, expose the Last Frame, choose one of two endings and play its epilogue.
- Fail condition: **None by design** (`ASM-007`, `DEC-009`). There is no health, damage, enemy, timer, lives or fail screen. A focus released outside a window is a **Soft Print**: a gentle non-punitive vignette that fades on Rewind, scene exit or re-framing. Rewind and Reset Scene are free.
- Session length (target): 35–60 minutes = one Exposure (20–35 min) plus a workshop/bench visit (10–15 min) and story beats (`ASM-006`).
- Intended emotional / cognitive experience: quiet curiosity -> absorbed tinkering -> the "aha" of a latent layer appearing in the viewfinder -> the tactile satisfaction of a developed Keeper Print -> a small pang as the Recoil changes the present -> warm closure at Exposure Complete; across the city, a growing mystery about Elias and The Erasure resolving into a respectful, bittersweet choice.
- Natural stopping point: every Exposure ends at `SCR-COMPLETE-01` with an honest summary, autosave and clear choices; every Quarter ends at `SCR-COMPLETE-02`; the Workshop Hub and Bench are always safe stops. There is no FOMO timer or timed reward.

## Classification (keep axes separate)

| Axis | Value | Source |
|---|---|---|
| Experience / genre (primary) | mystery adventure / exploration / camera crafting | `FACT-USER` |
| Secondary genre influences | narrative adventure, photography puzzle, cozy workshop | `ASM-004` |
| Session model | level session grouped by Quarter, with a workshop hub between Exposures | `ASM-006` |
| Content structure | 4 Quarters, 12 handcrafted story Exposures, 4 optional Echo Studies, one Workshop Hub | `ASM-005`, `DEC-010` |
| Dimension | **2.5D** — 3D models constrained to the X–Y plane, 3 painted backdrop layers plus a foreground layer, soft-depth 2.5D UI | `ASM-008`, `DEC-006` |
| Camera | fixed side-view perspective diorama per zone, gentle horizontal follow, no free camera; zoom/pan only inside Viewfinder | `ASM-027`, `DEC-006` |
| Art style and asset representation | "rain-warm archival storybook": hybrid modular 3D meshes for characters, cameras and objects; painted 2D far/mid/near/FG layers; 2D 2.5D-look UI | `ASM-008`, `DEC-019` |
| Interaction model | move, interact, open bench, enter Viewfinder, pan/zoom, hold-focus, expose, switch camera, rewind, choose dialogue | `DEC-007`, `DEC-009` |
| Narrative model | character-led linear story with one final binary choice and two complete endings; environmental change and collectible Album/Journal | `ASM-011`, `DEC-011` |
| Complexity | layered — camera build grammar -> 5 lens layers + 5 spliced pairs -> condition tags -> timing windows -> multi-Fixation scenes -> authored Recoil | `ASM-009`, `DEC-013` |
| Platform and input | Windows 10/11 PC via Steam; Steam Deck Verified target; keyboard + mouse and XInput gamepad; full remapping | `ASM-002`, `DEC-005` |
| Business model | premium one-time purchase (USD 19.99 base, `ASM-003`); no ads, IAP, subscription, battle pass or live operations | `DEC-004` |
| Production scale | small team (6–7 people), 10–12 months, USD 220k–300k assumption | `ASM-014` |
| Audience | family-friendly players aged 10+; reading age 10+; curious, cozy and photography-interested players | `ASM-004` |
| Preset (Prototype / Standard / Full) | **Standard** | `ASM-001`, `DEC-001` |

## Audience and constraints
- Intended audience / age band: **10+**, family-friendly, reading age 10+ (`ASM-004`). The story touches on a missing grandparent, memory loss and a city that forgets people and places; there is no violence, gore, combat, horror, gambling or adult content. Mystery scenes use soft light, not jump scares.
- Age / safety considerations: no ads, purchases, external links, chat or user-generated content exist inside the game. A static privacy notice is on the store page and in the local manual; no parental gate is needed because the game collects no personal data and exposes no online or purchase flow.
- Accessibility needs: full play with sound off via distinct layer sigils, pattern-coded condition badges and text captions; reduced-motion mode; high-contrast mode; colourblind-safe palette plus shape/icon/pattern backups; 150% text; full keyboard/gamepad remapping; hold-free focus option; a free Focus Window Assist (+0.3 s timing window); screen-reader labels; no more than 3 flashes per second and no full-screen white flash. Measurable rules are owned by `accessibility-localization.md`.
- Team / skills: 6–7 people — 1 designer/producer, 2 Unity developers (domain/tools and presentation/UI), 1–2 3D artists (characters, modular cameras, props), 1 2D/UI artist (backdrops, UI, Album prints), 1 contract composer/sound designer, shared part-time QA (`ASM-014`).
- Time / budget constraints: 10–12 months to launch, USD 220k–300k cash assumption including contract audio, art and QA (`ASM-025`; verify with vendors). Echo Studies and the six cosmetic restorations are the first cut list.
- Technical constraints: Unity 6 LTS with URP 3D renderer, 2.5D plane-constrained play, deterministic pure-C# 60 Hz exposure/world state, no Unity physics for puzzle outcomes, data-driven modules/scenes with schema validation and host solver, local save only, PC/Steam Deck budgets (`ASM-010`, `ASM-019`).
- Reuse opportunities (`FACT-PROJECT`): the WaterWheel organization hosts `WaterWheelSite/unity-publishing-pipeline` (build/release pipeline: `pubpipe`, `profiles`, `unity`, `tests`) and `WaterWheelSite/game-dev-unity-skills` (shared Unity conventions and skills). The `camera-collector` repository was empty at creation; no prior Camera Collector code or art exists. Gate 2 records both org repositories as tooling/reference reuse only; all runtime systems and assets are `NEW`.

## Experience Hypothesis
> "For curious, creative players aged 10+ who enjoy quiet exploration, tactile making and fair photographic puzzles, Camera Collector delivers the fantasy of a young repairer who builds cameras that reveal forgotten layers of his city while each keeper photograph changes the present, through assembling a Frame, Lens, Shutter, Film and Filter and framing anchor tags in a timing window; and it succeeds if, in a moderated prototype playtest with 5 target players, at least 4 of 5 understand the goal of the first two prototype scenes unaided, at least 4 of 5 can explain unprompted why a camera build succeeded or failed (Reach, Clarity, Exposure Time, or lens layer), at least 4 of 5 want to build another camera or reveal the next Fixation, median enjoyment is at least 4/5, median perceived fairness is at least 4/5, and there are zero crashes or P0 blockers."

## Risks and unknowns
- The one thing that must be fun: **the viewfinder reveal** — composing a camera and a frame, then watching a hidden layer resolve into a solid, walkable or readable change in the present, with the Recoil making that reveal feel consequential.
- Largest design risk: the camera builder becomes a spreadsheet of tiny stat bonuses and the photography becomes "select matching icon, press shutter"; or the Recoil feels like arbitrary punishment for experimenting (`RSK-001`, `RSK-002`, `RSK-006`).
- Largest technical risk: five lens layers, five spliced pairs and 22 modular parts staying visually coherent and deterministic at 60 FPS on minimum PC and Steam Deck while the viewfinder composites live world plus hidden layer and the settlement system applies Recoil without leaks or save corruption (`RSK-003`, `RSK-004`, `RSK-010`).
- Assumptions (`ASM`): `ASM-001`–`ASM-031` in `registers/assumptions.md`.
- Open questions (`OQ`): `OQ-001`–`OQ-014` in `registers/open-questions.md`.

Key assumptions summary:
- `ASM-001` Standard preset. `ASM-002` Windows/Steam + Steam Deck. `ASM-003` premium USD 19.99, no ads/IAP. `ASM-004` audience 10+ family-friendly. `ASM-005` 4 Quarters × 3 story Exposures + 4 optional Echo Studies. `ASM-006` 35–60 min sessions. `ASM-007` no fail state. `ASM-008` 2.5D = plane-constrained 3D + painted layers. `ASM-009` camera stat grammar (3 Frames, 5 Lenses, 3 Shutters, 4 Films, 4 Filters, 5 spliced pairs). `ASM-010` deterministic pure-C# 60 Hz domain. `ASM-011` two-ending final choice. `ASM-012` no voice-over; character signature motifs and text. `ASM-013` English-only launch, keyed strings. `ASM-014` 6–7 person team, 10–12 months. `ASM-015` original adaptive score. `ASM-016` free unlimited three-tier hints. `ASM-017` Loose Parts economy totals 480 earned / 480 optional sinks. `ASM-018` Recoil is authored and reversible before seal. `ASM-019` PC/Deck performance budgets. `ASM-020` accessibility baseline. `ASM-021` three local save slots. `ASM-022` no runtime telemetry. `ASM-023` difficulty targets. `ASM-024` human-final art with prompt-pack concept support. `ASM-025` price/budget. `ASM-026` no committed post-launch content. `ASM-027` fixed side-view camera framing. `ASM-028` bench editing from Pause without losing scene state. `ASM-029` 8–10 hour main path. `ASM-030` free Focus Assist and Hold-Free options. `ASM-031` content production rate ~1 Exposure per 10 person-days after templates stabilize.

## Smallest prototype
- Smallest prototype that tests the fun and the two risks: a Unity 2.5D greybox vertical slice of **two scenes (about 20–30 minutes)** plus the **Camera Bench** overlay with the Field/Rangefinder frames, Time/Reflection lenses, Leaf/Long shutters, Silver/Color films and Neutral/Amber/Cyan/Polar filters:
  - **Scene P1 — "The Street That Wasn't"** (`E-01` layout): start with a pre-built Time camera, scout the street, enter Viewfinder, frame two Anchor Tags, hold through a 1.2 s window and capture a Keeper Print; the forgotten bakery doorway resolves and the modern shutter sign changes (`RC-E01-1`); seal the Exposure Plate. Tests scouting, framing, focus timing, the viewfinder reveal and the Recoil.
  - **Scene P2 — "The Drowned Gallery"** (`E-04` layout adapted): a sealed gallery door needs Reflection layer, a motion-timed ripple window, 3 tags and 3 Clarity; the pre-built starter camera fails (shows an honest Clarity/Focus diagnostic), so the player opens the bench, swaps the Reflection lens and fits a matching Filter/Film (or adjusts the Shutter with longer time), sees the stats change, returns, resolves the Fixation, and uses Camera B for a second Time Fixation. Tests whether building and stats feel like purposeful craft rather than menu matching, and whether switching cameras feels fluid.
  - Includes the full minimal flow: Boot -> Menu -> Hub -> Bench -> Map/Briefing -> Explore -> Viewfinder -> Develop -> Rewind -> Pause -> Exposure Complete -> save -> quit/resume; settings with reduced motion, sound off, Focus Assist and Hold-Free; journal/hint overlay.
  - Placeholder list: `TEMP-ASSET-001`–`TEMP-ASSET-014` (greybox Nico capsule, placeholder camera rig, two lens cores, two frames, placeholder Anchor Tag/Fixation Gate/Exposure Plate, flat-colour backdrops, three UI panels, eight greybox SFX, one blockout music loop). All are recorded in `test-notes.md` and replaced by assets in `asset-engine.md`.
- Success criteria (see `references/quality-gates-and-validation.md` Gate 4; all thresholds are `ASM`):
  - At least 4 of 5 target players understand the goal of P1 unaided (observed, not prompted).
  - At least 4 of 5 can explain unprompted why a build succeeded or failed in P2 using at least one of Reach, Clarity, Exposure Time or lens layer.
  - At least 4 of 5 want to build another camera or reveal the next Fixation.
  - Median enjoyment at least 4/5; median perceived fairness at least 4/5.
  - Median time from opening the bench to a first deliberate camera rebuild is at most 90 seconds; at least 4 of 5 describe the act as "building" or "tuning" rather than "shopping" or "matching".
  - Zero crashes or P0 blockers; input-to-feedback on the minimum target PC is at most 100 ms.
- Test method: moderated think-aloud playtest with 5 target players (guardian consent for minors; adult consent otherwise), observation notes, 5-point enjoyment/fairness items, free-recall questions about why the build worked and what the Recoil made them feel, stored without personal data (`test-notes.md` §6).
