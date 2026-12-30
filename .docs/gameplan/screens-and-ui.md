# Screens and UI — Camera Collector: The World Through Another Lens

Version 1.0 · Owner: UI designer · Reference resolution: **1920x1080 landscape, 16:9** · 28 screens/overlays · 2.5D-look UI rules live in `art-assets.md` §3, tokens and contrast live here, accessibility measurements live in `accessibility-localization.md`.

## 1. Screen map and flow

| Screen ID | Screen | Purpose | Reachable from |
|---|---|---|---|
| `SCR-BOOT-01` | Boot / Splash | Initialise local services, settings and save index; show logo | App launch |
| `SCR-MENU-01` | Main Menu | Continue/Play, Album, Settings, Quit; show next unlocked Exposure | Boot, Pause→Quit to Menu |
| `SCR-SAVE-01` | Save Select | Choose one of three local slots; New Game, Load, Delete (confirm) | Menu New/Continue, Save/load settings |
| `SCR-INTRO-01` | Opening Letter | Skippable story text that sets up the inherited workshop | New Game after slot confirm |
| `SCR-HUB-01` | Workshop Hub | Central hub: Bench, Map, Album, Journal, Restorations, Settings | Intro, Menu Continue, Complete, Ending, Credits |
| `SCR-BENCH-01` | Camera Bench | Compose a camera from owned modules; inspect stats and diagnostics; save to slots | Hub Bench, Pause→Bench |
| `SCR-LOADOUT-01` | Loadout | Choose which prepared cameras occupy slots A/B/C | Hub, Bench |
| `SCR-MAP-01` | City Map | Choose a Quarter, story Exposure or optional Echo Study; replay nodes | Hub Map, Complete, Quarter Complete |
| `SCR-BRIEF-01` | Exposure Briefing | One-line goal, conditions, rewards, tutorial toggle, Start | Map node |
| `SCR-GAME-01` | Exploration HUD | Walk, interact, read objectives, camera cards, Present Ledger | Start Exposure, Resume, Pause return |
| `SCR-VIEW-01` | Viewfinder Overlay | Pan/zoom, frame tags, focus, diagnostics, expose | `SCR-GAME-01` |
| `SCR-PRINT-01` | Develop / Print Result | Animate a Keeper/Echo or Soft Print, Recoil, Rewind/Try again/Continue | `SCR-VIEW-01` shutter release |
| `SCR-PAUSE-01` | Pause | Resume, Bench, Field Notes, Settings, Reset Scene, Quit to Hub | `CTRL-09` in scene |
| `SCR-HINT-01` | Field Notes / Hint | Three free tiers generated from the validated solution; pause rule clock | HUD, Pause, auto-offer |
| `SCR-COMPLETE-01` | Exposure Complete | Honest summary, Loose Parts, Present Ledger, story beat, next choices | Seal confirm |
| `SCR-COMPLETE-02` | Quarter Complete | Quarter milestone, unlocked modules and next Quarter | Third story Seal |
| `SCR-DIALOGUE-01` | Story Beat overlay | Show a skippable two-line beat with speaker and portrait | Beat triggers |
| `SCR-ALBUM-01` | Album | 16 print cards + 2 ending cards; view large; no duplicates | Hub, Menu, Complete |
| `SCR-JOURNAL-01` | Journal / Mystery Board | Replay 40 beats, see 4 mystery answers, Present Ledger | Hub, Album tab |
| `SCR-RESTORE-01` | Restorations | Buy optional comfort modules and cosmetic restorations with Loose Parts | Hub |
| `SCR-FINALE-01` | Finale Choice | Unhurried two-option choice after `E-12` LAST capture; no default/timer | LAST capture, post-game Revisit |
| `SCR-ENDING-01` | Ending | Ending sequence text, title, epilogue, Credits / Return to Workshop | Finale confirm |
| `SCR-CREDITS-01` | Credits | Skippable scrolling credits and licences summary | Ending, Menu |
| `SCR-SETTINGS-01` | Settings | Audio, display, gameplay, accessibility, data; links to Controls/A11y | Menu, Pause, Hub |
| `SCR-CONTROLS-01` | Controls & Remapping | Keyboard/mouse and gamepad map; rebind; reset defaults | Settings |
| `SCR-A11Y-01` | Accessibility | Reduced Motion, High Contrast, colourblind palette, text size 100/125/150%, captions, Hold-Free, Focus Assist, hint-offer toggle | Settings |
| `SCR-ERROR-01` | Error / Recovery | Friendly save/load error with Retry, Load Backup, Continue Without Saving | Any save/load failure |
| `SCR-CONFIRM-01` | Confirmation Popup | Shared modal confirm for Delete Slot, Seal without Echo, Reset Scene, Replay Finale, Quit with pending draft | Destructive/ambiguous actions |

**Omitted screens (deliberate, no empty placeholders):** Shop / IAP / Purchase / Restore — `N/A — premium game, no real-money products or IAP`; Ad offer / Rewarded / Interstitial — `N/A — no ads`; Privacy / Consent / Consent Management — `N/A — no analytics, telemetry, accounts or data sharing; static privacy notice on store page only`; Daily Reward / Daily Puzzle — `N/A — no daily loop`; Notification Settings / deep link — `N/A — no notifications`; Rate Prompt — `N/A — no in-game review prompt, no telemetry to time it`; Parent Gate — `N/A — no purchases, external links, chat, UGC or data collection`; Language screen — `N/A — English-only launch, no in-game language switch`; Online/Offline Error — `N/A — offline single-player, no network calls`; Web fullscreen/tab rules — `N/A — Windows/Steam only, not a web build`.

```mermaid
flowchart TD
  BOOT[SCR-BOOT-01] --> MENU[SCR-MENU-01]
  MENU --> SAVE[SCR-SAVE-01]
  SAVE -->|New Game| INTRO[SCR-INTRO-01] --> HUB[SCR-HUB-01]
  SAVE -->|Load| HUB
  MENU -->|Continue| HUB
  MENU --> ALBUM[SCR-ALBUM-01]
  MENU --> SETTINGS[SCR-SETTINGS-01]
  SETTINGS --> CONTROLS[SCR-CONTROLS-01]
  SETTINGS --> A11Y[SCR-A11Y-01]
  HUB --> BENCH[SCR-BENCH-01]
  HUB --> LOADOUT[SCR-LOADOUT-01]
  HUB --> MAP[SCR-MAP-01]
  HUB --> ALBUM
  HUB --> JOURNAL[SCR-JOURNAL-01]
  HUB --> RESTORE[SCR-RESTORE-01]
  HUB --> SETTINGS
  HUB --> CREDITS[SCR-CREDITS-01]
  MAP --> BRIEF[SCR-BRIEF-01] --> GAME[SCR-GAME-01]
  GAME <--> VIEW[SCR-VIEW-01] --> PRINT[SCR-PRINT-01] --> GAME
  GAME --> PAUSE[SCR-PAUSE-01]
  PAUSE --> HINT[SCR-HINT-01]
  PAUSE -->|Bench overlay| BENCH
  PAUSE -->|Quit to Hub| HUB
  GAME --> DIALOGUE[SCR-DIALOGUE-01] --> GAME
  GAME -->|Seal| COMPLETE[SCR-COMPLETE-01]
  COMPLETE --> HUB
  COMPLETE --> MAP
  COMPLETE -->|third story Seal| QUARTER[SCR-COMPLETE-02] --> HUB
  PRINT -->|LAST capture| DIALOGUE
  GAME -->|E-12 LAST beat done| FINALE[SCR-FINALE-01] --> ENDING[SCR-ENDING-01]
  ENDING --> CREDITS
  ENDING --> HUB
  MENU -.-> CONFIRM[SCR-CONFIRM-01]
  HUB -.-> CONFIRM
  GAME -.-> CONFIRM
  ANY[any save/load failure] -.-> ERROR[SCR-ERROR-01]
```

**Navigation rules:** PC/Deck do not have an Android back button; `Esc` (keyboard) or `B` (gamepad) is Back. Back closes the top popup first, then returns to the parent; in `SCR-GAME-01` it opens Pause and never discards progress. In `SCR-FINALE-01` Back opens no choice and never selects an option; it only toggles the help text. `Ctrl+Q`/window close in a scene opens `SCR-CONFIRM-01` only if a dialogue/choice is active; otherwise autosave checkpoint and quit. Home/quit from the Hub saves immediately. No purchase, consent or parent-gate flows exist. All navigation buttons are debounced 300 ms; focus is restored to the invoking element on pop/close.

## 2. Screen specifications

For every screen, `REQ` links appear below; all screens list `ANL` as **None — no runtime analytics** (local QA log only, off by default, contains no personal data). Layout zones are at 1920x1080; `AST-UI-BTN-*` states refer to the full state set in §7.

### `SCR-BOOT-01` — Boot / Splash
| Field | Content |
|---|---|
| Purpose | Initialise local save index, settings, input and audio; show the workshop rain-window logo while loading. |
| Requirements | `REQ-015`, `REQ-019`, `REQ-020` |
| Preconditions | App launch only. |
| Layout | Full-bleed ink background with centred `AST-STORE-002` logo area (wordmark drawn by TMP) and a 320x8 progress bar at y=824; version label bottom-left `BUILD_VERSION`; safe inset 48 px. |
| Elements | `AST-UI-PANEL-001` subtle backing card (optional), TMP wordmark, progress bar (`AST-UI-HUD-006` style), no buttons during load. |
| States | Loading (progress 0–100%); ready (instant crossfade to Menu); error (route to `SCR-ERROR-01`). |
| Actions | None until ready; `Esc` ignored during first 0.5 s then opens Quit confirm. |
| Animations / sounds | `ANM-SCR-001` boot fade 600 ms; `MUS-001-A` fades in 1200 ms; `SFX-UI-004` on ready. |
| Back behaviour | After 0.5 s, Back opens `SCR-CONFIRM-01` "Quit to desktop?" with Quit / Cancel. |
| Edge cases / accessibility | Missing/corrupt save index routes to Error; text scales 150%; reduced motion uses instant crossfade; sound off no issue. |
| Analytics | None. |

