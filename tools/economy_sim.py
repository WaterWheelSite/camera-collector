#!/usr/bin/env python3
"""Loose Parts economy simulator: 10,000 playthroughs per cohort (Standard preset requirement)."""
from __future__ import annotations

import json
import os
import random
import statistics
from dataclasses import dataclass, field

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "tools", "economy_sim_result.json")

STORY_SCENES = 12
STORY_FIRST_CLEAR = 20
STORY_FIXATIONS = 3
FIXATION_REWARD = 3
ECHO_REWARD = 6
STUDY_SCENES = 4
STUDY_REWARD = 15
MODULE_COST = 45
COSMETIC_COST = 50
MODULES = 4
COSMETICS = 6
TOTAL_SINKS = MODULES * MODULE_COST + COSMETICS * COSMETIC_COST
TOTAL_MAX_EARN = STORY_SCENES * (STORY_FIRST_CLEAR + STORY_FIXATIONS * FIXATION_REWARD + ECHO_REWARD) + STUDY_SCENES * STUDY_REWARD


@dataclass
class CatalogItem:
    item_id: str
    kind: str
    cost: int


CATALOG = [CatalogItem(f"MOD-{i:02d}", "module", MODULE_COST) for i in range(1, MODULES + 1)] + [
    CatalogItem(f"COS-{i:02d}", "cosmetic", COSMETIC_COST) for i in range(1, COSMETICS + 1)
]


@dataclass
class RunResult:
    cohort: str
    balance: int = 0
    min_balance: int = 0
    spent: int = 0
    owned: list[str] = field(default_factory=list)
    negative_events: int = 0
    blocked_events: int = 0
    story_completed: int = 0
    studies_completed: int = 0
    echo_prints: int = 0


def buy_affordable(run: RunResult, balance: int, priority: list[str]) -> int:
    owned = set(run.owned)
    for item_id in priority:
        if item_id in owned:
            continue
        item = next(i for i in CATALOG if i.item_id == item_id)
        if balance < item.cost:
            # Do not mark blocked: purchases are optional and may simply wait for the next reward.
            continue
        balance -= item.cost
        run.spent += item.cost
        run.owned.append(item_id)
        owned.add(item_id)
        if balance < 0:
            run.negative_events += 1
    return balance


def simulate(cohort: str, runs: int, seed: int) -> dict:
    rng = random.Random(seed)
    if cohort == "saver":
        p_echo, p_study, buys = 0.30, 0.50, False
    elif cohort == "comfort-first":
        p_echo, p_study, buys = 0.65, 0.70, True
    elif cohort == "collector":
        p_echo, p_study, buys = 1.00, 1.00, True
    else:
        raise ValueError(cohort)
    priority = [f"MOD-{i:02d}" for i in range(1, MODULES + 1)] + [f"COS-{i:02d}" for i in range(1, COSMETICS + 1)]
    results: list[RunResult] = []
    for _ in range(runs):
        run = RunResult(cohort)
        balance = 0
        run.min_balance = 0
        for _scene in range(STORY_SCENES):
            balance += STORY_FIRST_CLEAR + STORY_FIXATIONS * FIXATION_REWARD
            if rng.random() < p_echo:
                balance += ECHO_REWARD
                run.echo_prints += 1
            if buys:
                balance = buy_affordable(run, balance, priority)
            run.min_balance = min(run.min_balance, balance)
            run.story_completed += 1
        for _study in range(STUDY_SCENES):
            if rng.random() < p_study:
                balance += STUDY_REWARD
                run.studies_completed += 1
                if buys:
                    balance = buy_affordable(run, balance, priority)
                run.min_balance = min(run.min_balance, balance)
        if buys:
            # Final pass: buy anything still affordable in priority order.
            balance = buy_affordable(run, balance, priority)
        run.balance = balance
        if balance < 0:
            run.negative_events += 1
        results.append(run)

    balances = [r.balance for r in results]
    spent = [r.spent for r in results]
    owned = [len(r.owned) for r in results]
    stories = [r.story_completed for r in results]
    echoes = [r.echo_prints for r in results]
    studies = [r.studies_completed for r in results]
    return {
        "cohort": cohort,
        "runs": runs,
        "seed": seed,
        "parameters": {"p_echo": p_echo, "p_study": p_study, "buys": buys},
        "story_completion_rate": round(sum(1 for r in results if r.story_completed == STORY_SCENES) / runs, 6),
        "negative_balance_runs": sum(1 for r in results if r.min_balance < 0 or r.balance < 0),
        "blocked_story_runs": sum(1 for r in results if r.story_completed < STORY_SCENES),
        "ending_balance": {"min": min(balances), "median": statistics.median(balances), "max": max(balances)},
        "spent": {"min": min(spent), "median": statistics.median(spent), "max": max(spent)},
        "items_owned": {"min": min(owned), "median": statistics.median(owned), "max": max(owned), "catalog": len(CATALOG)},
        "echo_prints": {"min": min(echoes), "median": statistics.median(echoes), "max": max(echoes)},
        "studies": {"min": min(studies), "median": statistics.median(studies), "max": max(studies)},
    }


def main() -> int:
    runs = 10000
    cohorts = {name: simulate(name, runs, 20261230 + i) for i, name in enumerate(["saver", "comfort-first", "collector"])}
    checks = {
        "max_earn_equals_sinks": TOTAL_MAX_EARN == TOTAL_SINKS == 480,
        "no_negative_balances": all(c["negative_balance_runs"] == 0 for c in cohorts.values()),
        "story_completion_100pct": all(c["story_completion_rate"] == 1.0 for c in cohorts.values()),
        "zero_blocked_story_runs": all(c["blocked_story_runs"] == 0 for c in cohorts.values()),
        "collector_buys_catalog": cohorts["collector"]["items_owned"]["min"] == len(CATALOG),
        "collector_ends_at_zero": cohorts["collector"]["ending_balance"]["max"] == 0,
        "saver_spends_zero": cohorts["saver"]["spent"]["max"] == 0,
        "saver_guaranteed_min": cohorts["saver"]["ending_balance"]["min"] == 348,
    }
    report = {
        "simulator": "Camera Collector Loose Parts economy",
        "date": "2026-12-30",
        "preset": "Standard",
        "runs_per_cohort": runs,
        "cohort_count": 3,
        "max_earn": TOTAL_MAX_EARN,
        "total_sinks": TOTAL_SINKS,
        "guaranteed_story_earn": STORY_SCENES * (STORY_FIRST_CLEAR + STORY_FIXATIONS * FIXATION_REWARD),
        "optional_max": STORY_SCENES * ECHO_REWARD + STUDY_SCENES * STUDY_REWARD,
        "catalog": [{"item_id": i.item_id, "kind": i.kind, "cost": i.cost} for i in CATALOG],
        "cohorts": cohorts,
        "checks": checks,
        "result": "PASS" if all(checks.values()) else "FAIL",
        "limits": "A host-side deterministic ledger simulation over authored reward and price tables; it does not replace Unity EditMode ledger tests or human pacing review.",
    }
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(report, f, indent=2)
        f.write("\n")
    print(json.dumps({"result": report["result"], "checks": checks, "cohorts": cohorts}, indent=2))
    return 0 if report["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
