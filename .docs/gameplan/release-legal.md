# Release, Legal and Production — Camera Collector: The World Through Another Lens

Version 1.0 · Owner: Producer / legal reviewer · Preset: **Standard** (checklist-level release package) · Date: 2026-12-30 · Platform: Windows 10/11 via Steam, Steam Deck Verified target · Business model: premium one-time purchase, USD 19.99 base (`ASM-003`, `DEC-004`), no ads, no IAP, no telemetry, no accounts, no live operations.

## 1. Policy register summary

All platform rules used by this package are owned by `registers/policy-register.md` (`POL-001`–`POL-012`, checked 2026-12-30, next review 2027-03-31). Summary:

| POL IDs | Area | Conservative value used at design | Verification status |
|---|---|---|---|
| `POL-001`, `POL-002`, `POL-005` | Steam store assets, page accuracy, AI disclosure | Plan at/above current documented store sizes; verify in Steamworks at submission; store copy matches build; provenance kept and AI disclosure answered truthfully | URL reachable; final store submission pending |
| `POL-003` | Steam Deck Verified | 1280x800 16:10 readable UI, full gamepad play, no launcher friction, 60 FPS target / 30 FPS floor, build <= 2.6 GB | URL reachable; device verification pending |
| `POL-004` | Steam refunds / completeness | Full 12-Exposure story, 4 studies, both endings and all optional items included at purchase; no future-purchase gating | URL reachable; review at beta |
| `POL-006`, `POL-007`, `POL-008` | ESRB / PEGI / IARC | Prepare **ESRB E10+** and **PEGI 7**, no violence/language/gambling/online; final questionnaire at beta; IARC only if required | ESRB/PEGI reachable; IARC check returned no response — browser check before submission |
| `POL-009`, `POL-010`, `POL-011` | GDPR / COPPA / CCPA-CPRA | No personal data collected, stored by the developer, sold or shared at runtime; privacy notice states this and gives a contact route | GDPR reachable; FTC returned 403 and CCPA returned no response to automated check — browser/legal check before launch |
| `POL-012` | WCAG 2.2 AA | 4.5:1 normal text, 3:1 large/essential UI, visible focus, no keyboard trap, 150% text, reduced motion, <=3 flashes/s | URL reachable; accessibility pass pending |

Any change to platform limits, price, age rating, privacy or store assets updates the policy row, affected requirement and test, and adds a `DEC` entry. No policy row is treated as a legal opinion.

## 2. Production plan and scope

### 2.1 MVP scope and cut list

**MVP / vertical-slice scope (first playable, about 20–30 min):** `E-01` The Street That Wasn't and adapted `E-04` The Drowned Gallery with the Bench overlay, Field/Rangefinder frames, Time/Reflection lenses, Leaf/Focal/Long shutters, Silver/Color films, Neutral/Amber/Cyan/Polar filters, a spliced pair preview, two camera slots, 60 Hz rule service, Viewfinder, Soft/Keeper Prints, Rewind/Reset, Recoil settlement, Seal, Exposure Complete, simple Hub/Map, Save/Load (1 slot for prototype, 3 slots for launch), Settings with reduced motion, sound off, Focus Assist, Hold-Free, 14 `TEMP-ASSET` placeholders. Success = `Gate 4` 5-player test criteria.

**Launch scope:** 4 Quarters, 12 story Exposures, 4 optional Echo Studies, 1 Workshop Hub, 25 modular camera assets, 22 world objects, 5 lens layers + 5 spliced pairs + First Camera, 40 two-line story beats, 4 mystery boxes, 2 complete endings + replay of the other, Album (16 cards + 2 ending cards), Journal/Present Ledger, 4 comfort modules + 6 cosmetic restorations, 3 local save slots, 28 screens/overlays, 178 animations, 148 SFX variant files, 14 music files/stems, mouse+keyboard and gamepad full support, accessibility baseline, English-only keyed strings.

**Cut list (in order, if schedule or budget slips; each cut needs a `DEC` and traceability/test update):** (1) optional Echo Studies `X-03`, `X-04` (never story-gating); (2) cosmetic restorations `COS-05`, `COS-06` (optional); (3) comfort modules `MOD-SOFT`, `MOD-THIRD` (optional); (4) preview video storyboard polish; (5) secondary ornament in Hub restorations; (6) English store-page extra lifestyle art. **Never cut:** the 12-Exposure main path, both endings, no-fail Rewind, free hints, Bench/stat parity, save integrity, accessibility baseline (sound-off, reduced motion, contrast, 150% text, keyboard/gamepad), the Recoil/Seal contract, or ethics/legal checks.

**Post-launch backlog (not committed; `ASM-026`):** (1) optional bug/accessibility patch; (2) optional extra Echo Study or Album print set, only after a new `DEC`, budget and tests; (3) optional localisation pack (new languages). No live-ops events, daily puzzles, season passes or purchases. Launch content is complete without any update.

### 2.2 Definition of done

