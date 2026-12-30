# Ethics Audit — Camera Collector: The World Through Another Lens

Version 1.0 · Audit type: **Standard full audit** (`references/ethics.md`) · Date: 2026-12-30 · Audit owner: Design lead / producer · Scope: all 15 MECHs, 28 screens, rewards, story, workshop economy, store copy, absent features (ads, IAP, retention, notifications, analytics) and accessibility. Result at design: **56 PASS, 0 FIX, 0 open**. Release-candidate re-audit on the final build and final store copy is **HOLD** until a build exists (`OQ-014`); no launch is claimed by this document.

## 1. Thank You Test

**Question:** *Would the player be glad tomorrow that they played and that they spent what they spent?*

**Answer (design intent, to validate in playtests):** **YES, by design.** The player leaves with cameras they built, a hidden city they revealed, authored Recoils they chose to seal, a warm story about memory and letting go, two respectful endings they can both see from one purchase, and no pressure, ads, purchases, streaks or shame. The $19.99 base purchase includes the complete 12-Exposure story, four studies, both endings and every optional item; there is nothing left to buy and nothing taken away for being away. Validation: Round 1/2 and soft-launch tester questions "Would you be glad tomorrow that you played? Why?" — results `HOLD`.

## 2. Audit rows (`ETH-001`–`ETH-056`)

Each row checks the authoritative rule in `references/ethics.md` (and the named owning file); evidence is concrete. `N/A` in a feature cell means the feature does not exist, documented so nothing is silently omitted.

