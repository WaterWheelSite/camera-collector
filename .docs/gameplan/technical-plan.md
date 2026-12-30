# Technical Plan — Camera Collector: The World Through Another Lens

Version 1.0 · Owner: Tech lead · Engine: **Unity 6 LTS (6000.0.x, exact patch pinned at project start) + URP 3D renderer** (`DEC-016`) · Platform: Windows 10/11 via Steam, Steam Deck Verified target · Offline single-player; no network, ads, IAP, analytics, accounts or cloud.

## 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | Unity 6 LTS | `6000.0.x` LTS; pin the exact patch in `ProjectSettings/ProjectVersion.txt` at project start and record it in the licence register | Stability and current LTS support | Tech lead |
| Render pipeline | URP 3D renderer + 2D Sprite/Canvas layers | URP 17.x package pinned with Unity 6 LTS | Plane-constrained 3D + painted 2D layers + Canvas UI | Tech lead |
| Scripting backend | IL2CPP | Windows x64 IL2CPP; managed stripping level `Medium`; preserve `Game.Domain` rule types | Performance, stripping safety | Tech lead |
| Minimum OS / browser | Windows 10 64-bit; Steam Deck SteamOS 3 via Steam Play/Proton target | Verify current Steam requirements (`POL-003`; verify current platform policy) | PC target | Producer |
| Input | Unity Input System | `1.11.x` or current LTS-compatible; pin in `manifest.json`; InputActionAsset built from intents | Keyboard/mouse and XInput gamepad parity + remapping | Tech lead |
| UI text | TextMeshPro + Unity UI | Unity 6 LTS-compatible | Crisp scalable text, localisation, titles | UI designer |
| 2D/3D tools | Sprites, Canvas, Addressables, Cinemachine, URP Lit/Unlit | `Cinemachine 3.x`, `Addressables 2.x` pinned in manifest | Fixed side-view diorama, safe camera follow, grouped loading | Tech lead |
| Data format | ScriptableObjects for module/catalog definitions; JSON `exposure-scene/1` for scene/beat data; JSON saves | Stable IDs; schema/version field; validation before build | Designer workflow, host validation, migration | Tech lead |
| Testing | Unity Test Framework | `1.4.x` LTS-compatible; EditMode + PlayMode | Automated rule regression and flow tests | QA lead |
| Localisation | Unity Localization | `1.5.x` LTS-compatible; keyed string tables | Keyed strings, no baked text, future languages | UI designer |
| Version control | Git + Git LFS | LFS for `.psd`, `.blend`, `.fbx`, `.wav`, `.png` over 1 MB; no binaries in text diffs | Team workflow and repository size | Tech lead |
| Target hardware (budgets) | Minimum Windows PC: Windows 10 x64, 4-core CPU, 8 GB RAM, GTX 1050-class GPU, 3 GB free disk; Steam Deck; Recommended: 6-core CPU, 16 GB RAM, GTX 1660-class, 4 GB free disk | `ASM-019`; validate on real hardware | Baseline for §6 | Tech lead |

## 2. Architecture and key systems

**Assembly boundaries (dependency direction: Presentation -> Application -> Domain; Infrastructure/Content -> Domain; nothing in Domain references UnityEngine):**

| Assembly | Contents | Must not |
|---|---|---|
| `CC.Domain` | `BuildSpec`, `BuildStats`, `CameraRuleService`, `ExposureEvaluator`, `SceneState`, `RecoilService`, `ProgressionLedger`, `SaveModel`, `HintModel`, pure C# types | Reference UnityEngine, ScriptableObjects or scene objects |
| `CC.Application` | Use cases: start scene, evaluate shot, apply print, seal, rewind, open Bench, save/load orchestration, grant rewards, replay beat | Directly touch UI widgets or device input |
| `CC.Infrastructure` | Atomic JSON save + backup + CRC32, local files, input adapters, settings storage, logging, Addressables loaders | Contain game rules or UI layout |
| `CC.Content` | ScriptableObjects for module catalog, object catalog, story beat table, cosmetic catalog; JSON scene loader + validator | Let display names act as IDs |
| `CC.Presentation` | MonoBehaviours for world, camera follow, Characters, Animator/Feedback, Canvas screens, TMP, AudioSources, pooling, VFX | Compute capture success independently of domain |
| `CC.Tools` (Editor only) | Exposure Scene editor window, content validator runner, asset naming checks, replay export | Ship in player build |
| `CC.Tests.EditMode` / `CC.Tests.PlayMode` | Rule matrix, stat table, window boundaries, save faults, UI flow smoke, input/focus tests | Depend on final art/audio assets unless testing presentation |