- **Feature:** requirement IDs, rule/edge cases, implementation in the right assembly, automated tests for domain logic, PlayMode test for flow, accessibility check, no P0/P1 defects, traceability updated.
- **Level:** validates against `exposure-scene/1`; 3 Fixations/3 beats/Echo Print for story (2–3 Fixations/no beats/no Echo Print for study); replay KEEPER; hint Plan equals validated solution; human play check; no `TEMP-ASSET` in staging; time within 40% of target; recorded evidence.
- **Screen:** all listed states/elements/asset IDs, Back/debounce/focus loss verified, 150% text and six-resolution layout pass, keyboard/gamepad/pointer reachable, contrast and non-colour checks pass, no dead ends.
- **Asset:** contract fields complete, prompt/source provenance recorded, imported and inspected in target camera/Canvas, acceptance check passed, licence registered, naming/atlas/compression applied, placeholder replaced.
- **Build:** reproducible CI build, package validator + scene validator + EditMode/PlayMode tests pass, no open P0/P1, save/corrupt/migration tests pass, performance budgets meet on minimum PC and Deck, ethics audit all PASS at RC, policy/store assets ready, checksum recorded.

### 2.3 Roles and responsibilities (RACI-style; 6–7 people, `ASM-014`)

| Role | Responsibilities | Deliverables | Approval authority |
|---|---|---|---|
| Producer / product owner | Scope, schedule, budget, policy/store submission, risk register, release go/no-go | Plan, milestone reviews, store page, sign-off | Release, scope cuts, price, store metadata |
| Game designer / narrative designer | Camera grammar, scenes, beats, economy, tutorial, playtest synthesis | `mechanics`, `levels`, `narrative`, `economy`, `reward-map`, scene JSON | Design rules and content sign-off |
| Tech lead / Unity developer (domain + tools) | Pure-C# rule model, save, content validator, replay, CI, Bench/Viewfinder parity | `technical-plan`, `CC.Domain`, tools, tests | Architecture, engine/package versions, build gate |
| Unity developer (presentation + UI) | World presentation, camera, UI screens, input, animation/feedback/audio integration | UI prefabs, screens, PlayMode flows, device fixes | Presentation implementation |
| 3D / 2D art & UI designer | Art direction, environments, characters, camera parts, UI tokens, Album/store art, prompt pack human finish | `art-assets`, `screens-and-ui`, asset register, final art | Visual quality, palette, accessibility contrast of art |
| Audio designer / composer (contract) | Score, stems, SFX, ambience, mix, loudness, haptics map | `animation-audio` audio section, WAV/OGG assets | Audio identity and loudness |
| QA lead / accessibility lead | Test plan, test cases, device matrix, playtests, accessibility audit, release smoke | `test-notes`, test evidence, accessibility report | Pass/fail evidence, accessibility sign-off |
| Legal / privacy reviewer (contract) | Policy register, privacy notice, licence register, IP/trademark check, rating questionnaire | `release-legal`, policy/licence records, advice | Legal/privacy sign-off (advice, not a guarantee) |

### 2.4 Milestones (all durations `ASM`)

| Milestone | Target window | Deliverables | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 — Prototype spec & paper check | Week 1 (2 days for paper/technical spike) | This Standard package, 10 sample scene JSONs, validator/economy sim, prototype protocol | Package validator passes; design baseline questions visible | User brief, skill references |
| M1 — Unity greybox prototype | Weeks 1–4 | `E-01` + adapted `E-04`, Bench overlay, 14 `TEMP-ASSET`, rule service, save stub, prototype build | 5-player Round 1 meets Gate 4 thresholds; zero crashes/P0; build under 100 ms input feedback | M0, Unity project bootstrap (`OQ-003`), playtest recruitment |
| M2 — Design baseline sign-off | Week 5 | Updated design from prototype evidence, asset/audio kit contracts, accessibility test plan | P0/P1 design gaps closed; baseline signed by producer/design/tech/QA; any scope change via `DEC` | M1 result, budget/team confirmation |
| M3 — Vertical slice | Weeks 6–10 | `E-01`, `E-04`, `E-06` slice with final-style kit, Hub, Bench, Map, Save 3 slots, Settings, key accessibility toggles | All slice tests pass; 60 FPS on minimum PC; content validator/replay pass; placeholder count 0 in slice | M2, art/audio kits, Unity tech baseline |
| M4 — Content production | Weeks 11–28 | All 12 story Exposures, 4 studies, 40 beats, 25 modules, 22 objects, audio, UI, Album/Journal, endings | Every unit validates/replays; 2 content playtests; every screen passes layout/a11y matrix; no open P0/P1 | M3, content pipeline, art/audio throughput |
| M5 — Beta / Round 2 playtest | Weeks 29–34 | Feature-complete beta, store capsules/screenshots, privacy/notice, final rating questionnaire prep, accessibility audit | 5–8 player Round 2 passes; 100% requirements tested; 30-min soak; corrupt-save/migration; external a11y review scheduled/completed | M4, QA device matrix, legal review |
| M6 — Soft launch | Weeks 35–38 (2–4 weeks `ASM`) | Limited-market Steam page/build (or closed beta if no soft-launch markets chosen), support/FAQ ready | Decision gates in §4 met; no P0/P1; rollback depot prepared | M5, store setup, `OQ-002` markets |
| M7 — Launch | Week 39–40 | 1.0 build, all store metadata/languages (English), privacy notice, credits/licences, final ethics re-audit | Release gate `Gate 6` evidence complete; zero open P0/P1; all ETH PASS at RC | M6, policy re-check |
| M8 — Post-launch 90 days | Weeks 41–53 | Hotfixes, tuning patch, accessibility/localisation patch, retrospective | Review response within 3 business days (`ASM`); no regression in ethics/accessibility; metrics reviewed against gates | M7 |

