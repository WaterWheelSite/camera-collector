# Level and Content Design — Camera Collector: The World Through Another Lens

Version 1.0 · Owner: Level designer · Content unit: **Exposure** (story) or **Echo Study** (optional). The 10 fully specified sample scenes live in `data/scenes/` and are checked by `tools/validate_scenes.py` (10/10 PASS at handoff).

## 1. Structure

- **Launch content:** 4 Quarters × 3 handcrafted story Exposures = **12 story Exposures**, plus **4 optional Echo Studies** (2 Relax, 2 Bonus/spectacle), one Workshop Hub, and one post-game replay of both endings. Total playable units: **16** (`ASM-005`, `DEC-010`).
- **Required story captures:** 36 Fixations (3 per story Exposure); **optional Echo Prints:** 12 (1 per story Exposure); **Echo Study captures:** 10 (X-01: 2, X-02: 3, X-03: 2, X-04: 3). Total authored capture slots: **58**.
- **Difficulty tiers:** Tutorial (guided), Easy (single layer, 2–3 Clarity, wide windows), Medium (condition matching, 3–4 Clarity, `0.5–0.9 s` windows), Hard (spliced pairs, two-camera planning, `0.9–1.0 s` windows), Expert (three interacting constraints and/or First Camera, 4–6 Clarity), Relax (no-fail optional study, 2 Fixations), Bonus (spectacle study, 3 flexible conditions). All tiers are no-fail by `DEC-009`; tier changes only complexity and margin.
- **Content types:** Story 12, Relax 2 (`X-01`, `X-03`), Bonus/spectacle 2 (`X-02`, `X-04`). Daily puzzle, endless and sandbox modes: `N/A — finite premium story; no daily/endless mode exists`.
- **Relief cadence:** `E-07` Easy relief follows `E-06` Hard; `E-10` Medium relief follows `E-09` Expert; optional Relax studies `X-01` and `X-03` sit beside the hardest ramps.
- **New-element cadence:** every 1–2 story Exposures introduces one new module or pair (see unlock schedule below), never more than one new idea in a tutorial prompt. Quarter map order:

| Quarter | Title | Story Exposures | Optional Echo Studies | Theme |
|---|---|---|---|---|
| Q1 | Lantern Row | `E-01`, `E-02`, `E-03` | `X-01` Pigeon Post (Relax) | Time, the bakery that was; first Recoil |
| Q2 | Tideglass Baths | `E-04`, `E-05`, `E-06` | `X-02` Bathhouse Echo (Bonus) | Reflection, Spectral, spliced optics, the Lamplighter |
| Q3 | Pocket Foundry | `E-07`, `E-08`, `E-09` | `X-03` Tiny Parade (Relax) | Macro, small civilization, Tick-Tock, First Camera crystal |
| Q4 | Meridian Station | `E-10`, `E-11`, `E-12` | `X-04` Terminus Rehearsal (Bonus) | Motion, compound builds, First Camera, two endings |

### Full launch unit table

