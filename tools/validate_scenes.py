#!/usr/bin/env python3
"""Validate exposure-scene/1 sample scenes and replay their authored solutions against game_rules."""
from __future__ import annotations

import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import game_rules as R  # noqa: E402

ROOT = os.path.dirname(HERE)
SCENES_DIR = os.path.join(ROOT, ".docs", "gameplan", "data", "scenes")

REQUIRED_SCENE = {"schema", "id", "quarter", "title", "tier", "type", "environment", "unlock_after",
                  "playable_seconds", "brief", "fixations", "echo_print", "hints", "story_beats", "music", "ambient_sfx"}
REQUIRED_FIX = {"id", "name", "layer", "pair", "condition", "min_clarity", "window_s", "focus", "spot",
                "tags", "recoil_id", "recoil", "resolves", "solution"}
TIERS = {"Tutorial", "Easy", "Medium", "Hard", "Expert", "Relax", "Bonus"}
TYPES = {"story", "relax", "bonus"}
LAYERS = {"TIME", "REFLECTION", "SPECTRAL", "MACRO", "MOTION", "LAST", None}


def validate_scene(scene: dict, path: str) -> tuple[list[str], list[str]]:
    errs, notes = [], []
    missing = REQUIRED_SCENE - set(scene)
    if missing:
        errs.append(f"missing scene fields: {sorted(missing)}")
    if scene.get("schema") != "exposure-scene/1":
        errs.append("schema must be exposure-scene/1")
    sid = scene.get("id", "?")
    if not (sid.startswith("E-") or sid.startswith("X-")) or len(sid) != 4 or not sid[2:].isdigit():
        errs.append(f"bad scene id {sid}")
    if scene.get("tier") not in TIERS:
        errs.append("bad tier")
    if scene.get("type") not in TYPES:
        errs.append("bad type")
    if len(scene.get("hints", {})) != 3 or set(scene.get("hints", {})) != {"read", "focus", "plan"}:
        errs.append("hints must contain read/focus/plan")
    try:
        avail = R.available_for_scene(scene)
    except Exception as exc:  # noqa: BLE001
        errs.append(f"cannot resolve loadout: {exc}")
        avail = set()
    fixes = scene.get("fixations") or []
    if scene.get("type") == "story" and len(fixes) != 3:
        errs.append("story scene must contain exactly 3 Fixations")
    if scene.get("type") in {"relax", "bonus"} and not (2 <= len(fixes) <= 3):
        errs.append("study scene must contain 2-3 Fixations")
    seen_ids, seen_recoil = set(), set()
    for fx in fixes:
        missing = REQUIRED_FIX - set(fx)
        if missing:
            errs.append(f"fixation missing fields: {sorted(missing)}")
            continue
        fid = fx["id"]
        if fid in seen_ids:
            errs.append(f"duplicate fixation id {fid}")
        seen_ids.add(fid)
        if fx["recoil_id"] in seen_recoil:
            errs.append(f"duplicate recoil id {fx['recoil_id']}")
        seen_recoil.add(fx["recoil_id"])
        if fx["layer"] not in LAYERS:
            errs.append(f"{fid}: bad layer {fx['layer']}")
        if fx["layer"] == "LAST" and not fx["solution"].get("first"):
            errs.append(f"{fid}: LAST layer requires First Camera")
        if fx["pair"] is not None and fx["pair"] not in R.PAIRS:
            errs.append(f"{fid}: unknown pair {fx['pair']}")
        if fx["condition"] not in R.CONDITIONS:
            errs.append(f"{fid}: unknown condition {fx['condition']}")
        if not (2 <= len(fx["tags"]) <= 3):
            errs.append(f"{fid}: must have 2-3 tags")
        if not fx["recoil"].strip() or not fx["resolves"].strip():
            errs.append(f"{fid}: recoil and resolves must be authored")
        issues = R.validate_solution(fx, avail, is_first_only=(fx["layer"] == "LAST"))
        if issues:
            errs.append(f"{fid}: " + "; ".join(issues))
        else:
            sol = fx["solution"]
            build = R.compute_build(sol)
            spot = sol.get("spot", fx["spot"])
            notes.append(
                f"{fid}: KEEPER — d={R.distance(fx, spot):.2f}m reach={build['reach']:.1f}m "
                f"clarity={fx['min_clarity']} (has {build['clarity'] if build.get('first') else build['base_clarity'] + R.condition_bonus(build, fx['condition'])}) "
                f"time={build['exposure_time']:.2f}s window={fx['window_s']:.2f}s"
            )
    echo = scene.get("echo_print")
    if scene.get("type") == "story":
        if not echo:
            errs.append("story scene needs an Echo Print")
        elif echo["id"] not in seen_ids:
            issues = R.validate_solution(echo, avail)
            if echo.get("reward") != 6:
                errs.append("Echo Print reward must be 6")
            if issues:
                errs.append(f"{echo['id']}: " + "; ".join(issues))
            else:
                notes.append(f"{echo['id']}: KEEPER Echo Print")
    elif echo is not None:
        errs.append("study scene must not carry an Echo Print reward")
    if not (scene.get("story_beats") if scene.get("type") == "story" else not scene.get("story_beats")):
        if scene.get("type") == "story":
            errs.append("story scene needs story beats")
        else:
            errs.append("study scene must not gate story beats")
    if scene.get("type") == "story":
        if len(scene.get("story_beats", [])) != 3:
            errs.append("story scene must list 3 story beats")
    return errs, notes