### 2.5 Budget and cost assumptions (`ASM`; verify with vendors)

| Cost line | Assumption | Estimate (USD) |
|---|---|---|
| Team time | ~6.5 FTE blended over ~11 months = ~71 person-months; blended in-house/contract rate ~USD 3,400–4,200/person-month | 240,000–300,000 |
| Contract audio | Original score (9 cues / 14 files), 148 SFX variant files, mixing/mastering, one revision pass | 18,000–28,000 (within/adjacent to team line; confirm not double-counted) |
| Art/UI production | Human finish of 201 visual assets, 3D modular kit, animation/setup, store art | Included in team time; external overflow 10,000–20,000 if needed |
| Software/tools | Unity seats (existing), Git LFS, font licences USD 0 (OFL), audio meters/tools | 2,000–5,000 |
| QA devices | One Steam Deck, one minimum-spec Windows PC, one mid PC | 1,800–3,000 (capital equipment; may be existing) |
| Store/legal | Steam Direct fee, legal review, trademark search, rating questionnaires, privacy notice | 2,500–6,000 |
| Contingency | 10–15% of cash costs | 25,000–40,000 |
| **Total launch budget assumption** | Excludes founder salaries not drawn and marketing spend | **USD 220,000–300,000 cash** (`ASM-014`, `ASM-025`) |

Marketing/trailer production, paid user acquisition and localisation beyond English are outside the v1.0 budget. No revenue, wishlist, retention or review-score guarantee is made.

**Build-start gate:** design baseline signed at M2, P0/P1 design gaps closed, prototype pass criteria agreed, budget/team confirmed. Any scope change after sign-off goes to the Decision Log, triggers re-review of affected requirements/tests and requires producer approval.

### 2.6 Risk summary (full detail in `registers/risk-register.md`, 18 active risks)

| RSK ID | Risk | Likelihood | Impact | Mitigation owner / early warning |
|---|---|---|---|---|
| `RSK-001` | Camera builder becomes stat spreadsheet / icon matching; reveal not fun | Medium | High | Prototype M1 tests understanding and "building" language; designer simplifies presentation |
| `RSK-002` | Recoil feels punitive or arbitrary | Medium | High | Authored, reversible before Seal, never blocks; Present Ledger explains; Round 1/2 asks what it felt like |
| `RSK-003` | Viewfinder composite + rule diagnostics miss 60 FPS on Deck/min PC | Medium | High | Pure rule model, pooled VFX, budgets in `technical-plan` §6; profile at M3/M4 |
| `RSK-004` | Spliced pairs/conditions confuse players | Medium | Medium | One idea per scene, bench preview, diagnostics; hints from validated solution; playtests |
| `RSK-005` | Deterministic rule drift between tools, bench and runtime | Low–Medium | High | Shared `game_rules.py` reference + EditMode parity tests + CI replay |
| `RSK-006` | Difficulty spikes / unfair Fixations | Medium | Medium | Sawtooth curve, margins, focus assist, free rewind; Round 2 time/success |
| `RSK-007` | Tutorial overload or skipped learning | Medium | Medium | One idea per scene, short prompt, skip/replay; comprehension questions |
| `RSK-008` | Scope too large (16 units, 25 modules, 40 beats) | Medium–High | High | Cut list, vertical slice gate, production-rate tracking; cut optional units first |
| `RSK-009` | Save corruption or lost sealed progress | Low–Medium | High | Atomic write/backup/CRC/migration; fault injection tests; error recovery UI |
| `RSK-010` | Art/audio production slower than planned | Medium | High | Prompt pack + modular kits, human finish plan, 20% art buffer, cut optional restorations |
| `RSK-011` | Accessibility/localisation defects | Medium | Medium–High | Measurable A11Y rules, early toggles, external review, 150% layout matrix |
| `RSK-012` | Platform policy change or store rejection | Low–Medium | Medium | Policy register + re-check at store page/beta/launch; conservative values |
| `RSK-013` | Name/trademark similarity or rating surprise | Medium | Medium–High | IP clearance before M2; rating questionnaire at beta; rename plan if needed |
| `RSK-014` | No telemetry limits difficulty tuning | Medium | Medium | Moderated playtests, local QA logs in QA builds, store reviews/support feedback |
| `RSK-015` | Performance/soak leak on Deck | Medium | Medium | 30-minute soak, no per-frame allocation, Addressables unload, profiler gates |
| `RSK-016` | Scope creep into live ops/daily systems | Low | Medium | `DEC-004`/`DEC-017` no live ops; any change via `DEC` and budget |
| `RSK-017` | Story beats feel intrusive or confusing | Low–Medium | Medium | Skip always visible, two lines max, journal replay, Round 2 feedback |
| `RSK-018` | Original prompt/asset provenance dispute or missing licence | Low | High | No third-party assets; licence register; human-finish provenance; OFL fonts; policy `POL-005` |

## 3. Store and launch assets

**Checklist by platform (exact dimensions verified in Steamworks at submission; verify current platform policy):**

