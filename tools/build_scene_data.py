#!/usr/bin/env python3
"""Write the 10 fully specified sample scenes as exposure-scene/1 JSON files."""
from __future__ import annotations

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, ".docs", "gameplan", "data", "scenes")


def tag(dx, dy):
    return {"dx": dx, "dy": dy}


def sol(frame, lenses, shutter, film, filt, spot):
    return {"frame": frame, "lenses": lenses, "shutter": shutter, "film": film, "filter": filt, "spot": spot}


def fix(fid, name, layer, pair, condition, clarity, window, focus, spot, tags, recoil_id, recoil, resolves, solution):
    return {
        "id": fid, "name": name, "layer": layer, "pair": pair, "condition": condition,
        "min_clarity": clarity, "window_s": window, "focus": focus, "spot": spot,
        "tags": tags, "recoil_id": recoil_id, "recoil": recoil, "resolves": resolves,
        "solution": solution,
    }


SCENES = []

SCENES.append({
    "schema": "exposure-scene/1", "id": "E-01", "quarter": "Q1", "title": "The Street That Wasn't",
    "tier": "Tutorial", "type": "story", "environment": "ENV-Q1", "unlock_after": None,
    "playable_seconds": [900, 1200],
    "brief": "Repair the Field Camera, reveal the bakery doorway and seal your first Exposure.",
    "fixations": [
        fix("FIX-E01-1", "The Missing Bakery Door", "TIME", None, "low_light", 2, 1.5, [11.5, 2.2], [8.0, 0.0],
            [tag(-0.28, 0.14), tag(0.28, 0.14)], "RC-E01-1",
            "The modern 'closed' shutter stencil becomes a flour-dusted bakery door.",
            "The bakery doorway becomes solid; Nico can cross the lane threshold.",
            sol("FRM-01", ["LNS-TIME"], "SHT-LEAF", "FILM-SILVER", "FLT-NEUTRAL", [8.0, 0.0])),
        fix("FIX-E01-2", "The Morning Window", "TIME", None, "low_light", 2, 1.2, [6.0, 2.5], [4.0, 0.0],
            [tag(-0.26, 0.10), tag(0.0, -0.16), tag(0.26, 0.10)], "RC-E01-2",
            "A blank shop window gains hand-painted loaf silhouettes and a warm interior light.",
            "A plank bridge unfolds from the window ledge to the opposite pavement.",
            sol("FRM-01", ["LNS-TIME"], "SHT-LEAF", "FILM-SILVER", "FLT-NEUTRAL", [4.0, 0.0])),
        fix("FIX-E01-3", "The Painted Street Sign", "TIME", None, "reflection", 2, 1.0, [15.5, 1.5], [12.0, 0.0],
            [tag(-0.30, 0.05), tag(0.30, 0.05)], "RC-E01-3",
            "A wet-pavement reflection reveals the old 'Lantern Row' hand-lettered sign; the modern parking sign fades.",
            "The lane's old name is readable and the Exposure Plate wakes at the end of the street.",
            sol("FRM-01", ["LNS-TIME"], "SHT-LEAF", "FILM-SILVER", "FLT-NEUTRAL", [12.0, 0.0])),
    ],
    "echo_print": {
        "id": "ECH-E01-1", "name": "Chalk Bread List", "layer": "TIME", "pair": None, "condition": "low_light",
        "min_clarity": 2, "window_s": 1.0, "focus": [2.0, 3.2], "spot": [1.0, 0.0],
        "tags": [tag(-0.24, 0.10), tag(0.24, 0.10)], "reward": 6,
        "solution": sol("FRM-01", ["LNS-TIME"], "SHT-LEAF", "FILM-SILVER", "FLT-NEUTRAL", [1.0, 0.0]),
    },
    "hints": {
        "read": "The bakery doorway is a Time Fixation. The Field Camera already carries the Time lens.",
        "focus": "Stand on the chalk mark, frame both tags and release inside the 1.5 s window.",
        "plan": "Use Field 4x5 + Time + Leaf + Silver + Neutral at the doorway, window and wet sign reflection.",
    },
    "story_beats": ["STB-001", "STB-002", "STB-003"], "music": "MUS-002", "ambient_sfx": "SFX-AMB-001",
})