| Audit ID | Feature (ID) | Question ID | Result | Evidence | Fix owner and date | Re-audit result |
|---|---|---|---|---|---|---|
| `ETH-001` | Story module unlocks (free, by Seal) | `EQ-01` | PASS | All 5 lenses, 3 Frames (First Camera included), 3 shutters, 4 films, 4 filters and 5 pairs unlock only by sealing story Exposures or building First Camera at the Bench; `economy.md` §4, `levels.md` unlock schedule; no purchase or chance. | — | Design PASS; RC HOLD |
| `ETH-002` | Loose Parts ledger (`CUR-01`) | `EQ-01` | PASS | Earned by first clears (`20`), Fixations (`3`), Echo Prints (`6`), Echo Studies (`15`); fixed authored rewards, no randomness, no repeatable farm; `economy.md` §2–3; simulator 10,000 runs x 3 cohorts PASS. | — | Design PASS; RC HOLD |
| `ETH-003` | Reward map (`DM-001`–`DM-032`) | `EQ-01` | PASS | All rewards come from skill, discovery or play; every "Skill-based surprise" is authored insight/recoil, none tied to payment or chance; `reward-map.md` §2–3. | — | Design PASS; RC HOLD |
| `ETH-004` | Random rewards / loot / spins | `EQ-01` | PASS | No loot boxes, gacha, card packs, paid spins, random drops or variable-value rewards exist in data or design; `economy.md` §6, `mechanics.md` §5. | — | Design PASS; RC HOLD |
| `ETH-005` | All UI, VFX and store visuals | `EQ-02` | PASS | No slot, reels, jackpot, coin-burst, betting or multiplier visual language; palette and prompts avoid gambling imagery (`art-assets.md` §1/§4, `asset-engine.md` avoid lists, `AST-STORE-*`). | — | Design PASS; RC HOLD |
| `ETH-006` | Bench, rewards and workshop | `EQ-02` | PASS | Restorations are labelled "Cosmetic only — no gameplay effect"; comfort modules show exact optional deltas; no chance-based or payment-tied multiplier; `screens-and-ui.md` `SCR-RESTORE-01`, `economy.md` §5. | — | Design PASS; RC HOLD |
| `ETH-007` | Countdowns / scarcity / urgency | `EQ-03` | PASS | No real-time timers for offers, no "last chance", no expiring rewards or content; all nodes stay open; `economy.md` §4, `screens-and-ui.md` §1; Timing windows are gameplay skill windows, not offers. | — | Design PASS; RC HOLD |
| `ETH-008` | Reward previews (Briefing, Complete, restoration cards) | `EQ-03` | PASS | Briefing previews max `+35` (29 guaranteed + 6 optional Echo Print); Complete reports exact split; replay states "Rewards already claimed on first seal"; restoration receipts repeat exact cost/effect; `SCR-BRIEF-01`, `SCR-COMPLETE-01`, `SCR-RESTORE-01`. | — | Design PASS; RC HOLD |
| `ETH-009` | Workshop prices and availability | `EQ-03` | PASS | Comfort modules `45`, restorations `50`; no discounts, countdowns or limited availability; all items remain available until bought; totals balance 480/480; `economy.md` §5. | — | Design PASS; RC HOLD |
| `ETH-010` | Core puzzle fairness (`MECH-003`–`005`, `MECH-009`–`010`) | `EQ-04` | PASS | All checks use the same deterministic rule model/validated solution (`tools/game_rules.py`, `validate_scenes.py` 10/10); live diagnostics name the unmet condition; no difficulty spike sells help because nothing is sold; `mechanics.md` §3.2, `screens-and-ui.md` `SCR-VIEW-01`. | — | Design PASS; RC HOLD |
| `ETH-011` | Hints and assists (`MECH-013`) | `EQ-04` | PASS | Three-tier hints are free and unlimited; Focus Assist (+0.3 s) and Hold-Free are free accessibility aids; no paid advantage; `mechanics.md` §7, `DEC-023`. | — | Design PASS; RC HOLD |
| `ETH-012` | Comfort modules (`MOD-WIDE`, `MOD-REST`, `MOD-SOFT`, `MOD-THIRD`) | `EQ-04` | PASS | Optional convenience only, never required, no new layer, no real-money price, no dominance (each trades cost/limited effect); story completable with none and with 0 spent; `economy.md` §5.1. | — | Design PASS; RC HOLD |
| `ETH-013` | Free / zero-spend completion | `EQ-05` | PASS | 12 story Exposures, 36 Fixations and both endings need `0` Loose Parts; story modules unlock from Seals; saver cohort ends 348–462 with 0 spent and 100% completion (`economy_sim_result.json`); `economy.md` §3. | — | Design PASS; RC HOLD |
| `ETH-014` | Echo Prints and Echo Studies (`X-01`–`X-04`) | `EQ-05` | PASS | All optional, no story/ending/module gate; missable nothing permanently; replayable from Map; each says "Optional study — no story gate"; `levels.md` §1, `SCR-MAP-01`. | — | Design PASS; RC HOLD |
| `ETH-015` | Base purchase contents | `EQ-05` | PASS | USD 19.99 base includes full story, both endings, 4 studies, all comfort modules/restorations (earned by play), Album, no DLC or future-purchase gate; `release-legal.md` §3, `POL-004`. | — | Design PASS; RC HOLD |
| `ETH-016` | Narrative copy (`STB-001`–`040`, `CH-01`–`05`) | `EQ-06` | PASS | Warm, family-friendly 10+; no character begs, scolds, guilt-trips or blames the player; absence is never mentioned; the Erasure is a phenomenon, not a punishing voice; `narrative.md` §4. | — | Design PASS; RC HOLD |
| `ETH-017` | Soft Print and failure copy (`DM-006`, `SCR-PRINT-01`) | `EQ-06` | PASS | Neutral copy "Soft Print — nothing lost"; diagnostic names rule + next step; no red shame flash, no harsh fail sound, no "you failed"; `mechanics.md` §8, `screens-and-ui.md` `SCR-PRINT-01`; forbidden-phrase scan planned. | — | Design PASS; RC HOLD |
| `ETH-018` | Absence / return messaging | `EQ-06` | PASS | No daily/streak/return notifications or "we missed you" copy; Hub shows current state neutrally; `mechanics.md` §1; `retention.md` absent. | — | Design PASS; RC HOLD |
| `ETH-019` | Store copy and metadata | `EQ-06` | PASS | No guaranteed engagement, retention, revenue, "endless" or addiction claims; counts/features match build; "two complete endings" and no "best ending"; `release-legal.md` §3. | — | Design PASS; legal/RC HOLD |
| `ETH-020` | Streaks, energy, daily rewards, missed-day penalty | `EQ-07` | PASS | `N/A — feature absent`; no daily loop, streak, energy, timers or offline earnings; nothing reads the device clock; `economy.md` §6, `technical-plan.md` §4; absence is intentional (`DEC-017`). | — | Design PASS; RC HOLD |
| `ETH-021` | Exposure Complete (`SCR-COMPLETE-01`) | `EQ-08` | PASS | Every seal ends in a summary with exact counts, Recoil ledger, autosave and clear Return/Next/Album buttons; a two-line beat closes the story; next node teaser is gentle, no timer; `screens-and-ui.md`. | — | Design PASS; RC HOLD |
| `ETH-022` | Pause, Hub, Album, Journal, Ending stopping points | `EQ-08` | PASS | Pause→Quit to Hub saves checkpoint; Hub, Bench, Album and Journal are safe stops; ending has a final card and Return to Workshop; every screen has Back; `screens-and-ui.md` §1/§3. | — | Design PASS; RC HOLD |
| `ETH-023` | Autosave and resume | `EQ-08` | PASS | Save after Seal settlement, capture/checkpoint, unlock, purchase, beat seen, setting change; `SCR-COMPLETE-01` and Hub always safe; atomic save tests planned; `technical-plan.md` §4. | — | Design PASS; RC HOLD |
| `ETH-024` | Near-miss / diagnostic feedback (`SYS-004`, `SYS-011`) | `EQ-09` | PASS | Diagnostics show exact numeric rule gap from the same rule service; "Clarity 2/3" only when true; no chance/paid outcome has near-miss; Soft Print feedback is skill-based; `mechanics.md` §3.2/§8. | — | Design PASS; RC HOLD |
| `ETH-025` | Hint auto-offer (`DM-027`) | `EQ-09` | PASS | Appears at most once per Fixation per attempt after 3 Soft Prints or 6 minutes without a resolve, optional, non-modal, dismissible, can be turned off; never repeats on an unfairly tuned level; `mechanics.md` §7. | — | Design PASS; RC HOLD |
| `ETH-026` | Reward value / preview relation | `EQ-09` | PASS | No "almost there" reward claims on any chance-based or paid outcome (none exist); reward previews match delivery; `reward-map.md` §3. | — | Design PASS; RC HOLD |
| `ETH-027` | Gameplay, Bench, Viewfinder and all screens | `EQ-10` | PASS | No purchase UI, store, IAP, ad or currency pack exists anywhere in the 28 screens; Loose Parts are not sold; `screens-and-ui.md` §1/§2, `economy.md` §2. | — | Design PASS; RC HOLD |
| `ETH-028` | Tutorial flows (`E-01`–`E-10` prompts) | `EQ-10` | PASS | Tutorial prompts teach one idea; no purchase or ad prompt in any tutorial unit (`mechanics.md` §6); Tutorial = Off/Always supported. | — | Design PASS; RC HOLD |
| `ETH-029` | Soft Print, retry and Soft Print offer | `EQ-10` | PASS | `SCR-PRINT-01` offers Try Again/Rewind/Continue only; no purchase prompt; hint offer is free Field Notes; no shop link; `mechanics.md` §8. | — | Design PASS; RC HOLD |
| `ETH-030` | Ads system | `EQ-11` | PASS | `N/A — no ads system exists`; no ads SDK, ad placement, banner, interstitial or rewarded video; `module-activation.md`, `screens-and-ui.md` §1. | — | Design PASS; RC HOLD |
| `ETH-031` | Ad placement rules | `EQ-11` | PASS | `N/A — no placements`; `monetization.md` and `ad-placement` records are intentionally absent; no ad offers/popups. | — | Design PASS; RC HOLD |
| `ETH-032` | Tutorial ad-free/ad-free first session | `EQ-12` | PASS | `N/A for ads — none exist`; tutorial also has no purchase/rate/consent popups; first launch shows Boot→Menu only; `screens-and-ui.md` §3. | — | Design PASS; RC HOLD |
| `ETH-033` | Lose screen | `EQ-13` | PASS | `N/A — no lose screen exists`; Soft Print alternative has Try Again primary, free Rewind secondary, no ad/purchase; `SCR-PRINT-01`. | — | Design PASS; RC HOLD |
| `ETH-034` | Rewarded continue-after-fail | `EQ-14` | PASS | `N/A — no rewarded continue exists`; retries are free/unlimited; no ad network or purchase. | — | Design PASS; RC HOLD |
| `ETH-035` | Hints | `EQ-15` | PASS | Hints are free and unlimited (`CTRL-10`), never sold, never prompted during play except the quiet free offer after repeated Soft Prints; no shop convenience; `mechanics.md` §7. | — | Design PASS; RC HOLD |
| `ETH-036` | Core loop needs (`MECH-001`–`008`) | `EQ-16` | PASS | Serves curiosity and competence: readable hidden Fixations, build stats, framing, focus, authored reveal and closure; no punishment fantasy; `profile.md` Needs Profile, `mechanics.md` §9. | — | Design PASS; RC HOLD |
| `ETH-037` | Workshop and choices (`MECH-002`, `006`, `007`, `012`) | `EQ-16` | PASS | Serves autonomy: free rebuilds, two/three slots, Bench-from-Pause, unlimited Rewind before Seal, optional modules/restorations and both endings replayable; no forced spend; `mechanics.md` §3/§7. | — | Design PASS; RC HOLD |
| `ETH-038` | Characters and world (`CH-01`–`05`, story beats) | `EQ-16` | PASS | Serves relatedness: Nico/Mira/Pell/Lamplighter/Elias are kind, specific relationships; the small city and guests are treated as neighbors, not exhibits; `narrative.md` §2/§4. | — | Design PASS; RC HOLD |
| `ETH-039` | Pacing and tone | `EQ-16` | PASS | Serves calm: no fail state, no combat, no timed pressure in exploration, quiet music, tactile feedback, Soft Print comfort; challenge is optional/replayable; `mechanics.md` §1/§8, `animation-audio.md` §4. | — | Design PASS; RC HOLD |
| `ETH-040` | Notifications and return prompts | `EQ-17` | PASS | `N/A — no notifications, push, email or re-engagement prompts exist`; no opt-in flow needed; `module-activation.md` N/A. | — | Design PASS; RC HOLD |
| `ETH-041` | Audience and children protection | `EQ-18` | PASS | Ages 10+ family-friendly; no ads, purchases, chat, social pressure, external links, UGC, data collection or gambling; one-time price only; `profile.md` Audience, `release-legal.md` §5.2–5.4. | — | Design PASS; RC HOLD |
| `ETH-042` | Story/art age appropriateness | `EQ-18` | PASS | No violence, gore, horror, scary faces, adult content or manipulative characters; erased guests are friendly/wistful; missing grandparent handled gently; `art-assets.md` §1, `narrative.md` §1/§2. | — | Design PASS; RC HOLD |
| `ETH-043` | Parent gate / external links / purchase controls | `EQ-18` | PASS | `N/A — no purchases, external links, chat or data collection inside the game`, so no gate is triggered; store page is external to the game; `screens-and-ui.md` §1. | — | Design PASS; RC HOLD |
| `ETH-044` | Sound-off accessibility (`A11Y-03`, `A11Y-04`) | `EQ-19` | PASS | Whole game playable with audio off via visual focus ring, tag check, shutter card, print diagnostics, captions and substitute table; `animation-audio.md` §5.1, `accessibility-localization.md` `A11Y-03`/`04`; test planned. | — | Design PASS; RC HOLD |
| `ETH-045` | Reduced motion and photosensitivity (`A11Y-05`, `A11Y-11`) | `EQ-19` | PASS | Reduced-motion toggle removes shake/parallax/confetti/bounce/flash travel; FX and Step 4/5 comply with ≤3 flashes/s and no full-screen white flash; `screens-and-ui.md` §3, `reward-map.md` §1; frame review planned. | — | Design PASS; RC HOLD |
| `ETH-046` | Colourblind, high contrast and text size (`A11Y-01`, `A11Y-02`, `A11Y-06`, `A11Y-10`) | `EQ-19` | PASS | Measured contrast pairs, shape/icon/pattern backups for every layer/tag/state, colourblind-safe palette toggle, High Contrast mode, 150% text; `screens-and-ui.md` §5/§6, `accessibility-localization.md`. | — | Design PASS; RC HOLD |
| `ETH-047` | Keyboard, gamepad and screen-reader access (`A11Y-07`–`09`, `A11Y-18`) | `EQ-19` | PASS | Full keyboard-only and gamepad-only flows, remapping, visible 4 px focus ring, logical order, 48 px pointer targets, screen-reader labels/announcements; `accessibility-localization.md`, `screens-and-ui.md` §7. | — | Design PASS; RC HOLD |
| `ETH-048` | Timing and reticle assistance (`A11Y-14`, `A11Y-15`) | `EQ-19` | PASS | Free Focus Assist (+0.3 s), Hold-Free two-tap focus, reticle sensitivity slider; no score/ending/reward penalty; `mechanics.md` §7, `accessibility-localization.md`. | — | Design PASS; RC HOLD |
| `ETH-049` | Analytics / consent | `EQ-20` | PASS | `N/A — no analytics, telemetry, crash upload or personal-data collection at runtime`; no consent flow is required or shown; privacy notice states this; `technical-plan.md` §2 N/A system, `release-legal.md` §5.3. | — | Design PASS; RC HOLD |
| `ETH-050` | Accounts, network, cloud and data sharing | `EQ-20` | PASS | Offline single-player; no accounts, cloud saves, network permissions, third-party SDKs or sharing; local files only; `technical-plan.md` §2/§4. | — | Design PASS; RC HOLD |
| `ETH-051` | Local QA logs | `EQ-20` | PASS | Release builds log locally at Warning and never upload; QA logs optional/local, no PII, used only with tester consent; `technical-plan.md` §9, `release-legal.md` §5.3. | — | Design PASS; RC HOLD |
| `ETH-052` | Thank You Test — core reveal loop | `EQ-21` | PASS | Design intent: player builds a camera, frames a hidden layer, sees a place resolve and an authored present change; skill-based wonder, no payment/chance; validated in Round 1/2 (HOLD). | — | Design PASS; RC HOLD |
| `ETH-053` | Thank You Test — workshop and economy | `EQ-21` | PASS | Free rebuilding, zero-spend completion, optional items clearly labelled, exact receipts, no FOMO; player keeps what they chose to buy/build and is never upsold; `economy.md` §6. | — | Design PASS; RC HOLD |
| `ETH-054` | Thank You Test — story and endings | `EQ-21` | PASS | Both endings are complete, warm and replayable from one purchase; no "best" ending; the player's own prints appear in the Photo Wall; `narrative.md` §7. | — | Design PASS; RC HOLD |
| `ETH-055` | Thank You Test — full product and price | `EQ-21` | PASS | Complete finite premium game at USD 19.99 base: 12 story Exposures + 4 studies + both endings + all accessories earnable; no microtransactions, ads or season pass; `release-legal.md` §3/§5.4. | — | Design PASS; RC HOLD |
| `ETH-056` | Absent manipulative systems (ads, IAP, daily, notifications, loot, live ops) | `EQ-21` | PASS | All absent by `DEC-004`, `DEC-017`; no dark patterns, fake urgency, guilt, pay-to-win or data sale; module activation records N/A with reasons; the player can stop at every Exposure boundary. | — | Design PASS; RC HOLD |