| Platform | App icon | Feature / cover image | Screenshots | Video | Short / long description | Keywords / category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Windows / Steam | `AST-STORE-001` 512x512 icon; additional Steam client/library sizes derived from the same master in the store template | `AST-STORE-003` main capsule master 1232x706; `AST-STORE-004` library capsule master 600x900; `AST-STORE-002` logo lockup 1600x900. Small/header/hero crops are resized/laid out from these masters in Steamworks; no extra generated asset is claimed. | 5 screenshots `AST-STORE-005`–`009`, 1920x1080 landscape; captions overlaid by store template, not baked; real gameplay replaced from build before release | 20–25 s preview (`AST-STORE-010` storyboard); final capture/edit by producer | Steam short description (<=300 chars; verify limit) + long description, feature bullets, What's New template, keywords, "Adventure / Puzzle / Photography" category; no guaranteed claims | Keywords: photography adventure, camera crafting, mystery, cozy, 2.5D, exploration, story-rich; category verify current Steam taxonomy | Target ESRB E10+ / PEGI 7; questionnaire at beta; content survey complete | Complete content survey (including AI disclosure `POL-005`), data safety/privacy URL, no in-game purchases, no ads, no network; full store asset dimensions verified in Steamworks |

**Complete store asset list (also covered in `asset-engine.md` Batch B):**

| File / asset ID | Dimensions | Format | Size limit | Locale variants | Owner |
|---|---|---|---|---|---|
| `AST-STORE-001` App Icon | 512x512 | PNG | <= 1 MB (verify) | None (symbol only) | Art director |
| `AST-STORE-002` Logo Lockup | 1600x900 | PNG with alpha | <= 3 MB (verify) | Wordmark/localised text supplied separately in store template; no baked text in image | Art director |
| `AST-STORE-003` Main Capsule | 1232x706 | PNG, no alpha | <= 3 MB (verify) | English caption overlay in template; future locales reuse image | Art director |
| `AST-STORE-004` Library Capsule | 600x900 | PNG, no alpha | <= 2 MB (verify) | Same master; captions avoided in image | Art director |
| `AST-STORE-005`–`009` Screenshots 01–05 | 1920x1080 | PNG | <= 4 MB each (verify) | Captions overlaid per locale in template | Producer / QA |
| `AST-STORE-010` Preview Storyboard | 1920x1080 | PNG contact sheet; final MP4 1920x1080 30 fps 20–25 s | <= 100 MB video (verify) | Music/motif no words; subtitles added in store captions | Producer / audio |
| Store copy documents | Markdown/CSV in store kit | Text | Steam limits verified at submission | English at launch | Producer |

**Store copy (English source; factual, no guarantees):**

- **Title:** Camera Collector — The World Through Another Lens
- **Short description (245 characters):** *"Repair your grandfather's strange cameras, photograph the forgotten layers of your city, and decide what every developed print changes in the present. A cozy 2.5D photography adventure about memory, tiny hidden worlds, and what we choose to keep."*
- **Long description (source):**
  *"Nico inherits a dusty camera workshop and one impossible photograph. The street in the picture is not the street outside: a bakery doorway stands where a shutter is bolted shut. His grandfather's cameras can photograph what the world has forgotten — a bakery at half-past six, guests still sitting by a drained pool, a tiny city living inside the workshop boiler, a train that left at nine.*
  *Build cameras from frames, lens cores, shutters, film and filters. Each Fixation asks for a layer, a clear enough image and the right moment; each Keeper Print reveals a hidden place and changes one detail in the present. Rewind freely before you seal an Exposure. Once sealed, the change stays.*
  *Explore four Quarters, meet the last members of The Last Exposure, follow the clues Elias left behind and build the First Camera. At Meridian Station you will choose whether to bring him back — even if that exposes the whole world to what erased him — or leave the last print unfinished.*
  *Camera Collector is a complete, offline single-player adventure: 12 story Exposures, 4 optional Echo Studies, two endings, no fail states, no timers, no ads and no in-game purchases. Play at your own pace with full mouse-and-keyboard or gamepad support, sound-off play, reduced motion, high-contrast and 150% text options."*
- **Feature bullets:** 12 handcrafted 2.5D Exposures across four Quarters; five hidden layers (Time, Reflection, Spectral, Macro, Motion) and five spliced pairs; a modular camera bench with 25 parts and a First Camera; every Keeper Print changes the present and is recorded in the Present Ledger; free rewind, free hints, no fail; 40 short story beats and two complete endings; 4 optional Echo Studies and 16 Album cards; original score and tactile camera sound; full keyboard/mouse and gamepad, sound-off, reduced-motion, high-contrast, 150% text, free Focus Assist; no ads, no in-game purchases, no telemetry.
- **What's New template:** *"Patch 1.0.x — [one-line fix]. Fixed: [issue]. Improved: [accessibility/performance]. No new purchases or ads. Thank you for playing."*
- **Keywords/category:** Adventure, Puzzle, Exploration, Photography, Story-Rich, Cozy, 2.5D, Single-Player; category "Adventure" (verify current taxonomy).
- **Competitor differentiation:** not a combat game or a photo-mode add-on; the camera is both a crafting bench and the only puzzle verb, and every reveal has a visible authored cost in the present. No competitor names, no copied assets, no "like [game]" claims.
- **Trademark/similarity summary:** preliminary wording check only; formal trademark/name search and similarity review are **HOLD** (`OQ-001`, `RSK-013`); no guarantee of availability.
- **Ethics rule 15 check:** no promise of addiction, retention, revenue, "endless content", "hundreds of hours" or "best ending"; counts and features match the design.

