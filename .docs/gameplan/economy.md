# Progression and Economy — Camera Collector: The World Through Another Lens

Version 1.0 · Owner: Game designer · Currency: **Loose Parts (`CUR-01`)** only. All rewards are earned by first-time play; no currency is bought, timed, randomised or wagered (`DEC-004`, `DEC-012`).

## 1. Progression goals and player choices

Camera Collector is a **premium single-player story**: all 12 story Exposures, 4 Echo Studies and both endings are included in the purchase. Progression has two layers:

1. **Story mastery (mandatory, free):** sealing story Exposures grants fixed **story modules** (`FRM-02`, `FRM-03`, 5 lens cores, 3 shutters, 4 films, 4 filters, 5 spliced pairs, First Camera) on the authored unlock schedule. No currency is required. Story modules are permanent and can be rebuilt freely at the Bench.
2. **Optional comfort and ownership (Loose Parts):** optional **comfort modules** (small convenience bonuses) and six purely cosmetic **workshop restorations** are bought with Loose Parts earned from play. Neither is required to finish the story, reach either ending, or solve any Fixation. A player who never spends a single Loose Part still completes 100% of story content.

**Player choices:** which two (or three with `MOD-THIRD`) camera builds to carry; whether to spend Loose Parts on a comfort module or a workshop restoration; whether to hunt optional Echo Prints and Echo Studies before sealing; and whether to replay the other ending. No choice is irreversible in a way that blocks content, and no purchase uses real money.

## 2. Currency / resource table

| Currency ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|
| `CUR-01` | Loose Parts | Optional comfort modules and cosmetic workshop restorations; visible proof of curiosity | Story first clear (`20` each, 12 = `240`); required Fixations (`3` each, 36 = `108`); optional Echo Prints (`6` each, 12 = `72`); Echo Studies (`15` each, 4 = `60`) | Comfort modules `MOD-WIDE`, `MOD-REST`, `MOD-SOFT`, `MOD-THIRD` (`45` each = `180`); Restorations `COS-01`–`COS-06` (`50` each = `300`) | `0` | `9999` | Ownership and completion (Heuristic: ownership; Research: autonomy). Spending is optional and transparent, so it never creates regret or pressure. |

**No other currency, energy, stamina, premium token, loot box, random reward or boost exists.** Real-money purchases inside the game: `N/A — premium one-time purchase only`.

## 3. Full-game balance

Total obtainable: **`480` Loose Parts** (guaranteed story path `348`; optional maximum `132`). Total sinks: **`480`**. A completionist who earns every optional part can buy every optional item and finish at exactly `0`; a player who buys nothing finishes with `348` to `480` and completes the story identically.

| Unit | Guaranteed earn (first clear + 3 Fixations) | Optional earn (Echo Print / Study) | Cumulative guaranteed | Cumulative maximum | Optional sink available from start | Notes |
|---|---|---|---|---|---|---|
| Start | `0` | `0` | `0` | `0` | 10 items, `480` total | All purchases optional; starter build complete. |
| `E-01` | `20 + 9 = 29` | `6` | `29` | `35` | Modules/restorations visible in Hub | Tutorial; no expectation to spend. |
| `E-02` | `29` | `6` | `58` | `70` | Same | Comfort-first player can buy first module (`45`) here. |
| `E-03` | `29` | `6` | `87` | `105` | Same | Q1 complete; Reflection parts earned free. |
| `E-04` | `29` | `6` | `116` | `140` | Same | Optional spend never affects access. |
| `E-05` | `29` | `6` | `145` | `175` | Same | — |
| `E-06` | `29` | `6` | `174` | `210` | Same | Q2 complete; Macro parts earned free. |
| `E-07` | `29` | `6` | `203` | `245` | Same | Relief unit. |
| `E-08` | `29` | `6` | `232` | `280` | Same | — |
| `E-09` | `29` | `6` | `261` | `315` | Same | Q3 complete; Motion parts earned free. |
| `E-10` | `29` | `6` | `290` | `350` | Same | — |
| `E-11` | `29` | `6` | `319` | `385` | Same | First Camera blueprint earned free. |
| `E-12` | `29` | `6` | `348` | `420` | Same | Story complete with `0` spent; all story modules earned. |
| `X-01` Pigeon Post | `0` (study) | `15` | `348` | `435` | Same | Optional Relax study. |
| `X-02` Bathhouse Echo | `0` (study) | `15` | `348` | `450` | Same | Optional Bonus study. |
| `X-03` Tiny Parade | `0` (study) | `15` | `348` | `465` | Same | Optional Relax study. |
| `X-04` Terminus Rehearsal | `0` (study) | `15` | `348` | `480` | Same | Optional Bonus study; collector reaches `480` earned. |