### `SCR-MENU-01` — Main Menu
| Field | Content |
|---|---|
| Purpose | Resume or start, view Album, open Settings/Credits, or quit; show next unlocked Exposure without pressure. |
| Requirements | `REQ-015`, `REQ-022`, `REQ-025` |
| Preconditions | Boot complete. |
| Layout | Top 120 px: logo and profile label. Left 58%: rainy-window hero (`AST-ENV-WS-FAR`/`MID`) with Nico idle lower-left. Bottom-left action stack: **Continue** primary `AST-UI-BTN-PRIMARY-default` (420x112), **New Game** secondary, **Album** secondary, **Settings** icon + label, **Quit** secondary. Right 34%: cream `AST-UI-PANEL-001` "Next Exposure" card with node icon, title and honest max reward (`+35` max, 29 guaranteed), plus progress `Exposures 4/12` — no percent-complete badge and no timer. |
| Elements | `AST-UI-PANEL-001`, `AST-UI-PANEL-005` next card, `AST-UI-BTN-PRIMARY-*`, `AST-UI-BTN-SECONDARY-*`, `AST-UI-BTN-ICON-*`, icons `AST-UI-ICON-001`/`004`/`007`/`018`. |
| States | Continue disabled when no save (shows "New Game" as primary instead); locked next card hidden before first save; loading indicator 300 ms if save reads; offline-safe. |
| Actions | Continue → `SCR-HUB-01` (load most recent slot); New Game → `SCR-SAVE-01`; Album → `SCR-ALBUM-01` (last save); Settings → `SCR-SETTINGS-01`; Credits → `SCR-CREDITS-01`; Quit → `SCR-CONFIRM-01` → desktop. |
| Animations / sounds | `ANM-SCR-002` 900 ms; `ANM-UI-001`–`009`, `ANM-UI-014`; `MUS-001-A`; `SFX-UI-001`/`004`; `HAP-001`. |
| Back behaviour | Opens Quit confirm; `B`/`Esc` never instant-quits. |
| Edge cases / accessibility | Focus starts on Continue; 150% text pushes action stack but never overlaps; button hit >= 48 px; colour-independent icons; reduced motion removes ambient drift and hover lift. |
| Analytics | None. |

### `SCR-SAVE-01` — Save Select
| Field | Content |
|---|---|
| Purpose | Choose one of three local save slots for New/Load/Delete. |
| Requirements | `REQ-015`, `REQ-020` |
| Preconditions | From Menu New/Continue or Settings data section. |
| Layout | Top 96 px heading "Choose a Save"; three `AST-UI-PANEL-005` cards (560x280) stacked/3-column in a 1680 px content well: slot number, Chapter/Quarter, Exposures sealed `n/12`, play time, last saved date from local file, ending badges A/B (icons only + text). Bottom bar: Back secondary, Load/New primary context label, Delete icon button. |
| Elements | `AST-UI-PANEL-005`, `AST-UI-BTN-PRIMARY-*`, `AST-UI-BTN-SECONDARY-*`, `AST-UI-BTN-ICON-*` (`AST-UI-ICON-017` save, `018` exit, `008` back). |
| States | Empty slot (New Game), populated (Load), current slot badge, corrupt slot (Error badge + Load Backup button), deleting (confirm modal). |
| Actions | Select card updates context; Primary loads or creates (empty asks name-free confirm: "Start a new game in Slot N?"); Delete opens `SCR-CONFIRM-01` with Delete / Cancel; Back returns to Menu. |
| Animations / sounds | `ANM-UI-001`–`009`; `ANM-SCR-002` on load; `SFX-UI-001`/`004`/`010`; `HAP-001`/`007`. |
| Back behaviour | Menu; confirm is modal top. |
| Edge cases / accessibility | Double-click debounced 300 ms; corrupt slot never auto-overwrites; long slot data truncates with ellipsis and full text in focus label; 150% text reflows vertically; keyboard focus order cards → Back → Primary → Delete. |
| Analytics | None. |

### `SCR-INTRO-01` — Opening Letter
| Field | Content |
|---|---|
| Purpose | Tell Nico's inheritance in a short skippable letter before the Hub. |
| Requirements | `REQ-011`, `REQ-015` |
| Preconditions | New Game confirmed. |
| Layout | Full-screen rain-window backdrop (`AST-ENV-WS-FAR`), cream letter panel `AST-UI-PANEL-001` 900x640 centered, 3 short paragraphs (TMP, localized keys `INTRO.L1`–`L3`), bottom-right Skip secondary + Continue primary. |
| Elements | `AST-UI-PANEL-001`, `AST-UI-BTN-PRIMARY-*`, `AST-UI-BTN-SECONDARY-*`, `AST-UI-ICON-019` decorative lens stamp. |
| States | Typewriter off by default (text fully shown); Continue enabled immediately; Skip returns same destination. |
| Actions | Continue/Skip → `SCR-HUB-01` and mark `intro_seen=true`; no other action. |
| Animations / sounds | `ANM-SCR-002` 900 ms; text fades 200 ms (instant in reduced motion); `MUS-001-A`; `SFX-UI-011` optional. |
| Back behaviour | Same as Skip (never traps the player). |
| Edge cases / accessibility | 150% text scrolls within panel if needed; screen-reader reads paragraphs in order; no timed auto-advance. |
| Analytics | None. |

### `SCR-HUB-01` — Workshop Hub
| Field | Content |
|---|---|
| Purpose | Home base and visually restorative hub: access Bench, Loadout, Map, Album, Journal, Restorations, Settings, Credits. |
| Requirements | `REQ-013`, `REQ-015`, `REQ-016` |
| Preconditions | Save loaded; Intro complete or skipped. |
| Layout | Full 2.5D workshop diorama (`AST-ENV-WS-FAR/MID/NEAR/FG`), bench left-centre, shelf right. Top-left wordmark + save slot; top-right Loose Parts chip (`AST-UI-PANEL-008`/`AST-UI-HUD-006`, numeric text) and Settings icon. Bottom interactive rail (8 buttons, 560 px max wide): Map primary, Bench primary, Restorations, Loadout, Album, Journal, Settings, Credits. Restored fixtures and photo wall visible in world; next-story silhouette pin sits over the Map button. |
| Elements | Environment layers; `OBJ-011` crates, `OBJ-021` pedestal (when unlocked), `AST-UI-PANEL-001` status card, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`/`ICON-*`, icons `002`–`007`, `018`. |
| States | Default; first-visit tutorial highlight on Map; new print badge; restorations purchased (fixture animates); post-game Revisit state; loading of hub assets <= 3 s. |
| Actions | Map → `SCR-MAP-01`; Bench → `SCR-BENCH-01`; Restorations → `SCR-RESTORE-01`; Loadout → `SCR-LOADOUT-01`; Album → `SCR-ALBUM-01`; Journal → `SCR-JOURNAL-01`; Settings → `SCR-SETTINGS-01`; Credits → `SCR-CREDITS-01`; Loose Parts chip opens no purchase, only a tooltip "Earned by playing. Never sold." |
| Animations / sounds | `ANM-SCR-003`/`004`; `ANM-UI-001`–`009`; `ANM-AMB-017`–`020`; world restore `ANM-FX-010`; `MUS-001-A`, `MUS-001-B` when Bench panel opens; `SFX-WLD-008`, `SFX-UI-001`/`004`; `HAP-001`. |
| Back behaviour | Opens `SCR-CONFIRM-01` "Save and return to Menu?" Save & Menu / Cancel. |
| Edge cases / accessibility | Focus on primary Map; 150% text collapses bottom rail to two rows without hiding buttons; no timed ambience affects input; reduced motion disables rain parallax/dust motes; high contrast flattens background depth. |
| Analytics | None. |

### `SCR-BENCH-01` — Camera Bench
| Field | Content |
| --- | --- |
| Purpose | Build and understand a camera: pick Frame, 1 Lens or valid spliced pair, Shutter, Film, Filter; see 2.5D preview, Reach, Clarity, Exposure Time, condition bonuses and diagnostics; save to slot. |
| Requirements | `REQ-001`, `REQ-007`, `REQ-013`, `REQ-015`, `REQ-019` |
| Preconditions | Hub or Pause→Bench; at least starter modules owned. |
| Layout | 1920x1080: left 40% = Bench 2.5D camera preview on `AST-ENV-WS-NEAR` dark vignette, turntable off by default; centre-right 60% = `AST-UI-PANEL-001` module board with five rows (Frame, Lens/pair, Shutter, Film, Filter), each module card 220x160 (`AST-MOD-*` + icon + name + owned lock); right panel 420 px = Stats card (`Reach x.x m`, `Clarity n`, `Time n.nn s`, condition tags), module effect lines, 3-slot loadout selector A/B/C, Primary "Save to Slot A/B/C", Secondary "Reset to Last Saved". Top-left Back; bottom-right "Test Readout" secondary showing values at 3 example conditions. |
| Elements | All `AST-MOD-001`–`025`; `AST-UI-PANEL-001`, `-003`, `-005`, `-008`; `AST-UI-BTN-PRIMARY-*`, `SECONDARY-*`, `ICON-*`, `TAB-*`; icons `003`, `010`, `019`–`024`; `AST-UI-ICON-024` compound. |
| States | Valid draft; invalid pair (Splicer slot shows "Not a stable pair"; Save disabled + inline text); locked module (silhouette + "After E-NN"); unsaved changes (dot badge); First Camera blueprint available ("Assemble" special card, confirm); load from Pause (scene frozen badge "Scene paused — resume after saving"). |
| Actions | Click/D-pad selects a module; clicking owned module equips, clicking owned lens pair with Splicer creates a valid pair; Save writes loadout, plays feedback and updates preview; Back with unsaved draft opens Confirm Keep/Discard (or Save/Discard/Cancel). From Pause, Resume returns to `SCR-GAME-01` at same tick. |
| Animations / sounds | `ANM-UI-001`–`009`, `ANM-GP-034`–`036` on splice, `ANM-FX-005` splice flare, `ANM-FX-011` First Camera assembly; `SFX-CAM-015`, `SFX-CAM-016`, `SFX-CAM-017`, `SFX-RWD-009`, `SFX-UI-009` locked, `SFX-UI-010` invalid; `HAP-001`/`003`. |
| Back behaviour | Close top dropdown first; then unsaved draft confirm; return to Hub or Pause. |
| Edge cases / accessibility | Stats update on every selection; invalid pair can never be saved; rapid module clicks debounce 200 ms and last selection wins; keyboard tab order follows rows; 150% text scrolls module board and stats separately, Save stays visible; no text on generated preview; condition pips use icon + label; reduced motion removes turntable/assembly orbit, shows static final camera. |
| Analytics | None. |

### `SCR-LOADOUT-01` — Loadout
| Field | Content |
|---|---|---|
| Purpose | Assign prepared cameras to slots A, B and optional C before entering a scene. |
| Requirements | `REQ-001`, `REQ-015` |
| Preconditions | At least one saved build; Hub or Bench. |
| Layout | Three large cards (`AST-UI-PANEL-005` 520x340) side by side for A/B/C: slot letter notch (`AST-UI-HUD-002`/`003`/`004`), saved build name, module summary line, stats, mini module icon row; each card has a dropdown of saved builds and "Edit in Bench" secondary. C shows "Optional — Third Clip" locked silhouette until `MOD-THIRD`. Bottom: Back secondary, Enter Map primary. |
| Elements | `AST-UI-PANEL-005`, `AST-UI-HUD-002`–`004`, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`/`ICON-*`, module icons. |
| States | Empty B (only A valid), locked C, duplicate slot allowed, invalid saved build never shown (validation rejects on load). |
| Actions | Dropdown selects saved build; Edit → Bench; Enter Map → `SCR-MAP-01`; Back → Hub. |
| Animations / sounds | `ANM-UI-010`/`014`; `SFX-CAM-002`, `SFX-UI-001`; `HAP-001`. |
| Back behaviour | Hub. |
| Edge cases / accessibility | Empty selection is skipped at runtime; keyboard dropdowns have visible focus; large text preserves only one card column scroll. |
| Analytics | None. |