**Data flow:** `data/scenes/*.json` -> import validator (`SceneSchemaValidator` + `RuleReplay`) -> runtime `SceneDefinition` -> `ExposureRoot` builds authored prefabs/anchors; the Bench, Viewfinder and host replay all call the same `CameraRuleService`/`ExposureEvaluator` so the displayed stats, diagnostics, hints and validators cannot disagree. `tools/game_rules.py` is the reference model used to author/validate sample data; Unity EditMode tests must mirror its cases.

**Scene loading:** `Boot` persistent -> `MainMenu` -> `Hub`/`Map` -> shared `Exposure` scene with per-Quarter Addressable environment/object groups; `Addressables.Unload` and `Resources.UnloadUnusedAssets` after leaving a Quarter; overlay prefabs loaded once under `OverlayCanvas`. No per-scene code scene for each Exposure; all 16 units are data layouts. Loading thresholds: show a simple cream loading card after 150 ms; never show raw progress percentages.

**Key system table:**

| System ID | System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|---|
| `SYS-001` | InputRouter | Map keyboard/mouse/gamepad to `CTRL-01`–`CTRL-14` intents; rebinding; focus loss; debounce | `InputIntent` events; `Rebind(actionId, binding)` | If gamepad disconnects, fall back to keyboard/mouse and show a non-modal notice; no input lockout | PlayMode intent tests; remap conflict; focus-loss test |
| `SYS-002` | SceneLoader and ContentLoader | Load `exposure-scene/1` JSON, validate, spawn objects, unload Quarter groups | `LoadScene(id)`, `UnloadQuarter()`, `ValidateOnImport()` | Invalid/unreadable scene -> `SCR-ERROR-01`, never start a broken scene; previous scene remains loaded; offline local | Validator/replay tests; 10/10 sample scenes; missing-asset scan |
| `SYS-003` | CameraRuleService | Compute Reach, Clarity, ExposureTime, layer/pair support, loadout validation, module ownership gating | `ComputeStats(BuildSpec)`, `CanEquip(BuildSpec, OwnedSet)`, `ApplyComfort(stats, owned)` | Pure deterministic; invalid pair returns `InvalidPair` and cannot be saved; no network | EditMode stat table, boundary, invalid-build tests |
| `SYS-004` | ExposureEvaluator | 60 Hz focus/window state; evaluate tags, Reach, Clarity, time, window at release; Keeper/Soft + diagnostic reason list | `Tick(dt)`, `EvaluateShot(ShotRequest)`, `BuildDiagnostics(Fixation, BuildStats)` | Pure deterministic; ticks clamp to 1/60 steps; paused on focus loss; no random | EditMode rule matrix; window +/-1 tick tests; 100-run repeatability |
| `SYS-005` | SceneStateService | Fixation/Gate/Echo flags, unsealed Recoil, snapshots, Rewind LIFO, Reset, Seal, permanent settlement | `ApplyKeeper`, `ApplySoft`, `Rewind()`, `ResetScene()`, `Seal()`, `SnapshotHash()` | Seal idempotent; Rewind unavailable after Seal; corrupted snapshot falls back to entrance checkpoint with notice | EditMode inverse-delta tests; seal idempotency; save/restore mid-scene |
| `SYS-006` | ProgressionLedger | Idempotent grants (`first_clear`, `fixation`, `echo`, `study`), purchases (`MOD-*`, `COS-*`), balances, check keys | `Grant(key, amount)`, `Purchase(itemId, price)`, `Has(key)`, `Balance` | All-or-nothing ledger; `InsufficientFunds` never mutates; unknown IDs ignored + local warning; cap 9999 | EditMode ledger tests; 10,000-run economy simulator; double-claim tests |
| `SYS-007` | SaveService | Three slot saves + global settings; atomic write, `.bak`, CRC32, schema version, migration, recovery; autosave triggers | `SaveAtomic(slot, SaveData)`, `Load(slot)`, `LoadBackup(slot)`, `Migrate(raw)` | On write failure keep old primary, show `SCR-ERROR-01`; on corrupt primary offer backup; never write partial JSON | Fault injection; kill-mid-write; storage-full; migration fixtures |
| `SYS-008` | AudioDirector | Music stems/crossfade, SFX pool, ambience, ducking, quiet dip, voice cap 32, focus mute, haptics | `SetQuarter`, `SetViewing`, `PlayCue(sfxId, variant?)`, `Duck(amount, ms)`, `SetHaptic` | Missing audio clip logs QA warning and plays visual substitute; no gameplay dependency | Audio event tests; voice-cap; sound-off playthrough; loudness QA |
| `SYS-009` | FeedbackDirector | Map DM events to ANM clips, colour-combo steps, particles, reduced-motion replacements; 100 ms budget | `Play(animId)`, `FireReward(dmId)`, `SetReducedMotion`, `SetHighContrast` | Missing Animator controller shows static end state; never blocks state transitions | PlayMode animation event log; reduced-motion comparison; latency measurement |
| `SYS-010` | ScreenStack and UIManager | Screen/popup stack, Back, 300 ms debounce, input blocker, focus restore, safe area, loading cards | `Push(screenId, args)`, `Pop()`, `ShowModal(confirmId)`, `PushToast` | Screen load failure returns to Hub with `SCR-ERROR-01`; no dead end; no purchase/consent screens | PlayMode navigation matrix; back path; rapid-tap; focus-order tests |
| `SYS-011` | TutorialHintService | Tutorial prompt state + skip/replay; hint Read/Focus/Plan from validated solution; quiet offer counter (3 Soft Prints or 6 min) | `GetTutorialStep(sceneId)`, `GetHint(fixationId, tier)`, `TickOffer(dt)`, `CompleteStep` | Hints loaded from validated scene data; if missing, shows "Field Notes unavailable" and never blocks; pauses rule clock | Hint-solution equivalence tests; offer cap test; tutorial skip/replay |
| `SYS-012` | LocalizationService | Keyed string lookup, font fallback, plural/integer formatting, pseudo-locale in QA | `Get(key, args)`, `SetLocale("en")` | Missing key shows visible `[key]` in QA, friendly fallback in release; English-only launch | Missing-key scan; pseudo-locale layout test |
| `SYS-013` | SettingsAccessibility | Persist volume, display, text scale, reduced motion, high contrast, colourblind palette, hold-free, focus assist, captions, haptics | `Get/Set(SettingKey)`, `Changed` event | Settings write failure keeps in-memory value and logs; defaults restored on corrupt global settings | PlayMode settings tests; 150% layout; reset defaults |
| `SYS-014` | AlbumJournalState | Album cards, Echo cards, ending cards, beat seen, journal replay, Present Ledger entries | `AddCard`, `MarkBeatSeen`, `GetLedger()`, `UnlockEnding` | Read-only projection from save; duplicate cards ignored; no story lock behind optional content | PlayMode collection tests; replay tests |
| `SYS-015` | CharacterDialogueDirector | Queue two-line skippable beats, pose/portrait, signature sound, `beat_seen` save, replay | `PlayBeat(stbId)`, `SkipBeat()`, `ReplayBeat(stbId)` | Missing portrait uses text-only card; Skip always available; never blocks input beyond overlay | PlayMode dialogue tests; beat length/key checks |
| `SYS-016` | QAReplayHarness | Headless rule replay of scene solutions; seeded presentation RNG; state hash and diagnostics export | `ReplayScene(json)`, `Hash(SceneState)`, `RunRepeatability(n)` | Editor/QA builds only; absent in release; writes local test logs only | 10/10 sample scenes; 100-run repeatability on 2 device classes |
| `SYS-017` | ContentValidator and BuildPipeline | Validate JSON, module/catalog links, asset names, localisation keys, duplicate IDs, prompt coverage; CI build | `ValidateAll()`, CLI exit codes, report artifact | Blocks a release build on schema/link errors; reports exact file/ID; no partial build | 10/10 sample + negative fixtures; package validator; CI dry-run |
| `SYS-018` | ErrorRecovery and Logging | Friendly player errors, local sanitized logs, crash-free flags, save recovery routing | `Handle(ErrorCode, context)`, `ShowRecovery()`, `LogSanitized()` | Never shows raw stack/code to player; logs contain no PII; no network upload | Fault tests; log/PII scan; corrupted-save recovery |
| — | Ads / IAP / analytics / consent / notifications | **N/A — no ads, purchases, telemetry, accounts, consent or notifications exist in v1.0** | — | No network permissions or SDKs; privacy by absence | Package scan for network permissions/SDK names |