SCENES.append({
    "schema": "exposure-scene/1", "id": "E-02", "quarter": "Q1", "title": "Bakery at Half-Past",
    "tier": "Easy", "type": "story", "environment": "ENV-Q1", "unlock_after": "E-01",
    "playable_seconds": [1200, 1800],
    "brief": "Catch three moments of the baker's morning before the last trace of the bakery fades.",
    "fixations": [
        fix("FIX-E02-1", "Flour on the Morning Air", "TIME", None, "backlit", 2, 0.5, [16.0, 2.5], [10.0, 0.0],
            [tag(-0.28, 0.14), tag(0.28, 0.14)], "RC-E02-1",
            "A warm flurry of flour appears in the sunlit doorway; one modern delivery flyer fades from the wall.",
            "The doorway opens and a flour-dusted step becomes climbable.",
            sol("FRM-01", ["LNS-TIME"], "SHT-LEAF", "FILM-SILVER", "FLT-AMBER", [10.0, 0.0])),
        fix("FIX-E02-2", "Rising Loaves", "TIME", None, "low_light", 3, 1.2, [7.0, 3.0], [3.0, 0.0],
            [tag(-0.26, 0.08), tag(0.26, 0.08), tag(0.0, -0.15)], "RC-E02-2",
            "Trays of unbaked loaves appear behind the window; the present display shelf loses one plastic sign.",
            "The window shelf lowers into a walkable bridge across the delivery alley.",
            sol("FRM-01", ["LNS-TIME"], "SHT-LEAF", "FILM-SILVER", "FLT-AMBER", [3.0, 0.0])),
        fix("FIX-E02-3", "The Baker's Handprint", "TIME", None, "none", 2, 1.0, [22.0, 2.0], [14.0, 0.0],
            [tag(-0.30, 0.10), tag(0.30, 0.10)], "RC-E02-3",
            "A flour handprint appears on the glass door; a fresh rent notice in the present fades to blank paper.",
            "The bakery's back door opens onto the old delivery yard.",
            sol("FRM-02", ["LNS-TIME"], "SHT-LONG", "FILM-SILVER", "FLT-AMBER", [14.0, 0.0])),
    ],
    "echo_print": {
        "id": "ECH-E02-1", "name": "The First Tray", "layer": "TIME", "pair": None, "condition": "backlit",
        "min_clarity": 2, "window_s": 0.5, "focus": [25.0, 4.0], "spot": [20.0, 0.0],
        "tags": [tag(-0.26, 0.10), tag(0.26, 0.10)], "reward": 6,
        "solution": sol("FRM-01", ["LNS-TIME"], "SHT-LEAF", "FILM-SILVER", "FLT-AMBER", [20.0, 0.0]),
    },
    "hints": {
        "read": "Amber Filter adds Clarity on backlit and low-light Fixations. The floor stamp marks a longer shot.",
        "focus": "The handprint is plain: use the Rangefinder with the Long shutter and release at 1.0 s.",
        "plan": "Field + Time + Leaf + Silver + Amber for the first two; Rangefinder + Time + Long + Silver + Amber for the handprint.",
    },
    "story_beats": ["STB-004", "STB-005", "STB-006"], "music": "MUS-002", "ambient_sfx": "SFX-AMB-001",
})