## 3. Check coverage summary

| Question ID | Check | Rows | Status |
|---|---|---|---|
| `EQ-01` | Skill/time/discovery rewards, never payment or pure luck | `ETH-001`–`004` | 4/4 PASS |
| `EQ-02` | No gambling look-alike | `ETH-005`–`006` | 2/2 PASS |
| `EQ-03` | Real/fair urgency, truthful previews | `ETH-007`–`009` | 3/3 PASS |
| `EQ-04` | Fair difficulty, no pay-to-win spike | `ETH-010`–`012` | 3/3 PASS |
| `EQ-05` | Free/zero-spend completion | `ETH-013`–`015` | 3/3 PASS |
| `EQ-06` | No guilt/shame/scolding/over-promising | `ETH-016`–`019` | 4/4 PASS |
| `EQ-07` | Missing day only small recoverable bonus / streaks | `ETH-020` | 1/1 PASS (N/A justified) |
| `EQ-08` | Clear stopping point at level/session end | `ETH-021`–`023` | 3/3 PASS |
| `EQ-09` | Truthful skill-based near-miss, never chance/paid | `ETH-024`–`026` | 3/3 PASS |
| `EQ-10` | No purchase prompts in play/tutorial/failure | `ETH-027`–`029` | 3/3 PASS |
| `EQ-11` | Ads opt-in or natural break within caps | `ETH-030`–`031` | 2/2 PASS (N/A justified) |
| `EQ-12` | Tutorial free of all ads | `ETH-032` | 1/1 PASS (N/A justified) |
| `EQ-13` | Lose screen no ad/purchase, Retry primary | `ETH-033` | 1/1 PASS (N/A justified) |
| `EQ-14` | Rewarded continue optional/secondary/capped | `ETH-034` | 1/1 PASS (N/A justified) |
| `EQ-15` | Paid hints optional shop only | `ETH-035` | 1/1 PASS (N/A justified) |
| `EQ-16` | Mechanic satisfies a need rather than frustrates | `ETH-036`–`039` | 4/4 PASS |
| `EQ-17` | Notifications opt-in, rare, useful, no shame | `ETH-040` | 1/1 PASS (N/A justified) |
| `EQ-18` | Child protection from spending/data/social pressure | `ETH-041`–`043` | 3/3 PASS |
| `EQ-19` | Sound-off, reduced motion, colourblind, photosensitivity complete | `ETH-044`–`048` | 5/5 PASS (execution HOLD) |
| `EQ-20` | Ads/analytics consent, reject as easy as accept | `ETH-049`–`051` | 3/3 PASS (N/A justified) |
| `EQ-21` | Thank You Test | `ETH-052`–`056` | 5/5 PASS (playtest validation HOLD) |
| **Total** | | **56 rows** | **56 PASS, 0 FIX, 0 open** |

