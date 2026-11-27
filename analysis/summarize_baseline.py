#!/usr/bin/env python3
"""Summarize an archived SVO test-query export without running the network."""
import argparse
from collections import defaultdict
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_trials(path):
    with Path(path).open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        required = {"Run", "Epoch", "Trial", "SentType", "Qtype", "Err"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
        rows = list(reader)
    if not rows:
        raise ValueError("The test export has no query rows.")
    seen = set()
    for row_number, row in enumerate(rows, 2):
        if None in row or any(row.get(column) is None for column in required):
            raise ValueError(f"Malformed CSV at row {row_number}")
        key = (row["Run"], row["Epoch"], row["Trial"])
        if any(not value.strip() for value in key) or key in seen:
            raise ValueError(f"Empty or duplicate run/epoch/trial key at row {row_number}")
        seen.add(key)
        if row["Qtype"] not in ("curq", "revq"):
            raise ValueError(f"Unknown query type at row {row_number}: {row['Qtype']!r}")
        if not row["SentType"].strip():
            raise ValueError(f"Missing sentence type at row {row_number}")
        try:
            error = float(row["Err"])
        except ValueError as exc:
            raise ValueError(f"Nonnumeric Err at row {row_number}") from exc
        if error not in (0.0, 1.0):
            raise ValueError(f"Err must be 0 or 1 at row {row_number}")
        row["error_flag"] = int(error)
    return rows


def summarize(rows):
    total = len(rows)
    errors = sum(row["error_flag"] for row in rows)
    return {"queries": total, "correct": total - errors, "errors": errors,
            "correct_proportion": (total - errors) / total if total else None}


def make_summary(rows):
    groups = {"all": summarize(rows)}
    for query_type in ("curq", "revq"):
        groups[query_type] = summarize([row for row in rows if row["Qtype"] == query_type])
    return groups


def save_plot(groups, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    names = ["all", "curq", "revq"]
    values = [groups[name]["correct_proportion"] for name in names]
    fig, ax = plt.subplots(figsize=(8, 4.8))
    bars = ax.bar(["All queries", "Current queries", "Review queries"],
                  [value * 100 if value is not None else 0 for value in values],
                  color=["#2c5f87", "#4a829d", "#8a647c"])
    for bar, name, value in zip(bars, names, values):
        group = groups[name]
        label = f"{value:.1%}\n{group['correct']}/{group['queries']} queries" if value is not None else "No queries"
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2,
                label, ha="center", va="bottom", fontsize=10)
    ax.set_ylim(0, 112)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_ylabel("Correct queries (%)")
    ax.set_title("Saved SVO baseline export\nDescriptive query-level summary; not SVO-to-SOV transfer results", fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def run(input_path, output_dir, plot=False):
    input_path, output_dir = Path(input_path), Path(output_dir)
    if input_path.resolve() in {(output_dir / name).resolve() for name in (
        "svo_baseline_summary.json", "svo_baseline_by_sentence_type.csv", "svo_baseline_accuracy.png") }:
        raise ValueError("Output paths must not overwrite the input.")
    rows = load_trials(input_path)
    groups = make_summary(rows)
    by_type = defaultdict(list)
    for row in rows:
        by_type[row["SentType"]].append(row)
    metadata = {
        "source_filename": input_path.name,
        "source_sha256": hashlib.sha256(input_path.read_bytes()).hexdigest(),
        "unit": "logged role/filler query",
        "run_epoch_pairs": sorted({(row["Run"], row["Epoch"]) for row in rows}),
        "sentence_type_labels": len(by_type),
        "groups": groups,
        "interpretation": "Recorded Err flags from an archived SVO baseline export; no new simulation. Queries within a sentence are not independent. Checkpoint provenance is unverified.",
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "svo_baseline_summary.json").write_text(json.dumps(metadata, indent=2) + "\n")
    with (output_dir / "svo_baseline_by_sentence_type.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["sentence_type", "queries", "correct", "errors", "correct_proportion"])
        writer.writeheader()
        for name, subset in sorted(by_type.items()):
            writer.writerow({"sentence_type": name, **summarize(subset)})
    if plot:
        save_plot(groups, output_dir / "svo_baseline_accuracy.png")
    for name, group in groups.items():
        score = group["correct_proportion"]
        print(f"{name}: {group['correct']}/{group['queries']} correct" + (f" ({score:.1%})" if score is not None else ""))
    print(f"Saved descriptive summaries in {output_dir}")
    return metadata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "results/raw/svo_test_baseline_trialplotdata.csv")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results/derived")
    parser.add_argument("--plot", action="store_true", help="Also render the figure; requires matplotlib.")
    args = parser.parse_args()
    try:
        run(args.input, args.output_dir, args.plot)
    except (ValueError, OSError, ImportError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
