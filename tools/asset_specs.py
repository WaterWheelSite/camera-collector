#!/usr/bin/env python3
"""Single source of truth for Camera Collector visual, animation and audio assets.

Used by build_assets.py to generate data/asset-register.csv and asset-engine.md.
"""
from __future__ import annotations

GAME_TITLE = "Camera Collector — The World Through Another Lens"
STYLE = "luminous, tactile, nostalgic, curious, handcrafted"
PALETTE_CORE = ("ink #17222B, dusk slate #23343F, paper cream #F3E6CC, brass #C9903A, "
                "verdigris #2E7D73, exposure coral #E45C3A, spectral violet #8A6FD1, amber glow #F2B65A")
AVOID_VISUAL = ("text, lettering, watermark, signature, existing IP characters, photorealism, off-palette neon, "
                "flat unshaded rectangles, top-right shadows, harsh pure black, duplicate objects, cropped subject, jpeg artifacts")
AVOID_UI = ("baked text, lettering, labels, watermark, logos, flat unshaded fill, shadows falling top-right, "
            "neon colours, photorealism, existing game UI, gambling or slot imagery")
AVOID_STORE = ("baked overlay text, fake UI, misleading gameplay, loot boxes, gambling imagery, real logos, watermark, "
               "existing IP characters, off-palette neon")
LIGHT_UI = ("2.5D soft-depth UI: fixed light from top-left 45 degrees, 8 px bevel/extrusion, lit top-left highlight #FFF1C9, "
            "shaded bottom-right #0D151A, layered body/highlight/shadow, gentle 2-3 stop gradient, soft drop shadow offset 0 6 px blur 12 px 35% #0D151A, "
            "rounded 4 px outline, 2D game art not a 3D render")

# ---------------------------------------------------------------------------
# Environments
# ---------------------------------------------------------------------------
ENVS = [
    dict(code="Q1", name="Lantern Row", quarter="Q1", motifs="rain-slick cobbles, gas lanterns, bakery awning, brass shop signs, teal/amber palette",
         far="dusk skyline of Lantern Row with distant tram wires, tiled roofs and a pale low sun between clouds",
         mid="old market street facades with bakery awning, bow windows, tiled roofs and shuttered shopfronts",
         near="workshop facade at left, curb stones, chalk capture marks, drainpipes and warm window boxes",
         fg="rain chains, awning scalloped edge, one hanging brass lantern and glass bead drops"),
    dict(code="Q2", name="Tideglass Baths", quarter="Q2", motifs="art-deco tiles, shallow reflecting pool, waterline mirrors, sea glass, verdigris/cyan palette",
         far="calm sea horizon and pier silhouettes behind a glass bathhouse dome under a pale evening sky",
         mid="art-deco bathhouse shell with arched windows, turquoise tile bands, a small clock tower and drained fountains",
         near="shallow reflecting pool deck, tiled steps, brass pool ladders, puddles and wet stone coping",
         fg="reed tips, floating glass beads, thin water ripple overlay and one mirror shard catching cyan light"),
    dict(code="Q3", name="Pocket Foundry", quarter="Q3", motifs="brass gears, boiler pipes, tiny rooftops, steam, amber/violet glow",
         far="cavernous boiler-room glow with giant pipe silhouettes, furnace embers and soft violet depth haze",
         mid="colossal gears, pistons, catwalks, pressure gauges and copper pipe junctions in a warm mechanical chamber",
         near="tiny city rooftops and brass chimneys sitting on boiler-top scale, miniature bridges and gatehouse",
         fg="steam curls, chain links, drifting ember pinpricks and a hanging scale ruler with tick marks"),
    dict(code="Q4", name="Meridian Station", quarter="Q4", motifs="hill station, twin clock towers, platform nine, timetable pages, dusk violet/gold",
         far="green hillside and layered cloud bank behind an abandoned hill station observatory under a violet dusk",
         mid="Meridian Station hall with two mismatched clock towers, arched iron roof, platform canopy and tiled ticket booth",
         near="stone platform, ticket office with station model, tall window frames and worn platform-nine floor tiles",
         fg="signal wires, drifting timetable pages, a brass indicator arm and wind-blown grass at the platform edge"),
    dict(code="WS", name="Workshop Hub", quarter="Hub", motifs="inky workbench, brass lenses, rainy window, photo line, warm cream/teal",
         far="rainy Lantern Row street seen through a large workshop window with soft bokeh lamps and a tea-coloured sky",
         mid="workbench wall with lens shelves, camera parts, pinned maps, a photo line and a cork rail",
         near="large oak bench, brass lamps, developing trays, camera stand and a red safelight corner",
         fg="hanging lens chain, dust motes in a lamp beam and a striped curtain edge"),
]
LAYER_DESC = {"FAR": ("far", "0.15", "no transparency, full background"), "MID": ("mid", "0.40", "transparent top/sky gap"),
              "NEAR": ("near", "0.80", "transparent top/sky gap"), "FG": ("foreground", "1.20", "mostly transparent, only edge elements")}

# ---------------------------------------------------------------------------
# Characters
# ---------------------------------------------------------------------------
CHARS = [
    dict(code="001", name="Nico Voss", height="1.72 m", desc="17-year-old camera repairer with short dark curly hair, mustard raincoat, teal scarf, brown leather camera satchel and scuffed boots",
         rig="24-bone humanoid rig, camera socket on right hand, satchel socket on left hip", bones="root, hips, spine, chest, neck, head, 2 arms, 2 legs"),
    dict(code="002", name="Elias Voss", height="1.75 m", desc="70-year-old grandfather with grey swept hair, square brass glasses, ink-blue work apron over rolled-sleeve shirt, lens-polishing cloth in hand",
         rig="24-bone humanoid rig, lens-cloth socket on left hand", bones="root, hips, spine, chest, neck, head, 2 arms, 2 legs"),
    dict(code="003", name="Mira Okonkwo", height="1.80 m", desc="40-year-old archivist with silver-threaded braids, rust archive coat, round glasses and a shutter-pendant necklace",
         rig="24-bone humanoid rig, pendant socket on chest, notebook socket on left hand", bones="root, hips, spine, chest, neck, head, 2 arms, 2 legs"),
    dict(code="004", name="Pell", height="0.06 m", desc="6 cm tall mapmaker with brass goggles, acorn-cap helmet, teal vest, belt of rolled maps and ink-stained fingers",
         rig="18-bone small-humanoid rig, map-roll socket on belt, bell socket on chest", bones="root, hips, spine, chest, head, 2 arms, 2 legs"),
    dict(code="005", name="The Lamplighter", height="1.85 m", desc="translucent amber-coated lamplighter with tallow lantern, rain-slick cap and soft semi-transparent edges in place of feet",
         rig="20-bone humanoid rig with translucent material, lantern socket on right hand", bones="root, hips, spine, chest, head, 2 arms, lower-body ribbon"),
]
CH_POSES = {
    "001": "idle, walk, enter, focus stance, expose press, happy, surprised, soft sad, hint point, celebrate, exit, rewind",
    "002": "idle, wave, letter portrait, proud, dissolve, return",
    "003": "idle, appear, explain, happy, concerned, thank-you, point, exit",
    "004": "idle, perch, map point, excited, worried, mischief, thank-you, exit",
    "005": "idle, appear, lantern raise, happy, sad, guide point, fade",
}

