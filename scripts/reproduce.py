#!/usr/bin/env python3
"""Reproduce verified metrics from the anonymised CSV datasets.

Zero third-party dependencies. Reads files from data/ relative to this script.
"""

from collections import defaultdict
import csv
from pathlib import Path
import statistics


ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

# Map execution tools recorded in agent-runs-anonymised.csv to model families.
TOOL_FAMILY = {
    "codex": "openai",
    "claude": "anthropic",
    "agy": "google",
    "gemini": "google",
    "opencode": "opencode",
    "deepseek": "deepseek",
}


def load_agent_runs():
    rows = []
    path = DATA_DIR / "agent-runs-anonymised.csv"
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            row["run_order"] = int(row["run_order"])
            row["minutes"] = float(row["minutes"]) if row["minutes"] else 0.0
            rows.append(row)
    return rows


def load_usage_by_week():
    path = DATA_DIR / "usage-by-week.csv"
    cols = ["factory_gpt", "factory_claude", "factory_gemini", "factory_glm"]
    totals = {c: 0 for c in cols}
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for c in cols:
                val = row[c].strip()
                if val:
                    totals[c] += int(val)
    return totals


def load_versions_by_week():
    path = DATA_DIR / "versions-by-week.csv"
    model_totals = []
    opus_burst = 0
    deepseek_total = 0
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        weeks = [col for col in reader.fieldnames if col != "model"]
        for row in reader:
            model = row["model"]
            total = sum(int(row[w]) for w in weeks if row[w].strip())
            model_totals.append((model, total))
            if model == "Claude Opus 5.5":
                opus_burst = int(row["2026-11-09"]) + int(row["2026-11-16"])
            if model == "DeepSeek V4.1 Flash":
                deepseek_total = total
    return model_totals, opus_burst, deepseek_total


def main():
    runs = load_agent_runs()
    by_change = defaultdict(list)
    for r in runs:
        by_change[r["change_id"]].append(r)

    merged_changes = {
        cid: sorted(rs, key=lambda x: x["run_order"])
        for cid, rs in by_change.items()
        if rs[0]["change_state"] == "merged"
    }

    med_runs_merged = statistics.median(len(rs) for rs in merged_changes.values())
    med_hours_merged = statistics.median(
        sum(r["minutes"] for r in rs) / 60.0 for rs in merged_changes.values()
    )

    print("== Agent runs (data/agent-runs-anonymised.csv) ==")
    print(f"Total change-linked runs: {len(runs):,}")
    print(f"Unique changes: {len(by_change):,}")
    print(f"Merged changes: {len(merged_changes):,}")
    print(f"Median runs per merged change: {med_runs_merged:g}")
    print(f"Median agent hours per merged change: {med_hours_merged:.1f}")
    print()

    print("Median minutes by job (all change-linked runs):")
    for job in ("write", "review", "qa"):
        vals = [r["minutes"] for r in runs if r["job"] == job]
        print(f"  {job:<6}  n={len(vals):>4}  median={statistics.median(vals):g} min")
    print()

    top_reviews = sorted(
        (
            (sum(1 for r in rs if r["job"] == "review"), cid)
            for cid, rs in by_change.items()
        ),
        reverse=True,
    )
    print("Top review loop counts:")
    for count, cid in top_reviews[:5]:
        print(f"  {cid}: {count} review runs")
    print()

    pre_minutes = 0.0
    post_minutes = 0.0
    qualifying = 0
    for rs in merged_changes.values():
        jobs = {r["job"] for r in rs}
        if "write" in jobs and "review" in jobs:
            qualifying += 1
            first_review = min(r["run_order"] for r in rs if r["job"] == "review")
            for r in rs:
                if r["job"] in ("write", "review"):
                    if r["run_order"] <= first_review:
                        pre_minutes += r["minutes"]
                    else:
                        post_minutes += r["minutes"]
    total_wr_hours = (pre_minutes + post_minutes) / 60.0
    post_share = (post_minutes / (pre_minutes + post_minutes)) * 100.0
    print("Post-first-review write+review hours (merged changes with both write & review):")
    print(f"  Qualifying merged changes: {qualifying}")
    print(f"  Up to and including first review: {pre_minutes / 60.0:.2f} h")
    print(f"  After first review: {post_minutes / 60.0:.2f} h")
    print(f"  Total: {total_wr_hours:.2f} h")
    print(f"  Post-first-review share: {post_share:.1f}%")
    print()

    total_pairs = 0
    cross_family = 0
    for rs in by_change.values():
        last_write_tool = None
        for r in sorted(rs, key=lambda x: x["run_order"]):
            if r["job"] == "write":
                last_write_tool = r["tool"]
            elif r["job"] == "review" and last_write_tool is not None:
                total_pairs += 1
                w_fam = TOOL_FAMILY.get(last_write_tool, last_write_tool)
                r_fam = TOOL_FAMILY.get(r["tool"], r["tool"])
                if w_fam != r_fam:
                    cross_family += 1
    cross_share = (cross_family / total_pairs) * 100.0
    print("Cross-family review share (reviews following a writing run in CSV):")
    print(f"  Cross-family: {cross_family:,} / {total_pairs:,} ({cross_share:.1f}%)")
    print()

    usage_totals = load_usage_by_week()
    usage_sum = sum(usage_totals.values())
    model_totals, opus_burst, deepseek_total = load_versions_by_week()
    versions_sum = sum(t for _, t in model_totals)

    print("== Factory totals (data/usage-by-week.csv + data/versions-by-week.csv) ==")
    for col, val in usage_totals.items():
        print(f"  {col:<15} {val:>5,}")
    print(f"  usage-by-week sum: {usage_sum:,}")
    print(f"  DeepSeek V4.1 Flash (from versions-by-week.csv): {deepseek_total:,}")
    print(f"  Total factory runs (usage + DeepSeek): {usage_sum + deepseek_total:,}")
    print()

    print("Per-model totals (data/versions-by-week.csv):")
    for model, total in model_totals:
        print(f"  {model:<30} {total:>5,}")
    print(f"  versions-by-week sum: {versions_sum:,}")
    print()
    print(f"Claude Opus 5.5 two-week burst (2026-11-09 + 2026-11-16): {opus_burst:,} runs")
    print()
    print(
        "Note: agent-runs-anonymised.csv contains the 4,340 change-linked runs only; "
        "versions-by-week.csv covers all 5,940 factory runs (health checks excluded). "
        "Differences from full internal run-record figures (e.g. qa median 14 vs 15 min, "
        "262 vs 302 write+review merged PRs, 1,309 vs 1,301 paired reviews) reflect that subset."
    )


if __name__ == "__main__":
    main()