| Unit ID | Quarter | Title | Tier | Type | Unlocks after Seal | Fixations (layer / pair) | Story beats | Music | Sample JSON | Target time | Parts total (max) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `E-01` | Q1 | The Street That Wasn't | Tutorial | Story | `FRM-02`, `FLT-AMBER`, `SHT-LONG` | 3 × `TIME` | `STB-001`–`003` | `MUS-002` | Yes | 15–20 min | 35 (20 + 9 + 6) |
| `E-02` | Q1 | Bakery at Half-Past | Easy | Story | `FLT-POLAR` | 3 × `TIME` | `STB-004`–`006` | `MUS-002` | Yes | 20–30 min | 35 |
| `E-03` | Q1 | The Lantern Keeper's Round | Easy | Story | `LNS-REFL`, `SHT-FOCAL`, `FILM-COLOR`, `FLT-CYAN` | 3 × `TIME` | `STB-007`–`009` | `MUS-002` | Described | 20–30 min | 35 |
| `E-04` | Q2 | The Drowned Gallery | Medium | Story | `LNS-SPEC`, `FILM-PAN` | 3 × `REFLECTION` | `STB-010`–`012` | `MUS-003` | Yes | 20–30 min | 35 |
| `E-05` | Q2 | Guests in the Chlorine | Medium | Story | `FRM-03`, `PAIR:THEN_HERE` | 3 × `SPECTRAL` | `STB-013`–`015` | `MUS-003` | Yes | 22–32 min | 35 |
| `E-06` | Q2 | Mirror Bath | Hard | Story | `LNS-MACRO`, `FILM-ORTHO` | 1 × `THEN_HERE`, 1 × `REFLECTION`, 1 × `TIME` | `STB-016`–`018` | `MUS-003` | Yes | 25–35 min | 35 |
| `E-07` | Q3 | The Sixty-Second City | Easy | Story | `PAIR:SMALL_VISITORS` | 3 × `MACRO` | `STB-019`–`021` | `MUS-004` | Yes | 20–30 min | 35 |
| `E-08` | Q3 | Loom of Small Hands | Medium | Story | `LNS-MOTION`, `PAIR:TICK_TOCK` | 1 × `MACRO`, 2 × `SMALL_VISITORS` | `STB-022`–`024` | `MUS-004` | Described | 25–35 min | 35 |
| `E-09` | Q3 | The Grand Escapement | Expert | Story | `PAIR:MIRROR_MOVE` | 1 × `TICK_TOCK`, 1 × `MACRO`, 1 × `MOTION` | `STB-025`–`027` | `MUS-004` | Yes | 30–40 min | 35 |
| `E-10` | Q4 | The Train That Left at Nine | Medium | Story | `PAIR:AFTERIMAGE` | 1 × `MOTION`, 1 × `MIRROR_MOVE`, 1 × `REFLECTION` | `STB-028`–`030` | `MUS-005` | Described | 22–32 min | 35 |
| `E-11` | Q4 | Two Clocks, One Platform | Hard | Story | `FIRST` (First Camera blueprint) | 1 × `AFTERIMAGE`, 1 × `TIME`, 1 × `SPECTRAL` | `STB-031`–`033` | `MUS-005` | Described | 25–35 min | 35 |
| `E-12` | Q4 | The Last Exposure | Expert | Story | Ending choice; post-game | 1 × `AFTERIMAGE`, 1 × `SMALL_VISITORS`, 1 × `LAST` | `STB-034`–`036` | `MUS-005` | Yes | 35–45 min | 35 |
| `X-01` | Q1 | Pigeon Post | Relax | Optional | — | 2 × `TIME` | None | `MUS-002` | Yes | 15–25 min | 15 |
| `X-02` | Q2 | Bathhouse Echo | Bonus | Optional | — | 1 × `REFLECTION`, 1 × `THEN_HERE`, 1 × `MACRO` | None | `MUS-003` | Yes | 25–35 min | 15 |
| `X-03` | Q3 | Tiny Parade | Relax | Optional | — | 2 × (`MACRO` or `MOTION`) | None | `MUS-004` | Described | 15–25 min | 15 |
| `X-04` | Q4 | Terminus Rehearsal | Bonus | Optional | — | 1 × `AFTERIMAGE`, 1 × `MIRROR_MOVE`, 1 × `SPECTRAL` | None | `MUS-005` | Described | 30–40 min | 15 |

**Unlock schedule (story modules, no currency):** start = `FRM-01`, `LNS-TIME`, `SHT-LEAF`, `FILM-SILVER`, `FLT-NEUTRAL`; after `E-01` = `FRM-02`, `FLT-AMBER`, `SHT-LONG`; after `E-02` = `FLT-POLAR`; after `E-03` = `LNS-REFL`, `SHT-FOCAL`, `FILM-COLOR`, `FLT-CYAN`; after `E-04` = `LNS-SPEC`, `FILM-PAN`; after `E-05` = `FRM-03`, `PAIR:THEN_HERE`; after `E-06` = `LNS-MACRO`, `FILM-ORTHO`; after `E-07` = `PAIR:SMALL_VISITORS`; after `E-08` = `LNS-MOTION`, `PAIR:TICK_TOCK`; after `E-09` = `PAIR:MIRROR_MOVE`; after `E-10` = `PAIR:AFTERIMAGE`; after `E-11` = `FIRST`; after `E-12` = none. Module ownership is permanent and free to use; no module is sold or consumable.