# ---------------------------------------------------------------------------
# Camera modules
# ---------------------------------------------------------------------------
MODULES = [
    ("AST-MOD-001", "FRM-01 Field 4x5 Frame", "Frame", "folding wooden 4x5 field camera body with leather bellows, brass corner caps and a small spirit level"),
    ("AST-MOD-002", "FRM-02 Rangefinder Frame", "Frame", "compact teal-enamel rangefinder camera body with silver top plate, round viewfinder window and brass dials"),
    ("AST-MOD-003", "FRM-03 Studio View Frame", "Frame", "large mahogany view camera on a short brass rail with red accordion bellows and ground-glass back"),
    ("AST-MOD-004", "FRM-FIRST First Camera", "Frame", "legendary First Camera body in warm brass and ivory with five lens sigils around a star-shaped shutter and a soft gold aperture glow"),
    ("AST-MOD-005", "LNS-TIME Time Lens Core", "Lens", "amber glass lens core with a concentric hourglass-spiral pattern etched in brass"),
    ("AST-MOD-006", "LNS-REFL Reflection Lens Core", "Lens", "cyan mirror-drop lens core with a water-reflection crescent and silver rim"),
    ("AST-MOD-007", "LNS-SPEC Spectral Lens Core", "Lens", "lilac glass lens core with an eye-and-ripple pattern and violet inner glow"),
    ("AST-MOD-008", "LNS-MACRO Macro Lens Core", "Lens", "green-gold magnifier lens core with concentric stepped rings and tiny ruler ticks"),
    ("AST-MOD-009", "LNS-MOTION Motion Lens Core", "Lens", "coral glass lens core with ghosted chevron trails and a brushed brass housing"),
    ("AST-MOD-010", "SHT-LEAF Leaf Shutter", "Shutter", "small brass leaf-shutter disc with five overlapping rounded blades"),
    ("AST-MOD-011", "SHT-FOCAL Focal-Plane Shutter", "Shutter", "black cloth focal-plane shutter cartridge with two teal stripes and a knurled tension knob"),
    ("AST-MOD-012", "SHT-LONG Long-Exposure Shutter", "Shutter", "clockwork long-exposure shutter with exposed brass gear, wire release and small seconds dial"),
    ("AST-MOD-013", "FILM-SILVER Silver Film", "Film", "monochrome silver film canister with a square pattern band and cream label-free sleeve"),
    ("AST-MOD-014", "FILM-COLOR Color Film", "Film", "warm color film canister with three coral/teal/gold stripe bands"),
    ("AST-MOD-015", "FILM-PAN Panchromatic Film", "Film", "deep blue panchromatic film canister with three motion-chevron marks"),
    ("AST-MOD-016", "FILM-ORTHO Ortho Film", "Film", "fine-line green-cream ortho film canister with a tiny-dot pattern band"),
    ("AST-MOD-017", "FLT-NEUTRAL Neutral Filter", "Filter", "clear glass filter ring in a thin brass mount"),
    ("AST-MOD-018", "FLT-AMBER Amber Filter", "Filter", "amber glass filter ring with a warm inner glow"),
    ("AST-MOD-019", "FLT-CYAN Cyan Filter", "Filter", "cyan glass filter ring with a cool water-like inner glow"),
    ("AST-MOD-020", "FLT-POLAR Polarizer", "Filter", "polarizing filter ring with diagonal chevron stripes etched on the glass"),
    ("AST-MOD-021", "SPLICER Dual-Lens Bridge", "Tool", "brass dual-lens bridge with two circular sockets, a small hinge and a teal locking lever"),
    ("AST-MOD-022", "MOD-WIDE Wide Bellows", "Comfort module", "compact folding leather bellows extender with three brass ribs"),
    ("AST-MOD-023", "MOD-REST Steady Rest", "Comfort module", "small brass chest brace and padded leather rest for steady hand-held exposures"),
    ("AST-MOD-024", "MOD-SOFT Soft-Focus Ring", "Comfort module", "thin ring of tiny dotted glass beads that clips around a lens for soft focus"),
    ("AST-MOD-025", "MOD-THIRD Third Clip", "Comfort module", "third leather camera clip with a brass snap and short satchel strap"),
]
MOD_ACCEPT = "Module silhouette readable at 48 px; fits camera socket; palette matches; no baked text; 1024 atlas."

# ---------------------------------------------------------------------------
# World objects
# ---------------------------------------------------------------------------
OBJECTS = [
    ("OBJ-001", "Camera Rig", "handheld camera silhouette with strap, lens and brass top plate, ready to be socketed onto Nico's hand"),
    ("OBJ-002", "Viewfinder Reticle and Focus Ring", "brass viewfinder reticle with a thin closing focus ring and four corner brackets"),
    ("OBJ-003", "Anchor Tag", "small brass-and-enamel triangular tag with a chevron notch and a translucent halo"),
    ("OBJ-004", "Fixation Anchor", "ghostly architectural fragment with a shimmering lattice edge and a warm core"),
    ("OBJ-005", "Fixation Gate", "old painted iron gate with a brass hinge and a faint aperture rosette plate"),
    ("OBJ-006", "Echo Print Spot", "small floating polaroid-like print with a glowing violet-gold corner"),
    ("OBJ-007", "Exposure Plate", "round brass wall plate with an aperture rosette and a cream indicator window"),
    ("OBJ-008", "Darkroom Checkpoint Lamp", "small red-glass darkroom lamp in a brass bracket with a pull chain"),
    ("OBJ-009", "Hint Marker", "soft glowing paper pin with a tiny chevron and dotted stem"),
    ("OBJ-010", "Loose Part", "small brass gear and screw cluster tied with teal thread"),
    ("OBJ-011", "Module Crate", "shallow wooden parts crate with three compartments and a brass latch"),
    ("OBJ-012", "Splicer Adapter", "brass dual-lens bridge tool with two glass sockets and a teal lever"),
    ("OBJ-013", "Reflection Sheet", "shallow mirror-like water sheet with a cyan edge and gentle rings"),
    ("OBJ-014", "Spectral Guest", "translucent pale tea-party guest silhouette with a simple hat and a warm lilac edge"),
    ("OBJ-015", "Pocket City Structure", "tiny brass-roofed gatehouse, tower and clothesline strung between miniature chimneys"),
    ("OBJ-016", "Motion Afterimage", "ghosted three-frame trail of a small object with coral chevrons"),
    ("OBJ-017", "Time Residue", "layered amber translucent wall fragment with an hourglass-spiral seam"),
    ("OBJ-018", "Recoil Scriptor", "small brass dial and paper strip marker that writes a faint present-change line"),
    ("OBJ-019", "Present Trace", "ordinary present-world detail, a faded sign or tile, rendered in muted slate with a lifted ghost edge"),
    ("OBJ-020", "Album Print Slot", "empty polaroid frame with a brass corner and a violet star stamp"),
    ("OBJ-021", "First Camera Pedestal", "round brass pedestal with four rope hooks and a star-shaped aperture cradle"),
    ("OBJ-022", "Light Shaft", "soft diagonal lantern beam patch with tiny floating dust motes and a brass edge marker"),
]

# ---------------------------------------------------------------------------
# UI assets
# ---------------------------------------------------------------------------
PANELS = [
    ("AST-UI-PANEL-001", "Paper Panel", "960x640", "warm cream paper panel with deckled edge, teal stitched border and faint map watermark", "16 px 9-slice"),
    ("AST-UI-PANEL-002", "Viewfinder Overlay Frame", "1920x1080", "transparent viewfinder overlay with four corner brackets, safe-frame ticks and a soft dark vignette", "center"),
    ("AST-UI-PANEL-003", "Modal Card", "900x560", "raised cream modal card with brass top band and soft drop shadow", "24 px 9-slice"),
    ("AST-UI-PANEL-004", "Toast Strip", "720x96", "slim dark slate toast strip with teal left tab and cream text area", "16 px 9-slice"),
    ("AST-UI-PANEL-005", "List Card", "560x132", "cream list card with left icon well, chalk underline and brass hover lip", "16 px 9-slice"),
    ("AST-UI-PANEL-006", "Polaroid Print Frame", "768x1024", "cream instant-photo frame with wide bottom lip, brass corner clips and a violet star emboss", "center"),
    ("AST-UI-PANEL-007", "Film Strip Rail", "1280x180", "dark slate film strip rail with cream sprocket holes and brass end caps", "16 px 9-slice"),
    ("AST-UI-PANEL-008", "Brass Plate", "640x160", "raised brass nameplate with chiselled edge, cream inset well and four rivets", "16 px 9-slice"),
]
PANEL_AVOID = AVOID_UI

BTN_SPECS = [
    ("AST-UI-BTN-PRIMARY-default", "Primary Button — default", "420x112", "raised verdigris-teal primary button with cream face inset, brass rim and top-left highlight", "no label text; inset blank for localized label"),
    ("AST-UI-BTN-PRIMARY-hover", "Primary Button — hover", "420x112", "raised verdigris-teal primary button, 10% brighter rim and soft amber halo", "no label text"),
    ("AST-UI-BTN-PRIMARY-pressed", "Primary Button — pressed", "420x112", "verdigris-teal primary button translated down 8 px, bevel flattened, shadow shrunk", "no label text"),
    ("AST-UI-BTN-PRIMARY-disabled", "Primary Button — disabled", "420x112", "desaturated slate-teal primary button with lowered contrast lip and dotted pattern edge", "no label text"),
    ("AST-UI-BTN-PRIMARY-focused", "Primary Button — focused", "420x112", "verdigris-teal primary button with a 4 px warm cream focus ring and chevron corner markers", "no label text"),
    ("AST-UI-BTN-SECONDARY-default", "Secondary Button — default", "360x96", "raised cream secondary button with teal outline, brass small cap and soft shadow", "no label text"),
    ("AST-UI-BTN-SECONDARY-hover", "Secondary Button — hover", "360x96", "cream secondary button with warm amber rim and lifted 2 px face", "no label text"),
    ("AST-UI-BTN-SECONDARY-pressed", "Secondary Button — pressed", "360x96", "cream secondary button translated down 8 px with flattened bevel and short shadow", "no label text"),
    ("AST-UI-BTN-SECONDARY-disabled", "Secondary Button — disabled", "360x96", "desaturated grey-cream secondary button with dotted border and lowered contrast", "no label text"),
    ("AST-UI-BTN-SECONDARY-focused", "Secondary Button — focused", "360x96", "cream secondary button with 4 px teal focus ring and corner chevrons", "no label text"),
    ("AST-UI-BTN-ICON-default", "Icon Button — default", "96x96", "rounded circular brass icon button with cream inset well and teal rim", "blank center, no glyph"),
    ("AST-UI-BTN-ICON-pressed", "Icon Button — pressed", "96x96", "circular brass icon button translated down 8 px, inset well darkened, shadow shrunk", "blank center"),
    ("AST-UI-BTN-ICON-disabled", "Icon Button — disabled", "96x96", "desaturated grey brass icon button with dotted rim", "blank center"),
    ("AST-UI-BTN-ICON-focused", "Icon Button — focused", "96x96", "circular brass icon button with 4 px warm cream focus ring and chevron notch", "blank center"),
    ("AST-UI-BTN-CLOSE-default", "Close Button — default", "72x72", "round cream close button with brass rim and an embossed blank center ready for an icon", "no lettering"),
    ("AST-UI-BTN-CLOSE-pressed", "Close Button — pressed", "72x72", "round cream close button translated down 8 px with inset shadow", "no lettering"),
    ("AST-UI-BTN-CLOSE-focused", "Close Button — focused", "72x72", "round cream close button with 4 px teal focus ring", "no lettering"),
    ("AST-UI-TAB-default", "Tab — default", "280x88", "low cream tab with teal outline and a small brass rivet on the left", "no label text"),
    ("AST-UI-TAB-selected", "Tab — selected", "280x88", "raised selected tab in cream with a brass bottom stripe and 6 px lift", "no label text"),
    ("AST-UI-TAB-focused", "Tab — focused", "280x88", "cream tab with 4 px amber focus ring and chevron corners", "no label text"),
    ("AST-UI-TOGGLE-on", "Toggle — on", "144x72", "pill toggle track in verdigris teal with brass knob on the right and check notch", "no text"),
    ("AST-UI-TOGGLE-off", "Toggle — off", "144x72", "pill toggle track in slate grey with cream knob on the left and short dash notch", "no text"),
    ("AST-UI-SLIDER-thumb", "Slider Thumb", "48x48", "round brass slider thumb with cream center dot and raised bevel", "no label"),
    ("AST-UI-FOCUS-ring", "Focus Ring", "128x128", "soft warm cream focus ring with four chevron corners and subtle teal outer glow", "transparent center"),
    ("AST-UI-SHUTTER-idle", "Shutter Button — idle", "160x160", "large round brass shutter button with a cream aperture rosette and raised 10 px rim", "no text"),
    ("AST-UI-SHUTTER-held", "Shutter Button — held", "160x160", "large round brass shutter button pressed halfway with a closing amber focus ring inside", "no text"),
    ("AST-UI-SHUTTER-pressed", "Shutter Button — pressed", "160x160", "large round brass shutter button fully depressed 10 px with a closed teal rosette", "no text"),
]