**Input:** `InputRouter` exposes intents; UI and gameplay never read raw keys/devices. Gamepad South = Interact/Confirm, East = Back, West/North map to Rewind/Hint context per `CTRL` table, bumpers/stick for tabs/pan, triggers for zoom/switch; all remappable. UI focus uses `Selectable` navigation; pointer uses canvas raycaster; one active input module per mode.

**Pooling and events:** all gameplay particles/pooled objects use explicit pools; all C# events are unsubscribed in `OnDisable`/`OnDestroy`; no LINQ or per-frame allocations in the rule loop, HUD update, viewfinder tick or save loop; no `FindObjectOfType` in gameplay; no hidden scene dependencies.

## 3. Content validation pipeline

- **Import:** `SceneSchemaValidator` validates required fields, enums, unique IDs, 2–3 tags in `±0.42`, 3 Fixations / 3 beats / Echo Print for story, 2–3 Fixations / no beats / no Echo Print for studies, existing music/ambient/beat IDs, and that every solution uses modules available at the scene's opening.
- **Rule replay:** `RuleReplay` computes each solution's build from the shared rule service and verifies layer/pair, Reach, Clarity, condition bonus, ExposureTime <= window and capture distance <= Reach; returns `KEEPER` or a diagnostic failure list.
- **Negative fixtures:** the same validator must reject bad schema, blank recoil/resolves, tag outside `±0.42`, wrong layer, unreachable focus, missing Echo Print, unknown pair, duplicate IDs.
- **Build gate:** CI runs `python tools/validate_scenes.py`, `python tools/validate_package.py`, then Unity content validation; any failure blocks the build. No runtime content is edited outside the JSON/import path.
- **Localisation keys:** a key scan rejects literal UI/dialogue strings outside localisation tables; pseudo-locale QA expands strings 140%.