### Unlisted scene summaries (not sample JSON)

- **`E-03` The Lantern Keeper's Round (Q1, Easy, `TIME` Course):** 28 m lane of old lamp posts. Fixations: `FIX-E03-1` "The First Lamp" (low_light, Clarity 2, window 0.8 s), `FIX-E03-2` "The Unlit Corner" (backlit, Clarity 2, window 0.6 s), `FIX-E03-3` "The Lamplighter's Step" (reflection on wet cobbles, Clarity 3, window 1.0 s). Intended builds: Field + Time + Leaf + Silver + Amber; Rangefinder + Time + Long + Silver + Polar. Teaches switching Camera A/B and matching window length. Recoil `RC-E03-1` modern LED sign becomes gas-lamp glow; `RC-E03-2` a lost lamplighter's ladder rises; `RC-E03-3` the old route is chalked onto the pavement. Answer: Reflection lens plus Focal/Color/Cyan modules.
- **`E-08` Loom of Small Hands (Q3, Medium, `SMALL_VISITORS` Course):** 30 m across giant looms and catwalks. Fixations: "The Ghost Loom" (`SMALL_VISITORS`, shimmer, Clarity 4, 0.9 s), "The Warp Threads" (`MACRO`, tiny, Clarity 3, 0.8 s), "The Apprentice's Shuttle" (`SMALL_VISITORS`, motion, Clarity 4, 0.9 s). Recoils: the full-size loom grows one golden thread; tiny warp spools appear on the pipe rack; a shuttle-shaped mark appears on the present freight crate. Unlock: Motion lens + Tick-Tock pair.
- **`E-10` The Train That Left at Nine (Q4, Medium, `MIRROR_MOVE` Course):** 30 m platform and ticket hall. Fixations: "The 9:00 Ghost" (`MOTION`, motion, Clarity 3, 0.5 s), "The Window Passenger" (`MIRROR_MOVE`, reflection, Clarity 4, 1.0 s), "The Platform Nine Sign" (`REFLECTION`, reflection, Clarity 3, 0.8 s). Recoils: departure board shows nine; a suitcase in the present gains an old luggage tag; the platform gate opens. Unlock: Afterimage pair.
- **`E-11` Two Clocks, One Platform (Q4, Hard, `AFTERIMAGE` Course):** 32 m twin clock towers and bridge. Fixations: "The Clock That Waited" (`AFTERIMAGE`, motion, Clarity 4, 1.0 s), "The Clock That Ran" (`TIME`, low_light, Clarity 3, 0.8 s), "The Conductor's Whistle" (`SPECTRAL`, shimmer, Clarity 4, 0.6 s). Recoils: both clocks synchronise to the present; the platform bridge firms; the conductor's lost whistle appears on the ticket counter. Unlock: First Camera blueprint.
- **`X-03` Tiny Parade (Q3, Relax, optional after `E-09`):** 24 m boiler rooftop; 2 fixations "The Lantern Float" (`MACRO`, tiny, Clarity 3, 0.8 s) and "The Marching Band" (`MOTION` or `TICK_TOCK`, motion, Clarity 3, 0.9 s). No fail; no gates; 15 parts.
- **`X-04` Terminus Rehearsal (Q4, Bonus, optional after `E-11`):** 32 m station hall; 3 fixations "The Afterimage Choir" (`AFTERIMAGE`, motion, Clarity 4, 1.0 s), "The Mirror Platform" (`MIRROR_MOVE`, reflection, Clarity 4, 1.0 s), "The Station Ghosts" (`SPECTRAL`, shimmer, Clarity 4, 0.6 s). Spectacle lighting and a long Aurora reward; 15 parts.

## 2. Difficulty curve

A **sawtooth** curve ramps over 2–3 units, gives a relief unit, then introduces one new element. Targets are `ASM-023` starting values, validated in playtests; no fail state exists, so "first-try success" means sealing with no Soft Print on the current Fixation beyond one diagnostic read.

