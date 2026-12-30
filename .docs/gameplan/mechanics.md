# Mechanics and Interaction — Camera Collector: The World Through Another Lens

Version 1.0 · Owner: Game designer · Constants match `tools/game_rules.py` and the sample data in `data/scenes/`. All values are `ASM` starting values unless marked `DEC` or a hard rule.

## 1. Core loop and play layers

**Core loop statement:** intention -> action -> system response -> feedback -> consequence -> next decision.

```text
Scout the diorama -> read the objective strip and visible Fixations
      -> choose / open Bench and build a camera (Frame + Lens[+Lens] + Shutter + Film + Filter)
      -> enter Viewfinder -> pan/zoom -> frame every Anchor Tag
      -> hold Shutter to focus -> release inside the timing window
      -> Keeper Print: hidden layer emerges -> Recoil changes one present trace -> Fixation resolves
           or Soft Print: gentle vignette + reversible ripple, no progress
      -> traverse / interact with what resolved -> rewind freely or take the next Fixation
      -> all required Fixations resolved -> interact with Exposure Plate -> Seal Exposure
      -> permanent Recoil settles -> Exposure Complete (autosave) -> story beat -> map/bench/next Exposure
```

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1–3 s | Pleasant, legible camera handling | Pan, frame a tag, hold focus, release, watch the ring close | Reticle settle, tag snap, focus tick, shutter click, film advance, `DM-001`–`DM-005` | Competence, calm | Clear cause-and-effect and tactile feedback reduce uncertainty (Research: feedback and self-determination; Heuristic: game feel). |
| Fixation | 15–90 s | Resolve one hidden subject | Read diagnostics, choose or adjust a build, find a spot, time the window | Hidden layer emerges, Keeper Print develops, `DM-007`–`DM-008`, Fixation world change | Curiosity, competence | A readable constraint plus an "aha" framing gives a fair insight moment (Heuristic: flow and insight). |
| Exposure | 20–35 min | Resolve 3 Fixations and seal | Scout the whole diorama, use two cameras, rewind mistakes, find the optional Echo Print, seal the plate | Recoil settles, Exposure Complete, story beat, Loose Parts, `DM-012` | Curiosity, autonomy, relatedness | Peak-end closure and visible consequence make the session feel complete (Limited: peak-end; Heuristic: narrative transportation). |
| Session | 35–60 min | One Exposure plus workshop visit | Play an Exposure, return to the hub, inspect Album/Journal, optionally tune a build | Clean save, next node shown, `DM-013`/`DM-015` | Autonomy, ownership | A clear stopping point supports player-endorsed sessions rather than pressure (Research: self-determination; Heuristic: closure). |
| Daily | 1 day | N/A — no daily loop | N/A — finite premium adventure; no streaks, login rewards or time-gated content | N/A | — | Not targeted; absence is deliberate (`DEC-004`, `DEC-017`). |
| Long-term | 8–10 h main path | Complete the 12 Exposures, 4 Echo Studies, Album and workshop, then choose an ending | Unlock modules, build expressive cameras, restore the workshop, resolve mysteries, replay the other ending | Quarter reveals, First Camera, both endings, Photo Wall, `DM-014`–`DM-016`, `DM-025`–`DM-026` | Competence, ownership, relatedness | Mastery plus visible ownership and a meaningful choice sustain investment (Limited: self-determination; Heuristic: ownership). |

**Second-by-second sequence (8–15 s):** open Viewfinder (`0.25 s` overlay) -> pan reticle (`0.2–0.8 s`) -> align tags (snap at `0.12` normalized units) -> hold focus (`0.3–1.3 s` ring close) -> release inside window -> `0.15 s` shutter confirmation -> `0.35 s` film advance -> print begins.
**Minute-by-minute sequence (60 s):** read objective (`5 s`) -> scout a Fixation and its condition (`15 s`) -> open Bench or check camera card (`10 s`) -> compose and capture (`20 s`) -> watch development and recoil (`5 s`) -> walk to what resolved (`5 s`).
**Session sequence (35–60 min):** Hub -> choose Map node -> Briefing -> Exposure (3 Fixations, rewinds, Echo Print) -> Seal -> Exposure Complete -> story beat -> Hub (Album/Journal/optional rest) -> save and stop.

**Natural stopping point:** every sealed Exposure ends at `SCR-COMPLETE-01`; every Quarter at `SCR-COMPLETE-02`; the Hub, Bench, Album and Journal are safe stops at any time. Saving is automatic on seal, unlock, purchase, print and settings change.

## 2. Controls

Platforms are Windows keyboard+mouse and XInput gamepad (Steam Deck included). Touch input is `N/A — no mobile or touch-first target`; the Deck touchscreen may emulate the mouse pointer but is never required. Input intents are separated from device events; every action is remappable.