**Preview video storyboard (20–25 s; hook in first 3 s; `AST-STORE-010` contact sheet is the visual plan):**

| Time | Visual | On-screen text (captions, not baked) | Audio / music | Purpose |
|---|---|---|---|---|
| 0–3 s | Rainy street; Nico raises camera; viewfinder closes on a blank wall | "Some things cannot be seen." | Quiet rain, one focus tick, tag-lock click | Hook and tone; no gore/action |
| 3–7 s | Bench: lens and frame/ shutter/ film/filter slot together; Recoil Clarity/Time pips change | "Build the camera that can see them." | Tactile brass clicks; `MUS-001-A` enters | Show crafting identity |
| 7–12 s | Viewfinder frames two tags; bakery door develops; present shutter sign becomes painted loaf sign | "Every photograph reveals. Every print changes something." | Focus ring to shutter to `SFX-RWD-003`; 200 ms dip | Prove core reveal + Recoil with real gameplay |
| 12–17 s | Quick cuts: tiny brass city on boiler, spectral guests by pool, ghost train at Platform Nine | "Four hidden Quarters. One missing grandfather." | Quarter motifs crossfade; gentle bell | Scope and wonder; no fake UI |
| 17–21 s | First Camera assembly, two equal choice cards, Elias portrait print | "Two endings. You choose what to keep." | `MUS-008`/`009` soft phrase | Story stakes and agency |
| 21–25 s | Logo + "Out now on Steam" template, no price claim | "Camera Collector — The World Through Another Lens" | Warm final chord; no vocals | Title memory, truthful call to action |

**Screenshot plan (real gameplay captures only, no misleading scenes):**

| Order | Asset | What it proves | Caption overlay (template, English source) |
|---|---|---|---|
| 1 | `AST-STORE-005` | Core hook: viewfinder + revealed bakery doorway + diagnostic strip | "Frame the forgotten layer." |
| 2 | `AST-STORE-006` | Camera Bench with modular parts and 3 clear stats | "Build the right camera for the shot." |
| 3 | `AST-STORE-007` | Pocket Foundry Macro world and tiny city | "Discover a city inside the boiler." |
| 4 | `AST-STORE-008` | Tideglass pool reflection + Lamplighter | "Some guests were never forgotten — only unseen." |
| 5 | `AST-STORE-009` | Meridian Station, First Camera print + two clocks | "Decide what your last photograph changes." |

**Store-asset prompts** follow `asset-engine.md` Batch B; screenshots must be recreated from the actual build, replacing the concept compositions before submission. App icon, capsule and store text contain no misleading gameplay, fake UI, gambling imagery or guaranteed-claim copy.

## 4. Soft launch and launch/update checklist

**Soft launch (Standard checklist; 2–4 weeks `ASM`, markets/scope chosen by producer — `OQ-002`):** limited-market Steam page and/or closed beta with 20–40 external testers (beyond the 5-player rounds), two accessibility/low-skill testers included. Because v1.0 has **no in-game telemetry**, decision evidence comes from moderated playtests, opt-in tester surveys, Steam store page aggregate visits/wishlists, public review text and support tickets; no personal data is collected inside the game.

| Decision gate (`ASM`, reviewed by producer + QA + designer) | Proceed | Tune | Fix / Stop |
|---|---|---|---|
| Crash-free playtest sessions | >=99% and zero open P0 | 97–98.9% or one P1 | <97% or any P0/P1 save/blocker |
| Tutorial unit `E-01` comprehension (5-player Round 2 and beta sample) | >=4/5 unaided | 3/5 | <=2/5 |
| Median enjoyment / fairness (1–5) | >=4 / >=4 | 3.5–3.9 | <3.5 |
| Round 2 first-try success on Medium/Hard within curve | Within ±15 points of targets | ±16–25 points | >25 points off or unfair spotlight |
| Review sentiment (if public reviews exist at soft launch) | >=70% positive and no recurring accessibility/save complaint | 55–69% or one recurring fixable complaint | <55% or safety/privacy/policy complaint |
| Accessibility critical items (sound-off, reduced motion, contrast, 150% text, keyboard/gamepad) | All pass | 1–2 minor items with owner/date | Any P0/P1 accessibility failure |
| Support response readiness | FAQ + response owner ready; reviews answered within 3 business days | Queue <= 5 business days | Unanswered critical issue |

If a gate is "Fix/Stop", the launch date moves until the fix passes a re-test with at least 3 new or returning testers; decisions go to the Decision Log.

**Launch/update checklist (owner: producer unless stated):** all store assets in every launch language/platform format (`AST-STORE-001`–`010` + derived template sizes; English); privacy notice URL live; no terms/EULA required beyond Steam standard unless legal advises; data safety/content survey complete; ESRB E10+/PEGI 7 questionnaires submitted; store copy accurate and ethics-compliant; credits/licences in build and store; soft-launch/playtest gates recorded with evidence; final package validator, scene validator, EditMode/PlayMode, soak, save fault and accessibility evidence attached; previous Steam depot build retained for rollback; support FAQ and response owner ready; final Ethics Audit all PASS at RC; policy register re-checked; build tagged 1.0.0 and archived with SHA-256.