| Level range | Tier | New element | Target first-try success | Avg. time | Moves / time limit | Psych target | Notes |
|---|---|---|---|---|---|---|---|
| `E-01` | Tutorial | Time lens, framing, focus, Recoil | >=95% | 15–20 min | N/A — no time limit; 3 Fixations | Curiosity and safety | Every prompt has one idea; no Soft Print punishes. |
| `E-02` | Easy | Condition Clarity, Rangefinder, Long shutter | >=90% | 20–30 min | 3 Fixations | Competence | Amber and Silver teach two bonus sources; wide windows. |
| `E-03` | Easy | Camera B planning, Polar filter | >=85% | 20–30 min | 3 Fixations | Competence, autonomy | Relief before Q2; Reflection lens earned. |
| `E-04` | Medium | Reflection layer, Focal shutter, Cyan, Color | >=75% | 20–30 min | 3 Fixations | Insight | Clarity 4 clock forces Silver + Cyan + Long; `E-04` is the prototype build test. |
| `E-05` | Medium | Spectral layer, Pan film, mid-scene bench swap | >=70% | 22–32 min | 3 Fixations | Insight, curiosity | Guests are visible in present after resolve; warm beat. |
| `E-06` | Hard | Spliced Then/Here, Studio View | >=55% | 25–35 min | 3 Fixations, 2 cameras | Mastery | Pair penalty must be read; full 1.0 s window. |
| `E-07` | Easy | Macro layer and short Reach | >=85% | 20–30 min | 3 Fixations | Relief, wonder | Relief after Hard; city reveal is the reward. |
| `E-08` | Medium | Small Visitors pair, Motion lens | >=60% | 25–35 min | 3 Fixations | Mastery | One `MACRO` breather then two pair Fixations. |
| `E-09` | Expert | Tick-Tock, three-constraint planning | >=50% | 30–40 min | 3 Fixations, 2 cameras | Mastery, insight | Margins: reach 8.69/9.0, clarity 4/4, time 0.90/1.00. |
| `E-10` | Medium | Motion, Mirror Move, station setup | >=70% | 22–32 min | 3 Fixations | Relief, curiosity | Relief after Expert; teaches new pair before `E-11`. |
| `E-11` | Hard | Afterimage pair, two-clock causality | >=55% | 25–35 min | 3 Fixations, 2 cameras | Mastery, meaning | Mystery box 4 recalled; First Camera blueprint earned. |
| `E-12` | Expert | First Camera, LAST layer, final choice | >=45% | 35–45 min | 3 Fixations, 2–3 cameras | Climax, meaning | Afterimage + Small Visitors + First Camera; peak then quiet choice. |
| `X-01`, `X-03` | Relax | No gates, optional views | >=95% | 15–25 min | 2 Fixations | Calm, ownership | No fail, no story gate; 15 parts. |
| `X-02`, `X-04` | Bonus | Spectacle and Album print | >=80% | 25–40 min | 3 Fixations | Wonder, ownership | 15 parts; no story or ending gate. |

Relief levels are never harder than the previous tier's first unit; each Hard/Expert peak is followed by an Easy/Medium unit or an optional Relax study. Every unit follows the Setup -> Struggle -> Insight -> Payoff -> Afterglow -> Teaser arc from `references/game-feel-and-reward.md`; Hard/Expert payoffs pair with a funny or touching beat (`STB-018`, `STB-024`, `STB-027`, `STB-033`).

## 3. Content unit specification and data format

Machine-readable samples use **`exposure-scene/1`** under `data/scenes/{ID}.json`; the full field schema is documented in `data/scenes/README.md` and checked by `tools/validate_scenes.py`.