### `SCR-MAP-01` — City Map
| Field | Content |
|---|---|
| Purpose | Navigate 4 Quarters, 12 story Exposures and 4 optional Echo Studies; show completion and replay states without pressure. |
| Requirements | `REQ-010`, `REQ-015`, `REQ-017` |
| Preconditions | Hub Map or after Complete. |
| Layout | Full `AST-UI-MAP-001` map on cream; four quarter medallions `AST-UI-MAP-002`–`005` placed at region anchors, exposure nodes `AST-UI-MAP-006-{locked,current,complete}` connected by path tiles `AST-UI-MAP-008-q1..q4`; Echo study nodes `AST-UI-MAP-007-{locked,complete}` smaller beside their Quarter; `AST-UI-MAP-009` avatar at current node. Top-left title + Back; right 380 px detail card `AST-UI-PANEL-001`: selected node name, goal line, tier, max parts, completion icons, "Start Exposure"/"Revisit" primary, "Optional study — no story gate" label for X nodes. |
| Elements | Map assets 001–009, `AST-UI-PANEL-001`, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`/`ICON-*`, icons `005`, `014`. |
| States | Locked node (dotted rim + "Seals after E-NN"), current (amber halo + ring pattern), complete (check rosette), Echo study locked/complete, in-progress badge, post-game E-12 "Revisit Last Frame". |
| Actions | Click/D-pad selects node and updates detail card; Primary → `SCR-BRIEF-01` (story/study first time) or direct `SCR-GAME-01` (replay confirm optional); Back → Hub. |
| Animations / sounds | `ANM-MAP-001`–`007`, `ANM-UI-014`; `SFX-UI-006`, `SFX-RWD-006` on unlock, `SFX-UI-009` on locked; `HAP-001`; music `MUS-001-A` at -6 dB or Quarter preview. |
| Back behaviour | Hub. |
| Edge cases / accessibility | Nodes never rely on colour: locked = padlock shape + dotted rim + text; current = halo + double ring + text; complete = check rosette + text. Map scrolls at 150% text instead of shrinking nodes; keyboard order Q1→Q4 then studies; reduced motion stops path draw/ambient float. |
| Analytics | None. |

### `SCR-BRIEF-01` — Exposure Briefing
| Field | Content |
|---|---|
| Purpose | Preview one-line goal, conditions, maximum parts, first-time hints and Start. |
| Requirements | `REQ-009`, `REQ-010`, `REQ-015` |
| Preconditions | Selected unlocked node on Map. |
| Layout | Left 55%: scene postcard illustration from Album art with environment layer; right 45% `AST-UI-PANEL-001` title, goal line, 3 objective rows (Fixations as generic count, not spoilers), condition badges, `Max +35 parts (29 guaranteed + 6 Echo Print)`, `No fail — Rewind is free`, Echo Study label if applicable; bottom: Back secondary, Start Exposure primary, "Tutorial prompts: On/Off" small toggle if tutorial settings. |
| Elements | `AST-UI-PANEL-001`, `AST-UI-ALBUM-0NN` (if available; before completion uses environment layer), `AST-UI-HUD-008` condition badges, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`/`TOGGLE-*`. |
| States | First visit (full briefing), replay (compact summary + "Play again — rewards already claimed on first seal" honest note), locked never reachable. |
| Actions | Start → `SCR-GAME-01`; Back → `SCR-MAP-01`; toggle tutorial setting; no purchase/ad. |
| Animations / sounds | `ANM-SCR-005`/`006`; `ANM-UI-010`; `SFX-UI-001`/`003`/`004`; `MUS-006` 0.6 s quiet pad preview then the Quarter base fades in; no hard stinger. |
| Back behaviour | Map. |
| Edge cases / accessibility | Reward text never promises more than 35; 150% text scrolls content; condition badges icon + text; Start is default focus. |
| Analytics | None. |

### `SCR-GAME-01` — Exploration HUD
| Field | Content |
|---|---|
| Purpose | Play the 2.5D diorama: move, interact, switch camera, enter Viewfinder, open hints/pause, read objectives and Present Ledger. |
| Requirements | `REQ-002`–`REQ-006`, `REQ-015`, `REQ-025` |
| Preconditions | Started Exposure. |
| Layout | World full-bleed. Top-left `AST-UI-HUD-001` objective strip (scene title, 3 progress pips, current selected Fixation label). Top-right `AST-UI-HUD-002`/`003`/`004` camera cards (active card raised 8 px, lens sigil + stat pips; 220x132) and icon cluster Hint (015), Pause (007). Bottom-centre interaction prompt card 360x64 ("Interact — Seal Exposure Plate [E]" / "[A]") appears within 1.2 m; bottom-right `AST-UI-HUD-009` Present Ledger strip showing last Recoil (collapsed after 6 s). Bottom-left small camera hint "Tab: Viewfinder · Q: Switch camera · Z: Rewind". |
| Elements | `AST-UI-HUD-001`–`004`, `-009`; icons `009`–`015`, `025`; `AST-UI-BTN-ICON-*`; world objects `OBJ-001`–`022`; tutorial hand/arrow overlay `AST-UI-ICON-012`+panel. |
| States | Explore; interact prompt; tutorial prompt; checkpoint lamp lit; Echo glint; in-progress; soft-print diagnostics preview (no overlay until release); paused hidden. |
| Actions | All `CTRL-01`–`CTRL-10`: move, interact, Viewfinder, switch camera, rewind, reset, pause, hints; no click-to-walk. |
| Animations / sounds | `ANM-CH-001`–`002` context (Nico idle/walk), `ANM-GP-001`–`066`, ambient `ANM-AMB-*`; `SFX-CAM-001`–`003`, `SFX-WLD-*`, `SFX-CH-001`, Quarter music; `HAP-001`/`005`. |
| Back behaviour | Opens `SCR-PAUSE-01`; never instant exit. |
| Edge cases / accessibility | Prompt copy stays on screen 150% text and wraps to 2 lines; all HUD elements scale and respect safe area; camera card stats use icons + numbers; tutorial prompt can be disabled; reduced motion stops parallax; sound-off play fully supported. |
| Analytics | None. |

### `SCR-VIEW-01` — Viewfinder Overlay
| Field | Content |
|---|---|
| Purpose | Compose the shot: pan/zoom, frame 2–3 Anchor Tags, read live diagnostics, hold focus, expose. |
| Requirements | `REQ-001`–`REQ-005`, `REQ-015`, `REQ-024`, `REQ-025` |
| Preconditions | `CTRL-03` in allowed Explore state. |
| Layout | `AST-UI-PANEL-002` full-screen overlay with 84% safe frame (`±0.42`), reticle at center, tags `AST-UI-HUD-005` attached to anchor points. Top-centre condition badge `AST-UI-HUD-008` + Fixation name. Bottom-left live diagnostic strip: four rows with icon + text (`Layer ✓`, `Reach 8.7 / 9.0 m ✓`, `Clarity 3 / 4 ✗ — Color/Cyan`, `Time 0.90 / 1.00 s ✓`). Bottom-centre large shutter `AST-UI-SHUTTER-idle/held/pressed` with `AST-UI-HUD-007` timing ring around it. Top-right camera card A/B and zoom indicator; top-left Exit hint. Under 2.5 s no input, hint arrows can gently pulse (reduced motion off). |
| Elements | `AST-UI-PANEL-002`, `AST-UI-HUD-005`–`008`, `AST-UI-SHUTTER-*`, `AST-UI-ICON-011`/`012`/`013`/`019`–`024`, `OBJ-002`/`003`. |
| States | Free aim; tag aligned/locked; focus holding; ring full; window active (ring segment ticks; no sound-only cue); constraint failing (diagnostic row marked icon + pattern + text, never colour only); assist on. |
| Actions | `CTRL-03` exit; `CTRL-04` pan/zoom; `CTRL-05` hold/release or Hold-Free tap/tap; `CTRL-06` switch camera allowed only when not focusing; `CTRL-09` pause; `H` hint panel. |
| Animations / sounds | `ANM-UI-020`, `ANM-GP-004`–`009`, `ANM-FX-001`/`002`, `ANM-UI-007`/`008`; `SFX-CAM-003`–`009`, `SFX-RWD-001`/`002`; `MUS-006`; `HAP-002`/`004`. Triggering exposure routes to `SCR-PRINT-01`. |
| Back behaviour | Exit Viewfinder to `SCR-GAME-01`; if focusing, first Back cancels focus with no print, second exits. |
| Edge cases / accessibility | Focus Assist adds +0.30 s displayed as "Assist +0.3 s"; Hold-Free displays "Tap to focus · Tap to expose"; tags have 64 px visual radius + 12 px snap; reticle follows mouse/right stick at adjustable sensitivity; reduced motion replaces ring pulse with static arc + numeric time; diagnostic text always present; no colour-only. |
| Analytics | None. |