ICONS = [
    ("AST-UI-ICON-001", "Play / Continue", "cream play triangle inside a teal circle with a small brass corner"),
    ("AST-UI-ICON-002", "Workshop", "small gabled workshop front with a camera sign and warm window"),
    ("AST-UI-ICON-003", "Bench", "wooden workbench with a lens and a tiny wrench silhouette"),
    ("AST-UI-ICON-004", "Album", "cream instant-photo stack with a violet corner star"),
    ("AST-UI-ICON-005", "Map", "folded teal city map with a brass pin and dotted path"),
    ("AST-UI-ICON-006", "Journal", "open cream notebook with a ribbon bookmark and tiny lens doodle"),
    ("AST-UI-ICON-007", "Settings", "brass gear with a camera-aperture center"),
    ("AST-UI-ICON-008", "Back", "curved teal arrow pointing left with a brass tail dot"),
    ("AST-UI-ICON-009", "Camera", "simple brass camera silhouette with a teal lens dot"),
    ("AST-UI-ICON-010", "Switch Camera", "two overlapping camera cards with curved swap arrows"),
    ("AST-UI-ICON-011", "Viewfinder", "four viewfinder corner brackets around a small amber focus dot"),
    ("AST-UI-ICON-012", "Focus", "concentric focus ring with four inward tick marks"),
    ("AST-UI-ICON-013", "Shutter", "brass aperture rosette with six blades"),
    ("AST-UI-ICON-014", "Rewind", "reverse curved film arrow over a cream spool"),
    ("AST-UI-ICON-015", "Hint / Field Notes", "paper note with a brass pin and a small star"),
    ("AST-UI-ICON-016", "Seal", "round exposure plate with a closed aperture rosette and check notch"),
    ("AST-UI-ICON-017", "Save", "cream notebook with a brass clasp and teal bookmark"),
    ("AST-UI-ICON-018", "Exit", "open teal door with a brass knob and a small leftward arrow"),
    ("AST-UI-ICON-019", "Time Lens", "amber hourglass-spiral sigil inside a lens rim"),
    ("AST-UI-ICON-020", "Reflection Lens", "cyan mirror-drop crescent sigil inside a lens rim"),
    ("AST-UI-ICON-021", "Spectral Lens", "lilac eye-and-ripple sigil inside a lens rim"),
    ("AST-UI-ICON-022", "Macro Lens", "green-gold concentric magnifier rings inside a lens rim"),
    ("AST-UI-ICON-023", "Motion Lens", "coral triple-chevron ghost trail inside a lens rim"),
    ("AST-UI-ICON-024", "Compound Lens", "two interlocked lens rims with a small brass bridge and five-point star"),
    ("AST-UI-ICON-025", "Recoil / Present Change", "slate tile with a lifted amber ghost edge and small spiral"),
    ("AST-UI-ICON-026", "Soft Print", "pale cream photo card with a soft grey corner and small wave"),
]
HUD = [
    ("AST-UI-HUD-001", "Objective Strip", "880x96", "cream objective strip with teal left tab, brass pin and three small progress pips"),
    ("AST-UI-HUD-002", "Camera Slot A", "240x144", "raised cream camera card with teal 'A' notch tab, lens sigil well and three small stat pips", "teal notch tab; no text"),
    ("AST-UI-HUD-003", "Camera Slot B", "240x144", "raised cream camera card with brass 'B' notch tab, lens sigil well and three small stat pips", "brass notch tab; no text"),
    ("AST-UI-HUD-004", "Camera Slot C", "240x144", "raised cream camera card with violet 'C' notch tab, dotted optional-slot rim and three stat pips", "violet notch tab; no text"),
    ("AST-UI-HUD-005", "Anchor Tag Ring", "128x128", "open brass tag ring with four chevron notches and a translucent cream center", "transparent center"),
    ("AST-UI-HUD-006", "Clarity Pip Row", "240x64", "row of six small cream clarity pips in a teal frame with diamond bullet ends", "no numbers"),
    ("AST-UI-HUD-007", "Exposure Timing Ring", "192x192", "amber timing ring with a moving-style segment notch and small focus dot at the top", "static art, no numbers"),
    ("AST-UI-HUD-008", "Condition Badge", "160x64", "cream pill badge with brass rivet, patterned edge and blank condition icon well", "blank icon well, no text"),
    ("AST-UI-HUD-009", "Recoil Banner", "720x96", "slate strip with amber ghost-edge tab, small spiral icon and cream message well", "no text"),
    ("AST-UI-HUD-010", "Caption Bar", "1200x96", "soft dark slate caption bar with cream text area, teal speaker notch and 6 px corners", "no text"),
]

MAP_ASSETS = [
    ("AST-UI-MAP-001", "City Map Backdrop", "1920x1080", "illustrated city map on cream paper with four quarter regions, river, tram line and compass rose", "full background, no labels"),
    ("AST-UI-MAP-002", "Quarter Node Q1 — Lantern Row", "320x320", "round brass-and-teal medallion showing a market street and a lantern", "quarter emblem, no text"),
    ("AST-UI-MAP-003", "Quarter Node Q2 — Tideglass Baths", "320x320", "round cyan-and-brass medallion showing a pool reflection and a tiled arch", "quarter emblem, no text"),
    ("AST-UI-MAP-004", "Quarter Node Q3 — Pocket Foundry", "320x320", "round amber-and-violet medallion showing a tiny rooftop and a gear", "quarter emblem, no text"),
    ("AST-UI-MAP-005", "Quarter Node Q4 — Meridian Station", "320x320", "round violet-and-gold medallion showing twin clock towers and a platform canopy", "quarter emblem, no text"),
    ("AST-UI-MAP-006-locked", "Exposure Node — locked", "256x256", "closed slate medallion with a brass padlock-shaped lens cap and dotted rim", "locked state, no text"),
    ("AST-UI-MAP-006-current", "Exposure Node — current", "256x256", "glowing cream-and-brass exposure medallion with an open aperture rosette and gentle amber halo", "current state, no text"),
    ("AST-UI-MAP-006-complete", "Exposure Node — complete", "256x256", "teal-and-brass completed exposure medallion with a closed rosette and small cream check notch", "complete state, no text"),
    ("AST-UI-MAP-007-locked", "Echo Study Node — locked", "256x256", "small dotted violet study medallion with a closed book and muted salt-and-pepper rim", "locked state, no text"),
    ("AST-UI-MAP-007-complete", "Echo Study Node — complete", "256x256", "small violet-and-cream study medallion with an open book and a tiny gold star", "complete state, no text"),
    ("AST-UI-MAP-008-q1", "Map Path Segment — Q1", "256x96", "teal chalk-dashed path segment with two brass pin ends", "tileable path, no text"),
    ("AST-UI-MAP-008-q2", "Map Path Segment — Q2", "256x96", "cyan stitched path segment with two silver pin ends", "tileable path, no text"),
    ("AST-UI-MAP-008-q3", "Map Path Segment — Q3", "256x96", "amber riveted path segment with two brass pin ends", "tileable path, no text"),
    ("AST-UI-MAP-008-q4", "Map Path Segment — Q4", "256x96", "violet corded path segment with two gold pin ends", "tileable path, no text"),
    ("AST-UI-MAP-009", "Nico Avatar Marker", "96x128", "small round portrait-badge marker of Nico in a mustard raincoat with a brass pin tail", "portrait marker, no text"),
]

