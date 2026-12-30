# Art Direction and Asset Pipeline — Camera Collector: The World Through Another Lens

Version 1.0 · Owner: Art director · Dimension: **2.5D** (`ASM-008`, `DEC-006`) · Asset register: `data/asset-register.csv` (203 contract rows: 201 generated visual/store/FX assets + 2 source-only OFL fonts) · Prompt pack: `asset-engine.md` (363 generated outputs, coverage PASS).

## 1. Art direction

**Visual pillars**

1. **Rain-warm archival storybook** — every place feels lived-in, softly wet and slightly remembered: cream paper, aged brass, painted teal, ink-blue shadow.
2. **Tactile making** — cameras, lenses, trays and shelves look touchable and mechanically honest; toy-like weight, not glossy sci-fi.
3. **Curiosity with kindness** — hidden layers are revealed with luminous wonder and gentle colour, never horror, threat or gore.
4. **Consequence made visible** — every Recoil changes one small present detail clearly and honestly; the world remembers what the player did.
5. **Designed for reading** — calm base palette, high silhouette contrast, icon + pattern + text backups for every mechanic; the viewfinder reveal is always the brightest, clearest focus.

**Five reference adjectives:** *luminous, tactile, nostalgic, curious, handcrafted.*

**Six reference images in words (original mood board; no external assets copied):**
1. A rain-slick cobblestone lane at teal dusk, warm brass lamps glowing on wet stone, a single mustard-yellow raincoat at the edge — soft painted storybook shapes, quiet depth.
2. A cluttered camera repair bench under a rainy window: cream paper, dark oak, brass lens rings, a red safelight, a cup of tea — warm top-left light and soft contact shadows.
3. An art-deco bathhouse pool reflecting an older arched gallery above the waterline, cyan tiles and cream mosaics, one glass bead of light on the surface — cool, gentle, suspended.
4. A cutaway of a colossal brass boiler containing tiny rooftops, chimneys and one lit window, gears turning behind it — miniature scale, amber glow, violet depth haze.
5. An abandoned hill station at violet dusk with two mismatched clock towers, drifting timetable sheets and a single platform lamp — wistful, wide, quiet.
6. Three pale translucent guests seated politely by an empty pool, lilac edges and warm faces, one folded towel — friendly and wistful, never frightening.

**Mood board structure:** 40% painted environment layers (teal/ink base), 25% tactile brass-and-oak object materials, 15% cream paper/print language, 10% luminous hidden-layer effects (violet/cyan/amber), 10% mustard raincoat and coral accents. The brightest colours are reserved for reward steps (`reward-map.md`), never for resting backgrounds.

