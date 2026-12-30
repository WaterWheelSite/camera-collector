#!/usr/bin/env python3
"""Authoritative Camera Collector rule model used by design-data validators and the economy simulator.

This is a host-side reference model for the design package. It is not the Unity runtime.
"""
from __future__ import annotations

import math
from typing import Any

FRAMES = {
    "FRM-01": {"name": "Field 4x5 Frame", "reach": 0.0, "clarity": 1, "time_mod": 0.0},
    "FRM-02": {"name": "Rangefinder Frame", "reach": 2.0, "clarity": 0, "time_mod": -0.1},
    "FRM-03": {"name": "Studio View Frame", "reach": 4.0, "clarity": 2, "time_mod": 0.3},
    "FRM-FIRST": {"name": "First Camera Frame", "reach": 18.0, "clarity": 6, "time_mod": 0.0},
}
LENSES = {
    "LNS-TIME": {"name": "Time Lens Core", "layer": "TIME", "reach": 12.0},
    "LNS-REFL": {"name": "Reflection Lens Core", "layer": "REFLECTION", "reach": 11.0},
    "LNS-SPEC": {"name": "Spectral Lens Core", "layer": "SPECTRAL", "reach": 10.0},
    "LNS-MACRO": {"name": "Macro Lens Core", "layer": "MACRO", "reach": 6.0},
    "LNS-MOTION": {"name": "Motion Lens Core", "layer": "MOTION", "reach": 9.0},
    "LNS-FIRST": {"name": "First Lens Core", "layer": "LAST", "reach": 18.0},
}
PAIRS = {
    "THEN_HERE": {"name": "Then/Here", "lenses": ("LNS-TIME", "LNS-REFL"), "layers": ("TIME", "REFLECTION")},
    "SMALL_VISITORS": {"name": "Small Visitors", "lenses": ("LNS-SPEC", "LNS-MACRO"), "layers": ("SPECTRAL", "MACRO")},
    "TICK_TOCK": {"name": "Tick-Tock", "lenses": ("LNS-MACRO", "LNS-MOTION"), "layers": ("MACRO", "MOTION")},
    "MIRROR_MOVE": {"name": "Mirror Move", "lenses": ("LNS-REFL", "LNS-MOTION"), "layers": ("REFLECTION", "MOTION")},
    "AFTERIMAGE": {"name": "Afterimage", "lenses": ("LNS-TIME", "LNS-MOTION"), "layers": ("TIME", "MOTION")},
}
SHUTTERS = {
    "SHT-LEAF": {"name": "Leaf Shutter", "clarity": 0, "time_mod": -0.1},
    "SHT-FOCAL": {"name": "Focal-Plane Shutter", "clarity": 1, "time_mod": 0.0},
    "SHT-LONG": {"name": "Long-Exposure Shutter", "clarity": 2, "time_mod": 0.5},
}
FILMS = {
    "FILM-SILVER": {"name": "Silver Film", "bonus": ("low_light", "reflection")},
    "FILM-COLOR": {"name": "Color Film", "bonus": ("backlit", "shimmer")},
    "FILM-PAN": {"name": "Panchromatic Film", "bonus": ("motion", "low_light")},
    "FILM-ORTHO": {"name": "Ortho Film", "bonus": ("tiny", "none")},
}
FILTERS = {
    "FLT-NEUTRAL": {"name": "Neutral Filter", "bonus": ()},
    "FLT-AMBER": {"name": "Amber Filter", "bonus": ("low_light", "backlit")},
    "FLT-CYAN": {"name": "Cyan Filter", "bonus": ("reflection", "shimmer")},
    "FLT-POLAR": {"name": "Polarizer", "bonus": ("reflection", "motion")},
}
CONDITIONS = ("low_light", "backlit", "shimmer", "reflection", "motion", "tiny", "none")
MODULES = set(FRAMES) | set(LENSES) | set(SHUTTERS) | set(FILMS) | set(FILTERS)
DIRECT_PAIR_LENSES = {tuple(sorted(v["lenses"])) for v in PAIRS.values()}
FRAME_SAFE = 0.42
VELOCITY_TOLERANCE_M = 0.0
WINDOW_EDGE_TICKS = 0


class BuildError(ValueError):
    pass