## 4. Save system

**Saved data (`SaveData` v1, JSON UTF-8, max 512 KB):**
- `schemaVersion` (int), `slotId`, `createdUtc`/`updatedUtc` (informational only; never used for rewards/timers), `playSeconds`.
- `sealedScenes[]` (scene ID, seal timestamp ignored for logic, `fixations[]`, `echoFound`, `recoilFlags[]`), `inProgress` (scene ID, entrance/checkpoint position, loadout, snapshots, unsealed recoil, seen Fixations), `moduleUnlocks[]`, `firstClearKeys[]`, `grantKeys[]`, `ownedModules[]`, `ownedComfort[]`, `ownedCosmetics[]`, `balance` (0–9999), `loadouts` (A/B/C build specs), `thirdSlotUnlocked` (derived from owned comfort), `tutorialSeen[]`, `beatSeen[]`, `albumCards[]`, `endingSeen[]`, `activeEnding`, `postGame`, `introSeen`.
- **Global settings (not slot-bound):** volumes, display, text scale, reduced motion, high contrast, colourblind palette, hold-free, focus assist, captions, haptics, tutorial mode, hint-offer toggle, remapped bindings, seen-keyboard/gamepad hints.

**When saved:** after Seal settlement, each first capture (or checkpoint on Quit to Hub), story beat seen, Echo Print, first clear/fixation grant, module/cosmetic purchase, ending choice, setting/remap change (250 ms debounce), and app pause/background. No save on every frame or every footstep.