### `SCR-PRINT-01` — Develop / Print Result
| Field | Content |
|---|---|
| Purpose | Show whether the exposure was a Keeper or Soft Print, the exact reward/consequence, and next choices; never punish. |
| Requirements | `REQ-003`–`REQ-005`, `REQ-015` |
| Preconditions | Shutter release. |
| Layout | Center `AST-UI-PANEL-006` Polaroid frame (768x1024 scaled to 460x620) developing image; top label "Keeper Print" / "Soft Print — nothing lost"; Keeper body: Fixation name, "Resolved" icon, Recoil line in amber `AST-UI-HUD-009`, optional "Echo Print found +6" if Echo; Soft body: exact failing rule sentence and suggested fix ("Add Color Film or Cyan Filter — Clarity 2/3"). Buttons bottom: Keeper → Continue primary (Rewind secondary); Soft → Try Again primary (closes to Viewfinder), Rewind secondary (only if earlier prints), Continue secondary (keeps going). |
| Elements | `AST-UI-PANEL-006`, `AST-UI-HUD-009`, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`, icons `013`/`014`/`025`/`026`. |
| States | Developing (0–900 ms, input buffered); Keeper result; Echo result; Soft result; first-time recoil explanation toggle. |
| Actions | Continue → `SCR-GAME-01`; Try Again → `SCR-VIEW-01`; Rewind → prior scene state and `SCR-GAME-01`; no purchase/ad prompt. |
| Animations / sounds | `ANM-FX-003`/`004`/`006`/`007`; `DM-006`–`009`, `DM-028`; `SFX-CAM-011`–`013`, `SFX-WLD-002`/`004`, `SFX-RWD-003`/`007`; `HAP-003`/`006`. |
| Back behaviour | Same as Continue (never traps, never auto-rewinds). |
| Edge cases / accessibility | Buttons enabled after 150 ms but never before development visual starts (<100 ms feedback); reduced motion shows static print and final Recoil text instantly; 150% text expands panel with scroll; Soft copy never uses red/shame; no failure sound harshness. |
| Analytics | None. |

### `SCR-PAUSE-01` — Pause
| Field | Content |
|---|---|
| Purpose | Freeze the scene and offer Resume, Bench, Field Notes, Settings, Reset Scene, Quit to Hub. |
| Requirements | `REQ-006`, `REQ-015` |
| Preconditions | `CTRL-09` or Back in Explore; not available during a non-skippable transition (transitions are skippable). |
| Layout | Dim world 55%, right 480 px cream `AST-UI-PANEL-003` modal: heading "Paused", scene name, sealed/in-progress note, vertical buttons Resume (primary), Bench, Field Notes, Settings, Reset Scene (secondary; hold confirm), Quit to Hub (secondary, autosaves checkpoint); left-bottom shows "All progress up to last seal is safe." |
| Elements | `AST-UI-PANEL-003`, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`/`ICON-*`, icons `003`, `007`, `014`, `015`, `018`. |
| States | Default; focus-loss auto-pause indicator; reset hold progress; saving spinner <=300 ms. |
| Actions | Resume → `SCR-GAME-01`; Bench → `SCR-BENCH-01` overlay; Field Notes → `SCR-HINT-01`; Settings → `SCR-SETTINGS-01`; Reset → `SCR-CONFIRM-01` (hold/tap confirm) → entrance checkpoint; Quit to Hub → saves unsealed checkpoint and goes `SCR-HUB-01`. |
| Animations / sounds | `ANM-SCR-007` 250 ms; `ANM-UI-014`; `SFX-UI-004`/`005`; music ducks -6 dB (pause); `HAP-001`. |
| Back behaviour | Resume. |
| Edge cases / accessibility | Auto-pauses on focus loss/app background; focus on Resume; keyboard/gamepad reach all; 150% text scrolls; reduced motion instant panel; no ads, no purchase, no rate prompt. |
| Analytics | None. |

### `SCR-HINT-01` — Field Notes / Hint
| Field | Content |
|---|---|
| Purpose | Free unlimited three-tier hint: Read, Focus, Plan from validated solution data; pauses rule clock. |
| Requirements | `REQ-008`, `REQ-015` |
| Preconditions | HUD hint button, Pause, auto-offer, or `CTRL-10`. |
| Layout | Left 560 px `AST-UI-PANEL-001` drawer: heading "Field Notes", selected Fixation name, three stacked selectable cards Read (tier 1) / Focus (tier 2) / Plan (tier 3) with lock-free state, content area 520 px reading width, "Show on map" secondary if Focus/Plan, Close primary. Right world remains visible dimmed 75% with static marker if Show on map. Footer: "Free and unlimited. No purchases." |
| Elements | `AST-UI-PANEL-001`, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`/`TAB-*`, icons `015`, `005`, `019`–`024`. |
| States | No unresolved Fixation ("All Fixations resolved — seal when ready"); tier 1/2/3 content; plan text scrolls; auto-offer variant is non-modal. |
| Actions | Choose tier; Show on map toggles static pin; Close → return to previous (`SCR-GAME-01` or `SCR-PAUSE-01`); no purchase. |
| Animations / sounds | `ANM-UI-014`; `DM-024`–`026`; `SFX-RWD-008`, `SFX-UI-004`; `HAP-006`. |
| Back behaviour | Close drawer, resume previous state. |
| Edge cases / accessibility | Plan is generated from the same validated solution and never auto-plays; text reads with screen reader; 150% scroll; reduced motion uses static pin/no pulse; offer can be turned off in `SCR-A11Y-01`. |
| Analytics | None. |

### `SCR-COMPLETE-01` — Exposure Complete
| Field | Content |
|---|---|
| Purpose | Honest closure for a sealed Exposure: summary, Loose Parts, Recoil ledger, print, story beat, next choice. |
| Requirements | `REQ-006`, `REQ-010`, `REQ-014`, `REQ-015` |
| Preconditions | Seal confirmed. |
| Layout | Full dim scene backdrop; centre-left 3 fanned Album prints (`AST-UI-ALBUM-0NN`, 3 x 320x427); right 560 px `AST-UI-PANEL-001`: title, "Exposure Complete", counts `Fixations 3/3`, `Echo Print found / not found` (honest), breakdown `+20 first seal`, `+9 Fixations`, `+6 Echo Print` (if found), total `+29` or `+35`, Recoil summary lines (up to 3) in `AST-UI-HUD-009`, unlocked module chips. Bottom primary "Return to Hub" / "Next on Map" secondary, "View Album" secondary. Story beat is queued before this screen when present, not repeated here; a replay shows "Rewards already claimed on first seal" and zero new parts. |
| Elements | `AST-UI-PANEL-001`, `AST-UI-ALBUM-0NN`, `AST-UI-HUD-006`/`009`, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`, `AST-UI-ICON-016`. |
| States | First seal; replay; Echo found/not; next node locked until Quarter complete (routes to Quarter screen first). |
| Actions | Return to Hub → `SCR-HUB-01`; Next on Map → `SCR-MAP-01`; View Album → `SCR-ALBUM-01`. |
| Animations / sounds | `ANM-SCR-008` 700 ms; `DM-014` payoff (900 ms + 200 ms quiet dip); `DM-029`/`031`; `SFX-RWD-004`, `SFX-UI-008`; `HAP-004`; `MUS-007` stinger. |
| Back behaviour | Same as Return to Hub (safe, saved). |
| Edge cases / accessibility | Count-up has final numbers from start for screen readers; reduced motion shows static coral banner and instant totals; 150% text scrolls panel while buttons remain pinned; no peak stacked before this screen; no purchase prompt. |
| Analytics | None. |