ALBUM_TITLES = [
    ("AST-UI-ALBUM-001", "The Street That Wasn't", "rainy Lantern Row with a restored bakery doorway and painted loaf sign"),
    ("AST-UI-ALBUM-002", "Bakery at Half-Past", "flour dust in warm morning light in the old bakery window with unbaked loaves"),
    ("AST-UI-ALBUM-003", "The Lantern Keeper's Round", "old gas lamp posts glowing along wet cobbles with a chalked route"),
    ("AST-UI-ALBUM-004", "The Drowned Gallery", "sunken tiled gallery and floating chandelier reflected in a shallow pool"),
    ("AST-UI-ALBUM-005", "Guests in the Chlorine", "pale polite spectral bathers beside an empty pool with a folded towel"),
    ("AST-UI-ALBUM-006", "Mirror Bath", "two bathhouse roofs meeting in a glass-still reflection bridge"),
    ("AST-UI-ALBUM-007", "The Sixty-Second City", "tiny brass-roofed city on a boiler pipe with miniature laundry lines"),
    ("AST-UI-ALBUM-008", "Loom of Small Hands", "tiny spectral weavers at a giant loom with one golden thread"),
    ("AST-UI-ALBUM-009", "The Grand Escapement", "huge clockwork wheel turning with a crystal glowing at its heart"),
    ("AST-UI-ALBUM-010", "The Train That Left at Nine", "ghostly midnight train at Platform Nine under twin clocks"),
    ("AST-UI-ALBUM-011", "Two Clocks, One Platform", "two station clocks agreeing at nine while a bridge of light settles"),
    ("AST-UI-ALBUM-012", "The Last Exposure", "Elias's warm portrait print held in a brass frame before a station window"),
    ("AST-UI-ALBUM-013", "Pigeon Post", "rooftop pigeon loft and hand-painted postmark in soft morning light"),
    ("AST-UI-ALBUM-014", "Bathhouse Echo", "mirror ballet, vanishing choir and tiny golden drain-city in one pool"),
    ("AST-UI-ALBUM-015", "Tiny Parade", "tiny lantern float and marching band on a boiler rooftop"),
    ("AST-UI-ALBUM-016", "Terminus Rehearsal", "afterimage choir and mirror platform filling Meridian Station with warm light"),
]

FX_SHEETS = [
    ("AST-FX-001", "ANM-FX-001", "Focus Ring Close", "amber focus ring closing from wide to a crisp double teal ring with four ticks"),
    ("AST-FX-002", "ANM-FX-002", "Anchor Tag Lock", "brass tag snapping into a chevron outline with three small amber sparks"),
    ("AST-FX-003", "ANM-FX-003", "Soft Print Puff", "pale desaturated paper card easing out with a soft dust puff and one grey corner"),
    ("AST-FX-004", "ANM-FX-004", "Keeper Print Reveal", "violet-edged instant print developing upward into amber and teal hidden scene colours"),
    ("AST-FX-005", "ANM-FX-005", "Compound Splice Flare", "two lens rims joining through a brass bridge with a violet-cyan halo"),
    ("AST-FX-006", "ANM-FX-006", "Echo Print Glint", "small cream photo card turning once with violet-gold glint stars"),
    ("AST-FX-007", "ANM-FX-007", "Recoil Ripple", "soft desaturated slate ripple passing over a tile while an amber ghost edge lifts"),
    ("AST-FX-008", "ANM-FX-008", "Seal Aperture", "brass aperture rosette closing with coral confetti paper squares and a small gold ring"),
    ("AST-FX-009", "ANM-FX-009", "Quarter Aurora", "three ribbon-like aurora streaks in teal, brass and violet over a warm gold card glow, no white flash"),
    ("AST-FX-010", "ANM-FX-010", "Workshop Restore Sparkle", "small brass-and-teal sparkle bloom around a newly placed workshop fixture"),
    ("AST-FX-011", "ANM-FX-011", "First Camera Assembly Halo", "five lens sigils orbiting into a brass-and-ivory camera rosette with a warm gold ring"),
    ("AST-FX-012", "ANM-FX-012", "Ending Photo Bloom", "stack of instant prints fanning open with cream paper edges and five small sigil stamps"),
]

STORE_ASSETS = [
    ("AST-STORE-001", "App Icon", "512x512", "Nico's brass camera with five coloured lens sigils and a glowing aperture on a teal rain-warm background", "square store icon, no text"),
    ("AST-STORE-002", "Logo Lockup", "1600x900", "camera-and-city emblem with a brass lens, stylized rooftops and soft rain lines, leaving clear space for an engine-overlaid wordmark", "no baked wordmark; wordmark is overlaid in store template"),
    ("AST-STORE-003", "Main Capsule Composition", "1232x706", "Nico on rain-slick Lantern Row lifting the camera as hidden Time and Reflection layers glow into view behind him", "key art, no text, text-safe right 38%"),
    ("AST-STORE-004", "Library Capsule Composition", "600x900", "vertical key art of Nico in a mustard raincoat holding the camera, four Quarter emblems floating in a deep teal sky", "key art, no text, text-safe top 25%"),
    ("AST-STORE-005", "Screenshot 01 — Viewfinder Composition", "1920x1080", "in-game view of the E-01 lane with the viewfinder overlay and a developed bakery doorway, no fake UI text", "store screenshot composition, no baked text"),
    ("AST-STORE-006", "Screenshot 02 — Camera Bench Composition", "1920x1080", "in-game bench view of modular camera parts, the Field and First Camera bodies, and a lens row, no baked labels", "store screenshot composition, no baked text"),
    ("AST-STORE-007", "Screenshot 03 — Pocket Foundry Composition", "1920x1080", "in-game macro view of the tiny brass-roofed city on a boiler with Nico miniature-scale in frame", "store screenshot composition, no baked text"),
    ("AST-STORE-008", "Screenshot 04 — Tideglass Reflection Composition", "1920x1080", "in-game pool reflection showing the old gallery and the Lamplighter, no baked text", "store screenshot composition, no baked text"),
    ("AST-STORE-009", "Screenshot 05 — Meridian Station Composition", "1920x1080", "in-game platform scene with the First Camera print and twin clocks, no baked text", "store screenshot composition, no baked text"),
    ("AST-STORE-010", "Preview Video Storyboard Contact Sheet", "1920x1080", "six-panel storyboard contact sheet: 1 ordinary street, 2 camera builds, 3 viewfinder reveal, 4 tiny city, 5 reflection, 6 sunset station; each panel 16:9 with cream gutters", "storyboard sheet, no text"),
]

# ---------------------------------------------------------------------------
# Visual asset list assembly
# ---------------------------------------------------------------------------
def _ui_prompt(subject, comp, size):
    return (f"2.5D archival storybook game UI art, {STYLE}. Subject: {subject}. Composition: {comp}. "
            f"Palette: {PALETTE_CORE}; calm base, reward colours only as specified. {LIGHT_UI}. "
            f"Output exact {size} transparent PNG, pivot center, 2D game art. No letters or labels.")