| Control ID | Action | Touch input | Mouse / keyboard / controller equivalent | Tolerance (drag threshold, snap distance, hit-box px) | Feedback (animation, sound, haptic) | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Move Nico along the diorama plane | N/A | `A/D` or arrows / left stick; walk speed `4.2 m/s`, no jump | Stops within `0.15 m` of a stop mark | `ANM-CH-002`, `SFX-CH-001`, no haptic | Held key during focus ignored; collisions clamp to walkable bounds. |
| `CTRL-02` | Interact / read object / seal plate | N/A | `E` / `A` button; `1.2 m` prompt radius | Prompt appears inside `1.2 m`; `0.10 s` press debounce | `ANM-UI-004`, `SFX-UI-001`, `HAP-001` | Cannot seal while a dialogue overlay is open; double press is debounced. |
| `CTRL-03` | Enter / exit Viewfinder | N/A | `Tab` or right mouse / `RT` (press); `Esc` or `B` exits; same buttons toggle | Hold-to-enter `0.05 s`; exit is immediate | `ANM-UI-014`, `SFX-CAM-003`/`004`, `HAP-002` | Cannot enter during dialogue, pause or cutscene; focus ring resets on exit. |
| `CTRL-04` | Pan reticle and zoom | N/A | Mouse move / right stick; wheel / `LT`–`RB`; pan ±18% of stage width, zoom `1.0–1.8x` in `0.2` steps | Reticle dead zone `0.05` normalized; anchor snap `0.12`; tag hit box `64 px` at 1080p | `ANM-GP-005`, `SFX-CAM-005`, `HAP-003` | At pan/zoom limits the reticle eases out; no camera clipping through backgrounds. |
| `CTRL-05` | Hold to focus; release to expose | N/A | `Space` or left mouse / `X` or `LT`; Hold-Free alternate: tap to start focus, tap again to expose | Exposure time is exact to `1/60 s`; Focus Assist adds `+0.30 s` to window | `ANM-GP-006`, `ANM-UI-020`, `SFX-CAM-007`–`009`, `HAP-004` | Release before ring full or outside window = Soft Print; focus cancels when leaving Viewfinder; rapid double-tap debounced `300 ms`. |
| `CTRL-06` | Switch prepared camera A/B/third slot | N/A | `Q` / `Y` button cycles available slots | Switch blocked while focusing; `0.20 s` swap | `ANM-GP-003`, `SFX-CAM-002`, `HAP-002` | Empty/disabled slot is skipped; switch during development is queued until the print resolves. |
| `CTRL-07` | Rewind last unsealed exposure | N/A | `Z` or `Ctrl+Z` / `X` (hold or tap) | `0.10 s` press debounce; rewinds in reverse capture order | `ANM-GP-024`, `SFX-CAM-014`, `HAP-005` | Disabled after Seal; with no capture shows a no-op tooltip; can undo Soft and Keeper Prints before seal. |
| `CTRL-08` | Reset scene to checkpoint | N/A | `R` (hold `0.6 s`) / hold `Y`; confirms only if a Seal is not possible to lose | Hold `0.6 s`, cancel on release | `ANM-SCR-007`, `SFX-UI-002`, `HAP-005` | Never deletes sealed progress; reset restores entrance checkpoint and resets all unsealed captures. |
| `CTRL-09` | Pause / open Bench from pause | N/A | `Esc` / `Start`; Pause menu has Resume, Bench, Field Notes, Settings, Quit to Hub | `300 ms` navigation debounce | `ANM-SCR-007`, `SFX-UI-004`, no haptic | Opening Bench from Pause freezes scene state; returning resumes at the same tick and position (`ASM-028`). |
| `CTRL-10` | Open Field Notes / Hint overlay | N/A | `H` / `D-pad Up`; in overlay `1`, `2`, `3` pick Read/Focus/Plan | `300 ms` debounce; pauses scene timing | `ANM-UI-014`, `SFX-RWD-008`, `HAP-006` | Available in every scene and tutorial; never disables progress or costs anything. |
| `CTRL-11` | Bench part selection and slotting | N/A | Mouse click / `A` confirm, D-pad/stick navigation, `Tab` region cycle, `Esc` back | All buttons ≥ `48 px` hit area; focus ring visible; `300 ms` debounce | `ANM-UI-004`/`005`, `SFX-CAM-015`, `HAP-001` | Invalid spliced pair shows inline message and cannot be equipped; leaving with unsaved draft asks Keep/Discard. |
| `CTRL-12` | Advance / skip story beat | N/A | `Space` or left click / `A`; `Esc` or `B` skips entire beat | `0.15 s` advance debounce; Skip always visible | `ANM-UI-019`, `SFX-UI-011`/`002`, no haptic | Skipping never blocks progress; skipped beats replay from Journal. |
| `CTRL-13` | Move between Album, Journal and Map tabs | N/A | `Tab`/`LB`–`RB` or shoulder buttons; click tab | `0.2 s` transition; focus retained per tab | `ANM-UI-011`, `SFX-UI-006`, no haptic | Locked tabs explain unlock without shaming; tab state saved on return. |
| `CTRL-14` | Remap, Focus Assist, Hold-Free and toggles | N/A | Settings and Controls screens; keyboard, mouse, gamepad capture | Conflict check before save; reset-to-default; `300 ms` debounce | `ANM-UI-010`, `SFX-UI-003`, `HAP-001` | Remapping cannot leave an action unbound; Focus/Hold-Free settings persist globally. |

## 3. Rules

### 3.1 Camera builds and statistics

A build is **one Frame + one lens core, or one stable spliced pair + one Shutter + one Film + one Filter**. Any owned Frame, Shutter, Film and Filter combines with any valid lens configuration; the First Camera is a unique special build. Building, dismantling and changing a build are free; only ownership of story modules and optional comfort modules is gated.

Constants (match `tools/game_rules.py`):

| Family | ID | Name | Effect / statistic | Unlock |
|---|---|---|---|---|
| Frame | `FRM-01` | Field 4x5 Frame | Reach `+0`, Clarity `+1`, time `+0.0 s` | Start |
| Frame | `FRM-02` | Rangefinder Frame | Reach `+2 m`, Clarity `+0`, time `-0.1 s` | After `E-01` |
| Frame | `FRM-03` | Studio View Frame | Reach `+4 m`, Clarity `+2`, time `+0.3 s` | After `E-05` |
| Frame | `FRM-FIRST` | First Camera Frame | Reach `18 m`, Clarity `6`, time fixed `0.5 s`; supports every layer and `LAST`; built at the bench from the story blueprint | After `E-11` |
| Lens core | `LNS-TIME` | Time Lens Core | Layer `TIME`, base Reach `12 m` | Start |
| Lens core | `LNS-REFL` | Reflection Lens Core | Layer `REFLECTION`, base Reach `11 m` | After `E-03` |
| Lens core | `LNS-SPEC` | Spectral Lens Core | Layer `SPECTRAL`, base Reach `10 m` | After `E-04` |
| Lens core | `LNS-MACRO` | Macro Lens Core | Layer `MACRO`, base Reach `6 m` | After `E-06` |
| Lens core | `LNS-MOTION` | Motion Lens Core | Layer `MOTION`, base Reach `9 m` | After `E-08` |
| Shutter | `SHT-LEAF` | Leaf Shutter | Clarity `+0`, time `-0.1 s` | Start |
| Shutter | `SHT-FOCAL` | Focal-Plane Shutter | Clarity `+1`, time `+0.0 s` | After `E-03` |
| Shutter | `SHT-LONG` | Long-Exposure Shutter | Clarity `+2`, time `+0.5 s` | After `E-01` |
| Film | `FILM-SILVER` | Silver Film | `+1` Clarity on `low_light` and `reflection` | Start |
| Film | `FILM-COLOR` | Color Film | `+1` Clarity on `backlit` and `shimmer` | After `E-03` |
| Film | `FILM-PAN` | Panchromatic Film | `+1` Clarity on `motion` and `low_light` | After `E-04` |
| Film | `FILM-ORTHO` | Ortho Film | `+1` Clarity on `tiny` and `none` | After `E-06` |
| Filter | `FLT-NEUTRAL` | Neutral Filter | No condition bonus | Start |
| Filter | `FLT-AMBER` | Amber Filter | `+1` Clarity on `low_light` and `backlit` | After `E-01` |
| Filter | `FLT-CYAN` | Cyan Filter | `+1` Clarity on `reflection` and `shimmer` | After `E-03` |
| Filter | `FLT-POLAR` | Polarizer | `+1` Clarity on `reflection` and `motion` | After `E-02` |