### `SCR-COMPLETE-02` — Quarter Complete
| Field | Content |
|---|---|
| Purpose | Celebrate a Quarter milestone, show restored hub fixture and new modules, open the next Quarter. |
| Requirements | `REQ-010`, `REQ-013`–`REQ-015` |
| Preconditions | Third story Seal in Q1–Q4. |
| Layout | Gold `AST-UI-PANEL-001` card on soft dark backdrop; top Quarter sigil (`AST-UI-MAP-002`–`005` 240 px), title, one short line "Lantern Row remembers"; row of new module assets `AST-MOD-*`; next Quarter label; primary "Return to Workshop", secondary "View Map"; skip always visible. |
| Elements | `AST-UI-PANEL-001`, quarter medallion, module icons, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`. |
| States | First completion; Q4 routes to post-game state; replay of a sealed scene never re-triggers milestone. |
| Actions | Return to Hub; View Map; skip. |
| Animations / sounds | `ANM-SCR-008` + `DM-015` Step 5 3200 ms; `ANM-FX-009`; `SFX-RWD-005`; `HAP-005`; Quarter music swell then `MUS-001-A` on Hub. |
| Back behaviour | Same as Return to Hub. |
| Edge cases / accessibility | No peak within 2 s before; reduced motion static gold card with sigil, title and counts; 150% text stacks modules vertically; skip at 400 ms; no timer. |
| Analytics | None. |

### `SCR-DIALOGUE-01` — Story Beat Overlay
| Field | Content |
|---|---|
| Purpose | Deliver a skippable two-line story beat with portrait, speaker name and caption; replayable from Journal. |
| Requirements | `REQ-011`, `REQ-015`, `REQ-024` |
| Preconditions | Beat trigger in scene/Hub/Finale. |
| Layout | Bottom third: `AST-UI-PANEL-004`/`AST-UI-HUD-010` caption bar 1400x220, portrait `AST-CH-0NN-P` 220 px at left (slide 24 px), speaker name 28 px, two lines 30 px, small beat counter dot; top-right always-visible **Skip Beat** secondary; Continue hint `[Space]/[A]`. World dims gently to 80%; rule clock paused during beat. |
| Elements | `AST-CH-001-P`–`005-P`, `AST-UI-PANEL-004`, `AST-UI-BTN-SECONDARY-*` (Skip), icons `008`. |
| States | Line 1 shown; line 2 shown; final; skipped; replay from Journal (same layout, no world clock needed). |
| Actions | Advance line 1 → line 2 → close; Skip closes immediately; Back skips beat; all paths mark `beat_seen=true`. |
| Animations / sounds | `ANM-CH-003`/`014`/`022`/`028`/`036` enter pose; `ANM-UI-019`; `DM-021` not here; character signature `SFX-CH-*`; `SFX-UI-011`/`002`; no haptic. |
| Back behaviour | Skip beat (never loses story; beat saved in Journal). |
| Edge cases / accessibility | Text-first, captions on, max 2 lines <=72 chars, 150% enlarges panel upward without covering portrait actions; reduced motion crossfade/instant; screen reader reads speaker then lines; queued second beat plays after. |
| Analytics | None. |

### `SCR-ALBUM-01` — Album
| Field | Content |
|---|---|
| Purpose | Browse collected prints, Echo Study cards and ending cards; see what remains without pressure. |
| Requirements | `REQ-013`, `REQ-015` |
| Preconditions | Hub/Menu/Complete. |
| Layout | Top tab rail `AST-UI-TAB-*`: Album (selected), Journal, Map. Content: 4x4 grid of `AST-UI-PANEL-006` frames with `AST-UI-ALBUM-001`–`016` inside; empty slots show `AST-UI-PANEL-006` with a faint dotted placeholder + "Not yet found"; ending row separate 2 cards (`ALB-END-A`, `ALB-END-B`). Right detail panel 520 px on selection: title, scene tier, short original memory line, "Replay scene" secondary; no percent-complete pressure on Menu. |
| Elements | `AST-UI-ALBUM-001`–`016`, `AST-UI-PANEL-006`, `AST-UI-BTN-SECONDARY-*`/`TAB-*`, icons `004`/`005`/`006`. |
| States | Empty card; new-badge card; collected; ending card locked/unlocked; selected; scroll. |
| Actions | Select card → detail; Replay scene → `SCR-MAP-01`/`SCR-GAME-01` (replay has no duplicate rewards); tabs → Journal/Map; Back → previous. |
| Animations / sounds | `ANM-UI-011`/`014`/`015`; `ANM-GP-058`–`060`; `SFX-UI-006`/`001`; `MUS-001-A`. |
| Back behaviour | Previous screen. |
| Edge cases / accessibility | Card art has text alt/key description; empty text explicit; 150% grid becomes 2 columns with scroll; keyboard grid navigation; no colour-only "new" badge (also text). |
| Analytics | None. |

### `SCR-JOURNAL-01` — Journal / Mystery Board
| Field | Content |
|---|---|
| Purpose | Replay the 40 story beats, view 4 mystery answers and the Present Ledger (permanent Recoil list). |
| Requirements | `REQ-011`, `REQ-013` |
| Preconditions | Hub or Album/Journal tab. |
| Layout | Three-column content: left 320 px cast chips (`CH-01`–`CH-05` portraits + names); centre 760 px scrollable beat list grouped by Quarter, each row shows beat ID, speaker, first line, replay icon; right 520 px `AST-UI-PANEL-001` Mystery Board with four rows (question, planted/recalled/answered pips + answer summary once answered) and Present Ledger list of sealed Recoil lines. |
| Elements | `AST-CH-*-P`, `AST-UI-PANEL-001`, `AST-UI-PANEL-005`, `AST-UI-BTN-ICON-*`/`TAB-*`, icons `006`/`025`. |
| States | Unseen beat hidden or "Not yet heard" (no spoiler); heard replayable; skipped beats still listed; mystery row unanswered shows question + pips only; Present Ledger empty before first Seal. |
| Actions | Select beat → Replay opens `SCR-DIALOGUE-01` overlay; filter by cast chip; tabs back to Album/Map; Back → previous. |
| Animations / sounds | `ANM-UI-014`/`015`; `SFX-UI-006`/`004`; `MUS-001-A`; no peak. |
| Back behaviour | Previous screen. |
| Edge cases / accessibility | Replaying a beat from Hub does not alter scene state; 150% text scrolls each column; list items have role/label; reduced motion no transition; no spoilers before triggers. |
| Analytics | None. |

### `SCR-RESTORE-01` — Restorations and Comfort Modules
| Field | Content |
|---|---|
| Purpose | Spend Loose Parts on optional comfort modules and purely cosmetic restorations; show exact deltas, no real-money products. |
| Requirements | `REQ-012`–`REQ-015` |
| Preconditions | Hub Restorations. |
| Layout | Tabs "Comfort Modules" and "Workshop Restorations" (`AST-UI-TAB-*`); top-right Loose Parts balance chip numeric; 2x2 module grid or 2x3 restoration grid of `AST-UI-PANEL-005` cards with preview icon/image (`AST-MOD-022`–`025`, or the `AST-ENV-WS-NEAR` workshop environment with a fixture caption for restorations), name, exact effect/cosmetic label, cost, owned check. Right detail drawer 480 px: larger preview, honest description, "Optional — not needed to finish" or "Cosmetic only — no gameplay effect", Buy secondary (disabled if insufficient with "Need N more Loose Parts"), main Back. |
| Elements | `AST-UI-PANEL-005`, `AST-UI-TAB-*`, `AST-UI-BTN-SECONDARY-*`/`ICON-*`, module icons `AST-MOD-022`–`025`, icons `004`/`025`. |
| States | Affordable; insufficient (disabled + exact difference); owned; buying confirm; receipt; all owned. |
| Actions | Select item updates drawer; Buy opens `SCR-CONFIRM-01` ("Spend 45 Loose Parts on Wide Bellows? Remaining: 13."), Confirm purchases atomically and plays feedback; Back → Hub. |
| Animations / sounds | `ANM-UI-014`/`018`; `DM-017`/`018`; `ANM-FX-010`; `SFX-RWD-009`/`004`; `HAP-003`/`004`. |
| Back behaviour | Hub. |
| Edge cases / accessibility | Double-click debounced/idempotent; insufficient balance impossible to confirm; no currency purchase button, no real money, no countdown; exact preview matches effect; 150% cards scroll; owned state icon + text; no colour-only price. |
| Analytics | None. |

### `SCR-FINALE-01` — Finale Choice
| Field | Content |
|---|---|
| Purpose | One unhurried binary choice after `E-12` LAST capture: bring Elias back and expose the world, or leave the print unfinished and keep the hidden world veiled. |
| Requirements | `REQ-012`, `REQ-015`, `REQ-029` |
| Preconditions | `FIX-E12-3` Keeper + `STB-034`–`036` completed; or post-game Revisit Last Frame. |
| Layout | Full still backdrop of Meridian platform at dusk (`AST-ENV-Q4-NEAR`), centred half-developed print `AST-UI-PANEL-006` with `STB-035` line; two equal-width cards (700x360) side by side, no primary/secondary styling: left "The Keeper's Exposure" with icon `019`–`023` ring sigil and body `CHOICE-A.BODY`; right "The Unfinished Frame" with icon `026` and body `CHOICE-B.BODY`. Bottom neutral text: "You can replay the other ending from the Workshop after the credits." Buttons "Choose this path" appear inside each card only when selected; focus starts on heading, not an option. Back toggles a help popup; no timer, no default, no recommended tag. |
| Elements | `AST-UI-PANEL-006`, `AST-UI-PANEL-005`, `AST-UI-BTN-SECONDARY-*`, icons `019`–`026`, portraits `AST-CH-002-P`/`003-P` small. |
| States | Initial (neither selected); selected A or B (card raised 8 px + confirm button focus); confirming; post-game replay confirm first; ended state returns. |
| Actions | Move focus/click selects card; Confirm opens `SCR-CONFIRM-01` "Choose The Keeper's Exposure? You can replay the other ending later." with Confirm / Cancel; Confirm → `SCR-ENDING-01`; Back shows help, never closes choice. |
| Animations / sounds | `ANM-SCR-009` 800 ms; `DM-021` quiet Step 5 static card; `SFX-RWD-010` first phrase or `MUS-008`/`009` start; `HAP-005`; no confetti. |
| Back behaviour | Help popup only; choice cannot be accidentally dismissed. |
| Edge cases / accessibility | Equal visual weight, no colour preference; 150% cards stack vertically with scroll; both options read fully by screen reader; reduced motion static; no countdown, no default selection; optional Revisit from Map for other ending. |
| Analytics | None. |

### `SCR-ENDING-01` — Ending
| Field | Content |
|---|---|
| Purpose | Deliver a complete, warm ending sequence and title card for choice A or B; allow credits and return to Hub. |
| Requirements | `REQ-012`, `REQ-015` |
| Preconditions | Finale confirmed. |
| Layout | Full-bleed ending illustration (Hub window for A; Photo Wall for B; source compositions in `AST-ENV-WS-*` with overlay art), `STB-038` or `STB-039` two-line text at lower third in `AST-UI-HUD-010`; ending title in Fraunces 64 px, subline `END-A.TITLE`/`END-B.TITLE`; buttons bottom-right after 3.2 s or Skip: Return to Workshop primary, View Credits secondary, View Album secondary. |
| Elements | Environment/Photo Wall composition, `AST-UI-HUD-010`, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`, icons `004`/`018`. |
| States | Playing; skippable; complete; post-game replay of other ending; ending flag set. |
| Actions | Skip reveals final card immediately; Return → `SCR-HUB-01` + `STB-040` on first return; Credits → `SCR-CREDITS-01`; Album → `SCR-ALBUM-01`; no "best ending" language. |
| Animations / sounds | `ANM-SCR-010` 1200 ms; `DM-022` Step 5 max 3200 ms; `MUS-008` or `MUS-009`; `SFX-RWD-010`; `HAP-005`. |
| Back behaviour | Same as Skip (never removes the choice; both endings replayable). |
| Edge cases / accessibility | No full-screen flash; 150% text overlays scroll over still image; captions on; reduced motion static card; no ending is labelled canonical/recommended; other ending pointer shown after return. |
| Analytics | None. |

### `SCR-CREDITS-01` — Credits
| Field | Content |
|---|---|
| Purpose | Show credits, licences and a "Thank you for looking" line; skippable. |
| Requirements | `REQ-015`, `REQ-028` |
| Preconditions | Ending, Menu, Hub. |
| Layout | Ink background with slow rain lines (`AST-ENV-WS-FAR` tinted); centred 900 px column: team roles, font/audio licences, engine acknowledgement, "Made with care for people who look twice."; bottom Skip/Back secondary. |
| Elements | `AST-UI-PANEL-001` (transparent overlay variant), `AST-UI-BTN-SECONDARY-*` (Skip), `AST-UI-ICON-008`. |
| States | Scrolling (18 s) or static list (reduced motion); complete. |
| Actions | Skip/back → previous screen; credits are not a progress gate. |
| Animations / sounds | `ANM-SCR-011` 18000 ms, scroll can be skipped; `MUS-001-A`; `SFX-UI-002`. |
| Back behaviour | Previous. |
| Edge cases / accessibility | Reduced motion shows a scrollable static list; 150% text scrolls; skip always visible; no external links. |
| Analytics | None. |