def build_visuals():
    rows = []

    def add(vid, name, category, purpose, repr_, fmt, size, pivot, imp, variants, prompt, neg, acc,
            mesh="", rig="", lod="", collision="", mats="", atlas="", sorting="", slicing_or_atlas=None,
            sorting_or_occlusion=None, dim="2.5D", licence="Original — WaterWheelSite owned"):
        rows.append(dict(id=vid, name=name, category=category, purpose=purpose, repr=repr_, fmt=fmt, size=size, pivot=pivot,
                         import_settings=imp, variants=variants, prompt=prompt, negative=neg, acceptance=acc,
                         mesh=mesh, rig=rig, lod=lod, collision=collision, materials_or_textures=mats,
                         slicing_or_atlas=(atlas if slicing_or_atlas is None else slicing_or_atlas),
                         sorting_or_occlusion=(sorting if sorting_or_occlusion is None else sorting_or_occlusion),
                         dimension=dim, licence=licence))

    # Environments (20)
    for env in ENVS:
        for layer in ("FAR", "MID", "NEAR", "FG"):
            lname, parallax, alpha = LAYER_DESC[layer]
            vid = f"AST-ENV-{env['code']}-{layer}"
            amb = {("Q1", "FAR"): "ANM-AMB-001"}
            purpose = f"{env['name']} {lname} layer, still and ambient; used in {env['quarter']} diorama"
            prompt = (f"2.5D archival storybook environment layer, {STYLE}. Subject: {env['name']} — {env[layer.lower()]}. "
                      f"World motifs: {env['motifs']}. Layer role: {lname} layer with parallax {parallax}, {alpha}; painted layered backdrop for a side-view diorama, "
                      f"orthographic 16:9 composition, horizon at upper third, no characters, no text. Palette: {PALETTE_CORE}; keep the layer slightly calmer and lower-contrast than gameplay objects, "
                      f"with the fixed light from top-left. Output 3840x2160 master PNG (runtime 2560x1440), sRGB, "
                      f"{'transparent PNG' if layer == 'FG' else 'opaque PNG'}, pivot center. 2D painted game art, not a 3D render, no baked text.")
            add(vid, f"{env['name']} — {lname} layer", "Environment layer", purpose, "sprite", "PNG", "3840x2160 master / 2560x1440 runtime (16:9)",
                "center", f"sRGB, parallax {parallax}, mipmaps {'off' if layer == 'FG' else 'on'}, max runtime 2560 wide", "Still + ambient loop",
                prompt, AVOID_VISUAL, f"Exact 16:9; {lname} silhouette holds at 25% scale; palette hexes match; {'transparent sky gap' if layer in ('MID','NEAR') else 'no unintended opacity'}; no text; no objects from gameplay layer baked in.",
                atlas="No atlas; per-layer texture, runtime 2560x1440", sorting=f"Sorting layer Env-{env['code']}-{layer}; parallax {parallax}")

    # Characters (10)
    for ch in CHARS:
        vid = f"AST-CH-{ch['code']}"
        prompt = (f"2.5D archival storybook game character mesh-reference sheet, {STYLE}. Subject: {ch['name']} — {ch['desc']}. "
                  f"Composition: orthographic front view and 3/4 turn side by side on neutral cream, full body, T-pose, clear face and hands, one character only, no background props, no text. "
                  f"Palette: {PALETTE_CORE} plus character colours described. 3D mesh for a 2.5D plane-constrained diorama; painted storybook materials with soft warm top-left key light, "
                  f"toy-like tactile depth, rounded forms. Output 2048x2048 texture atlas reference PNG; mesh target 18k–30k triangles, height {ch['height']}, 3 LODs, no baked text.")
        add(vid, f"{ch['name']} — character mesh", "Character mesh", "Plane-constrained 3D character used in story Exposures, Echo Studies and Hub", "mesh", "PNG texture atlas + mesh source (FBX/GLB reference)",
            f"2048x2048 atlas; {ch['height']} tall", "root at feet", "sRGB albedo, 2k atlas, mipmaps on, URP Lit, 3 LODs",
            CH_POSES[ch["code"]], prompt, AVOID_VISUAL,
            f"Silhouette readable at 5% frame height; {ch['height']}; palette matches; no text; hair/coat edges clean; mesh passes 30k triangle cap; rig sockets present.",
            mesh=f"Stylized 18k–30k tris, clean quads, watertight; {ch['height']} scale", rig=f"{ch['rig']}; bones: {ch['bones']}",
            lod="LOD0 100%, LOD1 60% at 15 m, LOD2 30% at 30 m; culled beyond 45 m", collision="Kinematic capsule for interaction; no rigidbody",
            mats="URP Lit, albedo + subtle roughness; translucent shader for Lamplighter; emission for lantern only")
        pid = f"AST-CH-{ch['code']}-P"
        pprompt = (f"2.5D archival storybook character portrait for dialogue and UI, {STYLE}. Subject: {ch['name']} — {ch['desc']}. "
                   f"Composition: head-and-shoulders 3/4 portrait facing slightly left, warm top-left light, expressive neutral-friendly face, transparent background, "
                   f"one character only, no text, no frame. Palette: {PALETTE_CORE} plus character colours. {LIGHT_UI}. Output 1024x1024 transparent PNG, pivot center.")
        add(pid, f"{ch['name']} — dialogue portrait", "Character portrait", "Dialogue overlay, Album credits, Journal cast card", "ui", "PNG", "1024x1024",
            "center", "sRGB, uncompressed or high-quality compressed, mipmaps off, UI canvas", "Neutral; companion expressions supplied by pose/overlay rig",
            pprompt, AVOID_UI, "Exact 1024; transparent corners; face readable at 128 px; palette matches; no baked text or frame; matches mesh colours.",
            slicing_or_atlas="No atlas; UI Image, preserve aspect", sorting="UI Canvas portrait layer")

    # Modules (25)
    for vid, name, cat, desc in MODULES:
        prompt = (f"2.5D archival storybook modular camera component icon, {STYLE}. Subject: {name} — {desc}. "
                  f"Composition: centered 3/4 view floating on transparent background with a soft contact shadow, one object only, no hand, no text, no label; clear silhouette and brass/teal/amber material logic. "
                  f"Palette: {PALETTE_CORE}. {LIGHT_UI}. Output 1024x1024 transparent PNG, pivot center, readable at 48 px.")
        add(vid, name, f"Camera component — {cat}", f"Bench module icon and socket preview for {name.split()[0]}", "ui", "PNG", "1024x1024",
            "center", "sRGB, alpha, mipmaps off, UI Image / world socket texture", "Unpicked; equipped state drawn by UI ring",
            prompt, AVOID_UI, MOD_ACCEPT, slicing_or_atlas="No atlas; 512 px runtime max", sorting="UI Canvas icon layer; world preview uses separate socket mesh")

    # Objects (22)
    for oid, name, desc in OBJECTS:
        vid = f"AST-{oid}"
        prompt = (f"2.5D archival storybook world object reference, {STYLE}. Subject: {name} — {desc}. "
                  f"Composition: orthographic front and 3/4 view of one object on neutral cream, centered, generous margin, no characters, no text. "
                  f"Plane-constrained 3D prop for a side-view diorama; toy-like tactile materials, warm top-left key light, painted soft shading, readable silhouette. "
                  f"Palette: {PALETTE_CORE}. Output 1024x1024 texture-atlas reference PNG; 2k–8k triangles, 3 LODs.")
        add(vid, name, "World object", f"Gameplay object {oid}", "mesh", "PNG texture atlas + mesh source (FBX/GLB reference)", "1024x1024 atlas; 0.2–2.0 m world size",
            "base pivot / socket at ground", "sRGB, URP Lit, mipmaps on, 3 LODs", "Idle / action / resolve states via Animator",
            prompt, AVOID_VISUAL, "Silhouette readable at diorama scale; pivot at base/socket; no text; palette matches; <8k tris; interaction collider fits.",
            mesh="2k–8k tris stylized prop, clean quads, authored pivot", rig="Animator toggles/scale/rotation or simple bone for movable parts",
            lod="LOD0 100%, LOD1 50% at 18 m, LOD2 25% at 32 m", collision="Trigger collider for interaction where needed; kinematic only",
            mats="URP Lit, albedo + roughness; emission for glow parts; transparent shader for spectral anchors")

    # Panels (8)
    for vid, name, size, desc, slice_ in PANELS:
        add(vid, name, "UI panel", f"Reusable panel frame — {name}", "ui", "PNG", size, "center",
            f"sRGB, alpha, mipmaps off, 9-slice {slice_}", "Default; selected/highlight via tint only",
            _ui_prompt(f"{name} — {desc}", f"centered UI panel sprite, {slice_} border", size), PANEL_AVOID,
            f"Exact {size}; corners clean; 9-slice border {slice_}; contrast against cream #F3E6CC and ink #17222B >= 3:1 for border; no text.",
            slicing_or_atlas=f"9-slice {slice_}; UI atlas UI_Panels max 2048", sorting="UI Canvas panel layer; no world occlusion")

    # Buttons (27)
    for vid, name, size, desc, extra in BTN_SPECS:
        prompt = _ui_prompt(f"{name} — {desc}", f"single button state centered in the canvas, {extra}, 8 px bevel travel for pressed states, no glyphs or labels", size)
        add(vid, name, "UI button state", f"Component state sprite for {name.split(' — ')[0]}", "ui", "PNG", size, "center",
            "sRGB, alpha, mipmaps off, 9-slice 24 px horizontal / 24 px vertical for 360 px+ buttons", "Single state file; pressed travels down 8 px",
            prompt, PANEL_AVOID, f"Exact {size}; state difference readable at 50%; 4.5:1 label-safe area (label drawn by TMP); focused ring visible; no text.",
            slicing_or_atlas=f"9-slice 24 px (or centered for ring/thumb); UI atlas UI_Buttons max 2048", sorting="UI Canvas button layer")

    # Icons (26)
    for vid, name, desc in ICONS:
        add(vid, name, "UI icon", f"Icon — {name}", "ui", "PNG", "128x128", "center",
            "sRGB, alpha, mipmaps off, 64 px runtime default", "Default; disabled uses 45% tint and dotted edge overlay",
            _ui_prompt(f"UI icon — {desc}", "one centered icon inside a 96 px visual box with 16 px margin, transparent background, bold simple silhouette, no label", "128x128"),
            PANEL_AVOID, "Exact 128; readable at 32 px; non-colour shape unique; contrast >= 3:1 on cream and ink; no text.",
            slicing_or_atlas="UI atlas UI_Icons max 2048", sorting="UI Canvas icon layer")

    # HUD (10)
    for item in HUD:
        vid, name, size, desc = item[0], item[1], item[2], item[3]
        extra = item[4] if len(item) > 4 else "blank text/icon wells"
        add(vid, name, "HUD element", f"Gameplay HUD — {name}", "ui", "PNG", size, "center",
            "sRGB, alpha, mipmaps off, 9-slice where stretched", "Default; warning/ready states via icon overlay, not colour only",
            _ui_prompt(f"HUD element — {desc}", f"single HUD element, clean functional layout, {extra}, no labels or numbers", size),
            PANEL_AVOID, f"Exact {size}; readable at 150% scale; no baked text/numbers; non-colour slot and state cues; contrast >= 3:1 for essential UI.",
            slicing_or_atlas="UI atlas UI_HUD max 2048", sorting="UI Canvas HUD layer, above world, below modal")

    # Map (15)
    for vid, name, size, desc, note in MAP_ASSETS:
        add(vid, name, "Map asset", f"City map — {name}", "ui", "PNG", size, "center",
            "sRGB, alpha (except backdrop), mipmaps off", "Static state sprite; animator handles transitions",
            _ui_prompt(f"City map asset — {desc}", f"one map element centered, {note}, soft paper/brass materials, no labels or numbers", size),
            PANEL_AVOID, f"Exact {size}; node state distinguishable in greyscale by shape/pattern; readable at 50%; no text; map backdrop 16:9.",
            slicing_or_atlas="Map atlas UI_Map max 2048 (backdrop separate 1920x1080)", sorting="UI Canvas map layer")

    # Album (16)
    for vid, title, desc in ALBUM_TITLES:
        prompt = (f"2.5D archival storybook collectible photograph illustration, {STYLE}. Subject: \"{title}\" — {desc}. "
                  f"Composition: composed like a tender 4:5 instant photograph of the described moment, no captions or text inside the picture, one clear focal subject, warm top-left light, painted layered depth. "
                  f"Palette: {PALETTE_CORE}, with the dominant Quarter palette and one Step-3 violet print-edge accent. Output 1536x2048 master and 768x1024 runtime PNG, opaque illustration inside a 2.5D photo frame supplied by UI. No baked text or frame.")
        add(vid, f"Album Print — {title}", "Album print", f"Album card illustration for {title}", "sprite", "PNG", "1536x2048 master / 768x1024 runtime (3:4)",
            "center", "sRGB, opaque, mipmaps on, max runtime 768x1024", "Collected / new badge via UI overlay",
            prompt, AVOID_VISUAL, "4:5-like portrait composition; focal subject readable at 256 px tall; palette matches Quarter; no text, frame, watermark or existing IP; matches scene description.",
            slicing_or_atlas="No atlas; per-card texture; album uses pooled addresses", sorting="UI Canvas album card layer")

    # FX sheets (12)
    for vid, anm, name, desc in FX_SHEETS:
        prompt = (f"2D VFX sprite sheet for a 2.5D archival storybook game, {STYLE}. Subject: {name} — {desc}. "
                  f"Sheet layout: exactly 8 frames in 4 columns x 2 rows of 256x256 cells, read left-to-right, top-to-bottom; first frame empty/start, frames 2–7 build, frame 8 clean settled end. "
                  f"Transparent background, no text, no characters, no frame grid lines. Palette: {PALETTE_CORE}; reward colours stay within the five-step combo, no full-screen white flash, no strobe. "
                  f"Output 1024x512 PNG with alpha, 24 fps, 8 frames = 333 ms per play, non-loop unless the animation owns a loop. Painted 2D game art with soft 2.5D bevel and top-left glow.")
        add(vid, f"FX Sheet — {name}", "VFX sprite sheet", f"Generated animation sheet for {anm} ({name})", "vfx", "PNG", "1024x512 (4x2 cells of 256x256)",
            "cell center", "sRGB, alpha, mipmaps off, point/bilinear as set per sheet, sprite sheet 4x2", "8 frames, 24 fps, 333 ms",
            prompt, "text, frame grid lines, white flash, strobing, watermarks, existing IP, photorealism, black background, off-palette neon, cropped FX",
            "Exact 1024x512; 8 clean 256 cells; frame 1 transparent/empty; frame 8 settled readable; no white flash; no text; palette matches combo step.",
            slicing_or_atlas="Sprite sheet 4x2, 256 px cells, no padding bleed, max 1024x512 per sheet", sorting="World VFX or UI particle layer per owning screen; pooled")

    # Store (10)
    for vid, name, size, desc, note in STORE_ASSETS:
        prompt = (f"Store and launch key art for Camera Collector: The World Through Another Lens, {STYLE}, 2.5D archival storybook look. Asset: {name} — {desc}. "
                  f"Palette: {PALETTE_CORE}. Composition: {note}; cinematic warm top-left light, strong readable silhouettes, camera-left focal subject, calm textured background with tactile paper-and-brass materials. "
                  f"Output exact {size} PNG, sRGB. No baked text, no fake UI, no logos, no watermark; screenshots must be recreated from real gameplay before release and captions added in the store template.")
        add(vid, name, "Store / launch asset", f"Store and launch — {name}", "other", "PNG", size, "center",
            "sRGB, no alpha except logo, store export at exact size", "One composition per platform export; localized caption overlay applied outside image",
            prompt, AVOID_STORE, f"Exact {size}; focal subject survives 0.25 scale crop; no baked text or fake UI; palette matches; text-safe area kept clear; truthful to build; no misleading gameplay or gambling imagery.",
            slicing_or_atlas="Store exports stored separately; not in runtime atlases", sorting="Store/marketing only; not imported in game scenes")
    return rows