**Pacing checks:**

- **No forced grind:** there is no repeatable reward source; every reward is a one-time authored milestone. The player never grinds a scene for currency.
- **No soft lock or negative balance:** story modules unlock from story seals, never from Loose Parts. The ledger rejects any purchase that would make the balance negative; no purchase can disable or block a scene.
- **No dead-end:** a player who spends early on any combination can still complete the story; optional items remain optional. After all 16 units the maximum balance is `0` only if every optional item was bought; no future content depends on having unspent parts.
- **Collector's outcome:** 4 comfort modules (`4 × 45 = 180`) + 6 restorations (`6 × 50 = 300`) = `480`; collector ends at `0` and owns `10/10` optional items.
- **Saver's outcome:** spend nothing; ends between `348` and `480`, with all story content and both endings available.
- **Optional-spender path:** `N/A — no real-money spender exists`. The in-game "comfort-first" cohort is a player who prefers convenience modules before cosmetics; it completes the story identically.
- **Endowed progress / visible next reward:** the Bench shows the next story module slot as a clearly labelled "earned by sealing `E-NN`" silhouette (no currency bar, no fake urgency); the Hub shows one upcoming restoration silhouette after `E-04` and one mid-game showcase restoration (`COS-03` Photo Wall) to fight the middle slump. The initial starter camera is a complete, functional build, so the player begins with capability rather than an empty bar.
- **Whole-game span:** launch content ends at `E-12`; there are no levels 17–30 and no post-launch currency sinks (`ASM-026`).

## 4. Unlock schedule

**Narrative days are illustrative of elapsed play, not gates.** Nothing is locked by a real-world clock, streak or appointment.