Supported conditions: `low_light`, `backlit`, `shimmer`, `reflection`, `motion`, `tiny`, `none`. Each Fixation declares exactly one condition. A Film and a Filter can each add `+1` for a matching condition (maximum `+2` condition bonus).

**Prime build formulas**

- `Reach = lens.baseReach + frame.reachMod + optional comfort bonus` (comfort module `MOD-WIDE` adds `+1 m`).
- `BaseClarity = frame.clarity + shutter.clarity` (no lens clarity term).
- `Clarity(condition) = BaseClarity + (1 if film matches condition else 0) + (1 if filter matches condition else 0) + optional comfort (MOD-SOFT adds +1 only when both matches are 0)`.
- `ExposureTime = max(0.3, 0.5 + frame.timeMod + shutter.timeMod - optional MOD-REST 0.1)` rounded to `0.01 s`.

**Spliced pair formulas** (5 stable pairs, available as unlocked):

| Pair token | Name | Lenses | Layers | Unlocked after | Signature use |
|---|---|---|---|---|---|
| `THEN_HERE` | Then/Here | Time + Reflection | `TIME`, `REFLECTION` | `E-05` | Two bathhouses aligned at once |
| `SMALL_VISITORS` | Small Visitors | Spectral + Macro | `SPECTRAL`, `MACRO` | `E-07` | Tiny spectral residents |
| `TICK_TOCK` | Tick-Tock | Macro + Motion | `MACRO`, `MOTION` | `E-08` | Tiny moving machinery |
| `MIRROR_MOVE` | Mirror Move | Reflection + Motion | `REFLECTION`, `MOTION` | `E-09` | Reflections that keep moving |
| `AFTERIMAGE` | Afterimage | Time + Motion | `TIME`, `MOTION` | `E-10` | Where a departed thing was |

- `Reach = min(lensA.baseReach, lensB.baseReach) - 1 + frame.reachMod + comfort`.
- `BaseClarity = frame.clarity + shutter.clarity - 1`.
- `ExposureTime = max(0.3, 0.6 + frame.timeMod + shutter.timeMod - optional MOD-REST 0.1)`.
- A spliced build supports any single-layer Fixation of either constituent layer without the pair penalty beyond its normal statistics, and supports a Fixation that names its exact `pair`. A single-layer Fixation never requires a specific lens ID, only layer support.
- An unordered pair outside the five listed is invalid and the Bench will not equip it.

**First Camera** (after `E-11`; built at the bench, then selectable like a normal camera): Reach `18 m`, Clarity `6`, Exposure Time `0.5 s`, supports all five layers and the unique `LAST` layer; no film/filter/shutter choice is needed and no comfort module applies. The bench assembly is one confirm action; it cannot fail.

### 3.2 Capture rules

A **Fixation** is an authored hidden subject with: layer or exact pair, one condition tag, required Clarity `2–6`, timing window `0.4–1.5 s`, a focus point `(x, y)`, an authored reachable capture spot (or free movement), and `2–3` Anchor Tags. A **Keeper Print** occurs on shutter release only when **all** of these hold at the same `1/60 s` tick:

1. **Layer/pair:** the active camera supports the Fixation's layer, or exactly matches its named spliced pair; `LAST` requires the First Camera.
2. **Reach:** `distance(build, capture position) <= Reach`, where `distance = hypot(focus.x - spot.x, (focus.y - spot.y) * 0.6)`.
3. **Clarity:** `Clarity(condition) >= Fixation.min_clarity`.
4. **Exposure time:** `ExposureTime <= Fixation.window_s + 0.30` when free Focus Assist is on, otherwise `<= Fixation.window_s`.
5. **Tags:** every Anchor Tag is inside the viewfinder safe frame (`|dx| <= 0.42`, `|dy| <= 0.42`), and the reticle is within `0.12` normalized units of the center or of any tag at release.
6. **Timing:** the focus ring completed at least `ExposureTime` earlier and the release tick lies inside a window cycle, `[open_at + k*2.0, open_at + k*2.0 + window_s(+assist)]` for integer `k >= 0`, sampled at `60 Hz`.

Release before the ring closes, outside the window, or with a missing tag = **Soft Print**. Any release with an unmet layer/reach/clarity/time build condition also produces a Soft Print; the Viewfinder shows the unmet condition as text + icon + pattern before release so the player is informed. A Soft Print never advances progress, never consumes a limited resource, and never fails the scene.

**Boundary examples (exact, from the rule model):**

| Rule | Below threshold | At threshold | Above threshold |
|---|---|---|---|
| Reach `10.00 m` | `10.01 m` -> Soft Print `reach` | `10.00 m` -> passes | `9.99 m` -> passes |
| Clarity `4` | `3` -> Soft Print `clarity` | `4` -> passes | `5` -> passes (no extra score) |
| Exposure time `1.00 s` window | `1.01 s` -> Soft Print `time` | `1.00 s` -> passes | `0.90 s` -> passes |
| Tag `|dx| = 0.42` | `0.43` -> tag outside safe frame | `0.42` -> passes | `0.41` -> passes |
| Window start at tick `k` | release at `k-1` -> Soft Print `timing` | release at `k` -> passes | `k+1` -> passes until window end |
| Window end at tick `k` | release at `k+1` -> Soft Print `timing` | release at `k` -> passes | `k-1` -> passes |