### `SCR-SETTINGS-01` — Settings
| Field | Content |
|---|---|
| Purpose | Audio/display/gameplay/data settings with links to Controls and Accessibility; no account or online section. |
| Requirements | `REQ-015`, `REQ-025` |
| Preconditions | Menu, Pause, Hub. |
| Layout | `AST-UI-PANEL-001` 960x760 centered with tabs: Audio (Master/Music/SFX/UI/Character sliders, mute all, mono downmix), Display (fullscreen, resolution, v-sync, brightness, no FOV), Gameplay (Tutorial prompts Always/First-time/Off; hint auto-offer toggle; language "English (launch)"), Data (3 save slots link, reset settings, no telemetry statement), plus big buttons Controls, Accessibility. Bottom Back primary. |
| Elements | `AST-UI-PANEL-001`, `AST-UI-SLIDER-thumb`, `AST-UI-TOGGLE-on/off`, `AST-UI-TAB-*`, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`, icons `AST-UI-ICON-007` and `AST-UI-ICON-019`–`024` |
| States | Defaults; changed (applies immediately with 300 ms debounce save); loading; resolution confirmation 10 s (revert if no input); reset settings confirm. |
| Actions | Sliders/toggles change and save; Controls → `SCR-CONTROLS-01`; Accessibility → `SCR-A11Y-01`; save slots → `SCR-SAVE-01`; Back → previous. |
| Animations / sounds | `ANM-UI-010`/`011`/`014`; `SFX-UI-003`/`007`; `HAP-007`; music/ambience pause/duck preview. |
| Back behaviour | Previous screen; unsaved draft impossible (changes auto-apply). |
| Edge cases / accessibility | Full keyboard/gamepad focus; values numeric + slider fill; 150% text scrolls; no hidden network/telemetry section; mono downmix and independent mute toggles present; label text not colour-only. |
| Analytics | None. |

### `SCR-CONTROLS-01` — Controls & Remapping
| Field | Content |
|---|---|
| Purpose | Show and remap keyboard/mouse and gamepad actions; reset defaults. |
| Requirements | `REQ-015`, `REQ-025` |
| Preconditions | Settings. |
| Layout | `AST-UI-PANEL-001` 1100x800 with two tabs Keyboard/Mouse and Gamepad; 14 action rows `CTRL-01`–`CTRL-14`, each with action label, current binding button (rebindable secondary/primary), Reset row; conflict banner; footer: Reset All second, Back primary. |
| Elements | `AST-UI-PANEL-001`, `AST-UI-PANEL-005` rows, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`, `AST-UI-TAB-*`. |
| States | Default; listening for input ("Press a key/button… Esc cancels"); conflict ("Already used by Move — Replace / Cancel"); rebound; reset; controller disconnected (gamepad tab shows "Connect a gamepad", keyboard remains). |
| Actions | Click row → listen; capture sets binding, saves, updates tutorial prompts; Reset All opens confirm; Back → Settings. |
| Animations / sounds | `ANM-UI-009`/`010`/`014`; `SFX-UI-003`/`010`; `HAP-007`. |
| Back behaviour | Cancel listening first, then back to Settings. |
| Edge cases / accessibility | No action can be left unbound; required actions have a non-remappable fallback; prompts update immediately; full keyboard-only rebind possible; gamepad/keyboard icons shown together; 150% scroll. |
| Analytics | None. |

### `SCR-A11Y-01` — Accessibility
| Field | Content |
|---|---|
| Purpose | All measurable accessibility toggles in one place: motion, contrast, colourblind palette, text scale, captions, Hold-Free, Focus Assist, hint offers. |
| Requirements | `REQ-022`–`REQ-025` |
| Preconditions | Settings (also reachable from Pause via Settings). |
| Layout | `AST-UI-PANEL-001` 1000x820 list with toggle/slider rows: Reduced Motion, High Contrast, Colourblind-safe palette (Off / Protanopia / Deuteranopia / Tritanopia simulation toggle for QA + palette variant), Text Size (100 / 125 / 150%), Captions (On default), Hold-Free Focus, Focus Assist (+0.3 s), Tutorial prompts, Hint auto-offer, Haptics, Screen-shake intensity fixed off when reduced motion. Live sample card shows a button, tag, layer badge and text line; Back primary; "Reset Accessibility Defaults" secondary. |
| Elements | `AST-UI-PANEL-001`, `AST-UI-TOGGLE-on/off`, `AST-UI-SLIDER-thumb`, `AST-UI-TAB-*`, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`, icons `019`–`024`. |
| States | Default; changed; preview card updates instantly; focus rings visible; reset confirm. |
| Actions | Toggle/slider changes apply immediately and save globally; Back → Settings; no locked options. |
| Animations / sounds | `ANM-UI-010`/`011`/`014`; preview respects reduced motion; `SFX-UI-003`; `HAP-007`. |
| Back behaviour | Settings. |
| Edge cases / accessibility | 150% text must not clip rows (scroll); colourblind palette changes layer/tag colours while preserving icons/patterns; high contrast overrides tokens; captions default On; haptics off by default; settings persist across slots; option names readable by screen reader. |
| Analytics | None. |

### `SCR-ERROR-01` — Error / Recovery
| Field | Content |
|---|---|
| Purpose | Friendly recovery from save/load failure without raw error codes or lost progress. |
| Requirements | `REQ-020` |
| Preconditions | Save/load exception, corrupt primary/backup, storage full. |
| Layout | Modal `AST-UI-PANEL-003` 760x460 over dim current screen; icon `AST-UI-ICON-025` + plain message ("We couldn't save to this folder. Your last sealed progress is still safe."); buttons Retry primary, Load Backup secondary (if available), Continue Without Saving secondary; small detail toggle "Technical details" for QA build only (stripped in release). |
| Elements | `AST-UI-PANEL-003`, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`, `AST-UI-ICON-025`. |
| States | Primary save failed; backup load prompt; backup missing (Load Backup disabled + explanation); retry success closes; repeated fail. |
| Actions | Retry repeats atomic save/load; Load Backup loads `.bak` after confirm; Continue Without Saving keeps session but warns sealing may not persist; no purchase/quit-shame. |
| Animations / sounds | `ANM-UI-014`; `SFX-UI-010` soft error; no haptic alarm. |
| Back behaviour | Same as Continue Without Saving after confirm; never silently discards. |
| Edge cases / accessibility | No raw stack traces or codes; 150% wraps; focus on Retry; screen reader reads full message; logs contain no PII. |
| Analytics | None. |

### `SCR-CONFIRM-01` — Confirmation Popup
| Field | Content |
|---|---|
| Purpose | Shared modal for destructive or ambiguous actions: Delete Slot, Seal without Echo, Reset Scene, Quit with pending draft, Replay Finale, Reset Controls/Defaults. |
| Requirements | `REQ-015`, `REQ-020` |
| Preconditions | Invoked by a parent screen/action. |
| Layout | Centre `AST-UI-PANEL-003` 720x400: title, one short body line, optional cost/claim line (e.g. `Spend 45 Loose Parts — balance 58 -> 13`), primary confirm and secondary Cancel side by side; focused default = Cancel for destructive actions; confirm label states the action ("Delete Slot 2", "Seal Now", "Reset Scene", "Replay Finale", "Quit") never generic "OK". |
| Elements | `AST-UI-PANEL-003`, `AST-UI-BTN-PRIMARY-*`/`SECONDARY-*`, focus ring. |
| States | Default; confirm pressed; confirm disabled while busy; error inline if save fails (routes to Error). |
| Actions | Confirm invokes callback once (debounced 300 ms) and closes; Cancel closes; Back closes = Cancel. |
| Animations / sounds | `ANM-UI-014`; `SFX-UI-004`/`005`; `HAP-001`/`008`. |
| Back behaviour | Cancel. |
| Edge cases / accessibility | Focus trap inside popup while open; returns focus to invoker; keyboard/gamepad; 150% wraps; no countdown; no purchase/ads. |
| Analytics | None. |

## 3. System UI rules

- **Main menu:** 4 primary actions max (**Continue**, **Album**, **Settings**, **Quit**); Continue/Play is the largest; next unlocked Exposure preview shown honestly; no daily entry, no ad, purchase or consent popup on first launch; Settings, sound and display reachable in one place; primary actions in lower-left half (relaxed one-hand reach is `N/A` on PC/Deck; controller and pointer paths tested).
- **Back:** `Esc`/`B` closes top popup, then returns to parent. In `SCR-GAME-01` it opens Pause. In `SCR-FINALE-01` it only shows help. In `SCR-DIALOGUE-01` it skips (beat saved to Journal). No back path loses saved or sealed progress.
- **Rapid taps / debounce:** navigation, confirm, purchase, claim, replay and rebinding confirm buttons debounce **300 ms** after activation; module selection in Bench uses 200 ms last-wins; reward claims and purchases are idempotent via ledger keys; Focus Assist/Hold-Free toggles debounce 150 ms.
- **Lifecycle:** focus loss or app background auto-pauses (`SCR-PAUSE-01`), freezes rule clock, ducks/mutes audio, saves current checkpoint; restore resumes at the same tick with audio focus; Deck sleep/resume tested. There is no web build, so tab/resize/fullscreen web rules are `N/A`.
- **Popup/system rules table:**

| Popup / system | Rule |
|---|---|
| Rate prompt | `N/A — no in-game review prompt, no telemetry; store reviews handled externally`. |
| Consent / privacy | `N/A — no analytics, ads, telemetry or data sharing; no consent UI needed`. Reopen-less by design; privacy notice is on the store page. |
| Parent gate | `N/A — no purchases, external links, chat, UGC or data collection inside the game`. |
| Ad offers | `N/A — no ads or rewarded placements`. |
| Offline / error | No network: offline error `N/A`. Local save/load error uses `SCR-ERROR-01` with Retry, Load Backup, Continue Without Saving; raw error codes never shown to players. |
| Rapid taps / double click | 300 ms debounce; confirm callbacks guarded; repeated claims idempotent. |
| Toast / tooltip | `AST-UI-PANEL-004`, top layer, never blocks input, auto-dismiss 4 s (8 s for hint offer), screen-reader announced, appears/disappears instantly under reduced motion. |
| Unlock notices | Map/module unlock notices are non-modal and honest; no fake countdown, no "last chance", no daily timer. |

## 4. Visual identity and 2.5D look

Five adjectives: **luminous, tactile, nostalgic, curious, handcrafted** (full art direction, six mood images and Quarter identities in `art-assets.md` §1). UI shape language: rounded cream paper cards, brass frames, teal inset wells, aperture/rosette stamps; 4 px ink contour + 2 px inner contour; fixed top-left 45° light; soft down-right drop shadows; gentle 2–3 stop gradients; no flat unshaded rectangles in final UI. World visual progression and restoration are defined in `art-assets.md` and `narrative.md` §6.

**Mandatory 2.5D look system:** all UI assets use the tokens in `art-assets.md` §3 — fixed light top-left 45°, `8 px` button bevel (`6 px` cards, `10 px` modals), highlight `#FFF1C9`, shadow `#0D151A` (offset `0, 6 px`, blur `12 px`, 35%; modals `0, 12 px`, blur `24 px`, 42%), 3–4 layered depth, 2–3 stop gradients, `4 px` rounded ink outline, pressed travel exactly `8 px`, elevation 0–3, and the same values are repeated in every prompt in `asset-engine.md`. High Contrast and Reduced Motion provide flat fallbacks (static state, no shadow/gloss, 3 px outline + icon + text).

## 5. Colour tokens

Values are measured WCAG 2.1 relative-luminance ratios at handoff (rounded); the contrast test script and manual review confirm. Base palette is calm; reward colours are reserved for the five combo steps in `reward-map.md`.