STORY_ORDER = ["E-01", "E-02", "E-03", "E-04", "E-05", "E-06", "E-07", "E-08", "E-09", "E-10", "E-11", "E-12"]
BASE_MODULES = {"FRM-01", "LNS-TIME", "SHT-LEAF", "FILM-SILVER", "FLT-NEUTRAL"}
# Modules and recipes earned after sealing a story Exposure; available from the next story scene.
UNLOCKS_AFTER = {
    "E-01": {"FRM-02", "FLT-AMBER", "SHT-LONG"},
    "E-02": {"FLT-POLAR"},
    "E-03": {"LNS-REFL", "SHT-FOCAL", "FILM-COLOR", "FLT-CYAN"},
    "E-04": {"LNS-SPEC", "FILM-PAN"},
    "E-05": {"FRM-03", "PAIR:THEN_HERE"},
    "E-06": {"LNS-MACRO", "FILM-ORTHO"},
    "E-07": {"PAIR:SMALL_VISITORS"},
    "E-08": {"LNS-MOTION", "PAIR:TICK_TOCK"},
    "E-09": {"PAIR:MIRROR_MOVE"},
    "E-10": {"PAIR:AFTERIMAGE"},
    "E-11": {"FIRST"},
    "E-12": set(),
}
# Echo Study ID -> the story scene whose "available before" loadout the study uses.
# X-01 opens after E-02, so it uses the loadout available when E-03 begins, and so on.
STUDY_LOADOUT_AT = {"X-01": "E-03", "X-02": "E-07", "X-03": "E-10", "X-04": "E-12"}


def loadout_unlock_for_scene(scene_id: str) -> set[str]:
    """Return module and pair tokens available when a story scene first becomes playable."""
    if scene_id not in STORY_ORDER:
        raise KeyError(scene_id)
    idx = STORY_ORDER.index(scene_id)
    avail = set(BASE_MODULES)
    for sid in STORY_ORDER[:idx]:
        avail |= UNLOCKS_AFTER[sid]
    return avail


def available_for_scene(scene: dict[str, Any]) -> set[str]:
    sid = scene["id"]
    if sid.startswith("X-"):
        return loadout_unlock_for_scene(STUDY_LOADOUT_AT[sid])
    return loadout_unlock_for_scene(sid)


def compute_build(spec: dict[str, Any]) -> dict[str, Any]:
    if spec.get("first"):
        return {
            "first": True, "reach": 18.0, "clarity": 6, "exposure_time": 0.5,
            "layers": {"TIME", "REFLECTION", "SPECTRAL", "MACRO", "MOTION", "LAST"},
            "pair": None, "modules": ["FIRST"], "name": "First Camera",
        }
    frame_id = spec.get("frame")
    lenses = list(spec.get("lenses") or [])
    shutter_id = spec.get("shutter")
    film_id = spec.get("film")
    filter_id = spec.get("filter")
    if frame_id not in FRAMES or shutter_id not in SHUTTERS or film_id not in FILMS or filter_id not in FILTERS:
        raise BuildError("unknown frame, shutter, film or filter")
    if len(lenses) not in (1, 2) or any(l not in LENSES for l in lenses):
        raise BuildError("camera needs one lens core or one stable pair of lens cores")
    if "LNS-FIRST" in lenses:
        raise BuildError("First Camera must be built with the first flag")
    comp = len(lenses) == 2
    pair_name = None
    if comp:
        key = tuple(sorted(lenses))
        if key not in DIRECT_PAIR_LENSES:
            raise BuildError("unordered lens pair is not a stable spliced pair")
        pair_name = next(k for k, v in PAIRS.items() if tuple(sorted(v["lenses"])) == key)
        reach = min(LENSES[l]["reach"] for l in lenses) - 1.0
        base_time = 0.6
        clarity = -1
        layers = set(PAIRS[pair_name]["layers"])
    else:
        lens = lenses[0]
        reach = LENSES[lens]["reach"]
        base_time = 0.5
        clarity = 0
        layers = {LENSES[lens]["layer"]}
    frame = FRAMES[frame_id]
    shutter = SHUTTERS[shutter_id]
    reach += frame["reach"]
    exposure_time = max(0.3, base_time + frame["time_mod"] + shutter["time_mod"])
    exposure_time = round(exposure_time + 1e-9, 2)
    clarity += frame["clarity"] + shutter["clarity"]
    condition = spec.get("condition")
    film = FILMS[film_id]
    filt = FILTERS[filter_id]
    bonus = 0
    condition_used = False
    if condition:
        if condition not in CONDITIONS:
            raise BuildError(f"unknown condition tag {condition}")
        if condition in film["bonus"]:
            bonus += 1
            condition_used = True
        if condition in filt["bonus"]:
            bonus += 1
            condition_used = True
    return {
        "first": False, "frame": frame_id, "lenses": lenses, "shutter": shutter_id,
        "film": film_id, "filter": filter_id, "pair": pair_name, "layers": layers,
        "reach": round(reach, 2), "clarity": clarity + bonus, "exposure_time": exposure_time,
        "condition_bonus": bonus, "condition_used": condition_used,
        "base_clarity": clarity, "modules": [frame_id] + lenses + [shutter_id, film_id, filter_id],
    }