**90-day post-launch plan (Standard checklist; rollback = re-promote prior Steam build; no remote kill switch because offline):**

| Window | Focus | Actions | Rollback / kill switch | Review |
|---|---|---|---|---|
| Weeks 1–2 | Stabilise | Monitor Steam reviews, support tickets and community reports; hotfix P0/P1 within 72 h; no feature changes | Prior depot build re-promoted if a hotfix regresses | Daily triage; producer sign-off |
| Weeks 3–4 | Tune from evidence | Tune clearly unfair windows/Clarity only from playtest/review evidence; update data re-validated/replayed; publish patch notes | Keep prior content bundle; scene manifest disables a changed scene ID while preserving save flags | Before/after tests of affected scenes |
| Weeks 5–8 | First patch | Accessibility/localisation/quality fixes; optional store-page copy clarity; no paid content | Roll back bad patch to previous depot | Regression smoke + validator |
| Weeks 9–12 | Second patch + review | Balance/comfort improvements if evidence supports; retrospective against quality gates, review sentiment, support trends; decide whether any optional content update is worth a new `DEC` | Rollback plan documented for any patch; no live events | Written retrospective; owner: producer |

Review response within 3 business days (`ASM`); no seasonal/FOMO events, no manipulation, no guaranteed metrics. Any content update needs its own requirements, tests, ethics re-audit, policy check and budget before starting.

## 5. Legal, privacy and compliance

### 5.1 Ethics and policy summary

The Ethics Audit (`ethics-audit.md`) covers `EQ-01`–`EQ-21` with all rows PASS at design and zero open FIX; release-candidate re-audit is `HOLD` until the build exists. No paid randomness, gambling look-alike, fake urgency, pay-to-win, paywall, guilt/shame copy, purchase prompt, ad, manipulative notification or unconsented data collection exists. Compliance sign-off owner: producer/legal reviewer; release sign-off remains HOLD (§8).

### 5.2 Age rating and content descriptors

- **Target audience:** 10+ family-friendly (`ASM-004`); not child-directed advertising; no ads, purchases, external links, chat or UGC in-game.
- **Rating preparation:** ESRB **E10+ (Everyone 10+)** and PEGI **7** conservatively planned; no violence, blood, language, sexual content, drugs, gambling, alcohol or online interaction. Mild fantasy themes involve a missing grandparent, a city forgetting places/people, translucent friendly figures and a bittersweet choice; no jump scares or horror imagery. Final questionnaires are completed at beta; descriptors are whatever the final questionnaire assigns (`HOLD`, `OQ-010`).
- **Parent/age gate:** `N/A — no purchases, external links, data collection or online features inside the game`. A static privacy notice and support route are on the store page.

### 5.3 Privacy policy outline and data inventory

**Outline:** what is collected (nothing by the developer); local save files and settings on the player's device; why (to save progress/settings); how long (until the player deletes slots or uninstalls); rights (access/deletion via local files; contact route for questions); children (no data collected from any player, including children); changes (notice updated with patches); no third parties receive data; contact route configured by producer on the store/support page before launch (OQ, not a placeholder email). Because v1.0 has no analytics, telemetry, crash upload, accounts, cloud save, ads, IAP or external links, no consent flow is needed; the notice states this plainly. Regional requirements to verify with counsel: GDPR, UK GDPR, CCPA/CPRA, COPPA, platform privacy/data-safety rules (`POL-009`–`011`; verify current policy).

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Local save slot JSON (`slot1–3.json`, `.bak`) | Save progress, unlocks, settings-independent game state | Yes for save/continue; game is playable without creating an account | Local storage on player's device; no developer collection | Player's device only | No one; never uploaded or shared | Until slot delete, overwrite or uninstall | Delete Slot in game, or uninstall/remove `AppData/LocalLow/...` folder | No consent needed (not transmitted); no analytics/ads consent UI | No personal data collected from children; no account/age data |
| Global settings JSON (`settings.json`, `.bak`) | Persist volume, accessibility, controls, tutorial preference | Yes for settings; defaults if absent | Local storage only | Player's device only | No one | Until uninstall/reset settings | Reset Settings in game or uninstall | None | No personal data; same for all ages |
| Local sanitized QA log (QA builds only; disabled in release by default) | Diagnose bugs during testing/playtests | No — optional local file | QA/legitimate testing only with tester consent; never uploaded | QA tester device | No one | Until test end/delete | Delete log file | Separate tester consent form outside game | No minor recording without guardian consent; notes stored without personal data |
| Platform purchase/ownership records (Steam) | Verify purchase/refund/ownership | Platform-managed, not collected by game | Platform contract | Steam | Valve only | Per Steam policy | Per Steam account tools | N/A | Per Steam policy; game has no purchase UI |
| No accounts, email, location, contacts, microphone, camera, photos, UGC, chat, telemetry, ads ID or device fingerprint | — | N/A | — | N/A | None | N/A | N/A | None | No collection |

**Deletion/retention:** the game has no server and keeps no player data; deleting a save slot or uninstalling removes local files; `.bak` is replaced/removed with slots; no developer-held backup exists. **Children's data:** none collected; no behavioural advertising; no social features; no external links.

### 5.4 Ad and IAP disclosures

