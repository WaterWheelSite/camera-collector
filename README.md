# Camera Collector — The World Through Another Lens

> *"Some things cannot be seen. Some memories cannot be forgotten. And some photographs should never have been taken."*

A story-driven **2.5D photography adventure** in which **Nico Voss**, a young camera repairer, inherits his missing grandfather's workshop and builds modular cameras that photograph the forgotten layers of his city — revealing hidden places, tiny civilizations and erased people while every developed print changes the present.

- **Genre:** mystery adventure / exploration / camera crafting
- **Audience:** family-friendly, **10+**
- **Platform:** Windows 10/11 PC via Steam; Steam Deck Verified target; keyboard + mouse and XInput gamepad
- **Business model:** premium one-time purchase (USD 19.99 base assumption); **no ads, no IAP, no telemetry, no daily loop**
- **Preset:** **Standard** — complete design and implementation-plan package

## Design and implementation package

The full package lives in [`.docs/gameplan/`](.docs/gameplan/). Start with the master document:

- **[GAME-DESIGN.md](.docs/gameplan/GAME-DESIGN.md)** — complete master design and implementation plan (document control, all sections, register snapshots, traceability summary, final self-check, handoff)
- [PROGRESS.md](.docs/gameplan/PROGRESS.md) — gate status, open counts, validation evidence, next actions
- [profile.md](.docs/gameplan/profile.md) — Game Profile, classification axes, Player Needs Profile and falsifiable Experience Hypothesis
- [module-activation.md](.docs/gameplan/module-activation.md) — 18 active · 5 N/A · 0 blocked
- [mechanics.md](.docs/gameplan/mechanics.md) — camera grammar (Frames/Lenses/Shutters/Films/Filters/pairs/First Camera), Keeper vs Soft rules, Recoil/Rewind/Seal, 22 objects, 15 mechanics
- [levels.md](.docs/gameplan/levels.md) — 4 Quarters, 12 story Exposures, 4 optional Echo Studies, difficulty curve, 10 fully specified samples, pipeline
- [narrative.md](.docs/gameplan/narrative.md) — 5 cast characters, 40 skippable two-line beats, 4 mystery boxes, both endings
- [economy.md](.docs/gameplan/economy.md) — Loose Parts economy (480 earned / 480 optional sinks), zero-spend completion proof, simulator
- [screens-and-ui.md](.docs/gameplan/screens-and-ui.md) — 28 screens/overlays, measured colour tokens, typography, 2.5D UI system, components, Unity scene/prefab plan
- [art-assets.md](.docs/gameplan/art-assets.md) — rain-warm archival storybook direction, 2.5D world/UI look rules, 203-row asset contract summary, budgets
- [animation-audio.md](.docs/gameplan/animation-audio.md) — 178 ANM IDs, 76 SFX bases / 148 variant files, 9 music IDs / 14 files, 8 haptics
- [technical-plan.md](.docs/gameplan/technical-plan.md) — Unity 6 LTS/URP architecture, pure-C# 60 Hz rules, save/migration, PC/Deck budgets, CI, debug strip
- [accessibility-localization.md](.docs/gameplan/accessibility-localization.md) — measurable rules `A11Y-01`–`A11Y-20`
- [test-notes.md](.docs/gameplan/test-notes.md) — 106 actual test cases, coverage maps, prototype protocol, playtest rounds, smoke list, honest Gate 4/6 HOLD
- [release-legal.md](.docs/gameplan/release-legal.md) — production plan, MVP/cut list, RACI, milestones, budget, store/copy/video/screenshots, privacy/licences, IP readiness
- [ethics-audit.md](.docs/gameplan/ethics-audit.md) — 56 ETH rows, all EQ-01..21, 56 PASS at design, 0 open FIX
- [reward-map.md](.docs/gameplan/reward-map.md) — 5-step colour combo, 32 DM rows
- [reuse-register.csv](.docs/gameplan/reuse-register.csv) — Gate 2 audit (25 rows: 16 NEW, 8 REUSE, 1 CONFIGURE)
- [asset-engine.md](.docs/gameplan/asset-engine.md) — 363 standalone generated prompts + 176 source-only rows, coverage **PASS — zero missing prompts**
- [data/asset-register.csv](.docs/gameplan/data/asset-register.csv) — 203 asset contract rows (201 generated visual/store/FX + 2 OFL fonts)
- [data/scenes/](.docs/gameplan/data/scenes/) — 10 machine-readable `exposure-scene/1` samples + schema README
- [registers/](.docs/gameplan/registers/) — requirements, assumptions, decisions, open questions, risks, policy, ID registry, traceability

## Status

**Design and implementation-plan package complete.** Prototype testing and release verification are intentionally **HOLD**:

- **Gate 4 — Prototype:** `HOLD — awaiting prototype test results` (`OQ-004`)
- **Gate 6 — Release readiness:** `HOLD — verification pending` (`OQ-014`)

No playable Unity project or build exists in this repository yet. Host-side checks on the design data pass (Python standard library only):

```powershell
python tools/validate_scenes.py
python tools/economy_sim.py
python tools/validate_package.py
```

- Scene validator: **10/10 sample scenes PASS**, all negative fixtures rejected
- Economy simulator: **PASS** — 10,000 playthroughs × 3 cohorts, 0 negative balances, 0 blocked story runs
- Package validator: **PASS — 0 errors** (saved in `tools/validation_result.txt`)
- Asset prompt coverage: **363 generated prompts / 176 source-only rows / 0 missing**

These are design-data/tooling checks, **not** Unity runtime tests. EditMode/PlayMode, hardware/Deck performance, save fault injection, 100-run repeatability, accessibility audit and 5-player playtests remain HOLD.

## Repository layout

```text
.docs/gameplan/          Design and implementation package (master doc, sections, registers, scene data, asset-engine)
tools/                   Reproducible generators, rule model, scene validator, economy simulator, package validator
README.md                This file
.gitignore               Ignore rules for Unity/OS/Python/IDE scratch files
```

## Next step

Build the Unity 6 LTS **2.5D greybox prototype** (`E-01` "The Street That Wasn't" + adapted `E-04` "The Drowned Gallery" with the Bench, two camera slots, Recoil/Rewind/Seal and 14 `TEMP-ASSET` placeholders) and run the **5-player Round 1 playtest** described in `test-notes.md` §5 to move Gate 4 from `HOLD`.
