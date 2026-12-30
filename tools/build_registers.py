#!/usr/bin/env python3
"""Generate requirements.md, test-notes.md and traceability.csv from spec_tests.py."""
from __future__ import annotations

import csv
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from spec_tests import REQS, TESTS  # noqa: E402

ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, ".docs", "gameplan")
REG = os.path.join(DOCS, "registers")
os.makedirs(REG, exist_ok=True)


def md(x) -> str:
    return str(x).replace("|", "/").replace("\r", " ").replace("\n", " ").strip()


def steps_html(s: str) -> str:
    parts = [p.strip() for p in str(s).split(";") if p.strip()]
    return "<br>".join(f"{i}. {md(p)}" for i, p in enumerate(parts, 1))


REQ_META = {
    "REQ-001": ("MECH-002, MECH-010; mechanics.md §3.1", "SYS-003; SYS-009", "GAME-001; GAME-009", "FRM-*, LNS-*, SHT-*, FILM-*, FLT-*, PAIR:*, OBJ-012, AST-MOD-001..025"),
    "REQ-002": ("MECH-001; CTRL-01..14; mechanics.md §2", "SYS-001; SYS-010", "GAME-006", "SCR-CONTROLS-01, AST-UI-BTN-*"),
    "REQ-003": ("MECH-003..005; mechanics.md §3.2", "SYS-004; SYS-016", "GAME-002", "data/scenes/*.json, FIX-*, ECH-*, OBJ-002/003"),
    "REQ-004": ("MECH-009..010; mechanics.md §3.1/§3.2", "SYS-003; SYS-004", "GAME-001; GAME-002", "LNS-*, PAIR:*, AST-UI-ICON-019..024, ANM-FX-005"),
    "REQ-005": ("MECH-006..008; mechanics.md §3.3/§8", "SYS-005; SYS-007", "GAME-003", "RC-*, OBJ-004..008/017..019, ANM-FX-007, DM-013/014"),
    "REQ-006": ("MECH-013; mechanics.md §7", "SYS-011; SYS-004", "GAME-006", "SCR-HINT-01, DM-024..027, SFX-RWD-008"),
    "REQ-007": ("mechanics.md §6; tutorials 1-10", "SYS-011; SYS-010", "GAME-006", "E-01..E-10, SCR-DIALOGUE-01, AST-UI-ICON-012"),
    "REQ-008": ("levels.md §1/§4; LVL/E/X maps", "SYS-002; SYS-005", "GAME-003", "E-01..E-12, X-01..X-04, data/scenes/*.json, ALB-*"),
    "REQ-009": ("levels.md §3/§5", "SYS-002; SYS-017", "TOOL-01", "data/scenes/*.json, tools/validate_scenes.py"),
    "REQ-010": ("screens-and-ui.md §1-§3", "SYS-010; SYS-013", "GAME-006", "SCR-*, AST-UI-PANEL-*, AST-UI-BTN-*, AST-UI-ICON-*"),
    "REQ-011": ("narrative.md §2-§8", "SYS-015; SYS-014", "GAME-011; GAME-010", "STB-001..040, CH-01..05, AST-CH-*-P, ANM-CH-*, SFX-CH-*"),
    "REQ-012": ("narrative.md §7; CHOICE-A/B", "SYS-010; SYS-015; SYS-005", "GAME-011; GAME-003", "SCR-FINALE-01, SCR-ENDING-01, ALB-END-A/B, MUS-008/009"),
    "REQ-013": ("screens-and-ui.md SCR-HUB/BENCH/ALBUM/JOURNAL/RESTORE; economy.md §5", "SYS-010; SYS-014; SYS-006", "GAME-009; GAME-010", "COS-01..06, MOD-*, AST-UI-ALBUM-001..016, ANM-FX-010"),
    "REQ-014": ("economy.md §2-§6; CUR-01", "SYS-006; SYS-007", "GAME-004", "CUR-01, MOD-*, COS-*, tools/economy_sim.py"),
    "REQ-015": ("art-assets.md §1-§5", "SYS-009; SYS-017", "ASSETS-01; ASSETS-02", "AST-* 201 generated + AST-FONT-001/002, data/asset-register.csv"),
    "REQ-016": ("animation-audio.md §1-§3", "SYS-009", "GAME-007", "ANM-UI/SCR/MAP/CH/GP/AMB/FX; AST-FX-001..012"),
    "REQ-017": ("animation-audio.md §4-§5", "SYS-008", "GAME-008", "SFX-*-v*, MUS-*-*, HAP-001..008"),
    "REQ-018": ("technical-plan.md §1-§3/§8", "SYS-001..018", "GAME-001..011", "CC.Domain, CC.Application, data/scenes/*.json, tools/"),
    "REQ-019": ("technical-plan.md §4", "SYS-007; SYS-018", "GAME-005", "SaveData v1, slot1-3.json, settings.json"),
    "REQ-020": ("technical-plan.md §6; ASM-019", "SYS-009; SYS-016", "GAME-002; GAME-007", "PC/Deck budgets, pooled FX/audio, 30-min soak"),
    "REQ-021": ("accessibility-localization.md A11Y-01/02/10; screens-and-ui.md §5", "SYS-013; SYS-009", "GAME-006; GAME-007", "tokens in screens-and-ui.md §5, AST-UI-ICON-019..026, ART colorblind palette"),
    "REQ-022": ("accessibility-localization.md A11Y-03/04; animation-audio.md §5.1", "SYS-008; SYS-010", "GAME-008", "SFX substitutes, captions, AST-UI-HUD-010"),
    "REQ-023": ("accessibility-localization.md A11Y-05/11; reward-map.md", "SYS-009", "GAME-007", "ANM reduced-motion rows, DM-014/015/022, AST-FX-001..012"),
    "REQ-024": ("accessibility-localization.md A11Y-06..09/14..18", "SYS-001; SYS-010; SYS-013", "GAME-006; GAME-007", "SCR-CONTROLS-01, SCR-A11Y-01, AST-UI-FOCUS-ring, HAP-001..008"),
    "REQ-025": ("accessibility-localization.md §2; screens-and-ui.md §6", "SYS-012", "GAME-006", "AST-FONT-001/002, string tables, pseudo-locale"),
    "REQ-026": ("test-notes.md; quality-gates-and-validation.md", "SYS-016; SYS-017", "TOOL-01; TOOL-02", "106 test cases, prototype protocol, playtest rounds, smoke list"),
    "REQ-027": ("release-legal.md §1-§6; registers/policy-register.md", "SYS-017", "TOOL-02", "POL-001..012, LIC-001..015, AST-STORE-001..010"),
    "REQ-028": ("ethics-audit.md ETH-001..056", "all SYS", "GAME-*", "56 ETH rows; absent-feature rationale"),
    "REQ-029": ("asset-engine.md; asset-specs.py", "SYS-017", "TOOL-02", "363 generated prompts, 176 source-only rows, data/asset-register.csv"),
    "REQ-030": ("tools/", "SYS-017; SYS-016", "TOOL-01; TOOL-02", "tools/validate_scenes.py, economy_sim.py, build_assets.py, build_animation_doc.py, build_registers.py, validate_package.py"),
}