## 4. Absent-feature rationale and re-audit triggers

- **Absent by design:** ads, rewarded video, interstitials, banners, IAP, subscriptions, loot/paid randomness, daily rewards, streaks, energy, notifications, remote events, accounts, cloud saves, telemetry, consent screens, parent gates, external links and rate prompts. Each is not an omission: the product is a premium offline single-player game with local saves (`DEC-004`, `DEC-017`), and the absence is recorded in `module-activation.md`, `deliverable-manifest.md`, `screens-and-ui.md` §1 and this audit. Adding any of them requires a new `DEC`, module activation, policy/POL entry, privacy review, store disclosure, accessibility review and a fresh full ethics audit before implementation.
- **Re-audit triggers:** every change to a mechanic, reward, price, screen, copy, economy item, store page text, accessibility default, save/recovery path, rating questionnaire or policy; release-candidate build; any playtest Thank You Test failure; any policy/privacy complaint. Re-audit owner: design lead + producer + legal reviewer; results recorded in this table with a new row/ID or updated evidence.
- **Open at handoff:** no open FIX at design. Execution evidence (build, playtest, final store copy, external accessibility review, legal/privacy sign-off) is `HOLD` under `OQ-004`, `OQ-009`, `OQ-010`, `OQ-011`, `OQ-014`. Launch is not claimed.

## 5. Acceptance criteria and compliance note

- [x] Every row in the audit is PASS at design; 0 open FIX; 56 rows cover every active mechanic, screen family, reward, story beat, workshop/economy item, store copy and absent feature family.
- [x] All `EQ-01`–`EQ-21` are covered at least once (see §3).
- [x] Evidence is concrete (file/section, copy text, counts, rule values, test references), not "looks fine".
- [x] Absent systems (`EQ-07`, `EQ-11`–`EQ-15` parts, `EQ-17`, `EQ-20`) are explicitly documented with reasons and linked to the N/A module records; no feature is silently omitted.
- [x] The Thank You Test is answered for each feature family and scheduled for playtest validation.
- [x] Release-candidate re-audit, playtest Thank You Test and final legal/privacy confirmation are explicitly **HOLD**; no launch is claimed without them.

Compliance note: this file owns the ethics audit against `references/ethics.md`. Feature rules live in `mechanics.md`, `reward-map.md`, `economy.md`, `narrative.md`, `screens-and-ui.md`, `accessibility-localization.md`, `release-legal.md`; absence records live in `module-activation.md`; open items live in `registers/open-questions.md` and `registers/risk-register.md`.