def run_fixtures() -> list[str]:
    """Negative fixtures prove the validator rejects broken data."""
    errors = []
    base_path = os.path.join(SCENES_DIR, "E-01.json")
    if not os.path.isfile(base_path):
        return ["E-01.json missing for fixture tests"]
    with open(base_path, encoding="utf-8") as f:
        base = json.load(f)
    import copy

    def expect_fail(name, mutate):
        s = copy.deepcopy(base)
        mutate(s)
        errs, _ = validate_scene(s, name)
        if not errs:
            errors.append(f"fixture {name} was not rejected")

    expect_fail("bad-schema", lambda s: s.update({"schema": "exposure-scene/0"}))
    expect_fail("missing-recoil", lambda s: s["fixations"][0].update({"recoil": ""}))
    expect_fail("outside-tags", lambda s: s["fixations"][0]["tags"][0].update({"dx": 0.9}))
    expect_fail("wrong-layer", lambda s: s["fixations"][0].update({"layer": "SPECTRAL"}))
    expect_fail("unreachable", lambda s: s["fixations"][0].update({"focus": [40.0, 2.0]}))
    expect_fail("no-echo", lambda s: s.update({"echo_print": None}))
    expect_fail("unknown-pair", lambda s: s["fixations"][0].update({"pair": "NOPE"}))
    return errors


def main() -> int:
    paths = sorted(glob.glob(os.path.join(SCENES_DIR, "*.json")))
    if not paths:
        print("FAIL: no scene JSON files found")
        return 1
    total_errors, passed = [], 0
    for p in paths:
        with open(p, encoding="utf-8") as f:
            scene = json.load(f)
        errs, notes = validate_scene(scene, p)
        print(f"[{'PASS' if not errs else 'FAIL'}] {os.path.basename(p)}")
        for n in notes:
            print("   " + n)
        for e in errs:
            print("   ERROR: " + e)
            total_errors.append(f"{os.path.basename(p)}: {e}")
        if not errs:
            passed += 1
    fixture_errors = run_fixtures()
    for e in fixture_errors:
        print("FIXTURE ERROR: " + e)
    total_errors.extend(fixture_errors)
    print(f"\nScenes: {passed}/{len(paths)} PASS; negative fixtures: {'PASS' if not fixture_errors else 'FAIL'}; errors: {len(total_errors)}")
    return 1 if total_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