**Atomic write and recovery:** write `slotN.json.tmp` with UTF-8 JSON + CRC32 trailer -> `Flush(true)` -> delete old `.bak` if present -> move current primary to `slotN.bak` -> replace primary with temp using `File.Replace`/atomic move; on load verify CRC32; if primary corrupt/missing, load `.bak` and show a non-shaming notice "Restored your last backup save."; if both fail, show `SCR-ERROR-01` and never overwrite either file. Maximum primary 512 KB; test with storage-full and kill-mid-write. Global settings uses same atomic approach (`settings.json` + `.bak`).

**Versioning and migration example:** `schemaVersion: 1` at launch. For a future v2 that adds `MOD-THIRD` or a new scene, migration chain `Migrate_1_to_2` sets missing fields to defaults (`ownedComfort` unchanged, `thirdSlotUnlocked=false`, unknown scene keys ignored) and sets `schemaVersion=2` only after successful validation. A newer save version is refused (not overwritten) with a message; migrations are pure functions tested with fixtures. Saves are never loaded from another slot or overwritten by New Game without explicit Delete confirm.

**Device clock and reinstall:** `N/A for timers — no streak, daily reward, energy or offline earning reads the clock`. Timestamps are display-only. Save is local only; reinstall starts fresh (no cloud restore), stated in the manual/privacy notice. No accounts or personal data in saves. Corrupt-save tests cover kill-mid-write, storage-full, corrupted primary, missing backup, rapid saves, newer-version save, and migration chain.

## 5. Determinism and repeatability

- **Physics dependency:** `N/A — deterministic rules only` (no Rigidbodies, joints, impulses or collision-driven puzzle outcomes). Movement is polygon-clamped at fixed walk speed; all puzzle outcomes are computed by pure C#.
- **Rule clock:** 60 Hz fixed tick; `FocusState` and window phase derived from accumulated ticks (`tick * 1/60`), not raw frame delta; exposure time rounded to 0.01 s; window comparisons integer-tick with exact endpoints. Pause/focus loss freezes the tick; resume continues from the stored tick.
- **Repeatability proof:** EditMode replay of every sample scenario 100 times on at least two device classes must produce identical `SceneState` hash and identical Keeper/Soft verdicts; presentation-only randomness (particle jitter, SFX variant/pitch) uses a seeded `PresentationRng` and is excluded from state hash.
- **State hash:** hash of `(sceneId, tick, activeCameraIndex, focusTicks, windowPhaseTicks, resolvedFixations, echoFound, unsealedRecoil, loadoutSpec, tagsLockedMask)`. Out-of-bounds movement clamps; no stuck/settled physics states.

## 6. Performance budgets

Targets are `ASM` starting values; validate on real hardware with Unity Profiler + frame timing capture. **60 FPS target, never below 30 FPS.** PC and Steam Deck targets; mobile/WebGL rows `N/A — not target platforms`.

| Metric | Minimum PC (GTX 1050 / 8 GB) | Steam Deck (LCD/OLED, 16 GB shared) | Recommended PC (GTX 1660 / 16 GB) | High PC (1440p/ultrawide) | Notes |
|---|---|---|---|---|---|
| Target FPS / floor | 60 / >=30 | 60 / >=30 | 60 / >=30 | 60 / >=30 | All gameplay and Viewfinder |
| Draw calls (worst diorama + HUD) | <= 250 | <= 250 | <= 300 | <= 300 | SRP Batcher, atlases, pooled VFX |
| Working memory | <= 2.2 GB | <= 2.8 GB | <= 2.8 GB | <= 3.2 GB | Addressables unload by Quarter |
| Texture memory | <= 520 MB | <= 600 MB | <= 650 MB | <= 750 MB | 2560-wide env layers; compressed UI atlases |
| Audio memory | <= 90 MB | <= 110 MB | <= 120 MB | <= 120 MB | Streaming music/ambience; decompress-on-load SFX |
| Build / download size | <= 2.6 GB | <= 2.6 GB | <= 3.0 GB | <= 3.0 GB | Verify current Steam/Deck policy (`POL-003`) |
| Cold start to Main Menu | <= 8 s | <= 9 s | <= 7 s | <= 6 s | After shader warmup; first run may exceed |
| Exposure load time | <= 4 s | <= 4 s | <= 3 s | <= 3 s | From Start Exposure to control |
| Restart / Reset Scene to playable | <= 0.8 s | <= 0.8 s | <= 0.8 s | <= 0.8 s | `SYS-005` + pooled objects |
| GC allocation in gameplay hot path | <= 1 KB/frame | <= 1 KB/frame | <= 1 KB/frame | <= 1 KB/frame | No LINQ/string concatenation per frame |
| 30-minute soak | Stable FPS, no memory leak | Stable FPS, no leak, battery/heat check | Stable | Stable | Required before release |