def condition_bonus(build: dict[str, Any], condition: str) -> int:
    if build.get("first"):
        return 0
    b = 0
    if condition in FILMS[build["film"]]["bonus"]:
        b += 1
    if condition in FILTERS[build["filter"]]["bonus"]:
        b += 1
    return b


def distance(fixation: dict[str, Any], spot: list[float]) -> float:
    fx, fy = fixation["focus"]
    sx = spot[0]
    sy = spot[1] if len(spot) > 1 else 0.0
    return math.hypot(fx - sx, (fy - sy) * 0.6)


def layer_supported(build: dict[str, Any], fixation: dict[str, Any]) -> bool:
    layer = fixation.get("layer")
    pair = fixation.get("pair")
    if layer == "LAST":
        return bool(build.get("first"))
    if pair:
        return build.get("pair") == pair
    if build.get("first"):
        return layer in build["layers"]
    return layer in build["layers"]


def check_tags(fixation: dict[str, Any]) -> list[str]:
    problems = []
    tags = fixation.get("tags") or []
    if len(tags) < 2 or len(tags) > 3:
        problems.append("a Fixation must have 2 or 3 anchor tags")
    for i, t in enumerate(tags, 1):
        dx, dy = float(t.get("dx", 0)), float(t.get("dy", 0))
        if abs(dx) > FRAME_SAFE or abs(dy) > FRAME_SAFE:
            problems.append(f"tag {i} lies outside the 84% safe frame")
    return problems


def diagnose(build: dict[str, Any], fixation: dict[str, Any], spot: list[float], available: set[str] | None = None) -> list[str]:
    """Return all failed conditions for a capture attempt. Empty list means Keeper Print."""
    issues = []
    if not layer_supported(build, fixation):
        issues.append(f"layer: needs {fixation.get('pair') or fixation.get('layer')}")
    d = distance(fixation, spot)
    if d > build["reach"] + 1e-9:
        issues.append(f"reach: needs {d:.2f} m, build has {build['reach']:.2f} m")
    clarity = build["clarity"]
    if not build.get("first"):
        # build["clarity"] was computed without condition; add for the target condition.
        clarity = build["base_clarity"] + condition_bonus(build, fixation["condition"])
    if clarity < fixation["min_clarity"]:
        issues.append(f"clarity: needs {fixation['min_clarity']}, build has {clarity}")
    if build["exposure_time"] > fixation["window_s"] + 1e-9:
        issues.append(f"time: needs <= {fixation['window_s']:.2f} s, build takes {build['exposure_time']:.2f} s")
    issues.extend(check_tags(fixation))
    if available is not None and not build.get("first"):
        for m in build["modules"]:
            if m not in available:
                issues.append(f"unlock: {m} is not available yet")
        if build.get("pair") and f"PAIR:{build['pair']}" not in available:
            issues.append(f"unlock: pair {build['pair']} is not available yet")
        for l in build.get("lenses", []):
            if l not in available:
                issues.append(f"unlock: {l} is not available yet")
        if build.get("frame") not in available:
            issues.append(f"unlock: {build.get('frame')} is not available yet")
    return issues


def validate_solution(fixation: dict[str, Any], available: set[str], is_first_only: bool = False) -> list[str]:
    sol = fixation.get("solution") or {}
    spot = sol.get("spot", fixation.get("spot"))
    if spot is None:
        return ["solution has no capture spot"]
    try:
        build = compute_build(sol)
    except BuildError as exc:
        return [f"invalid solution build: {exc}"]
    if is_first_only and not build.get("first"):
        return ["final LAST Fixation must use the First Camera"]
    return diagnose(build, fixation, spot, available)