| Token | Hex | Use |
|---|---|---|
| `bg-deep` | `#101A21` | Deepest dim/overlay background, Boot |
| `bg-base` | `#17222B` | World shade, dark panels, primary text on cream |
| `bg-raised` | `#23343F` | Elevated dark surface, viewfinder bar, captions |
| `surface` | `#F3E6CC` | Cream paper panels, cards, primary button inset well |
| `surface-alt` | `#E7D6B5` | Alternating rows, pressed paper, secondary wells |
| `primary` | `#2E7D73` | Teal frames, selected tabs, progress fill |
| `primary-hover` | `#3A9588` | Hover rim/tint on non-text surfaces |
| `primary-pressed` | `#1F5F58` | Pressed teal state, strong border |
| `secondary` | `#C9903A` | Brass frames, focus accents, reward Step 1 |
| `secondary-pressed` | `#A8712B` | Pressed brass |
| `accent` | `#E45C3A` | Exposure coral for Step 4/pressed markers; text always `bg-base` ink on it |
| `text-primary` | `#17222B` | Body/heading text on cream |
| `text-secondary` | `#46555C` | Secondary text on cream, disabled text on `disabled-surface` |
| `text-on-dark` | `#F3E6CC` | Body text on ink/slate |
| `text-on-dark-secondary` | `#C7D3D6` | Secondary/captions on dark |
| `success` | `#23704A` | Success text/icons on cream |
| `warning` | `#8A5A12` | Warning text/icons on cream |
| `error` | `#9E3329` | Error text/icons on cream |
| `disabled-surface` | `#D8D0BD` | Disabled fill (also dotted border + reduced contrast state) |
| `disabled-content` | `#5F6A6D` | Disabled icon/glyph (paired with dotted pattern, not colour alone) |
| `focus` | `#FFE28A` | 4 px focus ring on dark and cream, with corner chevrons |
| `selected` | `#2E7D73` | Selected tab/row indicator + 8 px lift |
| `pressed` | `#A8712B` | Pressed brass/pressed button underlay |
| `time` | `#F2B65A` | Time layer/badges (hourglass-spiral) |
| `reflection` | `#7FD8CC` | Reflection layer/badges (mirror-drop) |
| `spectral` | `#C9B8FF` | Spectral layer/badges (eye-ripple) |
| `macro` | `#A6B85A` | Macro layer/badges (concentric rings) |
| `motion` | `#E45C3A` | Motion layer/badges (triple chevron) |
| `first-last` | `#FFE7A8` | First/Last layer and Step 5 milestone |

**Measured contrast pairs (PASS thresholds: 4.5:1 normal text, 3:1 large text/essential UI):**

| Pair | Ratio | Use / result |
|---|---|---|
| `text-primary` #17222B on `surface` #F3E6CC | **13.08:1** | Body/heading text — PASS |
| `text-secondary` #46555C on `surface` #F3E6CC | **6.26:1** | Secondary text — PASS |
| `text-on-dark` #F3E6CC on `bg-base` #17222B | **13.08:1** | Body on dark — PASS |
| `text-on-dark-secondary` #C7D3D6 on `bg-base` #17222B | **10.55:1** | Secondary on dark — PASS |
| Primary button label #17222B on cream inset #F3E6CC | **13.08:1** | Primary label (teal frame is non-text) — PASS |
| Secondary button label #17222B on cream #F3E6CC | **13.08:1** | Secondary label — PASS |
| `text-primary` #17222B on `accent` #E45C3A | **4.53:1** | Coral Step-4 labels — PASS (normal text) |
| `success` #23704A on `surface` #F3E6CC | **4.87:1** | Success text — PASS |
| `warning` #8A5A12 on `surface` #F3E6CC | **4.79:1** | Warning text — PASS |
| `error` #9E3329 on `surface` #F3E6CC | **5.75:1** | Error text — PASS |
| `focus` #FFE28A on `bg-base` #17222B | **12.69:1** | Focus ring — PASS |
| `disabled` text #46555C on `disabled-surface` #D8D0BD | **5.04:1** | Disabled label remains readable — PASS |
| `primary` #2E7D73 border on `surface` #F3E6CC | **3.96:1** | Essential UI border — PASS (>=3:1) |
| `secondary` #C9903A frame on `bg-base` #17222B | **5.79:1** | Brass frame on dark — PASS (>=3:1) |
| `text-on-dark` #F3E6CC on `bg-deep` #101A21 | **14.27:1** | Captions/Boot — PASS |
| Type badges: ink #17222B on `motion` #E45C3A | **4.53:1** | Motion label — PASS |
| Type badges: ink #17222B on `time` #F2B65A / `reflection` #7FD8CC / `spectral` #C9B8FF / `first-last` #FFE7A8 | **8.93 / 9.69 / 9.06 / 13.27:1** | Layer labels — PASS |
| `text-on-dark` #F3E6CC on `primary` #2E7D73 | 3.96:1 | Fails normal text; **not used for text** — only non-text frames/underlays; body never sits on teal |
| `text-on-dark` #F3E6CC on `accent` #E45C3A | 2.89:1 | Fails; **not used** — accent always paired with ink text `#17222B` |

**Colourblind-safe variant:** toggle replaces Time/amber, Reflection/cyan, Spectral/lilac and Motion/coral with Okabe-Ito-informed hues (`#F0E442` yellow, `#56B4E9` sky blue, `#CC79A7` reddish purple, `#D55E00` vermilion) while every layer still has its unique sigil, outline pattern and text label; simulation presets protanopia/deuteranopia/tritanopia change only preview/QA in builds, the palette variant is a real user setting. Because every chip carries icon + pattern + text, no information depends on hue. High Contrast mode uses `#0A1014` background, `#FFFFFF` text (19.14:1), `#FFD27A` accent, 3 px white outlines, no gradients/shadows.

## 6. Typography

| Role | Font | Licence | Fallback | Size / line-height at 1080p (100% / 150%) |
|---|---|---|---|---|
| Display / screen titles | **Fraunces** (variable 400/600/700) | SIL OFL 1.1 | Georgia, serif | Title 64/72 → 96/108; Quarter title 48/56 → 72/84 |
| Heading | Fraunces 600 | OFL 1.1 | Georgia, serif | 44/52 → 66/78 |
| Subheading | Atkinson Hyperlegible Bold | OFL 1.1 | Segoe UI / system sans | 32/40 → 48/60 |
| Body | **Atkinson Hyperlegible** Regular | SIL OFL 1.1 | Segoe UI / system sans | 26/36 → 39/54 (min body 24 at 100%, never below 24) |
| Caption / metadata | Atkinson Hyperlegible Regular | OFL 1.1 | Segoe UI / system sans | 22/30 → 33/45 |
| Button label | Atkinson Hyperlegible Bold | OFL 1.1 | Segoe UI / system sans | 28/36 → 42/54 |
| Numeric / stat | Atkinson Hyperlegible Bold tabular | OFL 1.1 | Segoe UI / system sans | 32/40 → 48/60 |

Text is TextMeshPro, dynamic SDF, sRGB, full-glyph Latin Extended (English source is Latin; accents and names covered), no text baked into images except the approved store logo wordmark overlay. Text expansion allowance: **40%** (body/buttons); layouts pass 140% pseudo-localisation (`TC-A11Y-012`). Number formatting uses invariant integers (`+29`), no currency symbols; plural keys for counts (`1 Fixation / 3 Fixations`). Right-to-left: `N/A — English-only launch; no Arabic/Hebrew` (`ASM-013`). Font licences are recorded in `release-legal.md`. Text scaling is 100/125/150%, applied to TMP size and layout groups; captions 6 s display.

## 7. Layout, resolution and components

**Reference and scaling:** 1920x1080 landscape; Canvas `Screen Space - Camera`, `CanvasScaler`: `Scale With Screen Size`, reference 1920x1080, `Match = 0.5`; safe-area root uses 5% margins (48 px at reference) for HUD, 96 px top bar; safe bottom 72 px. Supported aspect range **16:10 to 21:9** (Deck 1280x800, 16:9 desktop, 21:9 ultrawide) plus 4:3 windowed minimum 1280x720. Min UI scale keeps 24 px body; UI never relies on the mouse being at a single distance.

**Spacing tokens:** 4, 8, 12, 16, 24, 32, 48, 64 px on an 8 px base (4 px allowed for optical gaps). **Placement rules:** primary CTA in bottom-right action bar or largest lower action; modal buttons stacked vertically if 3+; destructive action never default focus.

| Resolution / aspect | Class | What is checked |
|---|---|---|
| 1280x800 | Steam Deck 16:10 | HUD text readable at 7-inch; no overlap; 48 px pointer targets; 150% text |
| 1280x720 | Minimum window 16:9 | All screens, buttons, 150% text, no clip |
| 1920x1080 | Reference 16:9 | Pixel-perfect reference; full layout matrix |
| 2560x1440 | High desktop 16:9 | Scaling crispness, safe margins |
| 3440x1440 | Ultrawide 21:9 | Background extension, no stretched UI, centred panels, HUD anchored to safe area |
| 1024x768 | Clamped extreme 4:3 | Minimum supported window; panels scroll rather than clip |

**Component table (states required: default, pressed, disabled, focused, loading, selected, error where relevant; all use shared depth tokens and real ANM/SFX IDs):**

| Component | Dimensions (reference) | States | Depth / asset | Animations / sounds |
|---|---|---|---|---|
| Primary button | 420x112, min hit 420x112 | default, hover, pressed, disabled, focused | Teal frame, cream inset, 8 px bevel; `AST-UI-BTN-PRIMARY-*` | `ANM-UI-001`–`009`; `SFX-UI-001`; `HAP-001` |
| Secondary button | 360x96 | default, hover, pressed, disabled, focused | Cream face, teal outline, brass cap; `AST-UI-BTN-SECONDARY-*` | `ANM-UI-001`–`009`; `SFX-UI-001` |
| Icon button | 96x96, min hit 96 px | default, pressed, disabled, focused | Brass circle, blank glyph well; `AST-UI-BTN-ICON-*` + `AST-UI-ICON-*` | `ANM-UI-001`–`009`; `SFX-UI-001` |
| Shutter button | 160x160 | idle, held, pressed, disabled | `AST-UI-SHUTTER-idle/held/pressed`; 10 px rim | `ANM-UI-004`/`005`/`020`; `SFX-CAM-007`–`009`; `HAP-004` |
| Toggle | 144x72 | off, on, focused, disabled | `AST-UI-TOGGLE-off/on` | `ANM-UI-010`; `SFX-UI-003`; `HAP-007` |
| Slider | track 320x16, thumb 48x48 | default, dragging, focused, disabled | `AST-UI-SLIDER-thumb`; ratio value text | `ANM-UI-007` (tick); `SFX-UI-007` |
| Tab | 280x88 | default, selected, focused, disabled | `AST-UI-TAB-*`; selected lifts 6 px | `ANM-UI-011`; `SFX-UI-006` |
| Card | 560x132 (list), 520x340 (feature) | default, selected, focused, empty, locked, loading | `AST-UI-PANEL-005`; 6 px bevel | `ANM-UI-014`/`018`; `SFX-UI-001` |
| Popup / modal | 720x400–960x820 | opening, open, loading, error, closed | `AST-UI-PANEL-003`; elevation 2 (10 px bevel, 0 12 24 42% shadow) | `ANM-UI-014`; `SFX-UI-004`/`005` |
| Toast / tooltip | 720x96 / 320x64 | show, auto-dismiss, blocked-input none | `AST-UI-PANEL-004`, elevation 3 (4 px bevel) | `ANM-UI-013`; `SFX-UI-011` |
| Progress bar | 320x8 / 320x20 | empty, partial, full, indeterminate (<=300 ms) | Cream track, teal fill, brass end cap | `ANM-UI-016`; reduced motion instant fill |
| Badge / chip | 160x64 | locked, new, complete, selected | `AST-UI-HUD-008`; icon + pattern + text | `ANM-UI-012`/`019`; `SFX-UI-008` |
| List item | 560x132 | default, hover, selected, disabled | `AST-UI-PANEL-005`; left icon well 96 px | `ANM-UI-001`–`009`; `SFX-UI-001` |
| Map node | 256x256 / 320x320 | locked, current, complete, selected, focused | `AST-UI-MAP-006-*` / `007-*` / quarter medallions | `ANM-MAP-001`–`006`; `SFX-RWD-006` |
| Scroll view | fill parent; scrollbar 12 px | idle, dragging, edge | `AST-UI-PANEL-001`; 4 px padding | `ANM-UI-015`; reduced motion no bounce |
| Loading spinner | 64x64 | loading, done | `AST-UI-ICON-012` ring, static allowed | `ANM-UI-020`; no sound |
| Confirmation dialog | 720x400 | default, confirm, busy, error | `AST-UI-PANEL-003` + `SCR-CONFIRM-01` | `ANM-UI-014`; `SFX-UI-004`/`005`; `HAP-008` |
| Focus ring | 128x128 9-slice | focused | `AST-UI-FOCUS-ring`; 4 px cream/amber ring + corner chevrons | `ANM-UI-003`; `HAP-007` |
| Consent toggle / parent gate | N/A | N/A | `N/A — no consent, ads, purchases or external links exist` | — |
| Currency chip | 200x64 | default, gain, spend | `AST-UI-PANEL-008` + numeric TMP | `ANM-UI-017`; `SFX-UI-008`; reduced motion instant total |