**No score and no stars.** A scene records honest binary facts: each required Fixation resolved, Echo Print found (optional), Exposure sealed. The completion summary states exact counts; it never inflates a reward.

### 3.3 Recoil, Rewind and Seal

- Every Keeper Print applies its authored **Recoil** (`RC-<scene>-<n>`) immediately: one present trace changes in the diorama (a sign fades, a door gains tiles, a clock moves). The change is visible in the Fiction and listed in the "Present Ledger" side panel; it is not a currency, penalty or fail.
- Every Soft Print applies a `1.5 s` **Soft Ripple** (`OBJ-018`): local desaturation near the nearest present trace and a small dust puff. It changes nothing persistent and cannot block traversal.
- **Rewind** (`CTRL-07`) reverses captures in LIFO order, removes their Recoil (Soft or Keeper) and restores Fixation/Gate/Echo flags. It is free and unlimited before Seal.
- **Seal** is available after all required Fixations are resolved and Nico interacts with `OBJ-007` Exposure Plate. If the optional Echo Print is missing, a neutral confirm appears: "Seal now, or look for the Echo Print first?" with Seal and Keep Looking; no shaming, no timer.
- On Seal, all unsealed Recoil become permanent flags in the save and the city hub/Quarter map shows them; **Rewind and Reset are disabled** for sealed changes (Reset still returns Nico to the entrance without changing sealed state). Seal is idempotent.
- **No fail condition.** There is no health, combat, timer, moving hazard, lives or fail screen. Leaving walkable bounds is impossible; walkable polygons clamp movement. Pressing interact on an unavailable object shows a neutral prompt.

### 3.4 Edge cases

| Case | Rule |
|---|---|
| Empty camera slot / no build | Never possible: the starter build and a second empty slot are default; Bench assigns a valid starter if an import is corrupt. Slot B shows the Bench shortcut until filled. |
| Rapid shutter presses | `300 ms` debounce after a release; one print max per debounce. |
| Holding focus across a window and releasing in the next | Valid only if release lies in a window and ring is complete; window cycles every `2.0 s`, checked at the release tick. |
| Switch camera during focus | Ignored with a `0.15 s` card pulse; switch is allowed before focus starts or after a print. |
| Pausing or backgrounding during focus/development | Focus cancels without a print; development finishes to a deterministic end state on resume; no timers are lost. |
| App killed during development | On reload, the last confirmed capture state is restored (capture either fully before or not at all; atomic save on confirm). |
| Move outside allowed area | Nav bounds clamp; no fall/out-of-bounds. |
| Interact with a gate before its Fixation | Prompt explains "The way is not fully here yet" with a silhouette icon; no penalty. |
| Seal while story beat/choice pending | Seal queues the beat; Finale Choice at `E-12` triggers on capture of the LAST Fixation before the seal, and cannot be dismissed accidentally (`300 ms` guard). |
| Full save / corrupt save | Save error popup `SCR-ERROR-01` offers Retry and Continue without saving; no progress is silently erased; backup recovery in `technical-plan.md` §4. |
| Color-only information | Forbidden: layer, condition, diagnostic and reward always carry icon + pattern + text. |
| Untranslated or long text | All strings keyed; layouts allow 40% expansion; 150% text tested. |

### 3.5 State model

| State ID | State | Entry condition | Exit condition | Allowed transitions |
|---|---|---|---|---|
| `ST-01` | Boot / Load | App launch or slot load | Save resolved | `ST-02` Menu/Hub, `ST-12` Error |
| `ST-02` | Hub idle | From Boot, menu or Complete | Player starts navigation | `ST-03` Bench, `ST-04` Map, `ST-05` Scene |
| `ST-03` | Bench / loadout | Interact with bench or Pause→Bench | Back with valid or retained draft | `ST-02`, `ST-05` (when from Pause) |
| `ST-04` | Map / Briefing | Choose Map | Start Exposure | `ST-05` Scene, `ST-02` |
| `ST-05` | Explore | Scene loaded | Viewfinder, interact, pause | `ST-06` Viewfinder, `ST-03`, `ST-07` Pause, `ST-09` Dialogue, `ST-10` Complete |
| `ST-06` | Viewfinder | `CTRL-03` and allowed | Exit or release | `ST-05`, `ST-07` Pause, `ST-08` Print |
| `ST-07` | Pause / Field Notes | `CTRL-09` or `CTRL-10` | Resume | `ST-03` Bench overlay, `ST-05`, `ST-02` Hub, `ST-04` |
| `ST-08` | Print / Recoil resolve | Shutter release | Development resolves (`<=1.4 s`) | `ST-05` or `ST-06` (Viewfinder returns closed for Keeper), `ST-09` Dialogue, `ST-10` Complete |
| `ST-09` | Dialogue | Story beat queued | Beat skipped or finished | `ST-05` or `ST-10` Complete |
| `ST-10` | Exposure Complete | Seal and summary accepted | Return to Hub/Map or Quit | `ST-02`, `ST-04`, `ST-11` Quarter Complete |
| `ST-11` | Quarter Complete | Third story Exposure in a Quarter sealed | Continue | `ST-02` Hub |
| `ST-12` | Error / Recovery | Save or load failure | Retry, recover backup or quit | `ST-01`, `ST-02` |
| `ST-13` | Finale Choice / Ending | LAST Fixation captured in `E-12` | Choice made and epilogue finished | `ST-10`, `ST-02`, `ST-11` |

Simultaneous win/lose resolution is `N/A — no lose state`; simultaneous seal plus pending dialogue resolves dialogue first, then summary.

## 4. Objects, pick-ups and obstacles

All objects are authored scene objects with deterministic state changes; no dynamic Rigidbody controls puzzle outcomes. `ANM-GP` IDs follow the mapping in `animation-audio.md`; `SFX` IDs are defined there.