SCENES.append({
    "schema": "exposure-scene/1", "id": "E-04", "quarter": "Q2", "title": "The Drowned Gallery",
    "tier": "Medium", "type": "story", "environment": "ENV-Q2", "unlock_after": "E-03",
    "playable_seconds": [1200, 1800],
    "brief": "Use the Reflection lens to reveal a gallery under the water surface and the old bathhouse clock.",
    "fixations": [
        fix("FIX-E04-1", "Sunken Gallery Door", "REFLECTION", None, "reflection", 3, 0.5, [17.0, 2.0], [8.0, 0.0],
            [tag(-0.28, 0.12), tag(0.28, 0.12)], "RC-E04-1",
            "A tiled gallery doorway appears beneath the waterline; a modern hazard notice fades to a vintage mosaic.",
            "The gallery door rises as a solid tiled landing across the pool.",
            sol("FRM-01", ["LNS-REFL"], "SHT-FOCAL", "FILM-COLOR", "FLT-CYAN", [8.0, 0.0])),
        fix("FIX-E04-2", "The Drowned Chandelier", "REFLECTION", None, "shimmer", 3, 0.5, [5.0, 3.5], [0.5, 0.0],
            [tag(-0.26, 0.08), tag(0.26, 0.08), tag(0.0, -0.15)], "RC-E04-2",
            "A chandelier of glass floats in the reflection; the present pool loses one ugly fluorescent tube.",
            "The chandelier lowers a ring of light that reveals the first gallery step.",
            sol("FRM-01", ["LNS-REFL"], "SHT-FOCAL", "FILM-COLOR", "FLT-CYAN", [0.5, 0.0])),
        fix("FIX-E04-3", "The Old Bathhouse Clock", "REFLECTION", None, "reflection", 4, 1.0, [23.0, 3.0], [14.0, 0.0],
            [tag(-0.30, 0.10), tag(0.30, 0.10)], "RC-E04-3",
            "The clock shows forty years ago in the water; the present digital clock above it goes blank.",
            "The clock hand swings down into a bridge to the far gallery.",
            sol("FRM-02", ["LNS-REFL"], "SHT-LONG", "FILM-SILVER", "FLT-CYAN", [14.0, 0.0])),
    ],
    "echo_print": {
        "id": "ECH-E04-1", "name": "Towel Rail Reflection", "layer": "REFLECTION", "pair": None, "condition": "backlit",
        "min_clarity": 2, "window_s": 0.5, "focus": [2.0, 4.0], "spot": [0.0, 0.0],
        "tags": [tag(-0.24, 0.08), tag(0.24, 0.08)], "reward": 6,
        "solution": sol("FRM-01", ["LNS-REFL"], "SHT-FOCAL", "FILM-COLOR", "FLT-CYAN", [0.0, 0.0]),
    },
    "hints": {
        "read": "All three subjects are Reflection Fixations. Cyan Filter and Color Film add Clarity on shimmer.",
        "focus": "The clock needs 4 Clarity and 1.0 s: Rangefinder, Long shutter, Silver Film and Cyan Filter.",
        "plan": "Camera A: Field + Reflection + Focal + Color + Cyan. Camera B: Rangefinder + Reflection + Long + Silver + Cyan.",
    },
    "story_beats": ["STB-010", "STB-011", "STB-012"], "music": "MUS-003", "ambient_sfx": "SFX-AMB-002",
})

