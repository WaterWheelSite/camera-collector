#!/usr/bin/env python3
"""Validate the Camera Collector Standard design package.

Checks deliverables, N/A absence, registers, scene data/replay, economy result,
asset register, prompt coverage, IDs, narrative line limits, counts and traceability.
Writes tools/validation_result.txt and exits 0 only when there are zero errors.
"""
from __future__ import annotations

import csv
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, ".docs", "gameplan")
sys.path.insert(0, HERE)
import asset_specs as AS  # noqa: E402
import validate_scenes as VS  # noqa: E402
from spec_tests import REQS, TESTS  # noqa: E402

errors: list[str] = []
warnings: list[str] = []
lines_out: list[str] = []


def err(msg: str):
    errors.append(msg)


def warn(msg: str):
    warnings.append(msg)


def read(rel: str) -> str:
    with open(os.path.join(DOCS, rel), encoding="utf-8") as f:
        return f.read()


def ok(cond: bool, msg: str, detail: str = ""):
    if cond:
        lines_out.append(f"PASS  {msg}" + (f" — {detail}" if detail else ""))
    else:
        err(msg + (f" — {detail}" if detail else ""))
        lines_out.append(f"FAIL  {msg}" + (f" — {detail}" if detail else ""))


REQUIRED = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "deliverable-manifest.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md", "levels.md", "narrative.md",
    "economy.md", "art-assets.md", "animation-audio.md", "technical-plan.md", "accessibility-localization.md",
    "release-legal.md", "asset-engine.md",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md", "registers/decision-log.md",
    "registers/open-questions.md", "registers/risk-register.md", "registers/policy-register.md", "registers/traceability.csv",
    "data/asset-register.csv", "data/scenes/README.md",
]
NA_ABSENT = ["simulation.md", "ai-procedural.md", "monetization.md", "retention.md", "analytics-privacy.md"]


def check_deliverables():
    missing = [rel for rel in REQUIRED if not os.path.isfile(os.path.join(DOCS, rel))]
    ok(not missing, "required deliverables present", f"{len(REQUIRED)} checked" + (f"; missing {missing}" if missing else ""))
    present_na = [rel for rel in NA_ABSENT if os.path.exists(os.path.join(DOCS, rel))]
    ok(not present_na, "N/A deliverable files absent", f"{len(NA_ABSENT)} N/A" + (f"; unexpected {present_na}" if present_na else ""))
    scenes = sorted(glob.glob(os.path.join(DOCS, "data", "scenes", "*.json")))
    ok(len(scenes) == 10, "10 sample scene JSON files present", str(len(scenes)))
    # placeholders / prohibited placeholder words
    for rel in REQUIRED:
        if not rel.endswith(".md"):
            continue
        text = read(rel)
        for bad in ["TBD", "TODO", "PLACEHOLDER_ID"]:
            if re.search(rf"\b{bad}\b", text):
                err(f"placeholder token {bad} found in {rel}")
        # 'etc.' is forbidden by skill document rules
        if re.search(r"\betc\.", text, re.IGNORECASE):
            warn(f"'etc.' found in {rel} — consider replacing with an explicit list")