| Object ID | Name | Category | First scene | Behaviour and states | Physics values | Counter-play | Earning / use / limit | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Camera Rig | Player tool | `E-01` | Equipped camera visual; states idle/equip/switch; follows Nico's hand | N/A — kinematic attachment | Bench swaps build; switch two/three slots | Always available; starter cannot be removed | Ownership | `ANM-GP-001`–`003`; `SFX-CAM-001`/`002` |
| `OBJ-002` | Viewfinder Reticle and Focus Ring | UI-world tool | `E-01` | Hidden outside Viewfinder; idle/focus/lock; ring closes in `ExposureTime` | N/A — screen-space overlay | Focus Assist lengthens window; Hold-Free toggles input | Free, unlimited | Competence | `ANM-GP-004`–`006`; `SFX-CAM-003`–`006` |
| `OBJ-003` | Anchor Tag | Framing marker | `E-01` | Idle when unframed; align when inside safe frame; lock when all tags framed | N/A | Zoom out or pan to bring tags into `±0.42` | Authored 2–3 per Fixation | Competence | `ANM-GP-007`–`009`; `SFX-CAM-006` |
| `OBJ-004` | Fixation Anchor | Puzzle subject | `E-01` | Hidden -> emerge on Keeper Print -> resolved; returns to hidden on Rewind | N/A | Match layer, Reach, Clarity, time, tags, window | Required 3 per story scene; 2–3 per study | Curiosity | `ANM-GP-010`–`012`; `SFX-WLD-001`/`002`; `ANM-FX-004` |
| `OBJ-005` | Fixation Gate | Traversal change | `E-01` | Closed -> opening -> open when linked Fixation resolves; reverses on Rewind | N/A — walkable mesh toggles | Resolve linked Fixation | One per gate; no direct "unlock" prompt | Competence | `ANM-GP-013`–`015`; `SFX-WLD-003` |
| `OBJ-006` | Echo Print Spot | Optional collectible | `E-01` | Idle -> shimmer when framed -> collected once; not required for Seal | N/A | Optional composition with any valid build | 1 per story scene; `+6` Loose Parts | Ownership | `ANM-GP-016`–`018`; `SFX-WLD-005`; `ANM-FX-006` |
| `OBJ-007` | Exposure Plate | Seal point | `E-01` | Dormant -> wake when all Fixations resolved -> sealed; Seal idempotent | N/A | Interact after Fixations; optional "Keep Looking" if Echo missing | 1 per scene | Closure | `ANM-GP-019`–`021`; `SFX-WLD-006`; `ANM-FX-008` |
| `OBJ-008` | Darkroom Checkpoint Lamp | Save/rewind marker | `E-01` | Idle -> lit on checkpoint -> rewind pulse when Rewind used | N/A | `CTRL-07` / `CTRL-08` | Unlimited before Seal; disabled after Seal | Safety | `ANM-GP-022`–`024`; `SFX-CAM-014` |
| `OBJ-009` | Hint Marker | Help overlay | `E-01` | Hidden -> appear on hint -> dismiss on next action | N/A | Free three-tier hint | Unlimited, never blocks input | Autonomy | `ANM-GP-025`–`027`; `SFX-RWD-008` |
| `OBJ-010` | Loose Part | Optional collectible | `E-01` | Idle -> float -> collected; granted once on pickup or scene completion | N/A | Explore optional Echo Prints/studies | Earned only; 1 world pickup per scene, idempotent | Ownership | `ANM-GP-028`–`030`; `SFX-WLD-009` |
| `OBJ-011` | Module Crate | Story unlock | `E-01` | Sealed -> opening -> open at scene completion; grants listed modules once | N/A | Complete scene to open | Fixed story schedule | Competence | `ANM-GP-031`–`033`; `SFX-CAM-015` |
| `OBJ-012` | Splicer Adapter | Bench tool | `E-06` | Idle -> splice animation -> settle; equips a stable pair or rejects invalid pair | N/A | Choose one of five stable pairs | Owned after `E-05` | Creativity | `ANM-GP-034`–`036`; `SFX-CAM-016`; `ANM-FX-005` |
| `OBJ-013` | Reflection Sheet | World surface | `E-04` | Calm -> ripple -> reveal when Reflection Fixation resolves | N/A | Use Reflection lens; timing window | One active sheet per relevant scene | Curiosity | `ANM-GP-037`–`039`; `SFX-WLD-012` |
| `OBJ-014` | Spectral Guest | Hidden character-object | `E-05` | Unseen -> glimpse in Viewfinder -> greet in present after resolve | N/A | Spectral lens; frame tags | Visible in present only after Keeper Print; no combat | Relatedness | `ANM-GP-040`–`042`; `SFX-CH-017`–`020` |
| `OBJ-015` | Pocket City Structure | Miniature world | `E-07` | Still -> alive -> gate-open; tiny civilization never takes damage | N/A | Macro/Small Visitors builds | Authored per scene; no resource extraction | Curiosity, relatedness | `ANM-GP-043`–`045`; `SFX-WLD-010` |
| `OBJ-016` | Motion Afterimage | Hidden temporal object | `E-09` | Absent -> trail in Viewfinder -> resolve into solid/readable result | N/A | Motion/Afterimage/Tick-Tock builds; short windows | Required where authored; repeats every `2.0 s` | Competence | `ANM-GP-046`–`048`; `SFX-CAM-008` |
| `OBJ-017` | Time Residue | Hidden temporal object | `E-01` | Latent -> layered in Viewfinder -> settle when resolved | N/A | Time/Then-Here builds | Required where authored | Curiosity | `ANM-GP-049`–`051`; `SFX-WLD-001` |
| `OBJ-018` | Recoil Scriptor | Present-change marker | `E-01` | Absent -> shifting during `1.5 s` ripple -> settled; permanent only on Seal | N/A | Rewind before Seal; confirm at Seal | Authored one Recoil per Keeper Print | Ownership, meaning | `ANM-GP-052`–`054`; `SFX-WLD-004`; `ANM-FX-007` |
| `OBJ-019` | Present Trace | Present-world detail | `E-01` | Present -> ghosting during Recoil -> lifted or replaced; restored on Rewind before Seal | N/A | Rewind or accept and Seal | Authored per Recoil; never blocks progress | Meaning | `ANM-GP-055`–`057`; `SFX-WLD-004` |
| `OBJ-020` | Album Print Slot | Meta collection | `E-01` | Empty -> developing -> placed; Keeper/Echo/Study print stored once | N/A | Complete capture and Seal for story prints | 16 Album cards; no duplicates on replay | Ownership | `ANM-GP-058`–`060`; `SFX-RWD-006`; `ANM-FX-012` |
| `OBJ-021` | First Camera Pedestal | Story object | `E-12` | Dormant -> activate on bench assembly -> bloom at LAST capture | N/A | Build First Camera at bench before `E-12` | Exclusive story build; cannot be sold or lost | Competence, meaning | `ANM-GP-061`–`063`; `SFX-CAM-017`; `ANM-FX-011` |
| `OBJ-022` | Light Shaft | Navigation cue | `E-01` | Off -> sweep on hint/objective -> hold on active Fixation | N/A | Toggle hints; never blocks sight | Cosmetic cue; reduced motion uses static marker | Calm | `ANM-GP-064`–`066`; `SFX-CAM-005` |