**Shape language:** rounded rectangles and circles with one hand-cut irregular edge; camera apertures and shutter rosettes as the recurring circular motif; rooftops, envelopes and cards as the recurring paper motif. Characters are soft, compact and readable with large simple heads, clear hands and one strong silhouette cue (Nico's raincoat, Mira's braided silhouette, Elias's square glasses and apron, Pell's acorn-cap, the Lamplighter's lantern and translucent coat).

**Line and surface:** 4 px soft ink contour at 1080p plus 2 px inner contour on interactive and character assets; no harsh pure-black outlines. Materials: warm wood grain, brushed brass, enamel teal, cream paper fibre, glass lens coating, wet stone, water, printed photo paper, soft wool and leather.

**Lighting:** fixed key light from top-left at 45° for all UI, props and characters; environments inherit a low warm sun/lamp from upper-left and a soft cool fill from the right. Contact grounding is a soft blob/contact shadow directly beneath every 3D prop and character. Hidden layers glow from within (emission/lilac or cyan), but never wash out the HUD or reduce contrast.

**Scale and readability:** world scale 1 unit = 1 m; Nico is 1.72 m; standard doorway 2.2 m; diorama stage height 10–12 m and width 24–32 m; Pell is 0.06 m and only seen at Macro scale. Silhouettes must read at 25% of 1080p; interactive objects get a 1.2 m prompt zone and a 3–5 px outline lift. Background layers stay lower-contrast than gameplay objects.

**Camera relationship:** fixed side-view perspective camera per zone, 16:9 reference, FOV 32°, 6° downward tilt, gentle horizontal follow (`CinemachineCamera`), no free camera. The play plane is Z = 0; the camera never rotates. The Viewfinder is an in-game optical overlay (safe frame + reticle + zoom/pan), not a camera cut. All painted background layers are authored to be seen from this camera, with far/mid/near/FG separation matching the parallax table in §3.

**How each Quarter looks new:**

| Quarter / Hub | Dominant palette | Signature motifs | Light and weather | Visible restoration / progression |
|---|---|---|---|---|
| Q1 Lantern Row | Teal + amber + ink | Wet cobbles, bakery awning, brass lamps, tram wires | Dusk rain, warm pooled lamp light | Bakery door and painted sign appear; gas lamps glow; Hub bulbs light after Q1 |
| Q2 Tideglass Baths | Cyan + cream + verdigris | Art-deco tiles, shallow mirror pool, arched gallery, sea glass | Pale evening water-light, soft caustic shimmer | Gallery door and chandelier surface; old roof appears in pool; blue pool-light in Hub window |
| Q3 Pocket Foundry | Amber + violet + brass | Boiler pipes, giant gears, tiny rooftops, steam | Low furnace glow, violet depth haze, drifting embers | Tiny brass roofs, laundry lines and clock-tower stair appear; Hub boiler gauge ticks |
| Q4 Meridian Station | Violet + gold + slate | Twin clock towers, platform nine, timetable pages, station model | Clear violet dusk, warm platform lamp, moving cloud | Ghost platform and afterimage train settle; clocks synchronise; Hub window shows the last frame |
| Workshop Hub | Cream + teal + warm brass | Bench, lens shelves, rainy window, photo line, red safelight | Interior warm lamp against cool rain | Each Quarter adds fixtures and prints; six cosmetic restorations add personal objects |

**Content to avoid:** gore, weapons, monsters, horror faces, jump-scare imagery, gambling/slot visual language, neon cyberpunk, photorealistic humans, existing IP, real-brand logos, text baked into art, harsh flash, full-screen white transitions. **Age appropriateness:** 10+ family-friendly; the erased and spectral figures are friendly and wistful, never threatening; the Erasure is shown as fading light and quiet missing detail, not body horror.

## 2. Dimension, representation and asset contract

**2.5D definition:** the world is made of modular **3D meshes constrained to the X–Y gameplay plane at Z = 0** (characters, cameras, props, objects, anchors) placed in front of **painted 2D far/mid/near layers plus a separate foreground layer**, viewed by a fixed side-view perspective camera. The UI is 2D Canvas using the mandatory soft-depth 2.5D look system in §3. "2.5D" never means a single flat plane, and no free 3D camera or 3D puzzle physics is used.

| Asset family | Count | Representation | Required contract fields (owner: `schemas/asset-contract.schema.json`) |
|---|---|---|---|
| Environment layers | 20 (5 envs × FAR/MID/NEAR/FG) | 2D painted PNG, 3840x2160 master / 2560x1440 runtime | Pivot, import, parallax, sorting, variants, licence, prompt, acceptance |
| Character meshes | 5 | 3D mesh + 2048 texture atlas; 18k–30k tris; 3 LODs; rig + kinematic capsule | Mesh, rig/bones, LOD, collision, materials, animations, sockets, acceptance |
| Character portraits | 5 | 2D UI PNG 1024x1024, alpha | Pivot, import, states, licence, prompt, acceptance |
| Camera modules | 25 | 1024x1024 icons/rendered part previews + socket meshes in Bench | Size, pivot, import, variants, prompt, acceptance, module ID mapping |
| World objects | 22 | 3D props, 2k–8k tris, 1024 atlas, 3 LODs | Mesh, rig (toggle/movable part), LOD, trigger collider, materials, ANM mapping |
| UI panels / buttons / icons / HUD | 71 | 2D transparent PNG, 9-slice / atlas rules | Size, pivot, 9-slice, states, sorting/canvas, prompt, acceptance |
| City map assets | 15 | 2D UI PNG / atlases | Size, pivot, state, sorting, prompt, acceptance |
| Album prints | 16 | 2D painted illustration, 1536x2048 master / 768x1024 runtime | Size, pivot, import, prompt, acceptance |
| Generated FX sheets | 12 | 1024x512 PNG, 4x2 cells of 256x256, 8 frames | Sheet layout, fps/duration, loop, pooling, sorting, reduced-motion alternative |
| Store / launch assets | 10 | 2D key art / store compositions 512–1920 px | Exact size, text-safe area, no baked text, truthful to build, prompt, acceptance |
| Fonts | 2 | Source-only TTF (Fraunces, Atkinson Hyperlegible) | Licence, glyph coverage, sizes, fallback, where used |
| Audio | 76 SFX bases / 148 variants; 9 MUS IDs / 14 files | WAV 48 kHz source / OGG runtime (owner: `animation-audio.md`) | Duration, loop, mixer, loudness, variants, prompt, acceptance |

`data/asset-register.csv` contains **203 rows**: 201 generated visuals/store/FX + 2 source-only fonts. All 23 contract columns are populated; 3D rows fill mesh, rig, LOD, collision and materials; 2D rows fill pivot, import, slicing/atlas and sorting. No asset is claimed to exist yet: status is `Specified — prompt pack; production HOLD`.

**Asset production workflow (owner: art director):**
1. Search existing WaterWheel assets (Gate 2 found none for this title; all visuals `NEW`).
2. Check licence/source; generated work is org-owned original; OFL fonts recorded in `release-legal.md` licence register.
3. Generate from the standalone prompt in `asset-engine.md` (batch A–E) with shared style tokens; keep layered sources.
4. Validate silhouette, scale, perspective, palette, lighting, state set and naming against the acceptance check.
5. Import into the actual target camera / Canvas and inspect at gameplay scale, not just at generator resolution.
6. For animations, record sheet layout, frames, timing and loop flag exactly as in `animation-audio.md`.
7. Log rejected work and the fix; reject any text, watermark, existing IP, off-palette colour or misleading store image.
8. Replace every prototype placeholder before beta; a `TEMP-ASSET` in a release build is a release defect.

## 3. 2.5D look system (applies to every UI element and 2D panel; world depth rules also listed)

All UI is 2D Canvas; flat unshaded final rectangles are not allowed. The same depth tokens are reused by every screen, component and generation prompt; no screen redefines its own bevel or shadow.

| Rule | Specification (reference 1920x1080 Canvas) |
|---|---|
| Faux lighting | One fixed light direction: top-left at 45°. Every panel, button, card, popup and icon draws a lit top-left edge highlight `#FFF1C9` at 60–80% opacity and a shaded bottom-right edge shadow `#0D151A` at 50–65%. |
| Bevels and extrusion | Buttons: `8 px` bevel (pressed travel exactly `8 px`); cards/panels: `6 px`; modals: `10 px`; icon buttons: `6 px`; toggles: `6 px`. Top highlight `#FFF1C9`, side/edge shadow `#0D151A` with 35% opacity, bottom lip colour = base darkened 18%. |
| Layered depth | Every 2D UI asset is built from 3–4 layers: (1) soft back shadow, (2) body fill with 2–3 stop gradient, (3) top-left highlight + inner detail, (4) optional rim light or paper grain. World 3D meshes use separate geometry, contact shadow and backdrop layers; no fake bevel drawn on a 3D mesh. |
| Soft drop shadows | Offset `0, 6 px`, blur `12 px`, opacity `35%`, colour `#0D151A`; modals `0, 12 px`, blur `24 px`, opacity `42%`; toasts `0, 4 px`, blur `8 px`, opacity `30%`; no shadow falls up-right. |
| Gradients and gloss | Surfaces use 2–3 stop vertical/diagonal gradients (e.g. teal `#3A9588 -> #2E7D73 -> #23645C`); a soft specular highlight sits top-left; interactive elements get a 10–18% inner glow. Flat fills are limited to tiny icon shapes and particles. |
| Ink and outline | `4 px` rounded ink outline (`#17222B`) at 1080p plus a `2 px` darker inner contour (`#0D151A`) for depth; interactive focus adds a separate `4 px` cream/amber ring outside the contour. |
| Perspective cues | Cards and popups carry a slight top-face/3/4 tilt: top face `8–12%` taller when raised; pressable elements tilt `3–6°` on press in the direction of travel; map nodes use squashed sphere perspective. |
| Texture and material | Subtle paper fibre/grain noise (3–5% opacity) on cream surfaces, brushed-metal specular streaks on brass, soft rain/wet highlights on teal, gloss only on glass/lens. Background layers get gentle saturation falloff and atmospheric haze. |
| Parallax and atmosphere | Every environment has FAR, MID, NEAR and FG layers with parallax factors `0.15`, `0.40`, `0.80`, `1.20` respectively (`ASM`; validate on camera move). Backgrounds are painted to the fixed camera; layers never scroll faster than FG. |
| Pressed / raised feel | Buttons look raised by their bevel height (`8 px`), travel down `8 px` on press, shrink shadow to `0, 2 px` blur `4 px` and dim highlight in `<=70 ms`; release springs back in `120–220 ms` with one 2 px overshoot; exact clip IDs live in `animation-audio.md`. |
| UI depth stack | Elevation 0: world/background (no UI shadow). Elevation 1: panels/cards — bevel `6 px`, shadow `0 6 12 35% #0D151A`, border `2 px #2E7D73`. Elevation 2: modals/popups — bevel `10 px`, shadow `0 12 24 42% #0D151A`, border `3 px #C9903A`. Elevation 3: toasts/tooltips — bevel `4 px`, shadow `0 4 8 30% #0D151A`, border `2 px #F3E6CC`. |
| Consistency guard | Every visual prompt repeats these 2.5D rules: top-left 45° light, 8 px bevel, `#FFF1C9` highlight, `#0D151A` soft shadow, layered body/highlight/shadow, 2–3 stop gradient, 4 px rounded outline, calm palette. `asset-engine.md` checks them row by row. |
| Accessibility guard | High Contrast mode flattens gloss/gradients and removes drop shadows while keeping 3 px outlines, icons, patterns and text. Reduced Motion removes bevel travel/press bounce, replacing it with a static darker state. Depth never carries meaning alone; contrast meets `accessibility-localization.md` (`A11Y-01`/`02`/`10`/`11`). |

**9-slice and composite depth build note:** panels use a `24 px` (or listed) 9-slice border; the centre stretches, while the 6–10 px bevel, outline and drop-shadow margins live inside the border slices. Buttons use `24 px` horizontal/vertical slices for 360 px+ buttons. No baked text is inside any slice: labels are TextMeshPro children on top of the inset well, which preserves localisation and 150% scaling. Icon buttons reserve a central `48x48 px` blank glyph well; the icon sprite is layered above the button and below the focus ring. A pressed button moves the body layer (child) down 8 px while the shadow layer shrinks and the container stays fixed, so layout does not jump.

**World lighting and sorting:** 3D props use a single warm key light (top-left), cool rim/back fill, and a baked/pooled blob or contact shadow under each prop. Characters and objects share one URP lit material family; hidden-layer anchors use emissive/transparent shaders. Environment layers sort behind gameplay at Z = 4/3/2/1 (FAR furthest); FG sits in front at Z = -2 with no collider. Mixed 2D/3D occlusion is deterministic by sorting layer, not by depth buffer surprises; UI Canvas is always above world.

## 4. Palette and colour ownership

Base colour tokens, contrast ratios and state colours are owned by `screens-and-ui.md` §5. Art uses the same palette: ink `#17222B`, dusk slate `#23343F`, paper cream `#F3E6CC`, brass `#C9903A`, verdigris `#2E7D73`, exposure coral `#E45C3A`, spectral violet `#8A6FD1`, amber glow `#F2B65A`, mint glow `#7FD8CC`, lilac glow `#C9B8FF`, warm white-gold `#FFE7A8`. Layer sigils and condition badges always pair colour with a unique shape/pattern:

| Layer / tag | Colour | Shape / pattern backup |
|---|---|---|
| Time | Amber `#F2B65A` | Hourglass-spiral sigil + vertical hatch |
| Reflection | Cyan `#7FD8CC` | Mirror-drop crescent + wavy horizontal line |
| Spectral | Lilac `#C9B8FF` | Eye-and-ripple sigil + dotted halo |
| Macro | Green-gold `#A6B85A` | Concentric magnifier rings + fine dots |
| Motion | Coral `#E45C3A` | Triple chevron trail + diagonal hatch |
| First / Last | Warm white-gold `#FFE7A8` | Five-point aperture star + double ring |
| Conditions (`low_light`, `backlit`, `shimmer`, `reflection`, `motion`, `tiny`, `none`) | Tokens above | Each condition has a unique 24 px icon and border pattern (solid, dashed, dotted, chevron, wave, square-dot, plain) used on badges, tags and hints |

## 5. Inventory, naming, atlases, compression and import standards

**Complete inventory:** see `data/asset-register.csv` for all 203 contract rows and `asset-engine.md` for every standalone prompt and acceptance check. Counts: 20 environment layers (5 × 4), 5 character meshes + 5 portraits, 25 camera modules, 22 world objects, 8 panels, 27 button-state sprites, 26 icons, 10 HUD elements, 15 map assets, 16 Album prints, 12 FX sheets, 10 store assets, 2 fonts. Audio inventory (76 SFX bases / 148 variant files, 9 MUS IDs / 14 files, 8 HAP) lives in `animation-audio.md` and `asset-engine.md`.

**Naming convention:** `AST-ENV-<Q>-<LAYER>`, `AST-CH-<NNN>` (mesh) / `AST-CH-<NNN>-P` (portrait), `AST-MOD-<NNN>`, `AST-OBJ-<NNN>`, `AST-UI-PANEL-<NNN>`, `AST-UI-BTN-<KIND>-<state>`, `AST-UI-ICON-<NNN>`, `AST-UI-HUD-<NNN>`, `AST-UI-MAP-<NNN>[-state]`, `AST-UI-ALBUM-<NNN>`, `AST-FX-<NNN>`, `AST-STORE-<NNN>`, `AST-FONT-<NNN>`, `ANM-<AREA>-<NNN>`, `SFX-<AREA>-<NNN>[-v<n>]`, `MUS-<NNN>[-<stem>]`, `HAP-<NNN>`. File names match IDs in lowercase with underscores for slashes only in the content folder; stable IDs are never derived from display names.

**Atlas plan:** `UI_Icons` (26 × 128 px, 2048 max), `UI_Buttons` (27 states, 2048 max), `UI_HUD` (10, 2048 max), `UI_Map` (nodes/paths/marker, 2048 max), `UI_Panels` (8, 2048 max). Max atlas size `2048x2048`, padding `4 px`, no mipmaps for UI, `Max Size 1024` for icons/HUD at runtime; Album cards are separate Addressable textures (768x1024), not atlased. FX sheets are individual 1024x512, not atlased. Environment layers are per-layer 2560x1440 runtime textures with mipmaps on for FAR/MID/NEAR and off for FG. Character atlases 2048x2048, mipmaps on. All UI textures sRGB; compression: BC7/BC3 on Windows and ASTC 6x6 where supported on Deck; no crunch. 3D meshes: FBX/GLB source under LFS, Unity import normals, scale 1, 3 LODs, URP Lit. Source files: layered PSD/Krita for painted 2D and UI, Blender `.blend` and PNG atlas for 3D, kept under `Art/Source/` outside runtime Addressables.

**Runtime budgets (ASM, PC/Deck):** shared UI atlases <= 32 MB (compressed), environment textures <= 650 MB peak, character atlases <= 40 MB, world object atlases <= 80 MB, FX sheets <= 8 MB, music + ambience streams <= 120 MB; total build <= 3.0 GB (verify current Steam/Deck policy in `policy-register.md`). Memory is measured in `technical-plan.md` §6.

**Placeholder policy:** prototype placeholders use `TEMP-ASSET-001`–`TEMP-ASSET-014` (listed in `test-notes.md`). They are grey-box, labelled in the scene, never included in store captures, and must be replaced before beta. A release scan checks `TEMP-ASSET` count = 0. Generated prompt-pack concepts are **production inputs**, not released assets: every output must pass human finish and in-engine import review before release.

## 6. Acceptance criteria and compliance note

- [x] Art direction defines pillars, five adjectives, six described reference images, mood board proportions, shape/material/lighting/scale/silhouette rules, camera relationship, Quarter identity, restoration visibility and content to avoid.
- [x] Dimension and representation are explicit: plane-constrained 3D meshes + three painted backdrop layers + foreground + 2.5D-look UI; no free camera.
- [x] Every asset family has full contract fields in `data/asset-register.csv`; 3D rows include mesh/rig/LOD/collision/materials; 2D rows include pivot/import/slicing/sorting.
- [x] Every 2.5D-look rule (faux light, bevel, layered depth, shadow, gradient, outline, perspective, texture, parallax, press travel, elevation 0–3, consistency guard, accessibility fallback) has concrete values; every environment has FAR/MID/NEAR/FG layers.
- [x] Naming, atlas size/padding, compression, resolution, source and import standards are specified; every environment and object has at least one ambient/anim ID in `animation-audio.md`.
- [x] Every asset candidate was checked against workspace/org reuse (Gate 2); all visual/audio assets are `NEW` with no prior library.
- [x] Every `TEMP-ASSET` has a replacement plan and none may ship; generated prompts are not claimed as finished assets.
- [x] Reward colours reference the five-step combo in `reward-map.md`; base palette stays calm; layer/tag backups are icon + pattern + text.
- [ ] Production review of generated/final art, palette/silhouette audit and `TEMP-ASSET` zero scan are `HOLD` until assets and a build exist (`Gate 6`).

Compliance note: this file owns art direction, dimension representation, 2.5D look rules, asset contracts, budgets and placeholders. UI tokens/contrast live in `screens-and-ui.md` and `accessibility-localization.md`; reward colours in `reward-map.md`; exact prompts in `asset-engine.md`; animation/audio in `animation-audio.md`.