SCENES.append({
    "schema": "exposure-scene/1", "id": "E-05", "quarter": "Q2", "title": "Guests in the Chlorine",
    "tier": "Medium", "type": "story", "environment": "ENV-Q2", "unlock_after": "E-04",
    "playable_seconds": [1200, 1800],
    "brief": "Switch to the Spectral lens and photograph the forgotten guests who still sit by the empty pool.",
    "fixations": [
        fix("FIX-E05-1", "Guest in the Deep End", "SPECTRAL", None, "shimmer", 3, 0.5, [14.0, 2.5], [6.0, 0.0],
            [tag(-0.28, 0.10), tag(0.28, 0.10)], "RC-E05-1",
            "A polite pale guest appears at the pool edge; one empty deck chair now holds a folded towel.",
            "The guest points to the diving board, lowering it to a walkable gangway.",
            sol("FRM-02", ["LNS-SPEC"], "SHT-FOCAL", "FILM-COLOR", "FLT-CYAN", [6.0, 0.0])),
        fix("FIX-E05-2", "The Floating Towel", "SPECTRAL", None, "reflection", 4, 1.0, [22.0, 2.0], [13.0, 0.0],
            [tag(-0.26, 0.08), tag(0.26, 0.08), tag(0.0, -0.15)], "RC-E05-2",
            "A spectral towel floats on the water reflection; a modern pool-depth sign fades to a painted depth mark.",
            "The towel settles as a stepping-stone in the shallow end.",
            sol("FRM-01", ["LNS-SPEC"], "SHT-LONG", "FILM-SILVER", "FLT-CYAN", [13.0, 0.0])),
        fix("FIX-E05-3", "Poolside Guest Book", "SPECTRAL", None, "shimmer", 4, 0.5, [4.0, 3.0], [0.5, 0.0],
            [tag(-0.30, 0.10), tag(0.30, 0.10)], "RC-E05-3",
            "The guest book fills with names in soft light; the present lost-property clipboard empties.",
            "The guest book stamps the last tile into place and wakes the Exposure Plate.",
            sol("FRM-01", ["LNS-SPEC"], "SHT-FOCAL", "FILM-COLOR", "FLT-CYAN", [0.5, 0.0])),
    ],
    "echo_print": {
        "id": "ECH-E05-1", "name": "The Last Lane Float", "layer": "SPECTRAL", "pair": None, "condition": "low_light",
        "min_clarity": 3, "window_s": 0.5, "focus": [28.0, 3.0], "spot": [20.0, 0.0],
        "tags": [tag(-0.24, 0.08), tag(0.24, 0.08)], "reward": 6,
        "solution": sol("FRM-01", ["LNS-SPEC"], "SHT-FOCAL", "FILM-PAN", "FLT-POLAR", [20.0, 0.0]),
    },
    "hints": {
        "read": "Spectral Fixations need the Spectral lens. Color and Cyan add Clarity on shimmer; Silver and Cyan on reflection.",
        "focus": "The towel is far and needs 1.0 s: Field, Spectral, Long shutter, Silver and Cyan.",
        "plan": "Rangefinder + Spectral + Focal + Color + Cyan for the guest; Field + Spectral + Long + Silver + Cyan for the towel; Field + Spectral + Focal + Color + Cyan for the book.",
    },
    "story_beats": ["STB-013", "STB-014", "STB-015"], "music": "MUS-003", "ambient_sfx": "SFX-AMB-002",
})

SCENES.append({
    "schema": "exposure-scene/1", "id": "E-06", "quarter": "Q2", "title": "Mirror Bath",
    "tier": "Hard", "type": "story", "environment": "ENV-Q2", "unlock_after": "E-05",
    "playable_seconds": [1500, 2100],
    "brief": "Splice Time and Reflection to align two bathhouses, then use a second camera for the old entrance.",
    "fixations": [
        fix("FIX-E06-1", "Mirror Bath: Then and Here", "REFLECTION", "THEN_HERE", "reflection", 4, 1.0, [21.0, 3.0], [8.0, 0.0],
            [tag(-0.28, 0.12), tag(0.28, 0.12), tag(0.0, -0.16)], "RC-E06-1",
            "The pool reflection permanently shows the old bathhouse roof; a modern skylight tint fades.",
            "The aligned reflection becomes a walkable glass bridge to the far side.",
            sol("FRM-03", ["LNS-TIME", "LNS-REFL"], "SHT-FOCAL", "FILM-SILVER", "FLT-CYAN", [8.0, 0.0])),
        fix("FIX-E06-2", "The Reflector Lamp", "REFLECTION", None, "reflection", 3, 0.5, [10.0, 3.5], [3.0, 0.0],
            [tag(-0.26, 0.08), tag(0.26, 0.08), tag(0.0, -0.15)], "RC-E06-2",
            "A brass reflector lamp relights; the present harsh floodlight above it softens.",
            "The lamp tilts its beam toward the old entrance.",
            sol("FRM-01", ["LNS-REFL"], "SHT-FOCAL", "FILM-SILVER", "FLT-CYAN", [3.0, 0.0])),
        fix("FIX-E06-3", "The Old Bathhouse Door", "TIME", None, "low_light", 2, 0.5, [27.0, 2.0], [20.0, 0.0],
            [tag(-0.30, 0.10), tag(0.30, 0.10)], "RC-E06-3",
            "The old bathhouse door opens in the present wall; a vending machine in front of it fades away.",
            "The doorway becomes the route to the Pocket Foundry.",
            sol("FRM-02", ["LNS-TIME"], "SHT-FOCAL", "FILM-SILVER", "FLT-AMBER", [20.0, 0.0])),
    ],
    "echo_print": {
        "id": "ECH-E06-1", "name": "Two Roofs, One Puddle", "layer": "REFLECTION", "pair": "THEN_HERE", "condition": "reflection",
        "min_clarity": 4, "window_s": 0.9, "focus": [2.0, 4.0], "spot": [0.0, 0.0],
        "tags": [tag(-0.24, 0.08), tag(0.24, 0.08)], "reward": 6,
        "solution": sol("FRM-03", ["LNS-TIME", "LNS-REFL"], "SHT-FOCAL", "FILM-SILVER", "FLT-CYAN", [0.0, 0.0]),
    },
    "hints": {
        "read": "A spliced pair takes one Clarity and 0.1 s more; Studio View adds +4 Reach and +2 Clarity but +0.3 s.",
        "focus": "The Mirror Bath needs Then/Here, 4 Clarity and 1.0 s; the Studio View frame just fits.",
        "plan": "Studio + Time/Reflection + Focal + Silver + Cyan for the Mirror Bath; Field + Reflection + Focal + Silver + Cyan for the lamp; Camera B Rangefinder + Time + Focal + Silver + Amber for the door.",
    },
    "story_beats": ["STB-016", "STB-017", "STB-018"], "music": "MUS-003", "ambient_sfx": "SFX-AMB-002",
})