**Pick-up / power-up rules:** Loose Parts are granted once on first pickup per scene; optional comfort modules are bought in the Workshop Restorations panel for `45` each (never required). There are no temporary power-ups and no consumables. All objects have idle, action and transition/resolve states; all are kinematic or state toggles.

## 5. Physics and determinism

**N/A — no physics-dependent outcomes.** Puzzle outcomes use deterministic state rules: camera stats, tag bounds, window cycles, capture classification, Recoil and Seal. There are no Rigidbodies, joints, impulses or collision-driven puzzle results. Nico's movement is constrained to authored walkable polygons at `4.2 m/s`.

- Rule clock: fixed `60 Hz`; focus ring and window cycles advance by `1/60 s`; all thresholds use the rule model in `tools/game_rules.py`.
- Repeatability: the same input log at `60 Hz` produces the same capture classification and state hash across devices; test by 100 repeated runs on at least two device classes.
- No randomness exists in capture rules, scene content, rewards or hints. Audio variant/pitch selection is presentation-only and seeded for tests.
- Pause, focus loss and backgrounding freeze the rule clock; resume continues from the stored tick. An exposure in development resolves to a deterministic end state.
- Out-of-bounds movement is clamped; there are no settled/stuck physics states.
- Performance: at most one active Viewfinder composite, 6 pooled tag widgets, 4 pooled ripple/VFX instances and 12 active animation particles; no per-frame heap allocation in the rule loop.

## 6. Tutorial and onboarding

Tutorial mode is `First-time` by default and can be set to `Always`, `First-time` or `Off` in Settings; every tutorial sequence can be skipped at any prompt and replayed from Settings or the Journal. Prompts are one short line (`<=12 words`), never block input, have no timer, and appear in standard, sound-off and reduced-motion variants (text + icon, no colour-only cue). Wrong input gets a gentle nudge, never a penalty.

The first ten story Exposures each teach one idea:

| Unit | Scene / location | Teaching idea | Exact prompts (in order) | Safe practice | Exit condition |
|---|---|---|---|---|---|
| 1 | `E-01` Lantern Row | Move, open Viewfinder, frame tags | "Move with A and D. Stand on the chalk mark." / "Hold right mouse to look through the camera." / "Frame both tags, then hold and release Shutter." | Capture the bakery door and window; any miss is a gentle Soft Print and can be rewound | 3 Keeper Prints + Seal exposure plate |
| 2 | `E-02` Lantern Row | Clarity and condition matching | "Amber Filter adds Clarity in warm or low light." / "The Long shutter takes one second. Release when the ring is full." | Two forgiving Time subjects with an Echo Print to try freely | 3 Keeper Prints + Seal |
| 3 | `E-03` Lantern Row | Timing windows and camera B | "Match the shutter to the window. Press Q to switch cameras." / "Prep the other camera before you need it." | Lantern posts with `0.6–1.2 s` windows; switch once between two pre-built cameras | 3 Keeper Prints + Seal; Reflection lens earned |
| 4 | `E-04` Tideglass Baths | Reflection layer preview | "The Reflection lens sees what mirrors keep." / "Cyan and Silver add Clarity on reflections." | Frame a puddle before the gallery door; retry freely | 3 Keeper Prints + Seal |
| 5 | `E-05` Tideglass Baths | Spectral layer and swapping builds mid-scene | "Switch cameras from Pause whenever a subject needs another layer." / "Spectral guests answer only to the Spectral lens." | Try the Spectral camera on the deepest guest first | 3 Keeper Prints + Seal |
| 6 | `E-06` Tideglass Baths | Splicing and its cost | "Splice Time and Reflection to see then and here." / "Splicing costs one Clarity. Add Studio View or longer exposure." | Splice on the bench, read the delta, then align the Mirror Bath | 3 Keeper Prints + Seal; Macro lens earned |
| 7 | `E-07` Pocket Foundry | Macro layer and short Reach | "Macro sees a city inside the boiler. Its Reach is short." / "Use the Rangefinder or Studio View to stand farther back." | Frame the gatehouse from two distances; either valid choice works | 3 Keeper Prints + Seal |
| 8 | `E-08` Pocket Foundry | Small Visitors pair | "Spectral and Macro together reveal tiny guests." / "Small Visitors costs one Reach and one Clarity." | Frame one tiny ghost with the forgiving studio setup | 3 Keeper Prints + Seal; Motion lens earned |
| 9 | `E-09` Pocket Foundry | Three-key Expert puzzle | "Tick-Tock splices Macro and Motion for moving tiny things." / "Read all three diagnostics before you release." | Soft Print the escapement once to see the hint, then rebuild with Studio View | 3 Keeper Prints + Seal |
| 10 | `E-10` Meridian Station | Motion and Mirror Move | "Motion photographs what has already moved." / "Mirror Move splices Reflection and Motion. Frame the window and the ghost." | Use the optional Echo Print as a no-risk Motion target | 3 Keeper Prints + Seal; Afterimage earned |

