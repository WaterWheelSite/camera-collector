#!/usr/bin/env python3
"""Extract every design-pack ID from markdown/CSV/JSON and regenerate registers/id-registry.md."""
from __future__ import annotations

import csv
import json
import os
import re
import sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, ".docs", "gameplan")
OUT = os.path.join(DOCS, "registers", "id-registry.md")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asset_specs as AS  # noqa: E402

KNOWN_AST = {v["id"] for v in AS.get_visuals()} | {"AST-FONT-001", "AST-FONT-002"}
KNOWN_ANM = {a["id"] for a in AS.get_anm_rows()}
KNOWN_SFX = set()
for _g, _items in AS.SFX_GROUPS.items():
    for _sid, _n, _decl, _d, _l in _items:
        KNOWN_SFX.add(_sid)
        for _vi in range(1, AS.SFX_NAMES_FOR_VARIANTS.get(_sid, _decl) + 1):
            KNOWN_SFX.add(f"{_sid}-v{_vi}")
KNOWN_MUS = {m[0] for m in AS.MUSIC} | {m[1] for m in AS.MUSIC}

PATTERNS = [
    ("REQ", r"\bREQ-\d{3}\b"), ("ASM", r"\bASM-\d{3}\b"), ("DEC", r"\bDEC-\d{3}\b"), ("OQ", r"\bOQ-\d{3}\b"),
    ("RSK", r"\bRSK-\d{3}\b"), ("POL", r"\bPOL-\d{3}\b"), ("ETH", r"\bETH-\d{3}\b"), ("DM", r"\bDM-\d{3}\b"),
    ("TC", r"\bTC-[A-Z0-9]+-\d{3}\b"), ("MECH", r"\bMECH-\d{3}\b"), ("CTRL", r"\bCTRL-\d{2}\b"),
    ("OBJ", r"\bOBJ-\d{3}\b"), ("FIX", r"\bFIX-[A-Z0-9]+-\d+\b"), ("ECH", r"\bECH-[A-Z0-9]+-\d+\b"),
    ("RC", r"\bRC-[A-Z0-9]+-\d+\b"), ("STB", r"\bSTB-\d{3}\b"), ("CH", r"\bCH-\d{2}\b"),
    ("SCR", r"\bSCR-[A-Z0-9]+-\d{2}\b"), ("SYS", r"\bSYS-\d{3}\b"), ("ANM", r"\bANM-[A-Z]+-\d{3}\b"),
    ("SFX", r"\bSFX-[A-Z]+-\d{3}(?:-v\d+)?\b"), ("MUS", r"\bMUS-\d{3}(?:-[AB])?\b"), ("HAP", r"\bHAP-\d{3}\b"),
    ("AST", r"\bAST-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*\b"), ("ALB", r"\bALB-(?:\d{3}|END-[AB])\b"),
    ("COS", r"\bCOS-\d{2}\b"), ("MOD", r"\bMOD-[A-Z]+\b"), ("UNL", r"\bUNL-\d{2}\b"), ("LIC", r"\bLIC-\d{3}\b"),
    ("DEL", r"\bDEL-\d{3}\b"), ("E", r"\bE-\d{2}\b"), ("X", r"\bX-\d{2}\b"), ("Q", r"\bQ[1-4]\b"),
    ("PAIR", r"\bPAIR:[A-Z_]+\b"), ("CUR", r"\bCUR-\d{2}\b"), ("FIRST", r"\bFIRST\b"), ("CHOICE", r"\bCHOICE-[AB]\b"),
]
FAMILY_ORDER = ["REQ", "ASM", "DEC", "OQ", "RSK", "POL", "ETH", "DM", "MECH", "CTRL", "OBJ", "FIX", "ECH", "RC",
                "STB", "CH", "SCR", "SYS", "ANM", "SFX", "MUS", "HAP", "AST", "ALB", "COS", "MOD", "UNL", "LIC",
                "DEL", "E", "X", "Q", "PAIR", "CUR", "FIRST", "CHOICE", "TC"]
OWNER = {
    "REQ": "registers/requirements.md", "ASM": "registers/assumptions.md", "DEC": "registers/decision-log.md",
    "OQ": "registers/open-questions.md", "RSK": "registers/risk-register.md", "POL": "registers/policy-register.md",
    "ETH": "ethics-audit.md", "DM": "reward-map.md", "TC": "test-notes.md", "MECH": "mechanics.md", "CTRL": "mechanics.md",
    "OBJ": "mechanics.md", "FIX": "data/scenes/", "ECH": "data/scenes/", "RC": "data/scenes/", "STB": "narrative.md",
    "CH": "narrative.md", "SCR": "screens-and-ui.md", "SYS": "technical-plan.md", "ANM": "animation-audio.md",
    "SFX": "animation-audio.md", "MUS": "animation-audio.md", "HAP": "animation-audio.md", "AST": "data/asset-register.csv / asset-engine.md",
    "ALB": "narrative.md", "COS": "economy.md", "MOD": "economy.md", "UNL": "economy.md", "LIC": "release-legal.md",
    "DEL": "deliverable-manifest.md", "E": "levels.md / data/scenes/", "X": "levels.md / data/scenes/", "Q": "levels.md",
    "PAIR": "mechanics.md / game_rules.py", "CUR": "economy.md", "FIRST": "mechanics.md", "CHOICE": "narrative.md",
}
STATUS = {
    "REQ": "Specified — tests linked; execution HOLD", "ASM": "Open — starting value", "DEC": "Recorded",
    "OQ": "Open", "RSK": "Active", "POL": "Checked 2026-12-30 — review 2027-03-31", "ETH": "Design PASS — RC HOLD",
    "DM": "Specified — runtime HOLD", "TC": "Specified — execution HOLD", "AST": "Specified — prompt pack; production HOLD",
    "ANM": "Specified — production/runtime HOLD", "SFX": "Specified — production HOLD", "MUS": "Specified — production HOLD",
    "HAP": "Specified — runtime HOLD",
}