| Field | Rule |
|---|---|
| `schema` | Must equal `exposure-scene/1`. |
| `id` | `E-<NN>` story or `X-<NN>` optional study; unique; filename matches. |
| `quarter` | One of `Q1`–`Q4`; must match `levels.md`. |
| `title` | Human-readable localized key source; 2–40 characters. |
| `tier` | `Tutorial`, `Easy`, `Medium`, `Hard`, `Expert`, `Relax`, `Bonus`. |
| `type` | `story`, `relax`, `bonus`. Story requires 3 Fixations, 3 story beats and one Echo Print; study has 2–3 Fixations, no story beats and `echo_print: null`. |
| `environment` | `ENV-Q1`–`ENV-Q4`; must match the Quarter. |
| `unlock_after` | Previous story scene ID or `null` for `E-01`; study scenes use the loadout at their opening story scene. |
| `playable_seconds` | `[min, max]` target range `ASM`, in seconds. |
| `brief` | One-line goal shown on the Briefing screen. |
| `fixations[]` | 3 story / 2–3 study objects; each has `id` (`FIX-<scene>-<n>`), `name`, `layer` (`TIME`/`REFLECTION`/`SPECTRAL`/`MACRO`/`MOTION`/`LAST` or `null`), `pair` (`null` or one of 5 pair tokens), `condition` (7 allowed tags), `min_clarity` (2–6), `window_s` (0.4–1.5), `focus` `[x,y]`, `spot` `[x,y]`, `tags[]` 2–3 of `{dx,dy}` inside `±0.42`, `recoil_id` (`RC-<scene>-<n>`), `recoil` (visible present change), `resolves` (traversal/interaction change), `solution` (`frame`, `lenses[]`, `shutter`, `film`, `filter`, `spot`; or `{first:true, spot}` for LAST). |
| `echo_print` | Story only: `ECH-<scene>-1`, same condition fields, `reward: 6`, valid `solution`; null for studies. |
| `hints` | Exactly `read`, `focus`, `plan` strings; Plan must match the validated solution data. |
| `story_beats` | Story: exactly 3 existing `STB` IDs; Study: `[]`. |
| `music` | One existing `MUS` ID. |
| `ambient_sfx` | One existing `SFX-AMB` ID. |
| `tags` | 2–3 Anchor Tags per Fixation, all inside the `84%` safe frame (`|dx|, |dy| <= 0.42`). |

**Validation rules (enforced):** unique ID and filename; required fields present; schema version exact; allowed object/module types; layer/pair consistency (`LAST` only on the First Camera); known condition; 2–3 tags inside `±0.42`; every Fixation and Echo Print solution builds from modules available at the scene's opening; solution satisfies layer/pair, Reach, Clarity, time window and tags by the rule model; story scene has exactly 3 Fixations, 3 story beats and an Echo Print worth 6; study has 2–3 Fixations, no beats and no Echo Print; no duplicate Fixation or Recoil IDs; hints count exact. Negative fixtures (bad schema, missing recoil, tag outside safe frame, wrong layer, unreachable subject, missing Echo Print, unknown pair) are rejected by the validator.

**Example (excerpt of `E-01.json`):**

```json
{
  "schema": "exposure-scene/1",
  "id": "E-01",
  "quarter": "Q1",
  "tier": "Tutorial",
  "type": "story",
  "brief": "Repair the Field Camera, reveal the bakery doorway and seal your first Exposure.",
  "fixations": [{
    "id": "FIX-E01-1",
    "name": "The Missing Bakery Door",
    "layer": "TIME", "pair": null, "condition": "low_light",
    "min_clarity": 2, "window_s": 1.5, "focus": [11.5, 2.2], "spot": [8.0, 0.0],
    "tags": [{"dx": -0.28, "dy": 0.14}, {"dx": 0.28, "dy": 0.14}],
    "recoil_id": "RC-E01-1",
    "solution": {"frame": "FRM-01", "lenses": ["LNS-TIME"], "shutter": "SHT-LEAF", "film": "FILM-SILVER", "filter": "FLT-NEUTRAL", "spot": [8.0, 0.0]}
  }]
}
```

## 4. Fully specified sample scenes (10)

Every sample below is in `data/scenes/` with full fixation geometry, tags, Recoil, hints, beats and solutions. **Star thresholds:** `N/A — no stars or numeric score exist`; completion = all listed Fixations resolved + Exposure Plate interaction. Echo Print = optional `+6` parts. Expected times and difficulty are `ASM`.