SCENES.append({
    "schema": "exposure-scene/1", "id": "E-07", "quarter": "Q3", "title": "The Sixty-Second City",
    "tier": "Easy", "type": "story", "environment": "ENV-Q3", "unlock_after": "E-06",
    "playable_seconds": [1200, 1800],
    "brief": "Use the Macro lens to photograph the tiny gatehouse, roofs and clock-tower stair inside the boiler.",
    "fixations": [
        fix("FIX-E07-1", "The Tiny Gatehouse", "MACRO", None, "tiny", 2, 0.5, [9.0, 3.0], [3.0, 0.0],
            [tag(-0.28, 0.10), tag(0.28, 0.10)], "RC-E07-1",
            "The gatehouse becomes brass-roofed and complete; a rusted bolt at full scale gains tiny tiles.",
            "The gatehouse gate opens onto the boiler-top walkway.",
            sol("FRM-02", ["LNS-MACRO"], "SHT-FOCAL", "FILM-ORTHO", "FLT-NEUTRAL", [3.0, 0.0])),
        fix("FIX-E07-2", "The Rooftop Laundry", "MACRO", None, "tiny", 3, 1.0, [17.0, 4.0], [10.0, 0.0],
            [tag(-0.26, 0.08), tag(0.26, 0.08), tag(0.0, -0.15)], "RC-E07-2",
            "Golden clotheslines appear between tiny towers; a modern loose cable at full scale vanishes.",
            "One clothesline unfurls into a rope bridge to the clock-tower stair.",
            sol("FRM-03", ["LNS-MACRO"], "SHT-FOCAL", "FILM-ORTHO", "FLT-NEUTRAL", [10.0, 0.0])),
        fix("FIX-E07-3", "The Clock-Tower Stair", "MACRO", None, "tiny", 4, 1.0, [27.0, 2.0], [19.0, 0.0],
            [tag(-0.28, 0.10), tag(0.28, 0.10)], "RC-E07-3",
            "The tiny clock-tower stair spirals out of the boiler pipe; the housing's warning label fades.",
            "The stair becomes climbable to the next district lift.",
            sol("FRM-03", ["LNS-MACRO"], "SHT-FOCAL", "FILM-ORTHO", "FLT-NEUTRAL", [19.0, 0.0])),
    ],
    "echo_print": {
        "id": "ECH-E07-1", "name": "A Window With Curtains", "layer": "MACRO", "pair": None, "condition": "tiny",
        "min_clarity": 1, "window_s": 0.4, "focus": [2.0, 4.0], "spot": [0.0, 0.0],
        "tags": [tag(-0.24, 0.08), tag(0.24, 0.08)], "reward": 6,
        "solution": sol("FRM-02", ["LNS-MACRO"], "SHT-LEAF", "FILM-ORTHO", "FLT-NEUTRAL", [0.0, 0.0]),
    },
    "hints": {
        "read": "Macro has short Reach (6 m), so the Rangefinder and Studio View help. Ortho Film adds Clarity on tiny subjects.",
        "focus": "The roofs and stair are far: Studio View + Macro + Focal + Ortho gives 10 m Reach and 4 Clarity in 0.8 s.",
        "plan": "Rangefinder + Macro + Focal + Ortho + Neutral for the gatehouse; Studio + Macro + Focal + Ortho + Neutral for the roofs and stair.",
    },
    "story_beats": ["STB-019", "STB-020", "STB-021"], "music": "MUS-004", "ambient_sfx": "SFX-AMB-003",
})