**No ads and no in-game purchases exist.** The game is a premium one-time purchase (base USD 19.99 `ASM-003`, store controls final price and taxes). No loot boxes, paid randomness, DLC, subscription, season pass or boosters; all 12 Exposures, 4 studies, both endings, comfort modules, restorations and Album cards are included in the base purchase and earned by play. Store page and FAQ state "No in-game purchases. No ads. No telemetry." Refunds/support follow Steam's policy and the support route in §5.6. If a future product changes this, a new `DEC`, store disclosures, age/privacy review and ethics audit are required before work starts.

### 5.5 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Fraunces (font) | Undercase Type / Google Fonts (`AST-FONT-001`) | Font | SIL Open Font License 1.1 | Yes | No (OFL notice kept) | Yes (embedding permitted) | https://fonts.google.com/specimen/Fraunces | 2026-12-30 |
| `LIC-002` | Atkinson Hyperlegible (font) | Braille Institute / Google Fonts (`AST-FONT-002`) | Font | SIL Open Font License 1.1 | Yes | No (OFL notice kept) | Yes (embedding permitted) | https://fonts.google.com/specimen/Atkinson+Hyperlegible | 2026-12-30 |
| `LIC-003` | Unity 6 LTS Editor / Player | Unity Technologies | Engine/tool | Unity Companion License / Unity Terms | Yes, under seat and licence terms | Per Unity terms | Per Unity terms | https://unity.com/legal/terms-of-service | 2026-12-30 |
| `LIC-004` | Universal Render Pipeline (URP) | Unity Technologies | Code package | Unity Companion License | Yes | No | Per Unity terms | https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@latest | 2026-12-30 |
| `LIC-005` | Input System | Unity Technologies | Code package | Unity Companion License | Yes | No | Per Unity terms | https://docs.unity3d.com/Packages/com.unity.inputsystem@latest | 2026-12-30 |
| `LIC-006` | TextMeshPro / Unity UI | Unity Technologies | Code package | Unity Companion License | Yes | No | Per Unity terms | https://docs.unity3d.com/Packages/com.unity.ugui@latest | 2026-12-30 |
| `LIC-007` | Unity Localization | Unity Technologies | Code package | Unity Companion License | Yes | No | Per Unity terms | https://docs.unity3d.com/Packages/com.unity.localization@latest | 2026-12-30 |
| `LIC-008` | Addressables | Unity Technologies | Code package | Unity Companion License | Yes | No | Per Unity terms | https://docs.unity3d.com/Packages/com.unity.addressables@latest | 2026-12-30 |
| `LIC-009` | Cinemachine | Unity Technologies | Code package | Unity Companion License | Yes | No | Per Unity terms | https://docs.unity3d.com/Packages/com.unity.cinemachine@latest | 2026-12-30 |
| `LIC-010` | Unity Test Framework | Unity Technologies | Code package | Unity Companion License | Yes | No | Per Unity terms | https://docs.unity3d.com/Packages/com.unity.test-framework@latest | 2026-12-30 |
| `LIC-011` | Git LFS | GitHub / Git LFS contributors | Tool | MIT (verify repository copy) | Yes | Licence notice kept | N/A | https://github.com/git-lfs/git-lfs/blob/main/LICENSE | 2026-12-30 |
| `LIC-012` | WaterWheel `unity-publishing-pipeline` (configured later) | WaterWheelSite | Tooling | Org-owned; no LICENSE file found on 2026-12-30 — written ownership permission required before import | Internal use subject to owner confirmation | Per owner | Per owner | `gh api repos/WaterWheelSite/unity-publishing-pipeline` inspection; no licence file | 2026-12-30 |
| `LIC-013` | Original visual, character, UI and environment art (201 visual/store/FX assets) | WaterWheelSite / commissioned artists (human-final from prompt pack) | Art | Org-owned original work; commission agreements assigned before use | Yes, if assigned | No | Yes | `art-assets.md`, `asset-engine.md`, `data/asset-register.csv`; commission IP assignment to be signed (`OQ-009`) | 2026-12-30 |
| `LIC-014` | Original score, SFX and ambience (9 MUS / 14 files; 76 SFX bases / 148 variants) | WaterWheelSite / commissioned composer & sound designer | Audio | Org-owned original work; distribution rights assigned before use | Yes, if assigned | No | Yes | `animation-audio.md`, `asset-engine.md` Batch D/E; commission agreement (`OQ-009`) | 2026-12-30 |
| `LIC-015` | Python standard library + tools in `tools/` | Python Software Foundation / WaterWheelSite | Build/QA tooling | PSF License (Python); org-owned scripts | Yes | Not required for runtime; PSF notice retained | Yes | https://docs.python.org/3/license.html | 2026-12-30 |

No third-party art, music, SFX library, code asset, ad/IAP/analytics SDK or vendor service is planned. Any substitution must be added here with proof before use. Generated prompts are production inputs; AI-content disclosure on the Steam survey is answered truthfully per `POL-005`.

### 5.6 IP clearance, terms, support and incident handling