| ID | Goal, layout and authored objects | Fixations and intended solutions (verified) | Completion form, expected time, teaching and Psych rationale |
|---|---|---|---|
| `E-01` The Street That Wasn't (Tutorial, Q1) | 18 m lane; bakery wall, shop window, wet-sign puddle; chalk spots at 4, 8, 12 m; `OBJ-004`, `OBJ-005`, `OBJ-007`, `OBJ-018`. | `FIX-E01-1` Time/low_light/2/1.5 s: Field + Time + Leaf + Silver + Neutral at 8 m (`d 3.74 m`). `FIX-E01-2` Time/low_light/2/1.2 s: same build at 4 m (`d 2.50 m`). `FIX-E01-3` Time/reflection/2/1.0 s: same build at 12 m (`d 3.61 m`). Echo: Time/low_light/2/1.0 s at 1 m. | Seal plate at 16 m; 15–20 min. Teaches scouting, framing, focus, Recoil and Seal. Psych: safety and curiosity before mastery (Heuristic: scaffolding; Limited: peak-end). |
| `E-02` Bakery at Half-Past (Easy, Q1) | 28 m bakery frontage and delivery alley; flour cloud, loaf shelf, glass handprint; chalk spots at 3, 10, 14, 20 m. | `FIX-E02-1` Time/backlit/2/0.5 s: Field + Time + Leaf + Silver + Amber at 10 m (`6.18 m`). `FIX-E02-2` Time/low_light/3/1.2 s: same at 3 m (`4.39 m`). `FIX-E02-3` Time/none/2/1.0 s: Rangefinder + Time + Long + Silver + Amber at 14 m (`d 8.09 m`, time `0.90 s`). Echo: Time/backlit/2/0.5 s at 20 m. | Seal; 20–30 min. Teaches condition matching and choosing the long shutter for a still subject. Psych: competence through a readable two-variable choice (Heuristic: flow). |
| `E-04` The Drowned Gallery (Medium, Q2) | 30 m shallow pool and gallery wall; waterline door, floating chandelier, old clock; spots at 0.5, 8, 14 m. | `FIX-E04-1` Reflection/reflection/3/0.5 s: Field + Reflection + Focal + Color + Cyan at 8 m (`d 9.08 m`). `FIX-E04-2` Reflection/shimmer/3/0.5 s: same at 0.5 m (`4.97 m`). `FIX-E04-3` Reflection/reflection/4/1.0 s: Rangefinder + Reflection + Long + Silver + Cyan at 14 m (`d 9.18 m`, time `0.90 s`). Echo: Reflection/backlit/2/0.5 s at 0 m. | Seal; 22–32 min. Teaches the Reflection layer and Clarity trade-off (long shutter for 4 Clarity). Prototype P2 build test. Psych: insight and mastery (Heuristic: insight; Research: competence). |
| `E-05` Guests in the Chlorine (Medium, Q2) | 30 m empty pool deck; deep-end guest, floating towel, guest book; spots at 0.5, 6, 13, 20 m. | `FIX-E05-1` Spectral/shimmer/3/0.5 s: Rangefinder + Spectral + Focal + Color + Cyan at 6 m (`d 8.14 m`). `FIX-E05-2` Spectral/reflection/4/1.0 s: Field + Spectral + Long + Silver + Cyan at 13 m (`d 9.08 m`, time `1.00 s`). `FIX-E05-3` Spectral/shimmer/4/0.5 s: Field + Spectral + Focal + Color + Cyan at 0.5 m (`d 3.94 m`). Echo: Spectral/low_light/3/0.5 s at 20 m (Field + Spectral + Focal + Pan + Polar). | Seal; 22–32 min. Teaches the Spectral lens and swapping camera builds mid-scene. Psych: curiosity and relatedness (the guests become visible neighbors). |
| `E-06` Mirror Bath (Hard, Q2) | 30 m flooded mirror hall; Mirror Bath reflection, lamp, old entrance; spots at 0, 3, 8, 20 m. | `FIX-E06-1` Then/Here/reflection/4/1.0 s: Studio + Time/Reflection + Focal + Silver + Cyan at 8 m (`d 13.12 m`, reach 14, time `0.90 s`). `FIX-E06-2` Reflection/reflection/3/0.5 s: Field + Reflection + Focal + Silver + Cyan at 3 m (`d 7.31 m`). `FIX-E06-3` Time/low_light/2/0.5 s: Rangefinder + Time + Focal + Silver + Amber at 20 m (`d 7.10 m`). Echo: Then/Here/reflection/4/0.9 s at 0 m. | Seal; 25–35 min. Teaches spliced-pair cost and Studio View's reach/clarity vs. time trade-off. Psych: mastery and planning (Heuristic: combinatorial discovery). |
| `E-07` The Sixty-Second City (Easy, Q3) | 30 m boiler-top walkway with tiny gatehouse, laundry roofs and clock-tower stair; spots at 0, 3, 10, 19 m. | `FIX-E07-1` Macro/tiny/2/0.5 s: Rangefinder + Macro + Focal + Ortho + Neutral at 3 m (`d 6.26 m`). `FIX-E07-2` Macro/tiny/3/1.0 s: Studio + Macro + Focal + Ortho + Neutral at 10 m (`d 7.40 m`). `FIX-E07-3` Macro/tiny/4/1.0 s: same at 19 m (`d 8.09 m`, time `0.80 s`). Echo: Macro/tiny/1/0.4 s at 0 m (Rangefinder + Macro + Leaf + Ortho + Neutral). | Seal; 20–30 min. Relief after Hard; teaches Macro's short reach and Studio View compensation. Psych: wonder and relief (Heuristic: sawtooth pacing). |
| `E-09` The Grand Escapement (Expert, Q3) | 30 m giant clockwork chamber; escapement, tiny bellows, flywheel; spots at 0.5, 6.5, 16 m. | `FIX-E09-1` Tick-Tock/motion/4/1.0 s: Studio + Macro/Motion + Focal + Pan + Polar at 6.5 m (`d 8.69 m`, reach 9, time `0.90 s`). `FIX-E09-2` Macro/tiny/4/1.0 s: Studio + Macro + Focal + Ortho + Neutral at 16 m (`d 8.09 m`). `FIX-E09-3` Motion/motion/4/0.9 s: Studio + Motion + Focal + Pan + Polar at 0.5 m (`d 5.79 m`, time `0.80 s`). Echo: Motion/motion/3/0.5 s at 22 m (Rangefinder + Motion + Focal + Pan + Polar). | Seal; 30–40 min. Expert three-constraint planning and tight margins; teaches reading all diagnostics. Psych: mastery (Heuristic: flow at the edge of ability). |
| `E-12` The Last Exposure (Expert, Q4) | 32 m station platform; departure board, station model, window/pedestal; spots at 3, 15, 17 m. | `FIX-E12-1` Afterimage/motion/4/1.0 s: Studio + Time/Motion + Focal + Pan + Polar at 3 m (`d 10.16 m`). `FIX-E12-2` Small Visitors/shimmer/4/1.0 s: Studio + Spectral/Macro + Focal + Color + Cyan at 15 m (`d 8.14 m`). `FIX-E12-3` LAST/none/6/0.6 s: First Camera at 17 m (`d 13.12 m`, reach 18, clarity 6, time `0.50 s`). Echo: Reflection/reflection/3/0.5 s at 1 m. | Seal triggers the two-ending Finale Choice before summary; 35–45 min. Uses every mastered rule; First Camera must be built at the bench. Psych: climax and meaning (Limited: narrative transportation; Heuristic: peak-end). |
| `X-01` Pigeon Post (Relax, Q1) | 26 m Lantern Row rooftops; loft and old postmark wall; spots at 5 and 15 m. | `FIX-X01-1` Time/low_light/3/1.0 s: Rangefinder + Time + Long + Silver + Amber at 5 m (`d 7.31 m`, time `0.90 s`). `FIX-X01-2` Time/backlit/2/0.5 s: Field + Time + Leaf + Silver + Amber at 15 m (`d 7.16 m`). | No gate, no fail, no story beat; 15 parts; 15–25 min. Relax tier with two relaxed compositions. Psych: calm and ownership (Research: autonomy; Heuristic: restorative play). |
| `X-02` Bathhouse Echo (Bonus, Q2) | 30 m bathhouse gallery; mirror ballet, vanishing choir, golden drain; spots at 3, 8, 19 m. | `FIX-X02-1` Reflection/reflection/4/0.5 s: Field + Reflection + Focal + Silver + Cyan at 3 m (`d 7.23 m`). `FIX-X02-2` Then/Here/shimmer/4/1.0 s: Studio + Time/Reflection + Focal + Color + Cyan at 8 m (`d 12.13 m`, time `0.90 s`). `FIX-X02-3` Macro/tiny/3/0.9 s: Studio + Macro + Focal + Ortho + Neutral at 19 m (`d 7.10 m`, time `0.80 s`). | No gate, no story beat; 15 parts; 25–35 min. Bonus spectacle uses three layers for an Album showpiece. Psych: wonder and ownership (Heuristic: reward variety). |