SCENES.append({
    "schema": "exposure-scene/1", "id": "E-09", "quarter": "Q3", "title": "The Grand Escapement",
    "tier": "Expert", "type": "story", "environment": "ENV-Q3", "unlock_after": "E-08",
    "playable_seconds": [1800, 2400],
    "brief": "Splice Macro and Motion to photograph the stuck escapement, then free the First Camera's crystal.",
    "fixations": [
        fix("FIX-E09-1", "The Grand Escapement", "MOTION", "TICK_TOCK", "motion", 4, 1.0, [15.0, 3.0], [6.5, 0.0],
            [tag(-0.28, 0.12), tag(0.28, 0.12), tag(0.0, -0.16)], "RC-E09-1",
            "The great wheel turns one tooth; the present boiler loses its long-stuck pressure needle.",
            "The wheel becomes a rotating platform Nico can ride to the crystal chamber.",
            sol("FRM-03", ["LNS-MACRO", "LNS-MOTION"], "SHT-FOCAL", "FILM-PAN", "FLT-POLAR", [6.5, 0.0])),
        fix("FIX-E09-2", "The Tiny Bellows Workshop", "MACRO", None, "tiny", 4, 1.0, [24.0, 2.0], [16.0, 0.0],
            [tag(-0.26, 0.08), tag(0.26, 0.08)], "RC-E09-2",
            "Tiny bellows breathe and glow; the present hissing pipe is wrapped in brass banding.",
            "The bellows blow open the crystal-chamber screen.",
            sol("FRM-03", ["LNS-MACRO"], "SHT-FOCAL", "FILM-ORTHO", "FLT-NEUTRAL", [16.0, 0.0])),
        fix("FIX-E09-3", "The Escapement Flywheel", "MOTION", None, "motion", 4, 0.9, [6.0, 3.0], [0.5, 0.0],
            [tag(-0.30, 0.10), tag(0.30, 0.10)], "RC-E09-3",
            "The flywheel's afterimage shows its whole turn; the present stuck bolt now glows warm.",
            "The First Camera crystal drops into Nico's satchel and the Exposure Plate wakes.",
            sol("FRM-03", ["LNS-MOTION"], "SHT-FOCAL", "FILM-PAN", "FLT-POLAR", [0.5, 0.0])),
    ],
    "echo_print": {
        "id": "ECH-E09-1", "name": "A Second in a Bottle", "layer": "MOTION", "pair": None, "condition": "motion",
        "min_clarity": 3, "window_s": 0.5, "focus": [29.0, 3.0], "spot": [22.0, 0.0],
        "tags": [tag(-0.24, 0.08), tag(0.24, 0.08)], "reward": 6,
        "solution": sol("FRM-02", ["LNS-MOTION"], "SHT-FOCAL", "FILM-PAN", "FLT-POLAR", [22.0, 0.0]),
    },
    "hints": {
        "read": "Tick-Tock is Macro + Motion. It loses 1 Reach and 1 Clarity, adds 0.1 s, so Studio View and Focal are a strong base.",
        "focus": "The escapement is 8.7 m away and needs 4 Clarity in 1.0 s: Studio + Tick-Tock + Focal + Pan + Polar.",
        "plan": "Studio + Tick-Tock + Focal + Pan + Polar for the escapement; Studio + Macro + Focal + Ortho + Neutral for the tiny workshop; Studio + Motion + Focal + Pan + Polar for the flywheel.",
    },
    "story_beats": ["STB-025", "STB-026", "STB-027"], "music": "MUS-004", "ambient_sfx": "SFX-AMB-003",
})