def check_reuse():
    with open(os.path.join(DOCS, "reuse-register.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    req_cols = ["component_id", "name", "category", "status", "evidence", "capability_match", "dimension", "platform",
                "license_or_source", "integration_effort", "limitations", "tests", "decision", "rationale"]
    ok(len(rows) == 25, "reuse-register has 25 rows", str(len(rows)))
    ok(all(r.get("decision") in {"REUSE", "CONFIGURE", "COMPOSE", "EXTEND", "NEW", "REBUILD"} for r in rows), "reuse decisions use allowed labels")
    bad = [r["component_id"] for r in rows if any(not (r.get(c) or "").strip() for c in req_cols)]
    ok(not bad, "reuse rows have required fields", str(bad))
    from collections import Counter
    c = Counter(r["decision"] for r in rows)
    ok(c.get("NEW") == 16 and c.get("REUSE") == 8 and c.get("CONFIGURE") == 1, "reuse decision mix 16 NEW / 8 REUSE / 1 CONFIGURE", str(dict(c)))
    new_bad = [r["component_id"] for r in rows if r["decision"] == "NEW" and len((r["rationale"] or "").strip()) < 15]
    ok(not new_bad, "NEW reuse rows include rationale", str(new_bad))


def check_assets():
    with open(os.path.join(DOCS, "data", "asset-register.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    cols = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot",
            "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig",
            "lod", "collision", "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
    ok(list(rows[0].keys()) == cols if rows else False, "asset-register has 23 contract columns")
    ok(len(rows) == 203 and len({r["asset_id"] for r in rows}) == 203, "asset-register has 203 unique rows (201 generated + 2 fonts)", str(len(rows)))
    core = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot",
            "import_settings", "variants", "licence", "source", "acceptance_check", "status"]
    bad = [r["asset_id"] for r in rows if any(not (r.get(c) or "").strip() for c in core)]
    ok(not bad, "asset-register core fields non-empty", str(bad[:5]))
    mesh_bad = [r["asset_id"] for r in rows if r["representation"] == "mesh" and any(not (r.get(c) or "").strip() for c in ["mesh", "rig", "lod", "collision", "materials_or_textures"])]
    ok(not mesh_bad, "3D mesh rows include mesh/rig/LOD/collision/materials", str(mesh_bad[:5]))
    fonts = [r for r in rows if r["asset_id"].startswith("AST-FONT-")]
    ok(len(fonts) == 2, "2 OFL font rows in asset register", str([f["asset_id"] for f in fonts]))
    non_font = [r for r in rows if not r["asset_id"].startswith("AST-FONT-")]
    ok(all(r["generation_prompt"].strip() and not r["generation_prompt"].startswith("N/A") for r in non_font), "all generated asset rows have prompts")
    ok(all(r["generation_prompt"].startswith("N/A — sourced") for r in fonts), "fonts are source-only prompts N/A")
    two_d = [r for r in rows if r["asset_id"].startswith("AST-ENV-") or r["category"] in ("UI panel", "UI button state", "UI icon", "HUD element", "Map asset", "Album print", "VFX sprite sheet", "Store / launch asset", "Camera component", "Character portrait")]
    bad2 = [r["asset_id"] for r in two_d if not (r.get("slicing_or_atlas") or "").strip() or not (r.get("sorting_or_occlusion") or "").strip()]
    ok(not bad2, "2D asset rows include slicing/atlas and sorting fields", str(bad2[:5]))
    # family counts from specs
    vis = AS.get_visuals()
    from collections import Counter
    cat = Counter(v["category"] for v in vis)
    expected = {"Environment layer": 20, "Character mesh": 5, "Character portrait": 5, "World object": 22, "UI panel": 8,
                "UI button state": 27, "UI icon": 26, "HUD element": 10, "Map asset": 15, "Album print": 16,
                "VFX sprite sheet": 12, "Store / launch asset": 10}
    for k, n in expected.items():
        ok(cat.get(k, 0) == n, f"asset family {k} count = {n}", str(cat.get(k, 0)))
    ok(sum(n for k, n in cat.items() if k.startswith("Camera component")) == 25, "camera component assets = 25")
    ok(len(vis) == 201, "generated visual/store/FX assets = 201", str(len(vis)))


def check_asset_engine():
    text = read("asset-engine.md")
    ok("**Coverage result: PASS — zero missing prompts.**" in text, "asset-engine coverage PASS statement")
    ok("| Total generated outputs | 363 |" in text, "asset-engine summary total generated = 363")
    ok("| Source-only assets | 176 |" in text, "asset-engine summary source-only = 176")
    ok("| Missing assets (must be 0) | 0 |" in text, "asset-engine Missing = 0")
    ok("| Prompt check failures (must be 0) | 0 |" in text, "asset-engine Prompt failures = 0")
    sec7 = text.split("## 7. Source-only and non-generated assets", 1)
    before = sec7[0] if len(sec7) == 2 else ""
    after = sec7[1].split("## 8.", 1)[0] if len(sec7) == 2 else ""
    ast_prompt_rows = re.findall(r"^\| `AST-[^`]+` \|", before, re.M)
    sfx_rows = re.findall(r"^\| `SFX-[A-Z]+-\d{3}-v\d+` \|", before, re.M)
    mus_rows = re.findall(r"^\| `MUS-[^`]+` \|", before, re.M)
    ok(len(ast_prompt_rows) == 201, "asset-engine visual/store/FX prompt rows = 201", str(len(ast_prompt_rows)))
    ok(len(sfx_rows) == 148, "asset-engine SFX variant prompt rows = 148", str(len(sfx_rows)))
    ok(len(mus_rows) == 14, "asset-engine MUS file prompt rows = 14", str(len(mus_rows)))
    font_rows = re.findall(r"^\| `AST-FONT-\d{3}` \|", after, re.M)
    anm_rows = re.findall(r"^\| `ANM-[A-Z]+-\d{3}` \|", after, re.M)
    hap_rows = re.findall(r"^\| `HAP-\d{3}` \|", after, re.M)
    ok(len(font_rows) == 2, "source-only font rows = 2", str(len(font_rows)))
    ok(len(anm_rows) == 166, "source-only authored ANM rows = 166", str(len(anm_rows)))
    ok(len(hap_rows) == 8, "source-only haptic rows = 8", str(len(hap_rows)))
    ok(len(ast_prompt_rows) + len(sfx_rows) + len(mus_rows) == 363, "prompt rows sum to 363")
    temp_prompt_rows = [ln for ln in before.splitlines() if "TEMP-ASSET" in ln and ln.startswith("| `")]
    ok(not temp_prompt_rows, "no TEMP-ASSET final prompt rows")
    # prompt quality spot checks
    bad_2d = []
    for ln in before.splitlines():
        if ln.startswith("| `AST-UI-") and not ln.startswith("| `AST-UI-ALBUM-") and "2.5D soft-depth UI" not in ln:
            bad_2d.append(ln[:40])
    ok(not bad_2d, "every UI-component prompt repeats the 2.5D soft-depth UI style anchor", str(bad_2d[:3]))
    bad_sfx = [ln[:30] for ln in before.splitlines() if ln.startswith("| `SFX-") and not all(x in ln for x in ["length ", "mix target group", "Avoid:", "peak below -1 dBTP"])]
    ok(not bad_sfx, "every SFX prompt row states length, mix target, loudness/peak and avoid list", str(bad_sfx[:3]))
    bad_mus = [ln[:30] for ln in before.splitlines() if ln.startswith("| `MUS-") and not all(x in ln for x in ["BPM", "Music group", "Do not use", "peak below -1 dBTP"])]
    ok(not bad_mus, "every MUS prompt row states BPM, mix group, loudness/peak and avoid list", str(bad_mus[:3]))


def check_animation_audio():
    a = read("animation-audio.md")
    anm = AS.get_anm_rows()
    missing = [x["id"] for x in anm if f"`{x['id']}`" not in a]
    ok(not missing, "all 178 ANM IDs listed in animation-audio.md", str(missing[:5]))
    ok(len(anm) == 178 and len({x['id'] for x in anm}) == 178, "ANM total 178 unique")
    sfx_ids = [sid for _g, items in AS.SFX_GROUPS.items() for sid, _n, _v, _d, _l in items]
    miss_sfx = [s for s in sfx_ids if f"`{s}`" not in a]
    ok(len(sfx_ids) == 76 and not miss_sfx, "all 76 SFX bases listed in animation-audio.md", str(miss_sfx[:5]))
    mus_ids = [m[0] for m in AS.MUSIC]
    miss_mus = [m for m in mus_ids if f"`{m}`" not in a]
    ok(len(mus_ids) == 14 and not miss_mus, "all 14 MUS file/stem IDs listed in animation-audio.md", str(miss_mus[:5]))
    haps = [f"HAP-{i:03d}" for i in range(1, 9)]
    ok(all(f"`{h}`" in a for h in haps), "all 8 HAP IDs listed in animation-audio.md")


def check_scenes():
    files = sorted(glob.glob(os.path.join(DOCS, "data", "scenes", "*.json")))
    passed = 0
    for p in files:
        with open(p, encoding="utf-8") as f:
            sc = json.load(f)
        e, _notes = VS.validate_scene(sc, p)
        if e:
            err(f"scene {os.path.basename(p)}: {e}")
        else:
            passed += 1
    ok(passed == 10 and len(files) == 10, "scene validator: 10/10 sample scenes PASS", f"{passed}/{len(files)}")
    fx = VS.run_fixtures()
    ok(not fx, "scene validator negative fixtures rejected", str(fx))
    # story beat coverage in sample/launch data vs narrative narrative table
    narr = read("narrative.md")
    story_beats_in_scenes = set()
    for p in files:
        with open(p, encoding="utf-8") as f:
            sc = json.load(f)
        if sc["type"] == "story":
            story_beats_in_scenes.update(sc["story_beats"])
    ok(len(story_beats_in_scenes) == 24, "sample story scenes reference 24 distinct STB beats", str(len(story_beats_in_scenes)))


def check_narrative():
    text = read("narrative.md")
    rows = [ln for ln in text.splitlines() if re.match(r"^\| `STB-\d{3}` \|", ln)]
    ok(len(rows) == 40, "narrative delivery table has 40 STB rows", str(len(rows)))
    bad_lines, bad_rows, ids = [], [], []
    for ln in rows:
        m = re.match(r"^\| `(STB-\d{3})` \|", ln)
        if m:
            ids.append(m.group(1))
        quoted = re.findall(r'"([^"]+)"', ln)
        if len(quoted) != 2:
            bad_rows.append((m.group(1) if m else "?", len(quoted)))
        for q in quoted:
            if len(q) > 72:
                bad_lines.append((m.group(1) if m else "?", len(q)))
        if "| Yes |" not in ln:
            bad_rows.append((m.group(1) if m else "?", "not skippable"))
    ok(sorted(ids) == [f"STB-{i:03d}" for i in range(1, 41)], "STB-001..STB-040 all present once", f"{len(ids)} rows")
    ok(not bad_rows, "every beat has exactly 2 lines and Skippable=Yes", str(bad_rows[:5]))
    ok(not bad_lines, "every beat line is <=72 characters", str(bad_lines[:5]))
    cast = re.findall(r"^\| `CH-\d{2}` \|", text, re.M)
    ok(len(cast) == 5, "cast table has CH-01..CH-05", str(len(cast)))
    ok("CHOICE-A" in text and "CHOICE-B" in text and "The Keeper's Exposure" in text and "The Unfinished Frame" in text, "two equal endings and choice IDs present")


def check_registers():
    def ids_in(rel, pat):
        return re.findall(pat, read(rel), re.M)
    reqs = ids_in("registers/requirements.md", r"^\| `REQ-\d{3}` \|")
    ok(len(reqs) == 30, "requirements.md has 30 REQ rows", str(len(reqs)))
    asms = ids_in("registers/assumptions.md", r"^\| `ASM-\d{3}` \|")
    ok(len(asms) == 31, "assumptions.md has 31 ASM rows", str(len(asms)))
    decs = ids_in("registers/decision-log.md", r"^\| `DEC-\d{3}` \|")
    ok(len(decs) == 26, "decision-log.md has 26 DEC rows", str(len(decs)))
    oqs = ids_in("registers/open-questions.md", r"^\| `OQ-\d{3}` \|")
    ok(len(oqs) == 14, "open-questions.md has 14 OQ rows", str(len(oqs)))
    rsks = ids_in("registers/risk-register.md", r"^\| `RSK-\d{3}` \|")
    ok(len(rsks) == 18, "risk-register.md has 18 RSK rows", str(len(rsks)))
    pols = ids_in("registers/policy-register.md", r"^\| `POL-\d{3}` \|")
    ok(len(pols) == 12, "policy-register.md has 12 POL rows", str(len(pols)))
    ok(all("http" in ln and "2026-12-30" in ln and "2027-03-31" in ln for ln in read("registers/policy-register.md").splitlines() if re.match(r"^\| `POL-\d{3}` \|", ln)), "every POL row has URL, checked date, next review")
    eths = ids_in("ethics-audit.md", r"^\| `ETH-\d{3}` \|")
    ok(len(eths) == 56, "ethics-audit.md has 56 ETH rows", str(len(eths)))
    eth_text = read("ethics-audit.md")
    eq_cover = [f"EQ-{i:02d}" for i in range(1, 22) if f"`EQ-{i:02d}`" in eth_text]
    ok(len(eq_cover) == 21, "ethics audit covers EQ-01..EQ-21", str(len(eq_cover)))
    eth_rows = [ln for ln in eth_text.splitlines() if re.match(r"^\| `ETH-\d{3}` \|", ln)]
    ok(all("| PASS |" in ln for ln in eth_rows), "all 56 ETH rows are PASS at design")
    dms = ids_in("reward-map.md", r"^\| `DM-\d{3}` \|")
    ok(len(dms) == 32, "reward-map.md has 32 DM rows", str(len(dms)))
    screens = re.findall(r"^### `SCR-[A-Z0-9]+-\d{2}`", read("screens-and-ui.md"), re.M)
    ok(len(screens) == 28, "screens-and-ui.md specifies 28 screens", str(len(screens)))
    # traceability
    with open(os.path.join(DOCS, "registers", "traceability.csv"), encoding="utf-8") as f:
        tr = list(csv.DictReader(f))
    ok(len(tr) == 136, "traceability.csv has 136 rows (30 requirement + 106 test)", str(len(tr)))
    tset = {t["id"] for t in TESTS}
    tr_tests = {r["test_id"].split(";")[0] for r in tr if r["entity_type"] == "test"}
    ok(tset <= tr_tests, "every test appears in traceability.csv", str(len(tset - tr_tests)))
    req_ids = {r[0] for r in REQS}
    uncovered = [r for r in req_ids if not any(r in t["reqs"] for t in TESTS)]
    ok(not uncovered, "every requirement has >=1 linked test", str(uncovered))
    # id registry presence
    reg = read("registers/id-registry.md")
    required_ids = ["REQ-030", "ASM-031", "DEC-026", "OQ-014", "RSK-018", "POL-012", "ETH-056", "DM-032", "TC-PT-003",
                    "AST-STORE-010", "AST-UI-BTN-PRIMARY-default", "AST-FONT-002", "ANM-FX-012", "SFX-RWD-010-v2",
                    "MUS-009", "HAP-008", "E-12", "X-02", "CHOICE-A", "CHOICE-B", "ALB-END-A", "CUR-01"]
    missing_ids = [i for i in required_ids if i not in reg]
    ok(not missing_ids, "id-registry contains required key IDs", str(missing_ids))


def check_tests_and_manifest():
    ok(len(REQS) == 30 and len(TESTS) == 106, "spec_tests: 30 requirements, 106 test cases", f"{len(REQS)}/{len(TESTS)}")
    ok(len({t['id'] for t in TESTS}) == 106, "test IDs are unique")
    tn = read("test-notes.md")
    missing = [t["id"] for t in TESTS if f"`{t['id']}`" not in tn]
    ok(not missing, "every TC ID appears in test-notes.md", str(missing[:5]))
    for marker in ["HOLD — awaiting prototype test results", "TEMP-ASSET-001", "TEMP-ASSET-014", "Regression smoke list", "Device, environment and evidence matrix"]:
        ok(marker in tn, f"test-notes contains: {marker}")
    dm_manifest = read("deliverable-manifest.md")
    ok("N/A —" in dm_manifest and "| `DEL-031` |" in dm_manifest, "deliverable manifest has N/A reasons and DEL-031")
    # every manifest DEL row has Written or N/A
    rows = [ln for ln in dm_manifest.splitlines() if re.match(r"^\| `DEL-\d{3}` \|", ln)]
    ok(len(rows) == 31 and all(("| Written" in ln or "| N/A —" in ln) for ln in rows), "all 31 manifest rows are Written or N/A — reason", str(len(rows)))


def check_economy():
    p = os.path.join(HERE, "economy_sim_result.json")
    ok(os.path.isfile(p), "economy_sim_result.json exists")
    if os.path.isfile(p):
        r = json.load(open(p, encoding="utf-8"))
        ok(r.get("result") == "PASS" and all(r.get("checks", {}).values()), "economy simulator result PASS and all checks true", str(r.get("checks")))
        ok(r.get("runs_per_cohort") == 10000 and r.get("cohort_count") == 3, "economy simulator 10,000 runs x 3 cohorts")
        ok(r.get("max_earn") == 480 and r.get("total_sinks") == 480, "economy totals 480 earned / 480 sinks")
        cohorts = r.get("cohorts", {})
        ok(all(c["negative_balance_runs"] == 0 and c["blocked_story_runs"] == 0 and c["story_completion_rate"] == 1.0 for c in cohorts.values()), "economy cohorts: 0 negative, 0 blocked, 100% story completion")


def check_tools_output():
    # scenes validation direct covered; check package files generated counts
    ok(os.path.isfile(os.path.join(HERE, "game_rules.py")) and os.path.isfile(os.path.join(HERE, "asset_specs.py")), "host rule model and asset specs present")


def main() -> int:
    check_deliverables()
    check_reuse()
    check_assets()
    check_asset_engine()
    check_animation_audio()
    check_scenes()
    check_narrative()
    check_registers()
    check_tests_and_manifest()
    check_economy()
    check_tools_output()
    from collections import Counter
    result = "PASS" if not errors else "FAIL"
    header = [f"Camera Collector package validation — {result}",
              f"Errors: {len(errors)}; Warnings: {len(warnings)}",
              f"Checks passed: {sum(1 for l in lines_out if l.startswith('PASS'))}; failed: {sum(1 for l in lines_out if l.startswith('FAIL'))}",
              ""]
    out = header + lines_out
    if warnings:
        out += ["", "WARNINGS:"] + [f"- {w}" for w in warnings]
    if errors:
        out += ["", "ERRORS:"] + [f"- {e}" for e in errors]
    out += ["", "Note: these are host-side design-data/tooling checks, not Unity runtime, device, accessibility or playtest evidence. Gate 4 and Gate 6 remain HOLD."]
    with open(os.path.join(HERE, "validation_result.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print(f"PACKAGE VALIDATION: {result} — {len(errors)} errors, {len(warnings)} warnings; {sum(1 for l in lines_out if l.startswith('PASS'))} checks passed")
    for e in errors:
        print("ERROR:", e)
    for w in warnings:
        print("WARN:", w)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