**Coverage of required examples:** Tutorial `E-01`; Easy `E-02`, `E-07`; Medium `E-04`, `E-05`; Hard `E-06`; Expert `E-09`, `E-12`; Relax `X-01`; Bonus/spectacle `X-02`. All 10 are described in full in the table and data files.

## 5. Content pipeline

- **Authoring template:** copy an existing `exposure-scene/1` JSON or the editor form generated from its schema; stable IDs; all geometry in scene metres; every Fixation must author Recoil + resolves text; tags within the safe frame; hints must agree with the authored solution.
- **Authoring tool:** a Unity Editor window (`ExposureSceneWindow`, part of the technical plan) reads/writes the same JSON and draws focus/spot/tag handles over the greybox diorama. It does not invent solutions; designers select from owned modules and the tool calls the same C# rule service (`GAME-001`/`GAME-002`).
- **Validation pipeline:** (1) schema/field validator; (2) rule replay (`tools/validate_scenes.py`, then Unity EditMode `SceneRuleTests`); (3) negative-fixture suite; (4) human play check for readability and emotional arc; (5) 5-player Round 2 playtest for time and first-try success; (6) final line-edit and localization key check.
- **Rejection criteria:** unsolvable or only solvable with an unlisted module; hint Plan differs from validated solution; missing/blank Recoil or resolves text; tag outside `±0.42`; story scene not 3 Fixations / 3 beats / Echo Print; study carries a story gate or Echo Print; window/Reach/Clarity margin requires pixel-perfect input (target non-stress units have at least `0.1 s`, `0.25 m` or `1` Clarity margin except intentionally expert cells); duplicated idea without a new twist; Soft Print diagnostic unclear in human check; average time outside target by more than 40%.
- **Production rate estimate:** `ASM-031` — 1 completed Exposure per 10 person-days after the template and kit are stable (greybox 3 days, art dressing 3 days, beats/audio 2 days, validation/playcheck 2 days). No rate is claimed as measured.
- **Versioning and rollback:** scene JSON carries `schema` version; a content bundle version is recorded in the save. A bad patch is rolled back by shipping the previous content bundle and disabling the new scene ID in the content manifest; sealed save flags unknown to the old bundle are preserved as opaque keys. Offline single-player: rollback is a patch, not a live kill switch.
- **Release quality bar:** all 16 units pass schema + replay; all 10 samples pass negative fixtures; every story unit has 3 beats, Echo Print and all unlock links; every study is optional; zero `TEMP-ASSET` in release; all hints resolve to valid solutions; all capture slots can be completed with owned modules.