SCENES.append({
    "schema": "exposure-scene/1", "id": "E-12", "quarter": "Q4", "title": "The Last Exposure",
    "tier": "Expert", "type": "story", "environment": "ENV-Q4", "unlock_after": "E-11",
    "playable_seconds": [2100, 2700],
    "brief": "Build the First Camera, align the Afterimage and Small Visitors, then expose Elias's Last Frame.",
    "fixations": [
        fix("FIX-E12-1", "The Departure Board", "MOTION", "AFTERIMAGE", "motion", 4, 1.0, [13.0, 3.0], [3.0, 0.0],
            [tag(-0.28, 0.12), tag(0.28, 0.12), tag(0.0, -0.16)], "RC-E12-1",
            "The board fills with departed trains and one line reading NINE; the present blank board lights warm.",
            "A phantom platform bridge appears beneath the board.",
            sol("FRM-03", ["LNS-TIME", "LNS-MOTION"], "SHT-FOCAL", "FILM-PAN", "FLT-POLAR", [3.0, 0.0])),
        fix("FIX-E12-2", "The Station Model", "SPECTRAL", "SMALL_VISITORS", "shimmer", 4, 1.0, [23.0, 2.5], [15.0, 0.0],
            [tag(-0.26, 0.08), tag(0.26, 0.08), tag(0.0, -0.15)], "RC-E12-2",
            "The ticket-office model comes alive with tiny commuters; a present lost-property box empties.",
            "The model's tiny signal tower releases the platform gate.",
            sol("FRM-03", ["LNS-SPEC", "LNS-MACRO"], "SHT-FOCAL", "FILM-COLOR", "FLT-CYAN", [15.0, 0.0])),
        fix("FIX-E12-3", "Elias's Last Frame", "LAST", None, "none", 6, 0.6, [30.0, 3.0], [17.0, 0.0],
            [tag(-0.28, 0.10), tag(0.0, -0.14), tag(0.28, 0.10)], "RC-E12-3",
            "The stopped station clock moves to the present time; one clear print of Elias hangs in the workshop.",
            "The First Camera prints the truth behind the station and opens the Finale Choice.",
            {"first": True, "spot": [17.0, 0.0]}),
    ],
    "echo_print": {
        "id": "ECH-E12-1", "name": "The Last Timetable", "layer": "REFLECTION", "pair": None, "condition": "reflection",
        "min_clarity": 3, "window_s": 0.5, "focus": [7.0, 4.0], "spot": [1.0, 0.0],
        "tags": [tag(-0.24, 0.08), tag(0.24, 0.08)], "reward": 6,
        "solution": sol("FRM-02", ["LNS-REFL"], "SHT-FOCAL", "FILM-SILVER", "FLT-CYAN", [1.0, 0.0]),
    },
    "hints": {
        "read": "The First Camera blueprint is on the bench. The first two Fixations still use spliced pairs you already own.",
        "focus": "For the Last Frame, open the bench, build the First Camera and choose it for Camera A before entering the platform.",
        "plan": "Studio + Time/Motion + Focal + Pan + Polar for the board; Studio + Spectral/Macro + Focal + Color + Cyan for the model; then switch to the First Camera and frame the three tags within 0.6 s.",
    },
    "story_beats": ["STB-034", "STB-035", "STB-036"], "music": "MUS-005", "ambient_sfx": "SFX-AMB-004",
})

SCENES.append({
    "schema": "exposure-scene/1", "id": "X-01", "quarter": "Q1", "title": "Pigeon Post",
    "tier": "Relax", "type": "relax", "environment": "ENV-Q1", "unlock_after": "E-02",
    "playable_seconds": [900, 1500],
    "brief": "A no-fail rooftop study: photograph the pigeon loft and the forgotten postmark at your own pace.",
    "fixations": [
        fix("FIX-X01-1", "The Rooftop Loft", "TIME", None, "low_light", 3, 1.0, [12.0, 3.5], [5.0, 0.0],
            [tag(-0.28, 0.10), tag(0.28, 0.10)], "RC-X01-1",
            "A weathered pigeon loft appears on the roof; one present satellite dish fades into a weathervane.",
            "The loft ledge becomes a viewing perch; the optional print is added to the Album.",
            sol("FRM-02", ["LNS-TIME"], "SHT-LONG", "FILM-SILVER", "FLT-AMBER", [5.0, 0.0])),
        fix("FIX-X01-2", "The Forgotten Postmark", "TIME", None, "backlit", 2, 0.5, [22.0, 2.5], [15.0, 0.0],
            [tag(-0.26, 0.08), tag(0.26, 0.08)], "RC-X01-2",
            "A hand-painted postmark blooms on the wall; a modern sticker on the same brick fades away.",
            "The postmark completes the study print; no gate is required.",
            sol("FRM-01", ["LNS-TIME"], "SHT-LEAF", "FILM-SILVER", "FLT-AMBER", [15.0, 0.0])),
    ],
    "echo_print": None,
    "hints": {
        "read": "Nothing in this study can block you. Both subjects are Time Fixations on Lantern Row rooftops.",
        "focus": "The loft takes 0.9 s with the Long shutter, so frame it from the painted mark below.",
        "plan": "Rangefinder + Time + Long + Silver + Amber for the loft; Field + Time + Leaf + Silver + Amber for the postmark.",
    },
    "story_beats": [], "music": "MUS-002", "ambient_sfx": "SFX-AMB-001",
})