Battery/heat: Deck frame cap option 40/60 FPS optional; memory-warning callback lowers background texture resolution and drops FG particles, never gameplay state. WebGL context loss `N/A — not a web target`.

## 7. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save/lifecycle notes |
|---|---|---|---|---|---|---|
| Windows 10/11 (Steam) | Windows x64 IL2CPP build; 64-bit; size budget <=3.0 GB; verify current Steam depot/capsule requirements (`POL-001`–`POL-005`; verify current platform policy) | 35–60 min sessions; resume at any Exposure boundary | None | Keyboard + mouse; XInput gamepad; remappable | `N/A — no ads` | 3 local slots in `%USERPROFILE%/AppData/LocalLow/WaterWheelSite/CameraCollector`; focus loss auto-pause; window close/Alt-F4 prompt only mid-dialogue/choice; autosave on Seal/checkpoint |
| Steam Deck (SteamOS 3, Verified target) | Same Windows build through Steam Play/Proton, or native Linux build if the pipeline proves it; <=2.6 GB | Handheld 20–45 min; suspend/resume; 1280x800 UI | No feature cut; quality settings default to Medium | Built-in controls as XInput gamepad; full gamepad play; 48 px pointer targets; on-screen text readable at 7-inch; keyboard optional | `N/A — no ads` | Sleep/resume restores tick/audio focus; touch is optional pointer only; safe-area and 16:10 layout tested; controller disconnect notice |
| Mobile / WebGL / console | `N/A — not target platforms in v1.0` | — | — | — | — | — |

## 8. Build, CI, release and rollback

- **Versioning:** semantic version `MAJOR.MINOR.PATCH` + build number (`0.1.0-prototype`, `0.9.0-beta`, `1.0.0`); artifact names `CameraCollector_<version>_<platform>_<build>.zip`; SHA-256 checksum artifact. Signing keys/keystore handled by the org pipeline owner, never stored in the repo.
- **Reproducible build steps:** (1) checkout tagged commit + LFS; (2) run `python tools/build_assets.py`, `python tools/build_animation_doc.py`, `python tools/build_scene_data.py` in CI to confirm generated docs/data are current; (3) Unity batchmode `-quit -batchmode -projectPath . -executeMethod CIBuild.Run` with pinned 6000.0.x; (4) CI calls `python tools/validate_scenes.py`, `python tools/economy_sim.py`, `python tools/validate_package.py`; (5) Unity EditMode tests; (6) PlayMode smoke; (7) content validation; (8) build Windows64 (and Linux/Proton check), run size/dependency/contamination audit; (9) archive artifact, test report and SHA-256.
- **CI pipeline:** WaterWheel `unity-publishing-pipeline` is `CONFIGURE` for orchestration/gates once a Steam/Deck profile exists (Gate 2); until then a minimal GitHub Actions or local CLI pipeline runs the same steps. Pipeline must fail closed on any validator/test failure.
- **Release / rollback:** Steam staged release with a previous-build fallback; rollback by re-promoting the prior depot build. Offline game has no remote kill switch; bad content is fixed in a patch, and a local content manifest can disable a scene ID while preserving its saved flags as opaque keys (same mechanism as `levels.md` §5). Save migrations are forward-only; a newer save is never overwritten by an older build.
- **Debug / cheat menu (QA only):** `F1` in Editor/QA builds opens `DebugOverlay`: toggle FPS/state hash; jump to any scene; grant all modules/parts (set to 480); force Keeper/Soft; toggle tag/distance/clarity/time overlays; jump tick/window phase; fill/clear save; simulate corrupt save; unlock all studies; set ending flag. Access gate: compiled only under `#if DEVELOPMENT_BUILD || UNITY_EDITOR` and guarded by the QA build define. Release strip proof: CI scans IL2CPP `GameAssembly`/managed metadata and player preferences for `DebugOverlay`/`CIBuild` symbols; debug canvas is absent; manual QA confirms `F1` does nothing. No cheat affects a release save.

