#!/usr/bin/env python3
"""Generate animation-audio.md tables from asset_specs so every ANM/SFX/MUS ID is listed once."""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import asset_specs as S  # noqa: E402

ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, ".docs", "gameplan")


def md(x) -> str:
    return str(x).replace("|", "/").replace("\n", " ").strip()


def easing(a) -> str:
    if a["loop"]:
        return "sine in-out"
    if a["category"] in ("Screen transition", "UI / button"):
        return "ease-out cubic"
    if "Dissolve" in a["name"] or "Fade" in a["name"]:
        return "ease-in-out"
    return "ease-out back (no overshoot in reduced motion)"


def soundoff_for(group: str, sid: str = "") -> str:
    return {
        "UI": "Visible button state change, focus ring and text/toast label; no meaning only in sound",
        "CAM": "Viewfinder ring, tag outline, shutter flash card, print animation and diagnostic text",
        "WLD": "Object state change, Present Ledger text line and world silhouette icon",
        "CH": "Speaker name, portrait/pose change and caption line; character motif is redundant",
        "AMB": "Painted layer motion and visible ambience text on the pause/settings hint card",
        "RWD": "Reward card, count-up final number, text label and colour-combo shape/pattern",
    }.get(group, "Visible/text equivalent")


def anm_table(rows):
    out = ["| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers (sprite/particle/camera/UI) | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for a in rows:
        out.append(f"| `{a['id']}` | {md(a['target'])} | {md(a['trigger'])} | {md(a['name'])} | {a['duration_ms']} | {easing(a)} | {'Yes' if a['loop'] else 'No'} | {md(a['layers'])} | {md(a['interrupt'])} | {md(a['reduced'])} | {md(a['sound'])} | {md(a['haptic'])} | {a['priority']} |")
    return "\n".join(out)


def sfx_table():
    out = ["| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for group, items in S.SFX_GROUPS.items():
        mix = {"UI": "UI", "CAM": "SFX", "WLD": "SFX", "CH": "Characters", "AMB": "Ambience", "RWD": "SFX"}[group]
        for sid, name, variants, desc, length in items:
            is_loop = sid == "SFX-CAM-005" or group == "AMB"
            target = {"UI": "UI controls", "CAM": "Camera rig / Viewfinder / Bench", "WLD": "World objects / dioramas", "CH": "Characters (Nico, Mira, Elias, Pell, Lamplighter)", "AMB": "Scene ambience", "RWD": "Reward and feedback beats"}[group]
            out.append(f"| `{sid}` | {md(target)} | {md(name)} | {md(desc)} | {variants} variant(s); {'loop, 0 ms seam' if is_loop else 'one-shot'} | {length} | gentle mid-high range; 2-4% pitch variation between variants | P1 | {mix} | {md(soundoff_for(group))} |")
    return "\n".join(out)


def music_table():
    out = ["| Music ID | Base cue | Track / layer | When it plays | Mood | Tempo (BPM) | Key | Length (s) | Loop points | Fade in / out (ms) |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for item in S.MUSIC:
        fid, base, name, where, bpm, key, length, loop, ls, le, instr, form = item
        mood = "Warm, curious, archival storybook"
        loop_txt = f"loop {ls}–{le} ms (full track)" if loop else "N/A — clean composed ending"
        out.append(f"| `{fid}` | `{base}` | {md(name)} | {md(where)} | {mood} | {bpm} | {key} | {length} | {loop_txt} | 2500 / 1500 |")
    return "\n".join(out)


def haptic_table():
    rows = [
        ("HAP-001", "Light tap / button press, camera switch, tag lock", "Single pulse 12 ms", "Light", "Gamepad rumble", "Settings toggle; visual/audio always present"),
        ("HAP-002", "Focus ring complete, double pulse", "Two pulses 10 ms, 40 ms gap", "Light", "Gamepad rumble", "Settings toggle; visual/audio always present"),
        ("HAP-003", "Keeper Print develop, Echo Print, comfort module", "18 ms amplitude ramp 30% -> 65%", "Medium", "Gamepad rumble", "Settings toggle; visual/audio always present"),
        ("HAP-004", "Seal, Exposure Complete, restoration reveal", "Two pulses 25 ms, 90 ms gap", "Medium-strong", "Gamepad rumble", "Settings toggle; visual/audio always present"),
        ("HAP-005", "Quarter Cleared, First Camera, endings, soft swell", "40 ms ramp 20% -> 55% -> 20%", "Medium", "Gamepad rumble", "Settings toggle; visual/audio always present"),
        ("HAP-006", "Soft Print, hints, recoil settle, quiet info", "Single pulse 8 ms", "Very light", "Gamepad rumble", "Settings toggle; visual/audio always present"),
        ("HAP-007", "Toggle detent", "10 ms pulse, 5 ms gap, second tick", "Light", "Gamepad rumble", "Settings toggle; visual/audio always present"),
        ("HAP-008", "Reset Scene / hold confirm", "30 ms firm pulse, no buzzer", "Medium", "Gamepad rumble", "Settings toggle; visual/audio always present"),
    ]
    out = ["| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |", "|---|---|---|---|---|---|"]
    for r in rows:
        out.append("| " + " | ".join(f"`{r[0]}`" if i == 0 else md(x) for i, x in enumerate(r)) + " |")
    return "\n".join(out)


def main():
    anm = S.get_anm_rows()
    cats = [
        ("UI and button state animations (20)", [a for a in anm if a["category"] == "UI / button"]),
        ("Screen transitions (12)", [a for a in anm if a["category"] == "Screen transition"]),
        ("Map animations (7)", [a for a in anm if a["category"] == "Map"]),
        ("Character animations (41)", [a for a in anm if a["category"] == "Character"]),
        ("Gameplay object animations (66)", [a for a in anm if a["category"] == "Gameplay object"]),
        ("Ambient layer loops (20)", [a for a in anm if a["category"] == "Ambient layer"]),
        ("Generated colour-combo and FX sheets (12)", [a for a in anm if a["category"] == "Generated FX sheet"]),
    ]
    parts = []
    A = parts.append
    A("# Animation and Audio — Camera Collector: The World Through Another Lens\n")
    A("Version 1.0 · Owners: Art director / audio lead · Animation totals: **178 ANM IDs** (20 UI, 12 screen transitions, 7 map, 41 character, 66 gameplay-object, 20 ambient, 12 generated FX sheets). Audio totals: **76 SFX bases -> 148 variant files**, **9 music IDs -> 14 files**, **8 haptic patterns**. All IDs appear in `asset-engine.md` and `registers/id-registry.md`.\n")
    A("## 1. Animation principles\n")
    A("- Animate what communicates **state, character, input or payoff**. No decorative animation is added to every asset.\n- Feedback begins within **100 ms** of input; the press-down clip starts on the first frame and lasts 70 ms; the visible state must change on frame 1 even if the easing continues.\n- Use anticipation only on character and reward moments; follow-through ends in a deterministic state; every clip has an interrupt rule and a settled end state so no object or screen can stick.\n- Escalate within a chain (`DM-001`–`DM-008`), then reset to calm; never stack intensity 4–6 back-to-back (`reward-map.md` §3).\n- Every clip that changes state has a **reduced-motion alternative** and the associated sound/haptic has a **sound-off substitute**; no information is carried by motion or colour alone.\n- Every generated FX sheet is 4x2 cells of 256x256 (1024x512 PNG), 8 frames at 24 fps = 333 ms, non-looping unless stated. All other clips are authored in Unity Animator/Blender and listed as source-only in `asset-engine.md`.\n")
    A("## 2. Animation register (every ANM ID)\n")
    for title, rows in cats:
        A(f"### 2.{cats.index((title, rows)) + 1} {title}\n")
        A(anm_table(rows) + "\n")
    A("## 3. 2.5D animation rules\n")
    A("| Element | Rule |\n|---|---|\n"
      "| Fixed light and bevel travel | UI buttons sit 8 px above their shadow; press moves the body layer down exactly 8 px and shrinks the shadow to 0 2 4 px, release springs back 120–220 ms with at most a 2 px overshoot. Reduced motion snaps between raised/pressed states. |\n"
      "| Depth scale and parallax | FAR 0.15, MID 0.40, NEAR 0.80, FG 1.20; horizontal follow moves layers by parallax x camera delta; no layer ever moves opposite to the camera. Reduced motion disables parallax drift entirely. |\n"
      "| Shadow direction | World prop shadows sit directly beneath the object (top-left key light); UI shadows fall down-right from layer body; never top-right. |\n"
      "| Squash and stretch | Characters use up to 4% squash on movement landings; UI icons up to 3% on reward hits; never on text, hit areas or focus rings. |\n"
      "| Camera and Viewfinder | The world camera follows horizontally only; Viewfinder pan/zoom is an overlay transform with 0.2 s ease-out. No screen shake in normal play; the single optional Step-4 camera pulse is 4 px once and is removed in reduced motion. |\n"
      "| Performance and pooling | Max 12 active particles per scene (32 for a Step-5 card, pooled), max 1 active viewfinder composite, 6 pooled tag widgets, 4 pooled ripple/FX instances; ambient layers pause when offscreen, paused or behind a modal; no per-frame allocation in gameplay; atlases are 2048 max. |\n"
      "| Sound-off and reduced motion | Every clip row names a reduced-motion replacement; critical audio has a visual/text substitute in §5.6. Haptics are optional and never the only cue. |\n"
      "| Photosensitivity | No more than 3 flashes per second; no full-screen white flash; FX sheets avoid full-frame brightness sweeps; Step 5 uses a static hold, not a strobe. Frame-by-frame review required. |\n")
    A("**Button state set (every interactive button/control):** idle ambient loop (subtle highlight drift, 1800 ms; static in reduced motion), hover (140 ms light lift), focus ring (600 ms soft pulse/static 4 px ring), press-down (70 ms, 8 px travel), release/spring-back (180 ms), disabled (static lowered-contrast/dotted), locked wiggle (240 ms, 3 px side-to-side), success flash (220 ms), error shake (220 ms, 4 px side-to-side). A colour-only change is a defect. Exact IDs are `ANM-UI-001`–`009` and `ANM-UI-020`; press/haptics use `SFX-UI-001` and `HAP-001`.\n")
    A("## 4. Audio direction\n")
    A("**Mood:** a warm archival workshop heard through rain: felt piano, celesta/music box, clarinet-like reeds, muted strings, brass-and-glass chimes, gentle mechanical ticks, paper, fluid and water. Each Quarter has a distinct but related palette; the Viewfinder drops the world melody to a quiet glass pad so shutter, focus and print sounds read clearly. No vocals or lyrics; character voices are texture/motif-based (soft hums, bell chirps, glass-harmonica breaths) and always paired with text.\n")
    A("**Four musical identities:** Q1 Lantern Row = felt piano and gentle rain; Q2 Tideglass = glass harmonica and floating dorian harmony; Q3 Pocket Foundry = marimba, pizzicato, clock ticks and muted brass; Q4 Meridian = low strings, distant train-wheel rhythm and soft horn. Workshop = the shared home theme that every Quarter quotes briefly in its stem B.\n")
    A("### 4.1 SFX register (every base ID; variant counts in §5.5)\n")
    A(sfx_table() + "\n")
    A("### 4.2 Music register (every file and stem)\n")
    A(music_table() + "\n")
    A("**Adaptive rules:** each Quarter base (`MUS-002-A`–`MUS-005-A`) loops in Explore; stem B enters at `-8` to `-10 dB` when the matching lens layer is framed or a Keeper Print develops and fades out over 1.5 s when leaving; `MUS-006` replaces the Quarter track in Viewfinder at `-3 dB` under SFX; Workshop `MUS-001-B` enters while Bench or Restorations is open. Menu/Title uses `MUS-001-A`. Endings use `MUS-008`/`MUS-009` only; `MUS-007` plays as a 1.2 s Seal stinger, not a full track. All transitions crossfade 1.5–2.5 s; pause ducks Music by 6 dB over 150 ms; focus loss mutes all audio and resumes on focus regain.\n")
    A("## 5. Mixing, technical, sound-off and haptics\n")
    A("| Item | Rule |\n|---|---|\n"
      "| Mixer groups and defaults | Master 0 dB, Music -4 dB, SFX -2 dB, UI -4 dB, Characters -3 dB, Ambience -8 dB. Independent sliders for Master, Music, SFX, UI and Character; mute-all and mono downmix option in Settings. |\n"
      "| Loudness target | Integrated about **-16 LUFS** full mix and **-18 LUFS** for isolated music stems; true peak below **-1 dBTP**; verify with a loudness meter per platform (`ASM`). |\n"
      "| Ducking | Music dips **-6 dB** under big stingers (`MUS-007`, `SFX-RWD-004`/`005`/`010`), attack 80 ms, release 250 ms; a **200 ms quiet dip** (duck -6 dB and SFX duck -8 dB) precedes Step 4/5 payoffs (`DM-014`, `DM-015`, `DM-016`, `DM-018`, `DM-019`, `DM-020`). |\n"
      "| Voice limit and priority | 32 simultaneous voices (24 SFX + 8 UI); priority P0 story/feedback, P1 gameplay cues, P2 ambience; steal lowest-priority oldest voice; ambience counts as 1 loop voice and never steals P0/P1; UI burst above 8 queues one tick max. |\n"
      "| Variants and anti-repetition | per-row variant count (2–3); pitch variation 2–4%; avoid repeating the same variant twice consecutively; `SFX-CAM-011` rotates 3 variants; footsteps rotate 3 (`SFX-CH-001` v1–v3). |\n"
      "| Formats and import | WAV 48 kHz 24-bit stereo for music/stingers and mono for SFX sources; runtime OGG Vorbis q6 music/ambience and q5 SFX; loops marked in metadata; normalization to target per group; no clipping; stream music/ambience, decompress-on-load SFX. |\n"
      "| Audio focus and lifecycle | On calls, notifications, app switch, lock or desktop focus loss: pause game rule clock, duck/mute audio over 100 ms, save on background, restore focus safely; web not a target; Deck sleep/resume restores mixer state; unlock audio occurs on first input at Boot/Menu. |\n"
      "| Acceptance measurement | Every SFX/MUS/prompt row has an acceptance check; loudness/loop QA is manual plus scripted metadata scan; voice cap and focus-loss behaviour have test cases `TC-AUD-001`–`006`. |\n")
    A("### 5.1 Sound-off visual substitutes by group\n")
    A("| Group | Substitute when audio is muted |\n|---|---|\n"
      "| UI | Visible press/focus/disabled state, focus ring, toast text, count-up final number, locked icon + text. |\n"
      "| Camera / Viewfinder | Focus ring closure, tag lock check, shutter flash card, film-advance icon, print develop animation, full diagnostic text. |\n"
      "| World | Object state change, Gate opening, Echo glint sprite, Exposure Plate light, Present Ledger line and world silhouette icon. |\n"
      "| Characters | Speaker name, portrait pose/expression, caption line (captions default On); signature sounds always redundant. |\n"
      "| Ambience | Painted layer motion and pause/settings ambience caption; ambience is never puzzle-relevant. |\n"
      "| Reward | Static colour-combo card, icon/pattern, text label (`+29`/`+35`), count-up final total and silent tick; a complete sound-off playthrough is required (`TC-A11Y-003`). |\n")
    A("### 5.2 Captions and text cues\n")
    A("Dialogue is text-first. Captions default **On**; every non-dialogue critical audio cue has a text/visual substitute (table above and the per-SFX column). Caption style: cream text on 70% ink bar (`#17222B` at 70%), 28 px minimum, max 2 lines, 6 s on screen for non-dialogue cues. No meaning is carried by sound alone.\n")
    A("### 5.3 Haptic map\n")
    A(haptic_table() + "\n")
    A("Haptics are optional, off by default on keyboard/mouse and available on gamepad; independent **Haptics** toggle in Settings; every haptic has a visible/sound fallback. No haptic fires on disabled actions, during a modal wait or on failure; HAP-006 is the softest and used for non-punitive info.\n")
    A("### 5.4 Audio asset list and licences\n")
    A("All 148 SFX files and 14 music files are original, commissioned/owned by WaterWheelSite; each has a standalone prompt and acceptance check in `asset-engine.md` Batch D/E. Fonts are OFL and owned by their foundries (see `release-legal.md`). No third-party music library, sample pack or SFX library is assumed; any later licensed substitution must be added to the licence register before use.\n")
    A("### 5.5 Counts\n")
    sfx_bases = sum(len(items) for items in S.SFX_GROUPS.values())
    sfx_files = sum(S.SFX_NAMES_FOR_VARIANTS.get(sid, var) for _g, items in S.SFX_GROUPS.items() for sid, _n, var, _d, _l in items)
    A(f"- Animation IDs: **{len(anm)}** across 7 categories, every ID in the tables in §2.\n- SFX bases: **{sfx_bases}** -> **{sfx_files}** variant files, every base in §4.1 and every variant in `asset-engine.md` Batch D.\n- Music IDs: **{len({m[1] for m in S.MUSIC})}** -> **{len(S.MUSIC)}** files/stems, every file in §4.2 and `asset-engine.md` Batch E.\n- Haptics: **8** (`HAP-001`–`HAP-008`), every one in §5.3 and the source-only table.\n- World ambience loops: **5** (`SFX-AMB-001`–`005`); environment ambient animations: **20** (`ANM-AMB-001`–`020`).\n")
    A("## 6. Reduced-motion and photosensitivity summary\n")
    A("`Settings > Accessibility > Reduced Motion` removes: screen shake, camera pulse, parallax and ambient drift, particle travel, press bounce/overshoot, typewriter text, page-flip card turns, confetti travel, aurora ribbon motion, pulsing rings, hover lift and count-up motion. It replaces each with a deterministic static end state, a 3 px outline, an icon, a text label and the same sound. Crossfades are capped at 200 ms. Photosensitivity: no sequence exceeds 3 flashes per second; no full-frame white flash; Step 4/5 colours never cover the full screen at full brightness; an automated frame review and a manual review are required before release (`TC-A11Y-010`).\n")
    A("## 7. Acceptance criteria and compliance note\n")
    for c in [
        "Every animation and sound ID has a trigger, duration/timing, priority and a reduced-motion or sound-off substitute where relevant.",
        "Every existing category (screens, buttons, map, objects, characters, win/fail/soft-print, tutorial, ambient layers, colour-combo FX) has real ANM IDs with all required columns.",
        "Buttons have the full state animation set with exact ms timings and 8 px depth travel.",
        "Every background/foreground layer has an ambient loop ID (`ANM-AMB-001`–`020`).",
        "Every colour-combo step (1–5) has an animation and pitch pairing in `reward-map.md` and §4.",
        "Music layers, triggers, transitions, mixer groups, ducking, quiet dip, 32-voice limit and mute are set.",
        "Loudness target (-16 LUFS / -1 dBTP) and per-platform verification are stated (`ASM`; measured QA HOLD).",
        "Reduced-motion alternatives, photosensitivity limits and the sound-off path are complete.",
        "Haptics have a map, toggle and non-haptic fallback; licences are recorded for every sound, track and font.",
    ]:
        A(f"- [x] {c}")
    A("\nCompliance note: this file owns animation clips, audio cues, music stems, mixing, haptics and sound-off/reduced-motion replacements. Reward timing/colour combo lives in `reward-map.md`; accessibility rules in `accessibility-localization.md`; asset prompts in `asset-engine.md`; exact SFX/MUS asset rows in `asset-engine.md` Batch D/E. Runtime listening, loudness, particle and flash checks remain **HOLD** until a build and playtests exist.\n")
    with open(os.path.join(DOCS, "animation-audio.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(parts))
    print(f"wrote animation-audio.md: {len(anm)} ANM, {sfx_bases} SFX bases / {sfx_files} variants, {len(S.MUSIC)} music files")


if __name__ == "__main__":
    main()