Returning-player skip: once a tutorial unit's `tutorial_seen` flag is saved, prompts do not show unless Tutorial = Always or replayed from the Journal. Tutorial scenes never show purchase, ad, consent or rate prompts.

## 7. Hints, undo and assist

- **Field Notes button** (`CTRL-10`) is always visible in Explore and on the Pause menu. It opens `SCR-HINT-01` and pauses the rule clock.
- **Read** (tier 1) names the layer/pair and the condition of the selected unresolved Fixation.
- **Focus** (tier 2) marks the capture region, states the target's Reach, Clarity and window, and highlights the camera card stat that falls short.
- **Plan** (tier 3) shows the exact authored build and spot from the scene's validated solution (the same solution replayed by `tools/validate_scenes.py`), then a "Show on map" static marker; it never auto-plays the capture.
- Hints are **free and unlimited** (`DEC-023`). There are no paid hints, ad-funded hints or consumables.
- After **3 Soft Prints on the same Fixation** or **6 minutes with no new Fixation resolved**, one quiet non-modal offer appears at the bottom of the HUD: "Need a Field Note? [Open] [Not now]". It appears at most once per Fixation per attempt and can be turned off in Accessibility. It never blocks input and never shows after every miss.
- **Undo / Rewind:** `CTRL-07` reverses the most recent unsealed capture exactly (state flags, recoil, world objects, stats). It has no cost and does not reduce completion. After Seal, Rewind is disabled and the summary explains that sealed Recoil is permanent; the player can replay the scene from the Map.
- **Auto-assist:** no automatic difficulty change is silently applied. The free **Focus Assist** option adds `+0.30 s` to every timing window; **Hold-Free** changes focus to two-tap. Both live in Accessibility and can be toggled at any time. The optional comfort modules add Reach, speed or convenience but are never required and never purchased with real money.

## 8. Failure and recovery

- **No lose condition.** A missed capture is a Soft Print; a Soft Print is not a failure state.
- **Soft Print comfort:** the HUD shows the exact unmet rule as a short sentence with icon and pattern, e.g. "Clarity 2 / 3 — add Color Film or Cyan Filter". The message names a concrete next step and never scolds. `SCR-PRINT-01` labels it "Soft Print — nothing lost. Rewind or try again."
- **Rewind** returns to the last unsealed state in `<=0.10 s` of UI time; **Reset Scene** requires a `0.6 s` hold and returns to the entrance checkpoint without touching sealed progress.
- **Restart target:** Reset returns to playable control in `<=0.8 s` after confirmation on the minimum PC (`ASM-019`).
- **Leaving mid-scene:** Pause→Quit to Hub saves the unsealed checkpoint (entry position, resolved/rewound state, discovered Echo Print, camera loadout) and marks the scene "In progress". Re-entering restores that checkpoint.
- **Save error:** never show raw error codes; show `SCR-ERROR-01` with Retry, Load Backup, and Continue without saving.
- **Bench mistake:** all bench changes are free and reversible; module ownership and story progress are never lost. No purchase or ad prompt exists on any failure, hint, retry or summary surface.

## 9. Mechanic list and rationale