| Unlock ID | Feature / world / character / mode | Unlock condition | Exact level or currency cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNL-01` | Starter Field Camera (`FRM-01`, `LNS-TIME`, `SHT-LEAF`, `FILM-SILVER`, `FLT-NEUTRAL`) | New game | `0` | In hand at `E-01` start | Immediate competence |
| `UNL-02` | Rangefinder, Amber Filter, Long-Exposure Shutter | Seal `E-01` | `0` | Crate silhouette + text "Seal The Street That Wasn't" | Next-step clarity |
| `UNL-03` | Polarizer | Seal `E-02` | `0` | Bench slot silhouette | Visible progress |
| `UNL-04` | Reflection lens, Focal-Plane shutter, Color Film, Cyan Filter | Seal `E-03` | `0` | Quarter-complete card + bench reveal | Quarter milestone |
| `UNL-05` | Spectral lens, Panchromatic Film | Seal `E-04` | `0` | Bench slot silhouette | Progression |
| `UNL-06` | Studio View frame, spliced pair Then/Here (`OBJ-012` Splicer) | Seal `E-05` | `0` | Quarter card + splicer tutorial | Mastery expansion |
| `UNL-07` | Macro lens, Ortho Film | Seal `E-06` | `0` | Quarter-complete card + bench reveal | New world toy |
| `UNL-08` | Spliced pair Small Visitors | Seal `E-07` | `0` | Bench pair slot silhouette | Anticipation |
| `UNL-09` | Motion lens, spliced pair Tick-Tock | Seal `E-08` | `0` | Bench pair slot silhouette | Mastery |
| `UNL-10` | Spliced pair Mirror Move | Seal `E-09` | `0` | Quarter-complete card | New Quarter readiness |
| `UNL-11` | Spliced pair Afterimage | Seal `E-10` | `0` | Bench pair slot silhouette | Mastery |
| `UNL-12` | First Camera blueprint (`FIRST`) | Seal `E-11` | `0` | Pedestal silhouette + "Assemble at the bench" | Climax capability |
| `UNL-13` | Echo Studies `X-01`–`X-04` | `X-01` after `E-02`; `X-02` after `E-06`; `X-03` after `E-09`; `X-04` after `E-11` | `0` | Map node marked "Optional study — no story gate" | Autonomy |
| `UNL-14` | `MOD-WIDE` Wide Bellows | Bought from Bench with Loose Parts | `45` | Exact preview: "+1 m Reach. Optional." | Autonomy |
| `UNL-15` | `MOD-REST` Steady Rest | Bought with Loose Parts | `45` | Exact preview: "-0.1 s exposure time (minimum 0.3 s). Optional." | Autonomy |
| `UNL-16` | `MOD-SOFT` Soft-Focus Ring | Bought with Loose Parts | `45` | Exact preview: "+1 Clarity when film and filter both miss the condition. Optional." | Autonomy |
| `UNL-17` | `MOD-THIRD` Third Clip | Bought with Loose Parts | `45` | Exact preview: "Adds a third prepared camera slot. Optional." | Autonomy |
| `UNL-18` | `COS-01` Darkroom Lamp | Bought from Restorations | `50` | Preview image + "Cosmetic only" | Ownership |
| `UNL-19` | `COS-02` Plant Shelf | Bought from Restorations | `50` | Preview image + "Cosmetic only" | Ownership |
| `UNL-20` | `COS-03` Photo Wall | Bought from Restorations | `50` | Preview image + "Cosmetic only" | Ownership |
| `UNL-21` | `COS-04` Kettle Corner | Bought from Restorations | `50` | Preview image + "Cosmetic only" | Ownership |
| `UNL-22` | `COS-05` Window Awning | Bought from Restorations | `50` | Preview image + "Cosmetic only" | Ownership |
| `UNL-23` | `COS-06` Gramophone Shelf | Bought from Restorations | `50` | Preview image + "Cosmetic only" | Ownership |
| `UNL-24` | Post-game Revisit Last Frame + other ending | Complete either ending | `0` | Hub map node "Revisit Last Frame" | Agency, replay |

**Day 1 (first 60–90 min):** `E-01`, `E-02` and likely `E-03`; `UNL-02`–`UNL-04`; first comfort module affordable after `E-02` (`58` minimum if the `E-01` Echo Print is found). **Day 7 (about 4–5 h):** Q1–Q2 complete, `UNL-05`–`UNL-07`, optional `X-01`/`X-02`, one or two restorations, all four comfort modules affordable by `E-06` for a consistent player. **Day 30 (post-game):** all 12 story Exposures and 4 Echo Studies complete, both endings available, all 16 Album cards, collector has `10/10` optional items and `0` balance; saver has `348–480` and identical story access. These are pacing illustrations, not timed unlocks.

## 5. Upgrades, collection and restoration tree

### 5.1 Optional comfort modules (Loose Parts)

| Module ID | Name | Cost | Exact effect | Prerequisite | Max level | Time to earn (guaranteed) | Visible world change | Trade-off / choice |
|---|---|---|---|---|---|---|---|---|
| `MOD-WIDE` | Wide Bellows | `45` | `+1 m` Reach on all non-First builds | None | 1 | By `E-02` (`58` min after `E-02`) | Bellows visibly extend on the camera preview | Costs the price of a restoration; never increases Clarity or speed. |
| `MOD-REST` | Steady Rest | `45` | `-0.1 s` exposure time, floor `0.3 s` | None | 1 | By `E-02` | Small brass chest brace on the rig | Helps tight windows only; never adds Reach/Clarity. |
| `MOD-SOFT` | Soft-Focus Ring | `45` | `+1` Clarity only when both Film and Filter miss the current condition | None | 1 | By `E-03` | A soft bloom ring around the lens | Does nothing when a film/filter already matches; rewards generalist builds. |
| `MOD-THIRD` | Third Clip | `45` | Adds camera slot C; cycles A → B → C | None | 1 | By `E-03` | Third camera clip on Nico's satchel | Convenience only; no new lens or power. |

### 5.2 Cosmetic workshop restorations (Loose Parts; no gameplay effect)

| Restoration ID | Name | Cost | Visible change | Prerequisite | Max level |
|---|---|---|---|---|---|
| `COS-01` | Darkroom Lamp | `50` | Warm red safelight over the developing tray; ambience layer adds a soft hum | None | 1 |
| `COS-02` | Plant Shelf | `50` | Trailing plants and a small brass watering can above the bench | None | 1 |
| `COS-03` | Photo Wall | `50` | Cork rail with pinned Album prints of completed Exposures | None | 1 |
| `COS-04` | Kettle Corner | `50` | Enamel kettle, two chipped mugs and a slow steam wisp | None | 1 |
| `COS-05` | Window Awning | `50` | Striped teal-and-cream awning over the rainy window; rain sound softens | None | 1 |
| `COS-06` | Gramophone Shelf | `50` | Small horn gramophone that plays a 6 s workshop melody when inspected | None | 1 |

Every comfort module and restoration purchase shows a confirm with exact effect, cost, remaining balance and a clear "Cosmetic only — no gameplay effect" or "Optional comfort" label. No upgrade has levels beyond 1, so there is no upgrade treadmill. No item is sold for real money; none changes story access, difficulty gating or the ending.

### 5.3 Collection

- **Album:** 12 story Keeper Print cards (`ALB-001`–`ALB-012`), 4 Echo Study cards (`ALB-013`–`ALB-016`) and 2 ending cards (`ALB-END-A`, `ALB-END-B`). `ALB-001`–`ALB-012` are granted on Seal; Echo cards on Study completion; ending cards when each ending is seen. Replaying a sealed scene can update a card's image but gives no duplicate.
- **Journal:** 40 story beats, 4 mystery-box answers, 12 Present Ledger entries (one per story scene). No missable pages.
- **Progress display:** counts like "Album 7 / 16" without percent-complete pressure badges on the main menu; no "streak" or "daily".

## 6. Anti-exploit and integrity

| Case | Rule |
|---|---|
| Device clock changed forward/backward | `N/A — no timer, streak, daily reward, energy or offline earning exists`; nothing in the economy reads the device clock. |
| Double reward prevention | Every grant uses a stable idempotency key: `first_clear:<scene>`, `fixation:<FIX>`, `echo:<ECH>`, `study:<X>`, `module:<MOD>`, `cosmetic:<COS>`, `ending:<A|B>`. Replays and repeated confirms see the key and return the same result without granting again. |
| Negative balance | `Purchase` checks `balance >= cost` inside the ledger transaction; if false it returns `InsufficientFunds`, buys nothing and emits no negative deltas. Overflow cap `9999` clamps and logs a QA warning. |
| Offline / interrupted claim | Rewards are computed only on the Seal/complete confirm, applied in memory and saved atomically; if the save fails, `SCR-ERROR-01` shows Retry; the unsealed state remains, and on a later seal the idempotency key prevents a double grant. |
| App killed during claim | Save writes to temp then replaces primary with `.bak`; on reload, either the pre-claim or post-claim save exists; keys ensure consistency. |
| Save tampering | No DRM and no real-money value; a checksum detects accidental corruption, and out-of-range values are clamped on load (`balance`, owned sets, unlocks derived from sealed scenes). Unknown IDs are ignored and logged locally. |
| Dominant strategy / inflation | No repeatable income; comfort modules cannot substitute for story layers; there are no consumables, no random rewards, no player-to-player economy. The maximum wallet equals total optional sinks (`480`). |
| Reward preview mismatch | Every purchase preview states exact cost and effect; the receipt repeats the same numbers; no item's effect is larger or smaller than preview. |

**Economy simulator:** `tools/economy_sim.py` simulates **10,000 playthroughs per cohort** (30,000 runs total, seeds `20261230`–`20261232`) over the authored reward and price tables. Full output is in `tools/economy_sim_result.json`.

| Cohort | Runs | Behaviour | Story completion | Negative balance runs | Blocked story runs | Ending balance min / median / max | Items owned (of 10) | Result |
|---|---|---|---|---|---|---|---|---|
| `saver` | 10,000 | Buys nothing; optional Echo Print chance 30%, study chance 50% | 100% | 0 | 0 | `348 / 399 / 462` | `0` | PASS |
| `comfort-first` | 10,000 | Buys modules then cosmetics when affordable; Echo 65%, study 70% | 100% | 0 | 0 | `0 / 23 / 49` | `7–10`, median `9` | PASS |
| `collector` | 10,000 | Buys all modules and cosmetics; Echo 100%, study 100% | 100% | 0 | 0 | `0 / 0 / 0` | `10` | PASS |

**Pass criteria and result:** `max_earn == sinks == 480` (PASS); zero negative balances (PASS); 100% story completion (PASS); zero blocked story runs (PASS); collector owns all 10 optional items and ends at `0` (PASS); saver spends `0` and ends with at least `348` (PASS); overall **PASS**. The simulator is a host-side design-data check; Unity EditMode ledger tests and human pacing review remain required (`Gate 4`/`Gate 6` HOLD).

## 7. Psych rationale and evidence strength

| Progression mechanic | Need served | Principle | Evidence strength | Application |
|---|---|---|---|---|
| Story module unlocks | Competence, curiosity | Goal gradient, visible next unlock | Limited / Heuristic | Every scene lists the module it will earn; each unlock opens a new build option directly usable in the next scene. |
| Free rebuilding and two camera slots | Autonomy, creativity | Self-determination | Research | No cost to experiment; the player can pause to Bench without losing scene state. |
| Optional comfort modules | Autonomy, ownership | Ownership, meaningful choice | Heuristic | Small, clearly described conveniences; none required; price comparable to a cosmetic so it is a real preference choice. |
| Cosmetic restorations | Ownership, calm | Ownership, visible progress | Heuristic | Hub visibly accumulates personal touches; no stat changes, so no pay-to-win or dominance. |
| Echo Prints and Studies | Curiosity, completion | Collection, self-set goals | Heuristic | Optional, no story gates, replayable, and capped so they cannot become a grind. |
| Present Ledger / Recoil | Meaning, agency | Consequence, narrative transportation | Limited / Heuristic | Sealing makes authored changes permanent until replay; the Ledger records them honestly and never shames. |
| No streak/daily energy | Autonomy, calm | Self-determination | Research | Nothing punishes absence; the game is finite and can be stopped at every Exposure boundary. |

## 8. Acceptance criteria and compliance note

- [x] Every currency, source and sink has an ID, an exact number and a linked test (`TC-ECO-*` in `test-notes.md`).
- [x] Whole-game balance table covers all 16 launch units; no missing late-game band; optional items total `480` earned / `480` sunk; guaranteed story earn is `348`.
- [x] Zero-spend story completion is proven by the table and simulator; all 12 story Exposures and both endings require `0` Loose Parts.
- [x] Negative balances, duplicate claims, interrupted claims, save tampering and clock manipulation are handled; timers/daily systems are `N/A` with reason.
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 as illustrative pacing; nothing is time-gated.
- [x] Simulator runs 10,000 playthroughs per cohort (saver, comfort-first, collector) with pass criteria and PASS result in `tools/economy_sim_result.json`.
- [x] Every progression mechanic has a Psych Rationale with evidence strength.
- [x] No rule creates paid randomness, gambling, pay-to-win, paywall, fake urgency, guilt or purchase prompts; there are no real-money products.

Compliance note: this file owns currency, balance, unlocks, optional modules/restorations and economy integrity. Module statistics live in `mechanics.md`; scene rewards in `levels.md`; the Hub/shop-like screen design in `screens-and-ui.md`; tests in `test-notes.md`; legal/privacy statements in `release-legal.md`.