# ---------------------------------------------------------------------------
# Audio
# ---------------------------------------------------------------------------
SFX_GROUPS = {
    "UI": [
        ("SFX-UI-001", "Button tap", 2, "soft wooden click with a tiny brass tick", 90),
        ("SFX-UI-002", "Back / close", 2, "paper folder closing gently", 140),
        ("SFX-UI-003", "Toggle", 2, "small brass switch click", 80),
        ("SFX-UI-004", "Popup open", 2, "paper card unfolding with a soft wooden tick", 180),
        ("SFX-UI-005", "Popup close", 2, "paper card folding away", 150),
        ("SFX-UI-006", "Tab switch", 2, "index card flick", 110),
        ("SFX-UI-007", "Slider tick", 2, "fine ratchet tick", 50),
        ("SFX-UI-008", "Reward claim", 2, "small warm bell with a paper stamp", 320),
        ("SFX-UI-009", "Locked", 2, "muted wooden thunk, never harsh", 120),
        ("SFX-UI-010", "Soft error", 2, "two soft descending wooden notes", 220),
        ("SFX-UI-011", "Text advance", 2, "light page brush", 70),
        ("SFX-UI-012", "Star fill", 2, "warm glass ping", 180),
    ],
    "CAM": [
        ("SFX-CAM-001", "Camera equip", 2, "leather strap and brass latch", 220),
        ("SFX-CAM-002", "Camera switch", 2, "two-part brass slide with soft leather", 180),
        ("SFX-CAM-003", "Viewfinder open", 2, "soft iris glass bloom", 260),
        ("SFX-CAM-004", "Viewfinder close", 2, "soft iris closing", 200),
        ("SFX-CAM-005", "Focus ring loop", 2, "fine clockwork tick with gentle rising tension, seamless loop", 600),
        ("SFX-CAM-006", "Tag lock", 2, "crisp small lens-cap click", 90),
        ("SFX-CAM-007", "Leaf shutter", 2, "quick leaf-shutter click-clack", 90),
        ("SFX-CAM-008", "Focal shutter", 2, "sharper cloth-shutter snap", 110),
        ("SFX-CAM-009", "Long shutter", 2, "slow winding click and mechanical whirr", 550),
        ("SFX-CAM-010", "Film advance", 2, "ratcheting film advance", 260),
        ("SFX-CAM-011", "Print develop", 3, "liquid swish and rising warm tone", 900),
        ("SFX-CAM-012", "Keeper print reveal", 2, "warm chime and paper unfurl", 420),
        ("SFX-CAM-013", "Soft print", 2, "soft paper puff and neutral low note, non-punitive", 300),
        ("SFX-CAM-014", "Rewind", 2, "reverse film-reel whirr", 260),
        ("SFX-CAM-015", "Lens attach", 2, "glass seating into brass bayonet", 160),
        ("SFX-CAM-016", "Splicer click", 2, "double socket snap and small hinge", 180),
        ("SFX-CAM-017", "First Camera hum", 2, "deep warm mechanical bloom with glass shimmer", 1200),
    ],
    "WLD": [
        ("SFX-WLD-001", "Anchor emerge", 2, "stone-and-glass emergence with a rising shimmer", 520),
        ("SFX-WLD-002", "Anchor settle", 2, "solid stone settling with a soft bell", 360),
        ("SFX-WLD-003", "Barrier open", 2, "old brass gate unfolding with a wooden creak", 600),
        ("SFX-WLD-004", "Recoil settle", 2, "soft air-pull and a low reverse bell, gentle not ominous", 700),
        ("SFX-WLD-005", "Echo glint", 2, "tiny glass sparkle", 240),
        ("SFX-WLD-006", "Seal aperture", 2, "aperture closing and warm brass lock", 420),
        ("SFX-WLD-007", "Quarter bloom", 2, "four-note warm pad bloom", 1400),
        ("SFX-WLD-008", "Workshop restore", 2, "wooden fixture settling with a small sparkle", 520),
        ("SFX-WLD-009", "Loose part collect", 2, "small gear tinkle", 180),
        ("SFX-WLD-010", "Tiny clock tick", 2, "tiny clockwork tick", 80),
        ("SFX-WLD-011", "Paper flutter", 2, "timetable paper flutter", 300),
        ("SFX-WLD-012", "Water ripple", 2, "gentle shallow pool ripple", 420),
    ],
    "CH": [
        ("SFX-CH-001", "Nico enter", 2, "soft boot scuff and a curious rising hum", 220),
        ("SFX-CH-002", "Nico happy", 2, "warm two-note hummed rise, no words", 320),
        ("SFX-CH-003", "Nico soft / thinking", 2, "low thoughtful hum and a tiny shutter-click pendant", 360),
        ("SFX-CH-004", "Nico surprised", 2, "short bright inhale-like rising hum, no words", 240),
        ("SFX-CH-005", "Mira enter", 2, "low flute-like warm note with a shutter-pendant click", 300),
        ("SFX-CH-006", "Mira happy", 2, "soft reed-like two-note rise", 340),
        ("SFX-CH-007", "Mira soft / concerned", 2, "gentle falling flute-like note", 360),
        ("SFX-CH-008", "Mira signature", 2, "camera shutter pendant click with paper shuffle", 240),
        ("SFX-CH-009", "Elias enter", 2, "warm cello-like hum with a cloth-polish squeak", 360),
        ("SFX-CH-010", "Elias proud", 2, "warm rising cello-like phrase, no words", 520),
        ("SFX-CH-011", "Elias soft", 2, "low tender cello-like note with a gentle lens tap", 460),
        ("SFX-CH-012", "Elias dissolve", 2, "fading warm harmonic shimmer", 900),
        ("SFX-CH-013", "Pell enter", 2, "high bright bell-like voice chirp, no words", 220),
        ("SFX-CH-014", "Pell excited", 2, "quick three-note bell-like chirp and map-paper rattle", 360),
        ("SFX-CH-015", "Pell worried", 2, "tiny wobbling bell-like two-note fall", 300),
        ("SFX-CH-016", "Pell signature", 2, "small brass belt bell tap with ink-pen scratch", 180),
        ("SFX-CH-017", "Lamplighter enter", 2, "breathy glass-harmonica phrase with lantern chime", 520),
        ("SFX-CH-018", "Lamplighter happy", 2, "warm rising glass-harmonica shimmer", 420),
        ("SFX-CH-019", "Lamplighter sad", 2, "slow descending glass-harmonica note with fading shimmer", 640),
        ("SFX-CH-020", "Lamplighter signature", 2, "tallow lantern chime with soft breathy air", 420),
    ],
    "AMB": [
        ("SFX-AMB-001", "Lantern Row ambience loop", 1, "steady light rain on awnings with a distant tram bell and soft wet street air, seamless loop", 12000),
        ("SFX-AMB-002", "Tideglass ambience loop", 1, "shallow pool lapping on tiles with a distant glassy echo, seamless loop", 12000),
        ("SFX-AMB-003", "Pocket Foundry ambience loop", 1, "tiny clockwork ticks, soft steam hiss and a low boiler hum, seamless loop", 12000),
        ("SFX-AMB-004", "Meridian ambience loop", 1, "hill wind through platform beams, soft timetable-paper flutter, seamless loop", 12000),
        ("SFX-AMB-005", "Workshop ambience loop", 1, "rain on glass, slow kettle simmer, tiny clock tick and paper rustle, seamless loop", 12000),
    ],
    "RWD": [
        ("SFX-RWD-001", "Focus step 1", 2, "single glass tick at C5, warm and clear", 120),
        ("SFX-RWD-002", "Focus step 2", 2, "two-note glass-and-wood rise at E5, encouraging", 180),
        ("SFX-RWD-003", "Keeper bell", 2, "three-note warm bell phrase at G5 with paper shimmer", 520),
        ("SFX-RWD-004", "Seal chord", 2, "brass-and-glass major chord with paper confetti flutter, no cymbal crash", 1200),
        ("SFX-RWD-005", "Quarter fanfare", 2, "warm three-chord bell cascade with soft pad swell", 2200),
        ("SFX-RWD-006", "Echo sparkle", 2, "tiny three-note music-box sparkle", 320),
        ("SFX-RWD-007", "Recoil soft", 2, "low warm glass bell with gentle air movement, reflective not scary", 700),
        ("SFX-RWD-008", "Hint chime", 2, "gentle single paper-and-glass chime", 200),
        ("SFX-RWD-009", "Upgrade ratchet", 2, "small brass ratchet with warm click", 280),
        ("SFX-RWD-010", "Ending swell", 2, "emotional eight-second ensemble swell with bell and strings, no vocals", 8000),
    ],
}
SFX_NAMES_FOR_VARIANTS = {"SFX-CAM-011": 3}
SFX_LENGTH = {}
SFX_DESC = {}
SFX_GROUP = {}
for g, items in SFX_GROUPS.items():
    for sid, name, variants, desc, length in items:
        SFX_LENGTH[sid] = length
        SFX_DESC[sid] = (name, desc)
        SFX_GROUP[sid] = g