## 6. Post-launch content

`N/A — no committed post-launch content (ASM-026).` Camera Collector is a finite premium single-player game with both endings on disc; v1.0 includes the full 12-Exposure story. Patch releases are limited to defects, accessibility, localization and platform compatibility; any future content would require a new Decision Log entry, budget and playtest plan. No live-ops events, daily puzzles or time-limited content exist.

## 7. Acceptance criteria and compliance note

- [x] Every level has an ID, tier, type, intended solution and exact completion form; stars are `N/A — no star rating`.
- [x] All 10 sample scenes pass `tools/validate_scenes.py` 10/10 against the deterministic rule model; all 16 unit concepts are specified in the unit table and summaries.
- [x] Every hint Plan is written from the same validated solution data; no hint is paid, ad-funded or auto-played.
- [x] Sawtooth ramps, relief units and new-element cadence are shown in the curve table; no level requires a purchase.
- [x] Relax studies have no fail state and no gates; every unit is no-fail per `DEC-009`.
- [x] Target durations and first-try success are labelled `ASM` and require playtest validation (`Gate 4` HOLD).
- [x] Content data format, validation rules, negative fixtures, pipeline, rejection criteria and rollback are defined.

Compliance note: this file owns scene structure, curve, samples and content pipeline. Camera rules live in `mechanics.md` / `game_rules.py`; narrative beats in `narrative.md`; economy totals in `economy.md`; art/audio IDs in `art-assets.md` / `animation-audio.md`; tests in `test-notes.md`.
