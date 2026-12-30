# Sample Scene Data — `exposure-scene/1`

This folder holds the **10 fully specified sample scenes** for Camera Collector. They are design data validated by `tools/validate_scenes.py` against the host rule model in `tools/game_rules.py`; they are not a Unity runtime build.

| File | Scene | Quarter | Tier / type | Captures | Notes |
|---|---|---|---|---|---|
| `E-01.json` | The Street That Wasn't | Q1 | Tutorial / story | 3 + 1 Echo | Prototype P1; starter build only |
| `E-02.json` | Bakery at Half-Past | Q1 | Easy / story | 3 + 1 Echo | Condition matching, Rangefinder/Long |
| `E-04.json` | The Drowned Gallery | Q2 | Medium / story | 3 + 1 Echo | Prototype P2; Reflection layer |
| `E-05.json` | Guests in the Chlorine | Q2 | Medium / story | 3 + 1 Echo | Spectral layer and camera B |
| `E-06.json` | Mirror Bath | Q2 | Hard / story | 3 + 1 Echo | Then/Here spliced pair + Studio View |
| `E-07.json` | The Sixty-Second City | Q3 | Easy / story | 3 + 1 Echo | Macro layer and short Reach |
| `E-09.json` | The Grand Escapement | Q3 | Expert / story | 3 + 1 Echo | Tick-Tock + Macro + Motion |
| `E-12.json` | The Last Exposure | Q4 | Expert / story | 3 + 1 Echo | Afterimage + Small Visitors + First Camera `LAST` |
| `X-01.json` | Pigeon Post | Q1 | Relax / relax | 2 | No fail, no gates, no Echo Print reward |
| `X-02.json` | Bathhouse Echo | Q2 | Bonus / bonus | 3 | Spectacle study, no story gate |

## Schema fields (`exposure-scene/1`)

| Field | Type / rule |
|---|---|
| `schema` | `"exposure-scene/1"` exact. |
| `id` | `E-NN` story or `X-NN` optional study; unique and matches filename. |
| `quarter` | `Q1`, `Q2`, `Q3`, `Q4`. |
| `title` | Human-readable source title (2–40 chars). |
| `tier` | `Tutorial`, `Easy`, `Medium`, `Hard`, `Expert`, `Relax`, `Bonus`. |
| `type` | `story`, `relax`, `bonus`. |
| `environment` | `ENV-Q1`–`ENV-Q4`. |
| `unlock_after` | Story: previous scene ID or `null` (`E-01`); study uses its opening story loadout (`X-01`→`E-03`, `X-02`→`E-07`, `X-03`→`E-10`, `X-04`→`E-12`). |
| `playable_seconds` | `[min, max]` target time, `ASM`, in seconds. |
| `brief` | One-line goal for the Briefing screen. |
| `fixations[]` | 3 for story; 2–3 for study. Each: `id` `FIX-<scene>-<n>`, `name`, `layer` (`TIME`/`REFLECTION`/`SPECTRAL`/`MACRO`/`MOTION`/`LAST`/`null`), `pair` (`null` or `THEN_HERE`/`SMALL_VISITORS`/`TICK_TOCK`/`MIRROR_MOVE`/`AFTERIMAGE`), `condition` (one of `low_light`, `backlit`, `shimmer`, `reflection`, `motion`, `tiny`, `none`), `min_clarity` (2–6), `window_s` (0.4–1.5), `focus` `[x,y]` metres, `spot` `[x,y]` metres, `tags` 2–3 `{dx,dy}` inside `±0.42`, `recoil_id` `RC-<scene>-<n>`, `recoil` text, `resolves` text, `solution` build + capture spot. |
| `solution` | `{frame, lenses[1–2], shutter, film, filter, spot}` or `{first: true, spot}` for the First Camera LAST Fixation. |
| `echo_print` | Story: `ECH-<scene>-1` with same condition fields, `reward: 6`, valid `solution`; study: `null`. |
| `hints` | Exactly `read`, `focus`, `plan`; Plan matches the authored solution. |
| `story_beats` | Story: exactly three `STB-NNN` IDs; study: `[]`. |
| `music` | `MUS-002`–`MUS-005` per Quarter. |
| `ambient_sfx` | `SFX-AMB-001`–`004` per Quarter. |

## Validation

Run from the repository root:

```powershell
python tools/build_scene_data.py
python tools/validate_scenes.py
```

`validate_scenes.py` checks schema/fields, ID uniqueness, tags/safe frame, story/study counts, unlock availability, build validity and each solution's layer/pair, Reach, Clarity, ExposureTime and tags. It also rejects negative fixtures (bad schema, blank Recoil, tag outside safe frame, wrong layer, unreachable focus, missing Echo Print, unknown pair, duplicate IDs). Latest result: **10/10 PASS, negative fixtures PASS, errors 0** (saved in `tools/validation_result.txt`).

The host rule model in `tools/game_rules.py` is the reference for the Unity `CC.Domain` service; Unity EditMode tests must mirror these cases. A passing host replay is **design-data evidence only**, not a runtime test.