def natural_key(s: str):
    return [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", s)]


def main():
    seen = {}
    files = []
    for base, _dirs, names in os.walk(DOCS):
        for n in names:
            if not n.lower().endswith((".md", ".csv", ".json")):
                continue
            p = os.path.join(base, n)
            rel = os.path.relpath(p, DOCS).replace("\\", "/")
            if rel == "registers/id-registry.md":
                continue
            files.append((rel, p))
    files.sort()
    compiled = [(fam, re.compile(pat)) for fam, pat in PATTERNS]
    for rel, p in files:
        try:
            text = open(p, encoding="utf-8").read()
        except UnicodeDecodeError:
            continue
        for fam, rx in compiled:
            for m in rx.finditer(text):
                tok = m.group(0).rstrip("-")
                if tok in ("FIRST",):
                    continue
                seen.setdefault(tok, fam)
    # Known entity IDs that do not match simple numeric forms and are required by the design package.
    for extra in ["FIRST", "PAIR:THEN_HERE", "PAIR:SMALL_VISITORS", "PAIR:TICK_TOCK", "PAIR:MIRROR_MOVE", "PAIR:AFTERIMAGE",
                  "MOD-WIDE", "MOD-REST", "MOD-SOFT", "MOD-THIRD", "CUR-01", "ALB-END-A", "ALB-END-B", "CHOICE-A", "CHOICE-B"]:
        fam = extra.split("-")[0].split(":")[0]
        seen.setdefault(extra, fam if fam in FAMILY_ORDER else "MOD")
    # Remove accidental captures that are patterns/prose rather than real IDs.
    for tok in list(seen):
        fam = seen[tok]
        if fam == "AST" and tok not in KNOWN_AST:
            del seen[tok]
        elif fam == "ANM" and tok not in KNOWN_ANM:
            del seen[tok]
        elif fam == "SFX" and tok not in KNOWN_SFX:
            del seen[tok]
        elif fam == "MUS" and tok not in KNOWN_MUS:
            del seen[tok]
    fams = {f: [] for f in FAMILY_ORDER}
    for tok, fam in seen.items():
        if fam == "FIRST":
            continue
        fams.setdefault(fam, []).append(tok)
    lines = ["# ID Registry — Camera Collector: The World Through Another Lens", "",
             "Version 1.0.0 · Auto-extracted from every package markdown/CSV/JSON file by `tools/build_id_registry.py`; do not hand-edit (rebuild with `python tools/build_id_registry.py`). IDs are identical everywhere they occur. Statuses reflect the design package at handoff; runtime/production verification remains `HOLD` where stated.", "",
             "| Family | Count | Owning file | Status |", "|---|---|---|---|"]
    total = 0
    for f in FAMILY_ORDER + sorted(k for k in fams if k not in FAMILY_ORDER):
        items = sorted(set(fams.get(f, [])), key=natural_key)
        if not items:
            continue
        total += len(items)
        lines.append(f"| `{f}` | {len(items)} | {OWNER.get(f, 'package')} | {STATUS.get(f, 'Specified')} |")
    lines += ["", f"**Total unique IDs listed: {total}.** Duplicate IDs in source data are defects caught by `tools/validate_package.py`.",""]
    for f in FAMILY_ORDER + sorted(k for k in fams if k not in FAMILY_ORDER):
        items = sorted(set(fams.get(f, [])), key=natural_key)
        if not items:
            continue
        lines.append(f"## {f} ({len(items)})")
        lines.append("")
        lines.append("| Entity ID | Family | Owning file | Status |")
        lines.append("|---|---|---|---|")
        for tok in items:
            lines.append(f"| `{tok}` | {f} | {OWNER.get(f, 'package')} | {STATUS.get(f, 'Specified')} |")
        lines.append("")
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"id-registry: {total} unique IDs across {sum(1 for k,v in fams.items() if v)} families")
    for k in ["REQ", "TC", "ASM", "DEC", "OQ", "RSK", "POL", "ETH", "DM", "ANM", "SFX", "MUS", "AST"]:
        print(f"  {k}: {len(set(fams.get(k, [])))}")


if __name__ == "__main__":
    main()