- **IP clearance (HOLD):** formal trademark and similarity search for the name "Camera Collector", subtitle and character names has **not** been completed; a preliminary wording overview found no copied assets or existing-IP references in our design, but that is not a clearance. Action: producer/legal reviewer complete a trademark search and "too similar to existing game" review across mechanics, art, characters, names, UI and audio before M2/beta; record findings and changes in `DEC`/`OQ-001`. All designs, characters, script, art prompts, audio briefs and code are original to this project; no copied assets, music or UI; commission agreements must assign ownership (OQ-009).
- **Terms/EULA:** no standalone EULA planned at v1.0; Steam Subscriber Agreement/standard terms apply unless legal advises otherwise. Credits include third-party licences (Unity, OFL fonts); a local `LICENSES.txt` is included in the build.
- **Support / FAQ:** contact route is the Steam store support page/support email configured by producer before store-page submission (not invented here). FAQ topics: how Rewind/Seal works; how to delete slots; how to reset accessibility; gamepad connection; save location; no cloud saves; no ads/IAP; refunds follow Steam; report a bug with build version and steps (no personal data needed). Review response cadence within 3 business days (`ASM`).
- **Security:** no secrets in client, no network permissions, no PII in logs or saves, no third-party SDKs; local files only. Any security/privacy issue is logged and fixed with a hotfix; no server to compromise.
- **Incident process:** detect (review/support/tester report) -> classify P0 (crash/data loss/policy/privacy) vs P1 -> disable bad content via previous build rollback or local manifest while preserving saves -> notify producer/legal owner -> fix -> test/validator -> patch -> document in `DEC`/risk register. No remote kill switch; no data-breach notification needed where no personal data is held, but legal reviews each incident.

## 6. Documentation handoff and sign-off

**Documentation handoff:** this package in `.docs/gameplan/` (master `GAME-DESIGN.md`, `PROGRESS.md`, sections, registers, data, tools); repository `WaterWheelSite/camera-collector`; generated docs reproducible with `tools/build_assets.py`, `build_animation_doc.py`, `build_scene_data.py`; validation with `tools/validate_package.py`, `validate_scenes.py`, `economy_sim.py`. Change control: edit owning file only, update `DEC`, re-run validators/affected tests, rebuild `GAME-DESIGN.md`/`id-registry.md`/`traceability.csv`, update `PROGRESS.md`.

| Role | Name / owner | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Producer / product owner | Producer role (named at M1 staffing, `OQ-006`) | **HOLD — design package accepted for production start; launch not signed** | 2026-12-30 | Store/legal/rating items open; owner producer |
| Game designer / narrative | Design lead | **HOLD — design baseline ready; prototype and playtests pending** | 2026-12-30 | Gate 4/6 HOLD; owner designer/QA |
| Tech lead | Tech lead (named at M1) | **HOLD — architecture complete; Unity build/performance evidence pending** | 2026-12-30 | Unity project/bootstrap, hardware tests; owner tech lead |
| Art / UI lead | Art director / UI designer | **HOLD — art direction and contracts complete; asset production pending** | 2026-12-30 | Asset review/accessibility contrast on final art; owner art lead |
| Audio lead | Audio lead (contract) | **HOLD — specifications and prompts complete; audio production/loudness QA pending** | 2026-12-30 | Mix/loudness/loop checks; owner audio lead |
| QA / accessibility lead | QA lead | **HOLD — tests specified; execution and playtests pending** | 2026-12-30 | Gate 4/6, external accessibility review; owner QA |
| Legal / privacy reviewer | Legal reviewer (contract) | **HOLD — privacy/licence checklist prepared; trademark/IP, rating, counsel review pending** | 2026-12-30 | `OQ-001`, `OQ-009`, `OQ-010`; owner producer/legal |

No signer has approved launch, legal clearance or platform compliance in this package; all are `HOLD` until the named evidence exists.

## 7. Acceptance criteria and compliance note

- [x] Every platform policy item has a `POL` entry with source URL, date checked, owner and next review; unverified sites noted; consuming sections say "verify current platform policy".
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified for Steam; Standard-level checklist complete; final dimensions/flags verified at submission.
- [x] Soft-launch plan has a 2–4 week window, metrics (no in-game telemetry), go/no-go gates (`ASM`), support readiness and re-test rule.
- [x] MVP scope, cut list, roles/RACI, milestones, budget assumptions (`ASM`) and an 18-risk register (`RSK-001`–`018`) exist.
- [x] Age-rating preparation, privacy-policy outline, data inventory, no-consent rationale, children's rules and no-ads/no-IAP disclosures are specified.
- [x] Every third-party asset/package/font/tool is in the licence register with source, licence, commercial use and proof where available; org ownership gaps flagged.
- [ ] Formal trademark/name/similarity search is **HOLD** — not completed; owner producer/legal, before M2/beta (`OQ-001`).
- [x] 90-day post-launch plan has rollback paths, review cadence, no live-ops events and owner.
- [ ] Legal/privacy sign-off owner/date and rating questionnaires are **HOLD** until review/build evidence (`OQ-009`, `OQ-010`).
- [x] No store copy claims guaranteed retention, revenue, addiction, "endless content" or a "best ending".

Compliance note: this file owns production plan, store/launch checklist, copy, soft launch, legal/privacy, licences, IP readiness, support/incident and sign-off. Policy rows live in `registers/policy-register.md`; risks in `registers/risk-register.md`; ethics in `ethics-audit.md`; store asset prompts in `asset-engine.md` Batch B; open questions in `registers/open-questions.md`.