MUSIC = [
    ("MUS-001-A", "MUS-001", "Workshop — Rain on Glass (base)", "Hub, title and menu", 72, "D major", 120, True, 0, 4000, "felt piano, celesta, soft rain texture, low cello pad", "A-B-A form; sparse, welcoming, loop-safe"),
    ("MUS-001-B", "MUS-001", "Workshop — Tinkering (stem B)", "Hub when Bench or Restorations is open", 72, "D major", 120, True, 0, 3000, "pizzicato strings, music box, soft brush percussion", "Adds gentle motion over base; enters at -10 dB"),
    ("MUS-002-A", "MUS-002", "Lantern Row — Street of Small Things (base)", "Q1 dioramas and map card", 84, "G major", 150, True, 0, 5000, "felt piano, clarinet-like reed, warm upright bass, light rain shaker", "Warm 8-bar loop with open fifth resolution"),
    ("MUS-002-B", "MUS-002", "Lantern Row — Memory (stem B)", "Q1 when Viewfinder is open and a Keeper Print develops", 84, "G major", 150, True, 0, 2500, "harmonium pad, soft celesta, distant accordion", "Slow harmonic pad that blooms over base; enters at -8 dB"),
    ("MUS-003-A", "MUS-003", "Tideglass — Drowned Light (base)", "Q2 dioramas and map card", 76, "A dorian", 150, True, 0, 5000, "felt piano, glass harmonica, muted low strings, soft water drops", "Floating 8-bar loop, unresolved dorian colour"),
    ("MUS-003-B", "MUS-003", "Tideglass — Reflection (stem B)", "Q2 when a Reflection or Spectral Fixation is framed", 76, "A dorian", 150, True, 0, 2500, "glass harmonica shimmer, vibraphone, breathy pad", "Shimmering counterline; enters at -9 dB"),
    ("MUS-004-A", "MUS-004", "Pocket Foundry — Sixty Seconds (base)", "Q3 dioramas and map card", 96, "C major", 140, True, 0, 5000, "marimba, pizzicato strings, clock ticks, warm muted brass, small bell", "Playful clockwork 8-bar loop, never frantic"),
    ("MUS-004-B", "MUS-004", "Pocket Foundry — Small Hands (stem B)", "Q3 when Macro or Tick-Tock is framed", 96, "C major", 140, True, 0, 2500, "music box, tiny flute, soft ticking shaker", "Delicate high register; enters at -9 dB"),
    ("MUS-005-A", "MUS-005", "Meridian — The Nine O'Clock Line (base)", "Q4 dioramas and map card", 80, "E dorian", 160, True, 0, 5000, "felt piano, low strings, distant train-wheel rhythm, soft horn", "Resolute 8-bar loop with tender fall"),
    ("MUS-005-B", "MUS-005", "Meridian — Last Frame (stem B)", "Q4 when Afterimage/Mirror Move is framed or the First Camera is active", 80, "E dorian", 160, True, 0, 2500, "full strings pad, glass bell, soft choir-like synth without words", "Cautious swell; enters at -8 dB"),
    ("MUS-006", "MUS-006", "Viewfinder — Quiet Focus", "Viewfinder mode for every Quarter", 60, "D major", 60, True, 0, 1200, "glass pad, soft clock tick, very light felt piano single notes", "Nearly static single-chord 8-bar pad; no melody that competes with SFX"),
    ("MUS-007", "MUS-007", "Seal Stinger — Aperture", "Exposure Complete first-seal payoff", 78, "D major", 8, False, 1.2, 1500, "warm bell, felt piano chord, paper texture", "Rising 3-note phrase into held major chord, resolves cleanly"),
    ("MUS-008", "MUS-008", "Ending A — The Keeper's Exposure", "Ending A sequence and card", 72, "G major", 70, False, 0, 4000, "felt piano, strings, horn, celesta, gentle hand percussion", "Hopeful dawn: sparse start, full ensemble by 35 s, warm sustained end"),
    ("MUS-009", "MUS-009", "Ending B — The Unfinished Frame", "Ending B sequence and card", 68, "D major", 70, False, 0, 4000, "solo felt piano, cello, distant glass harmonica", "Quiet lullaby: theme over held cello, unresolved-to-peaceful final cadence"),
]

# ---------------------------------------------------------------------------
# Animation spec (all 178 ANM IDs)
# ---------------------------------------------------------------------------
ANM_FX = [(anm, name) for _vid, anm, name, _desc in FX_SHEETS]