## 9. Coding standards and hygiene

- **C#:** nullable reference analysis enabled where Unity LTS supports; one public type per file matching name; `readonly struct` for immutable rule data; no service locators inside Domain; no `static` mutable game state; no `UnityEngine.Random` in rule code; explicit `CancellationToken`-free local flows; exceptions only at I/O boundaries and never used for control flow in Domain.
- **Naming:** assemblies `CC.*`; namespaces `CameraCollector.Domain`, `.Application`, `.Infrastructure`, `.Presentation`, `.Content`, `.Tools`, `.Tests`; scenes/prefixes per technical conventions; asset names follow `art-assets.md` §5; stable IDs in constants or `Ids` class, not string literals scattered through code.
- **Logging:** local sanitized logs at Info/Warning/Error; never include PII, file paths containing usernames, or save contents; release log level Warning; QA logs are local and never uploaded.
- **Review rules:** two-reviewer rule for Domain rule changes; every change adds/updates EditMode tests and content fixtures; no merge with failing validator; architecture decisions recorded in `registers/decision-log.md`; accessibility impact checked in every UI PR.
- **Third-party packages:** only Unity Companion-licensed packages and OFL fonts (Fraunces, Atkinson Hyperlegible); all versions and licences in `release-legal.md`; no ad/IAP/analytics/consent/notification SDK; no network permissions or endpoints in the player.

## 10. Technical acceptance criteria and compliance note

- [x] Unity version policy, render pipeline, packages, build steps, target hardware and folder/assembly boundaries are recorded; exact LTS patch and package patch versions are pinned at project start.
- [x] Every system has responsibilities, interface/events, failure/offline behaviour and test hooks; ads/IAP/analytics/consent/notifications are explicitly `N/A` and no SDK/network exists.
- [x] Core gameplay rules run in pure C# (`CC.Domain`) with no UnityEngine reference; Bench, Viewfinder, Hints and host replay share the same rule model.
- [x] Save is atomic with `.bak`, CRC32, schema version and migration example; clock-dependent timers are `N/A`; no accounts/cloud/telemetry; reinstall limitation stated.
- [x] Physics determinism plan is honest: `N/A — no physics-dependent outcomes`; 60 Hz rule determinism, state hash and 100-run repeatability defined.
- [x] Performance budgets include 60 FPS target / 30 FPS floor, draw calls, memory, build size, load time, GC, audio/texture memory and 30-minute soak for Minimum PC, Deck, Recommended and High; no mobile/WebGL target.
- [x] Platform adaptation covers Windows and Steam Deck; policy register entries required and `verify current platform policy` stated for store/Deck limits.
- [x] Debug/cheat menu is listed and proved stripped from release through conditional compilation + CI scan + manual QA.
- [x] Multiplayer: not requested; no networking is designed. If requested later, `BLOCKED` until a dedicated module exists.
- [ ] Compile, EditMode/PlayMode tests, hardware performance, 30-minute soak, save fault injection, 100-run repeatability and Deck verification are **HOLD** until a Unity project/build exists (`OQ-003`, `OQ-014`).

Compliance note: this file owns Unity baseline, architecture, systems, save, determinism, performance, platform adaptation, build/CI/rollback and debug strip. Rule constants live in `mechanics.md`/`game_rules.py`; UI/UX in `screens-and-ui.md`; content format in `levels.md`; exact test cases in `test-notes.md`; store/legal/licences in `release-legal.md`; policy values in `registers/policy-register.md`.