def tests_by_req():
    out = defaultdict(list)
    for t in TESTS:
        for r in t["reqs"]:
            out[r].append(t["id"])
    return out


def write_requirements(tmap):
    lines = ["# Requirements Register — Camera Collector: The World Through Another Lens", "",
             "Version 1.0.0 · 30 atomic requirements (`REQ-001`–`REQ-030`) · All are **Specified** with linked tests; runtime verification is **HOLD** until a Unity build, host-run results and playtests exist (`OQ-004`, `OQ-014`). Every requirement is linked in `registers/traceability.csv` and `test-notes.md`.", "",
             "| REQ ID | Statement | Area | Priority | Source | Acceptance criterion | Verification method | Test IDs | Status |",
             "|---|---|---|---|---|---|---|---|---|"]
    for rid, stmt, area, prio, source, acc, ver in REQS:
        tids = ", ".join(f"`{t}`" for t in tmap[rid])
        lines.append(f"| `{rid}` | {md(stmt)} | {md(area)} | {prio} | {md(source)} | {md(acc)} | {md(ver)} | {tids} | Specified — tests linked; execution HOLD |")
    cnt = Counter(r[3] for r in REQS)
    lines += ["", "## Summary", "",
              f"- Requirements: **{len(REQS)}** (P0 **{cnt.get('P0',0)}**, P1 **{cnt.get('P1',0)}**, P2 **{cnt.get('P2',0)}**, P3 **{cnt.get('P3',0)}**).",
              f"- Test cases: **{len(TESTS)}**; every requirement has at least one linked test (`{len([r for r in REQS if not tmap[r[0]]])}` uncovered).",
              "- Status values: `Specified` (design complete, tests written); no requirement is claimed `Tested` without build/playtest evidence.",
              "- Traceability: `registers/traceability.csv` links each requirement and test to design, system, component, asset/data and test; `registers/id-registry.md` lists every ID in the package.", ""]
    with open(os.path.join(REG, "requirements.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))


def write_test_notes(tmap):
    by_area = defaultdict(list)
    for t in TESTS:
        by_area[t["area"]].append(t["id"])
    # group by test prefix for a clean area table
    groups = defaultdict(list)
    for t in TESTS:
        prefix = t["id"].rsplit("-", 1)[0]
        groups[prefix].append(t)
    prio = Counter(t["priority"] for t in TESTS)
    types = Counter(t["type"] for t in TESTS)
    L = []
    A = L.append
    A("# Test Notes and Test Cases — Camera Collector: The World Through Another Lens")
    A("")
    A("Version 1.0 · Owner: QA lead · **106 test cases** (`TC-UI 15`, `TC-CORE 18`, `TC-CONT 8`, `TC-ECO 6`, `TC-SAVE 6`, `TC-NAR 6`, `TC-ANM 4`, `TC-AUD 7`, `TC-A11Y 16`, `TC-PERF 5`, `TC-ASSET 4`, `TC-REL 4`, `TC-ETH 4`, `TC-PT 3`). Priority mix: " + ", ".join(f"{k} {prio.get(k,0)}" for k in ["P0", "P1", "P2", "P3"]) + ". Type mix: " + ", ".join(f"{k} {v}" for k, v in types.items()) + ". **No runtime or playtest result is claimed in this package**; Gate 4 and Gate 6 are honestly `HOLD`.")
    A("")
    A("## 1. Coverage summary")
    A("")
    A("| Test prefix | Area | Count | Test IDs | Requirements covered |")
    A("|---|---|---|---|---|")
    area_name = {
        "TC-UI": "Menus, navigation, Bench/Loadout/Map/Hub/Restore, layout, button states, Finale, focus loss",
        "TC-CORE": "Stats, pairs, First Camera, controls, rule boundaries, repeatability, Recoil/Rewind/Seal, hints",
        "TC-CONT": "Launch counts, scene structure, unlock schedule, Echo Prints/Studies, validator/replay, tutorial units",
        "TC-ECO": "Currency totals, ledger idempotency, comfort modules, cosmetics, zero-spend, simulator",
        "TC-SAVE": "Atomic save, write failure, corruption, mid-scene checkpoint, migration/privacy, rapid saves",
        "TC-NAR": "Beat length/mapping, cast links, mystery boxes, forbidden copy, Finale flags, post-game endings",
        "TC-ANM": "178 ANM coverage, button/screen clips, ambient/object/character clips, reward/reduced-motion FX",
        "TC-AUD": "SFX/MUS/HAP coverage, variants/quiet dip, music logic, loudness/cap, sound-off, focus/haptics",
        "TC-A11Y": "Contrast, colourblind, sound-off, captions, reduced motion, high contrast, 150% text, keyboard/gamepad, flash, screen reader, pseudo-loc, assist, tutorial, targets, haptics",
        "TC-PERF": "FPS/draw calls, memory/load/size, soak, allocations/pool caps, architecture/release strip",
        "TC-ASSET": "Asset register, family counts, 2.5D look/final art/TEMP, prompt coverage",
        "TC-REL": "Policy register, store/legal checklist, sign-off HOLD, reproducible host checks",
        "TC-ETH": "Ethics coverage, no purchase/ad/consent UI, Thank You/RC re-audit, forbidden copy scan",
        "TC-PT": "Prototype Round 1, tutorial comprehension Round 2, soft-launch/RC research",
    }
    for g in ["TC-UI", "TC-CORE", "TC-CONT", "TC-ECO", "TC-SAVE", "TC-NAR", "TC-ANM", "TC-AUD", "TC-A11Y", "TC-PERF", "TC-ASSET", "TC-REL", "TC-ETH", "TC-PT"]:
        rows = groups[g]
        ids = ", ".join(f"`{r['id']}`" for r in rows)
        reqs = sorted({r for t in rows for r in t["reqs"]})
        A(f"| {g}-* | {area_name[g]} | {len(rows)} | {ids} | " + ", ".join(f"`{r}`" for r in reqs) + " |")
    A("")
    A("**N/A test areas (no feature exists):** ads placements/ad simulator/IAP/consent/notifications/daily rewards/cloud/accounts — `N/A — premium offline single-player with no ads, IAP, retention or telemetry`; physics repeatability with Rigidbodies — `N/A — no physics-dependent puzzle outcomes; rule repeatability covered by TC-CORE-011`; mobile/touch one-hand — `N/A — PC/Steam Deck target`.")
    A("")
    A("## 2. Test cases (actual steps and expected results)")
    A("")
    A("| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |")
    A("|---|---|---|---|---|---|---|---|---|---|")
    for t in TESTS:
        A(f"| `{t['id']}` | " + ", ".join(f"`{r}`" for r in t["reqs"]) + f" | {md(t['entities'])} | {md(t['area'])} | {md(t['pre'])} | {steps_html(t['steps'])} | {md(t['expected'])} | {t['type']} | {t['priority']} | {md(t['platforms'])} |")
    A("")
    A("## 3. Requirement coverage map")
    A("")
    A("| REQ ID | Area | Priority | Linked tests | Coverage |")
    A("|---|---|---|---|---|")
    for rid, _stmt, area, pr, _src, _acc, _ver in REQS:
        A(f"| `{rid}` | {area} | {pr} | " + ", ".join(f"`{t}`" for t in tmap[rid]) + " | Covered — execution HOLD |")
    A("")
    A("## 4. Device, environment and evidence matrix")
    A("")
    A("| Class | Minimum / device | Purpose | Tests run there |")
    A("|---|---|---|---|")
    A("| Minimum Windows PC | Windows 10 x64, 4-core CPU, 8 GB RAM, GTX 1050-class, 1920x1080 | FPS floor, memory, load, keyboard/mouse, minimum spec | TC-PERF-001..005, TC-UI-*, TC-CORE-*, TC-SAVE-*, TC-A11Y-* |")
    A("| Steam Deck | SteamOS 3 / Deck LCD or OLED, 1280x800 16:10, built-in gamepad | Verified target: gamepad-only, 7-inch readability, sleep/resume, heat/battery, 16:10 layout | TC-A11Y-009, TC-UI-005, TC-PERF-001..003, TC-AUD-006 |")
    A("| Recommended Windows PC | Windows 11 x64, 6-core CPU, 16 GB RAM, GTX 1660-class, 2560x1440 | High-end budget, 1440p/ultrawide layout, soak | TC-PERF-001..004, TC-UI-005 |")
    A("| Accessibility review | Minimum PC + Deck + platform screen reader (Narrator) | Sound-off, reduced motion, high contrast, colourblind, 150%, keyboard/gamepad, screen reader, flash analysis | TC-A11Y-001..016 |")
    A("| Browser/phone/console | `N/A — not target platforms` | — | — |")
    A("")
    A("**Evidence convention:** every run records build version + commit, device/OS, date, tester initials (no personal data), result, and the linked TC ID. Manual evidence is stored as a test-run note/attachment; automated evidence is a CI log or `tools/` result JSON; playtest notes store no personal data and use participant codes P1–P5.")
    A("")
    A("**Host-side design-data evidence already run at handoff (not runtime tests):** `tools/validate_scenes.py` — 10/10 sample scenes PASS + negative fixtures PASS; `tools/economy_sim.py` — 10,000 runs × 3 cohorts PASS; `tools/validate_package.py` — saved in `tools/validation_result.txt`; `tools/build_assets.py` — asset-engine coverage PASS, 363 generated prompts + 176 source-only rows, Missing 0. Unity EditMode/PlayMode, device, soak, accessibility and playtest evidence remain **HOLD**.")
    A("")
    A("## 5. Prototype scope and test protocol (Gate 4)")
    A("")
    A("### 5.1 Smallest useful prototype (M1, ~20–30 min)")
    A("")
    A("- **P1 — `E-01` The Street That Wasn't layout:** pre-built Time camera; scout, enter Viewfinder, frame 2 tags, hold focus 0.4 s, release in a 1.5 s window; Keeper Print resolves bakery doorway, applies `RC-E01-1`, wakes the Exposure Plate; seal; Exposure Complete.")
    A("- **P2 — `E-04` The Drowned Gallery layout adapted:** Reflection Fixations with a Clarity 4 clock; the starter camera shows an honest Clarity/Time diagnostic; player opens Bench, swaps Reflection lens/Focal shutter/Color or Silver film/Cyan filter, sees stats change, returns; uses Camera B for a Time Fixation; captures Echo Print; seals.")
    A("- **Minimal flow:** Boot → Menu → Hub → Bench → Map/Briefing → Explore → Viewfinder → Develop → Rewind → Pause → Exposure Complete → save → quit/resume; Settings with Reduced Motion, sound off, Hold-Free, Focus Assist; Field Notes; Story beat overlay.")
    A("- **Prototype placeholders (`TEMP-ASSET`):** `TEMP-ASSET-001` Nico greybox capsule; `TEMP-ASSET-002` box camera rig; `TEMP-ASSET-003` Field frame block; `TEMP-ASSET-004` Reflection lens block; `TEMP-ASSET-005` Time lens block; `TEMP-ASSET-006` anchor-tag sprite; `TEMP-ASSET-007` Fixation gate block; `TEMP-ASSET-008` Exposure Plate block; `TEMP-ASSET-009` Q1 backdrop flats; `TEMP-ASSET-010` Q2 backdrop flats; `TEMP-ASSET-011` three flat UI panels; `TEMP-ASSET-012` plain UI button blocks; `TEMP-ASSET-013` 8 greybox SFX; `TEMP-ASSET-014` one blockout music loop. All are prototype-only and must be replaced by assets from `asset-engine.md` before beta/release.")
    A("- **Prototype does not include:** final art/audio, 16 units, Progression UI, both endings, Journal/Album polish. It must prove the paper-or-greybox rule model, the reveal loop, Bench comprehension, Recoil feeling and the input/feedback latency.")
    A("")
    A("### 5.2 Participants, tasks, measures and pass thresholds (`ASM`; `TC-PT-001`)")
    A("")
    A("| Element | Specification |")
    A("|---|---|")
    A("| Participants | 5 target players aged 10+ matching the Player Needs Profile (curious/cozy/photography-friendly); guardian consent for minors and adult consent for adults; at least 1 low-skill and 1 accessibility-aware tester in the round where possible |")
    A("| Session | 20–30 min moderated think-aloud; no prompts from moderator unless the player is blocked for 90 s; no recording of minors without guardian consent; notes use P1–P5 codes and no personal data |")
    A("| Tasks | (1) First 30 seconds: say what you think this game is; (2) play P1 to Seal unaided; (3) in P2 open Bench and make a deliberate rebuild before your next Keeper Print; (4) explain why a build worked/failed using Reach, Clarity, Exposure Time or layer; (5) make one Soft Print and recover with Rewind; (6) find or skip the Echo Print; (7) open Field Notes once; (8) stop at Exposure Complete |")
    A("| Observe | Goal understood unaided (yes/no), time to first meaningful action (Viewfinder open), time from Bench open to first deliberate rebuild, rebuild reason, language used ('building/tuning' vs 'shopping/matching'), Bench diagnostics read, Soft Print reaction, Recoil reaction, hints used, confusion points, stopping behaviour |")
    A("| Measure | Goal understanding (unaided), build-reasoning understanding, want-to-play-next (yes/no), enjoyment 1–5, perceived fairness 1–5, Thank You Test (yes/no) with reason, prototype SUS-style usability score (10 items, 0–100; `ASM`), input-to-feedback latency (ms) |")
    A("| Pass thresholds | Understand P1 goal unaided >=4/5; explain P2 build success/failure >=4/5; want to play next >=4/5; median enjoyment >=4/5; median fairness >=4/5; median Bench-to-rebuild <=90 s; >=4/5 say 'building/tuning'; zero crashes/P0 blockers; input-to-feedback <=100 ms |")
    A("| Outcome rule | All thresholds pass -> `PASS`; any missed -> `REVISE` with a design fix and re-test with at least 3 new or returning testers; missing evidence/build -> `HOLD`; concept fails agreed goals -> `CANCEL` |")
    A("")
    A("### 5.3 Current Gate 4 status")
    A("")
    A("**`HOLD — awaiting prototype test results` (`OQ-004`).** No Unity prototype build exists in this repository and no session has been run; no pass is claimed. The smallest prototype, protocol, tasks, measures and thresholds above are ready for M1.")
    A("")
    A("## 6. Playtest rounds and privacy")
    A("")
    A("| Round | When | Participants | Focus / tasks | Measures | Exit rule |")
    A("|---|---|---|---|---|---|")
    A("| Round 1 — Prototype | M1 | 5 target players (guardian consent for minors) | P1 + adapted P2; think-aloud; build explanation; Soft Print/Rewind; Recoil; Thank You | Pass thresholds in §5.2 | All thresholds pass -> proceed; otherwise design fix + re-test with >=3 testers |")
    A("| Round 2 — Vertical slice/content | M3/M5 | 5–8 target players including >=2 accessibility/low-skill testers | Tutorial units 1–10, one Medium and one Hard Exposure, both camera slots, hint tiers, Album/Journal, settings modes, ending choice comprehension | Understanding, first-try success, time, hint use, enjoyment/fairness, Recoil feeling, accessibility mode success, Thank You | Any P0/P1 confusion fixed and re-tested; difficulty targets within curve before content lock |")
    A("| Soft launch / external beta (Standard checklist) | M6, 2–4 weeks | 20–40 external testers; opt-in survey; no in-game telemetry | Full 12-Exposure + 4-study path both endings; save/reload; Deck; accessibility modes; support/review review | Release-legal.md §4 gates (`ASM`): crash-free >=99%, tutorial >=4/5, median enjoyment/fairness >=4, review sentiment and the remaining gates in release-legal.md §4 | Proceed/Tune/Fix/Stop gate; failed gate delays launch until fix + re-test |")
    A("")
    A("**Privacy:** no recording of minors without guardian consent; notes stored without personal data (participant codes only); no audio/video upload; consent forms stored separately from game data; participants can withdraw and ask for notes deletion. No in-game telemetry is collected; soft-launch evidence comes from opt-in surveys, store aggregates and support messages.")
    A("")
    A("## 7. Regression smoke list (run on every build)")
    A("")
    A("| # | Smoke case | TC IDs |")
    A("|---|---|---|")
    smoke = [("Boot→Menu→Hub→E-01→Seal→Complete→reload", "TC-UI-001, TC-CORE-015, TC-SAVE-001"),
             ("Keeper vs Soft boundary and exact diagnostics", "TC-CORE-006, TC-CORE-007, TC-CORE-008, TC-CORE-009, TC-CORE-010"),
             ("Bench rebuild saves and stats match runtime", "TC-UI-004, TC-UI-007, TC-CORE-001"),
             ("Recoil/Rewind before Seal; Seal permanence", "TC-CORE-013, TC-CORE-014, TC-CORE-015"),
             ("Mid-scene Pause→Bench→Resume", "TC-UI-010, TC-SAVE-004"),
             ("Focus loss auto-pause and resume", "TC-UI-015, TC-AUD-006"),
             ("Corrupt primary loads backup; error recovery", "TC-SAVE-002, TC-SAVE-003"),
             ("Restoration purchase confirm/insufficient/idempotent", "TC-UI-009, TC-ECO-002"),
             ("Dialogue skip/replay and journal", "TC-UI-011, TC-NAR-001"),
             ("Finale both choices and post-game Revisit", "TC-UI-014, TC-NAR-005, TC-NAR-006"),
             ("Sound-off completion of E-04 sample", "TC-A11Y-003, TC-AUD-005"),
             ("Reduced motion + 150% text on HUD/Bench", "TC-A11Y-005, TC-A11Y-007"),
             ("Keyboard-only and gamepad-only to first Seal", "TC-A11Y-008, TC-A11Y-009"),
             ("Deck/PC frame-rate and Exposure load budget", "TC-PERF-001, TC-PERF-002"),
             ("No purchase/ad/telemetry UI or network SDK", "TC-ETH-002, TC-PERF-005")]
    for i, (s, tc) in enumerate(smoke, 1):
        A(f"| {i} | {s} | {tc} |")
    A("")
    A("## 8. Acceptance checklist and compliance note")
    A("")
    A("- [x] Every requirement has priority, acceptance criterion and verification method; every requirement links to >=1 test (`30/30`).")
    A("- [x] Coverage meets the Standard traceability level: 106 actual test cases across every applicable area, with steps, expected results, priority and platform.")
    A("- [x] Every applicable area has real test cases, not just headings; N/A areas are explicitly recorded with reasons (ads/IAP/consent/notifications/daily/physics/mobile).")
    A("- [x] Simulator has explicit pass criteria and run counts (10,000 runs × 3 cohorts) and PASS result in `tools/economy_sim_result.json`; no ad simulator exists because no ads exist.")
    A("- [x] Playtest rounds (prototype, content/vertical slice, soft launch), participants, tasks, measures, privacy and iteration rules are set; Round 1/2/soft-launch are HOLD until run.")
    A("- [x] Device matrix (Minimum PC, Steam Deck, Recommended PC, accessibility review) and evidence storage convention are defined.")
    A("- [x] Regression smoke list exists (15 cases) and Gate 4/6 status is honest (`HOLD — awaiting prototype test results`; `HOLD — verification pending`).")
    A("- [x] No runtime test, playtest, hardware measurement or external audit is claimed as executed in this package; host-side design-data checks are labelled as such.")
    A("")
    A("Compliance note: this file owns test cases, coverage, device matrix, prototype protocol, playtest rounds, smoke list and honest gate outcomes. Gate definitions/thresholds live in `references/quality-gates-and-validation.md`; requirements in `registers/requirements.md`; rule constants in `mechanics.md`/`game_rules.py`; release criteria in `release-legal.md`; open items in `registers/open-questions.md`.")
    with open(os.path.join(DOCS, "test-notes.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")


def write_traceability(tmap):
    with open(os.path.join(REG, "traceability.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"])
        for rid, stmt, area, prio, source, acc, ver in REQS:
            design, system, comp, asset = REQ_META[rid]
            w.writerow(["requirement", rid, rid, design, system, comp, asset, ";".join(tmap[rid]), "Specified — execution HOLD", f"registers/requirements.md; {area}; {prio}"])
        for t in TESTS:
            first = t["reqs"][0]
            design, system, comp, asset = REQ_META[first]
            w.writerow(["test", t["id"], ";".join(t["reqs"]), design, system, comp, asset, t["id"], "Specified — execution HOLD", f"registers/requirements.md; test-notes.md §2; {t['area']}"])


def main():
    tmap = tests_by_req()
    write_requirements(tmap)
    write_test_notes(tmap)
    write_traceability(tmap)
    print(f"requirements: {len(REQS)}; tests: {len(TESTS)}; traceability rows: {len(REQS) + len(TESTS)}")


if __name__ == "__main__":
    main()