SCENES.append({
    "schema": "exposure-scene/1", "id": "X-02", "quarter": "Q2", "title": "Bathhouse Echo",
    "tier": "Bonus", "type": "bonus", "environment": "ENV-Q2", "unlock_after": "E-06",
    "playable_seconds": [1500, 2100],
    "brief": "A spectacle study: stage three vivid prints as the old bathhouse sings back to you.",
    "fixations": [
        fix("FIX-X02-1", "The Mirror Ballet", "REFLECTION", None, "reflection", 4, 0.5, [10.0, 3.0], [3.0, 0.0],
            [tag(-0.28, 0.10), tag(0.28, 0.10)], "RC-X02-1",
            "Dancers made of reflected light cross the pool; the present pool lights warm for one minute.",
            "Their reflection forms a viewing arch and adds a spectacle print to the Album.",
            sol("FRM-01", ["LNS-REFL"], "SHT-FOCAL", "FILM-SILVER", "FLT-CYAN", [3.0, 0.0])),
        fix("FIX-X02-2", "The Vanishing Choir", "REFLECTION", "THEN_HERE", "shimmer", 4, 1.0, [20.0, 3.0], [8.0, 0.0],
            [tag(-0.26, 0.08), tag(0.26, 0.08), tag(0.0, -0.15)], "RC-X02-2",
            "A choir appears in the reflection of the old gallery; the present fire-exit sign softens into a lantern.",
            "The choir's last note raises the gallery floor into a stage.",
            sol("FRM-03", ["LNS-TIME", "LNS-REFL"], "SHT-FOCAL", "FILM-COLOR", "FLT-CYAN", [8.0, 0.0])),
        fix("FIX-X02-3", "The Golden Drain", "MACRO", None, "tiny", 3, 0.9, [26.0, 2.0], [19.0, 0.0],
            [tag(-0.28, 0.10), tag(0.28, 0.10)], "RC-X02-3",
            "A tiny golden drain-city glitters at the bathhouse outflow; one present plastic grate turns to brass.",
            "The drain-city lights the finale of the spectacle print; the study can be sealed.",
            sol("FRM-03", ["LNS-MACRO"], "SHT-FOCAL", "FILM-ORTHO", "FLT-NEUTRAL", [19.0, 0.0])),
    ],
    "echo_print": None,
    "hints": {
        "read": "Bonus study: three flexible conditions, generous windows and no fail state. The drain uses the Macro lens found after E-06.",
        "focus": "The choir needs Then/Here and 1.0 s; the drain needs 0.9 s with Studio View.",
        "plan": "Field + Reflection + Focal + Silver + Cyan; Studio + Time/Reflection + Focal + Color + Cyan; Studio + Macro + Focal + Ortho + Neutral.",
    },
    "story_beats": [], "music": "MUS-003", "ambient_sfx": "SFX-AMB-002",
})


def main():
    os.makedirs(OUT, exist_ok=True)
    for s in SCENES:
        with open(os.path.join(OUT, s["id"] + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(s, f, indent=2, ensure_ascii=False)
            f.write("\n")
    print(f"wrote {len(SCENES)} scenes to {OUT}")


if __name__ == "__main__":
    main()