def build_anm():
    """Return list of dicts: id, name, category, generated (bool), target, duration_ms, loop, reduced."""
    rows = []
    # SCR 12
    scr = [
        ("boot_fade", "Splash to Menu crossfade", 600, "crossfade to static menu"),
        ("menu_to_hub", "Menu to Workshop Hub", 900, "cut with 300 ms fade"),
        ("hub_to_bench", "Hub to Bench panel", 400, "panel snaps open"),
        ("hub_to_map", "Hub to City Map", 700, "map crossfade"),
        ("map_to_brief", "Map node to Briefing", 450, "briefing card appears"),
        ("brief_to_scene", "Briefing to diorama", 1000, "cut to diorama with 400 ms fade"),
        ("scene_to_pause", "Scene to Pause", 250, "pause card appears"),
        ("complete_in", "Scene to Exposure Complete", 700, "summary card appears"),
        ("choice_in", "LAST capture to Finale Choice", 800, "choice card crossfade"),
        ("scene_to_ending", "Finale to Ending sequence", 1200, "ending card crossfade"),
        ("credits_scroll", "Credits roll", 18000, "static credits pages"),
        ("return_hub", "Summary/Ending to Hub", 700, "cut with fade"),
    ]
    for i, (n, nm, d, rm) in enumerate(scr, 1):
        rows.append(dict(id=f"ANM-SCR-{i:03d}", name=nm, category="Screen transition", generated=False, target="screen layer", duration_ms=d, loop=False, reduced=rm, trigger="screen change", interrupt="latest screen wins; outgoing cancelled", priority="P0", layers="UI overlay", sound="SFX-UI-004" if i not in (1,2,11,12) else "SFX-UI-005", haptic="N/A"))
    # UI 20
    ui = [
        ("Button idle ambient", "Button component", 1800, True, "static button; no breathing"),
        ("Button hover", "Button component", 140, False, "instant outline state"),
        ("Button focus ring", "Button component", 600, True, "static 4 px focus ring"),
        ("Button press-down", "Button component", 70, False, "instant 8 px down state"),
        ("Button release / spring", "Button component", 180, False, "instant raised state"),
        ("Button disabled", "Button component", 120, False, "static dotted disabled edge"),
        ("Locked wiggle", "Locked control", 240, False, "static padlock icon + text"),
        ("Success flash", "Confirm/success event", 220, False, "static success outline"),
        ("Error shake", "Error event", 220, False, "static error edge + text"),
        ("Toggle slide", "Toggle component", 160, False, "instant on/off state"),
        ("Tab indicator move", "Tab component", 180, False, "instant selected tab"),
        ("Badge pulse", "New badge", 900, True, "static badge"),
        ("Toast slide in / out", "Toast", 250, False, "toast appears/disappears instantly"),
        ("Panel open / close", "Panels", 220, False, "instant panel"),
        ("List scroll bounce", "Scroll view", 180, False, "no bounce"),
        ("Progress fill", "Progress bar", 320, False, "instant filled state"),
        ("Count-up", "Reward counts", 600, False, "final number shown immediately"),
        ("Lock open", "Node/module unlock", 260, False, "static unlocked icon"),
        ("Reward stamp", "Claim confirm", 240, False, "static stamp"),
        ("Viewfinder reticle breathe", "Viewfinder HUD", 1600, True, "static reticle"),
    ]
    for i, (nm, tg, d, loop, rm) in enumerate(ui, 1):
        rows.append(dict(id=f"ANM-UI-{i:03d}", name=nm, category="UI / button", generated=False, target=tg, duration_ms=d, loop=loop, reduced=rm, trigger=tg, interrupt="interruptible; end state applied immediately", priority="P1", layers="UI transform / canvas group", sound="SFX-UI-001" if i in (4,5) else "N/A", haptic="HAP-001" if i in (4,5,8) else "N/A"))
    # MAP 7
    for i, nm in enumerate(["Node unlock", "Path draw", "Avatar move", "Quarter reveal", "Completion flourish", "Story marker", "Map ambient markers"], 1):
        rows.append(dict(id=f"ANM-MAP-{i:03d}", name=nm, category="Map", generated=False, target="map UI", duration_ms=320 if i != 4 else 900, loop=(i == 7), reduced="static node/path/avatar state; no path draw or ambient float", trigger=nm, interrupt="end state committed", priority="P1", layers="UI map", sound="SFX-UI-008" if i in (1, 4, 5) else "N/A", haptic="HAP-001" if i == 1 else "N/A"))
    # CH 41
    nico = ["Idle", "Walk", "Enter", "Focus stance", "Expose press", "Happy", "Surprised", "Soft sad", "Hint point", "Celebrate", "Exit", "Rewind"]
    mira = ["Idle", "Appear", "Explain", "Happy", "Concerned", "Thank-you", "Point", "Exit"]
    elias = ["Idle", "Wave", "Letter portrait", "Proud", "Dissolve", "Return"]
    pell = ["Idle", "Perch", "Map point", "Excited", "Worried", "Mischief", "Thank-you", "Exit"]
    lamp = ["Idle", "Appear", "Lantern raise", "Happy", "Sad", "Guide point", "Fade"]
    idx = 0
    for code, names, allowed_sounds in (("Nico", nico, ["SFX-CH-001", "SFX-CH-002", "SFX-CH-003", "SFX-CH-004"]), ("Mira", mira, ["SFX-CH-005", "SFX-CH-006", "SFX-CH-007", "SFX-CH-008"]), ("Elias", elias, ["SFX-CH-009", "SFX-CH-010", "SFX-CH-011", "SFX-CH-012"]), ("Pell", pell, ["SFX-CH-013", "SFX-CH-014", "SFX-CH-015", "SFX-CH-016"]), ("Lamplighter", lamp, ["SFX-CH-017", "SFX-CH-018", "SFX-CH-019", "SFX-CH-020"])):
        for nm in names:
            idx += 1
            d = 90 if nm in ("Walk", "Expose press", "Rewind") else (1400 if nm == "Dissolve" else 420)
            loop = nm in ("Idle", "Perch")
            rows.append(dict(id=f"ANM-CH-{idx:03d}", name=f"{code} — {nm}", category="Character", generated=False, target=f"CH-{['Nico','Mira','Elias','Pell','Lamplighter'].index(code)+1:02d} — {code}", duration_ms=d, loop=loop, reduced=f"Static pose and portrait expression for {nm}; no bounce/travel", trigger=nm, interrupt="one-shot clips end at neutral; idle resumes; dialogue skip jumps to end", priority="P1", layers="mesh Animator + portrait overlay", sound=allowed_sounds[0] if nm in ("Enter", "Appear") else (allowed_sounds[1] if nm == "Happy" else (allowed_sounds[2] if "Sad" in nm or "Worried" in nm or "Concerned" in nm else "N/A")), haptic="N/A"))
    # GP 66
    gp_names = []
    for oid, name, _desc in OBJECTS:
        gp_names.append((oid, name))
    states = [("Idle", "Idle / dormant loop", 1200, True), ("Action", "Action / trigger state", 300, False), ("Resolve", "Resolve / settled end state", 420, False)]
    n = 0
    for oid, name in gp_names:
        for si, (sname, sdesc, dur, loop) in enumerate(states):
            n += 1
            rows.append(dict(id=f"ANM-GP-{n:03d}", name=f"{oid} {name} — {sname}", category="Gameplay object", generated=False, target=f"{oid} {name}", duration_ms=dur, loop=loop, reduced=f"Static {sdesc.lower()}; no scale/travel/flash", trigger=f"{oid} {sdesc}", interrupt="state end applied immediately; scene rewind snaps to snapshot", priority="P1", layers="mesh Animator / world VFX", sound="N/A", haptic="N/A"))
    # AMB 20
    n = 0
    for env in ENVS:
        for layer in ("FAR", "MID", "NEAR", "FG"):
            n += 1
            rows.append(dict(id=f"ANM-AMB-{n:03d}", name=f"{env['name']} {layer} — ambient loop", category="Ambient layer", generated=False, target=f"AST-ENV-{env['code']}-{layer}", duration_ms=12000, loop=True, reduced="static painted layer; no parallax/drift/particle travel", trigger="scene active and not paused", interrupt="pause/any popup freezes; resume continues at 0 opacity phase", priority="P2", layers="2D layer transform + particle", sound=f"SFX-AMB-00{ENVS.index(env)+1}", haptic="N/A"))
    # FX 12
    for i, (anm, nm) in enumerate(ANM_FX, 1):
        rows.append(dict(id=anm, name=f"FX — {nm}", category="Generated FX sheet", generated=True, target=f"AST-FX-{i:03d}", duration_ms=333, loop=False, reduced="static end-state icon/card with text, no particles/travel/flash", trigger=f"{nm} event", interrupt="particle stops at next frame and shows final state if interrupted twice", priority="P1", layers="pooled world/UI particle sheet", sound="SFX-RWD-003" if i == 4 else ("SFX-WLD-005" if i == 6 else "N/A"), haptic="HAP-003" if i in (4, 8) else "N/A"))
    return rows


def build_anm_rows_structured():
    return build_anm()


# fill missing atlas/slicing fields for 3D & module rows
for _r in build_visuals():
    pass  # build_visuals is called by build_assets; defaults are handled there

VISUALS = None
ANM_ROWS = None


def get_visuals():
    global VISUALS
    if VISUALS is None:
        VISUALS = build_visuals()
    return VISUALS


def get_anm_rows():
    global ANM_ROWS
    if ANM_ROWS is None:
        ANM_ROWS = build_anm()
    return ANM_ROWS


if __name__ == "__main__":
    v = get_visuals()
    a = get_anm_rows()
    sfx_files = sum(variants for _g, items in SFX_GROUPS.items() for _id, _n, variants, _d, _l in items)
    print(f"visuals: {len(v)}; ANM: {len(a)}; SFX bases: {sum(len(items) for items in SFX_GROUPS.values())}; SFX files: {sfx_files}; MUS files: {len(MUSIC)}")