Every interactive component has at least idle, hover (where pointer), focus, pressed, release, disabled, locked, success and error state animations in `animation-audio.md`; a colour-only change fails delivery.

## 8. Icon and asset inventory

Complete contract rows and prompts are in `data/asset-register.csv` and `asset-engine.md`. UI families owned here and referenced by the screens above:

| Family | Asset IDs | Count | Format / atlas | Notes |
|---|---|---|---|---|
| Panels / frames | `AST-UI-PANEL-001`–`008` | 8 | PNG 9-slice; `UI_Panels` 2048 | Paper, modal, toast, list, Polaroid, film strip, brass plate |
| Buttons | `AST-UI-BTN-PRIMARY-*` (5), `SECONDARY-*` (5), `ICON-*` (4), `CLOSE-*` (3), `TAB-*` (3), `TOGGLE-*` (2), `SLIDER-thumb`, `FOCUS-ring`, `SHUTTER-*` (3) | 27 | PNG states; `UI_Buttons` 2048 | Every state separate; 8 px bevel travel |
| Icons | `AST-UI-ICON-001`–`026` | 26 | 128x128 PNG; `UI_Icons` 2048 | Play, hub, bench, album, map, journal, settings, back, camera, switch, viewfinder, focus, shutter, rewind, hint, seal, save, exit, 5 layers, compound, recoil, soft print |
| HUD | `AST-UI-HUD-001`–`010` | 10 | PNG; `UI_HUD` 2048 | Objective, slots A/B/C, tag ring, clarity pips, timing ring, condition badge, recoil banner, caption bar |
| Map | `AST-UI-MAP-001`–`009` states | 15 | PNG; backdrop 1920x1080, `UI_Map` 2048 | Backdrop, 4 quarter medallions, exposure node 3 states, study node 2, 4 path segments, avatar |
| Album prints | `AST-UI-ALBUM-001`–`016` | 16 | 768x1024 runtime each | 12 story + 4 study cards; ending cards use `AST-UI-PANEL-006` + text/rosette overlay |
| Backgrounds/characters/objects | `AST-ENV-*`, `AST-CH-*`, `AST-MOD-*`, `AST-OBJ-*`, `AST-FX-*` | 84 | per `art-assets.md` | Referenced by Hub/Bench/Gameplay; full rows in register |
| Store/launch | `AST-STORE-001`–`010` | 10 | exact store sizes | App icon, logo, capsules, 5 screenshot compositions, storyboard |
| Fonts | `AST-FONT-001`, `AST-FONT-002` | 2 | TTF source-only | OFL; licences in release-legal |
| Audio | 76 SFX bases / 148 files; 9 MUS IDs / 14 files; 8 HAP | — | WAV/OGG; per `animation-audio.md` | Cross-referenced in prompts Batch D/E |

**Placeholder policy:** prototype UI uses `TEMP-ASSET-001`–`TEMP-ASSET-014` blockouts (see `test-notes.md`), never final style claims. No `TEMP-ASSET` may remain in beta/release. Naming, atlas padding (4 px), max atlas 2048, compression, cross-references and web budget (`N/A — not a web target`) are in `art-assets.md` §5.

## 9. Unity scene, prefab and folder plan

**Scenes / load strategy:**
- `Boot` (always loaded persistent): bootstrap, settings, save index, UI camera/canvas base, input system, audio mixer; loads `MainMenu` or `Hub` additively and unloads unused screens.
- `MainMenu` (Menu, Save Select, Intro, Credits overlays in one UI scene).
- `Hub` (Workshop environment + Hub/Bench/Loadout/Album/Journal/Restorations UI; addressable environment group `env_ws`).
- `Map` (map UI + addressable map assets).
- `Exposure_<Quarter>` or shared `Exposure` scene with addressable environment/O(bject) prefabs per `ENV-Q1..Q4`; load on Start Exposure, unload on Exit; within scene all 12 story/study layouts are data-driven from `exposure-scene/1` JSON and object prefabs (no per-scene code scenes).
- UI overlays (`Pause`, `Hint`, `Print`, `Dialogue`, `Complete`, `Finale`, `Ending`, `Settings`, `Confirm`, `Error`) are additive prefabs spawned under the persistent `OverlayCanvas`; only one modal stack at a time.

**Prefab list and owner:** `BootRoot` (tech lead), `MainMenuScreen`, `SaveSlotCard`, `HubScreen`, `BenchScreen`, `ModuleCard`, `CameraPreviewRig`, `LoadoutScreen`, `MapScreen`, `MapNode`, `BriefingScreen`, `ExposureRoot`, `NicoController`, `CharacterActor`, `WorldObject` (camera/anchor/gate/plate/echo/lamp/pedestal variants), `ViewfinderOverlay`, `FocusRingWidget`, `AnchorTagWidget`, `ShutterButton`, `PrintResultCard`, `PauseModal`, `HintDrawer`, `CompleteCard`, `QuarterCard`, `DialogueOverlay`, `AlbumScreen`, `AlbumCard`, `JournalScreen`, `RestorationsScreen`, `FinaleChoiceScreen`, `EndingScreen`, `CreditsScreen`, `SettingsScreen`, `ControlsScreen`, `AccessibilityScreen`, `ErrorModal`, `ConfirmModal`, `ToastStack` (UI designer); `AudioDirector`, `FeedbackDirector`, `SaveService`, `RuleService`, `SceneStateService`, `ProgressionLedger` (tech lead).

**Canvas hierarchy and sorting:** `Canvas_WorldUI` (Screen Space - Camera, sorting order 0; rare world labels), `Canvas_HUD` (Screen Space - Overlay, order 100, safe-area root), `Canvas_Menu` (order 200), `Canvas_Modal` (order 300, input blocker), `Canvas_Toast` (order 400, never blocks), `Canvas_Debug` (QA only, stripped from release). Popup stack pushes an input blocker under the top modal; Back pops only the top; focus is restored to the invoker. World sorting layers: `Env-FAR`, `Env-MID`, `Env-NEAR`, `Gameplay`, `FG`, `VFX-World`; UI always above. Layer animations: background layers each have an `ANM-AMB-*` controller and pause when a modal is open or the screen is not active; particles are pooled under `FXPool`.

**Folder structure:** `Assets/Scripts/Domain`, `Application`, `Infrastructure`, `Presentation/UI`, `Presentation/World`, `Content/Scenes`, `Content/Modules`, `Content/Story`, `Art/Environment`, `Art/Characters`, `Art/Modules`, `Art/Objects`, `Art/UI`, `Art/FX`, `Art/Source`, `Audio/Music`, `Audio/SFX`, `Audio/Ambience`, `Data/Localization`, `Scenes`, `Prefabs/UI`, `Prefabs/World`, `Addressables/Groups/{Env_Q1..Q4, Env_WS, UI, Audio_{Quarter}, Story}`, `Tests/EditMode`, `Tests/PlayMode`, `ThirdParty` (font files only + licence notes). Addressable groups unload when leaving a Quarter, after Bench/Album textures no longer referenced.

## 10. Acceptance criteria and compliance note

- [x] Every screen and popup has an ID, purpose, requirements, preconditions, layout, elements, states, actions, animations/sounds, back behaviour, edge cases and accessibility; all conditional screens are listed as `N/A — reason`.
- [x] Every interactive element names a real `AST-UI-*`/`AST-MOD-*`/`AST-CH-*` asset ID or a TMP typography token.
- [x] Every component lists required states, dimensions, depth tokens and real `ANM`/`SFX` IDs; focus states exist for keyboard/gamepad.
- [x] 2.5D look is applied consistently through shared tokens; no flat unshaded final rectangles.
- [x] Every background/foreground/character/button state has real `ANM` IDs in `animation-audio.md`.
- [x] Reward/dopamine colour combo is wired to combo/reward UI elements without colour-only signals.
- [ ] Layout matrix at five+ resolutions/aspect ratios, 150% text, focus order and clipping are verified in a Unity build — **HOLD** until build/playtest (`TC-UI-*`, `TC-A11Y-*`).
- [x] All sounds, animations and analytics references use real IDs; analytics is `None` because no runtime telemetry exists.
- [x] First-launch overlays comply with ethics: no ads, purchases, consent popups or nags; Intro is skippable.
- [ ] Back, debounce, focus-loss and pause rules are specified and tested in PlayMode — execution **HOLD**.

Compliance note: this file owns screens, navigation, UI tokens, typography, layout, components and Unity UI scene/prefab plan. The 2.5D depth rules live in `art-assets.md` §3; animation/audio IDs in `animation-audio.md`; measurable accessibility in `accessibility-localization.md`; ethics in `ethics-audit.md`; asset prompts in `asset-engine.md`.