| Mechanic ID | Name | Description and rules | Introduced unit | Mastery arc (first learn -> practice -> expert) | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Diorama exploration | Walk the 2.5D plane, read Fixations, interact, use two/three camera slots, pause anywhere | `E-01` | Walk and read prompts -> scout sight lines and conditions -> plan a route and camera switch order | Curiosity, autonomy (Research: self-determination; Heuristic: environmental storytelling) | Empty walking risks boredom; scenes are 24–32 m with a Fixation every 6–10 m and a visible objective strip. |
| `MECH-002` | Camera assembly | Frame + Lens[+Lens] + Shutter + Film + Filter, free rebuilds, stable pairs, First Camera | `E-01` | Starter build -> swap film/filter/shutter -> craft pair builds and First Camera | Competence, creativity (Research: competence; Heuristic: ownership) | Stats could feel like a spreadsheet; bench shows only three primary stats (Reach, Clarity, Time), three condition pips and plain diagnostics. |
| `MECH-003` | Viewfinder framing | Enter Viewfinder, pan/zoom, frame 2–3 tags inside `±0.42` safe frame | `E-01` | Frame two near tags -> frame three offset tags -> use zoom and pan for far, compact or edge subjects | Competence, calm (Heuristic: tactile feedback) | Tags could be fiddly; `0.12` snap, `64 px` hitbox and hold-free option keep it accessible. |
| `MECH-004` | Focus and timing window | Hold focus for `ExposureTime`, release inside a `0.4–1.5 s` window repeating every `2.0 s` | `E-01` | Release in wide `1.5 s` window -> match `0.5–0.9 s` windows -> choose shutter/frame to fit a tight window | Competence, flow (Heuristic: timing skill) | Timing stress; all windows are generous, repeat endlessly, can be tracked visually, and Focus Assist is free. |
| `MECH-005` | Keeper vs Soft classification | Deterministic check of layer/pair, Reach, Clarity, time, tags and window at the release tick | `E-01` | See simple Keeper/Soft -> read diagnostics and self-correct -> predict borderline builds before release | Competence, autonomy (Limited: near-miss feedback) | Diagnostics must be honest; show the same rule model numbers the validator uses, never arbitrary "missed". |
| `MECH-006` | Recoil | Each Keeper Print applies one authored present change; Soft Print applies a reversible ripple | `E-01` | Notice the change -> understand it is authored and reversible -> use rewind deliberately and own the sealed result | Meaning, ownership (Heuristic: consequence; Limited: narrative transportation) | Recoil could feel punitive; every change is cosmetic/traversal-positive, never blocks, is fully reversible before Seal and is explained in the Present Ledger. |
| `MECH-007` | Rewind, Reset and Bench pause | Free LIFO rewind before Seal; hold-to-reset; Bench from Pause without losing scene state | `E-01` | Rewind a Soft Print -> undo a mistaken Keeper Print and recoil -> plan a chain and bench-swap mid-scene confidently | Autonomy, safety (Research: autonomy; Heuristic: safe experimentation) | State bugs could desync world; the Scene State service applies exact inverse deltas and is tested by snapshot equivalence. |
| `MECH-008` | Seal and Exposure Complete | All Fixations + plate interaction; optional Keep Looking if Echo missing; permanent Recoil + autosave | `E-01` | Seal first Exposure -> choose whether to hunt Echo Print first -> seal after exploring and return to replay | Closure, ownership (Limited: peak-end; Heuristic: completion) | Fear of irreversible mistakes; confirm before sealing without Echo, explain permanence in plain text, allow replay from map. |
| `MECH-009` | Five layers and conditions | Time, Reflection, Spectral, Macro, Motion; seven condition tags with film/filter matches | `E-01`, `E-04`, `E-05`, `E-07`, `E-10` | One layer -> swap layers between two cameras -> read conditions and match film/filter | Curiosity, competence (Heuristic: mastery curve) | Layer overload; each Quarter introduces at most two new layers/pairs, one idea per scene, and the layer sigil is always icon + pattern + text. |
| `MECH-010` | Spliced pairs | Five stable two-lens builds: cost `-1` Reach, `-1` Clarity, `+0.1 s`; exact-pair Fixations | `E-06` | Learn Then/Here -> use Small Visitors and Tick-Tock -> choose primes versus pairs by margin | Creativity, competence (Heuristic: combinatorial discovery) | Pair penalty may be opaque; bench preview shows the exact delta and diagnostics name "spliced pair" when relevant. |
| `MECH-011` | Echo Prints and Echo Studies | One optional Echo Print per story scene (`+6` parts); four optional no-fail studies (`+15` parts) | `E-01` | Find the glint -> solve an alternate-condition composition -> collect all prints and studies | Ownership, curiosity (Heuristic: collection) | Completionism pressure; Echo Prints never gate story, endings or core upgrades and are replayable from the map. |
| `MECH-012` | Workshop restoration | Six cosmetic restorations (`50` parts each) and four optional comfort modules (`45` each) | Hub | See a restored fixture -> choose a comfort module or cosmetic -> finish a no-spend run or a full collection | Autonomy, ownership (Research: self-determination; Heuristic: ownership) | Cosmetics mistaken for power; labels state "Cosmetic — no gameplay effect" and modules state exact deltas; nothing is sold for money. |
| `MECH-013` | Hints and free assist | Three-tier hints generated from validated solutions; one quiet offer after 3 Soft Prints or 6 minutes; free Focus Assist and Hold-Free | `E-01` | Read a hint -> follow a Plan -> toggle assist by preference | Autonomy, competence (Heuristic: scaffolding) | Hint dependence or nagging; offers are capped once per Fixation, dismissible, and can be turned off. |
| `MECH-014` | Story beats and final choice | 40 skippable two-line beats, replayable in Journal; one unhurried final choice with two complete endings | `E-01`–`E-12` | Enjoy short beats -> follow mystery boxes -> choose and replay the other ending | Relatedness, meaning (Limited: narrative transportation) | Story fatigue; beats are max two short lines, skippable, and paired after hard scenes with warm or funny moments. |
| `MECH-015` | Album, Journal and City Map | Collect 16 prints, record mystery answers and track node states without fail | Hub | Browse Album -> use Journal recall -> plan next node on map | Ownership, competence (Heuristic: progress visibility) | Collection checklists could pressure; no percent-complete badge is shown on the main menu, only counts without urgency. |

**Mastery arc summary:** the player first learns one camera layer and one framing rule in `E-01`; by `E-06` they manage two cameras and a spliced pair; by `E-09` they read three simultaneous constraints and use Studio View/timing trade-offs; in `E-12` they assemble the First Camera and apply everything. No mechanic is added simply because it is common in the genre: no combat, no inventory weight, no crafting grind, no skill trees, no timed events, no daily login.

## 10. Prototype acceptance criteria

- [ ] The core loop (scout -> frame -> focus -> expose -> develop -> recoil -> seal) is playable in `E-01` and adapted `E-04`.
- [ ] Player goal, rules, feedback and consequence are explained in one line each on the briefing and visible in the HUD.
- [ ] Win/seal, Soft Print, retry (Rewind/Reset), pause, Bench-from-Pause and exit-to-Hub paths work; there is no fail screen.
- [ ] The one thing that must be fun — the viewfinder reveal plus authored Recoil — is the first prototype test.
- [ ] Every mechanic has edge cases and a Psych Rationale; all 15 MECH rows trace to requirements and tests.
- [ ] No unsupported genre feature (combat, energy, paid hints, daily rewards, procedural scenes) is included.
- [ ] Prototype gate passes per `references/quality-gates-and-validation.md`; no result is claimed without playtest evidence (`Gate 4` is `HOLD` in this package).

## Acceptance checklist and compliance note

- [x] Core loop and existing play layers are stated; Daily is marked `N/A — no daily loop`.
- [x] Every control has intent, keyboard/mouse/gamepad mapping, tolerance, feedback and edge case; touch is `N/A` for the chosen platform.
- [x] Win (Seal), no-lose, scoring (`N/A — no score/stars`), combo (`N/A — no combo`), state transitions and boundary examples are exact.
- [x] Every object has ID, first scene, states, counter-play, limits, rationale and real ANM/SFX IDs; physics is `N/A — deterministic rules only`.
- [x] Tutorial covers the first ten story units with exact prompts, practice and exit; skip/replay included.
- [x] Hints, undo, assist, failure/recovery and Bench-pause are specified; no paid, ad or shamed path exists.
- [x] Every mechanic has a mastery arc, Psych Rationale with evidence strength and UX risk mitigation.
- [x] Prototype acceptance criteria are written and honest (runtime execution is `HOLD`).

Compliance note: this section defines only rules owned here. Feedback intensity, colour combo and reward rows live in `reward-map.md` / `references/game-feel-and-reward.md`; screen layouts in `screens-and-ui.md`; exact scene instances in `levels.md`; technical implementation in `technical-plan.md`; accessibility limits in `accessibility-localization.md`.
