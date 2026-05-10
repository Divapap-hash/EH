import csv
from pathlib import Path

import matplotlib.pyplot as plt


COMPARISON_TABLE = Path("results/comparison/comparison_table.csv")
OUTPUT_DIR = Path("results/comparison")
EVIDENCE_DIR = Path("evidence/11_experiment_comparison")


def read_rows():
    with COMPARISON_TABLE.open(newline="") as f:
        return list(csv.DictReader(f))


def save_bar_chart(rows, metric, title, filename):
    labels = [f"{row['method']}\n{row['scenario']}" for row in rows]
    values = [float(row[metric]) for row in rows]

    plt.figure(figsize=(12, 6))
    plt.bar(labels, values)
    plt.title(title)
    plt.xlabel("Method and Scenario")
    plt.ylabel(metric)
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()

    output_path = OUTPUT_DIR / filename
    evidence_path = EVIDENCE_DIR / filename

    plt.savefig(output_path, dpi=150)
    plt.close()

    evidence_path.write_bytes(output_path.read_bytes())

    print(f"[OK] Saved {output_path}")
    print(f"[OK] Copied to {evidence_path}")


def save_metric_by_scenario(rows, metric, title, filename):
    scenarios = sorted(set(row["scenario"] for row in rows))
    methods = ["Random Agent", "Rule-Based Agent", "DQN", "PPO"]

    x_labels = []
    values = []

    for scenario in scenarios:
        for method in methods:
            matched = [
                row for row in rows
                if row["scenario"] == scenario and row["method"] == method
            ]
            if matched:
                x_labels.append(f"{method}\n{scenario}")
                values.append(float(matched[0][metric]))

    plt.figure(figsize=(12, 6))
    plt.bar(x_labels, values)
    plt.title(title)
    plt.xlabel("Method and Scenario")
    plt.ylabel(metric)
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()

    output_path = OUTPUT_DIR / filename
    evidence_path = EVIDENCE_DIR / filename

    plt.savefig(output_path, dpi=150)
    plt.close()

    evidence_path.write_bytes(output_path.read_bytes())

    print(f"[OK] Saved {output_path}")
    print(f"[OK] Copied to {evidence_path}")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

    rows = read_rows()

    save_metric_by_scenario(
        rows,
        "success_rate",
        "Success Rate Comparison",
        "success_rate_comparison.png",
    )

    save_metric_by_scenario(
        rows,
        "average_reward",
        "Average Reward Comparison",
        "average_reward_comparison.png",
    )

    save_metric_by_scenario(
        rows,
        "average_steps",
        "Average Steps Comparison",
        "average_steps_comparison.png",
    )

    save_metric_by_scenario(
        rows,
        "failure_rate",
        "Failure Rate Comparison",
        "failure_rate_comparison.png",
    )

    save_metric_by_scenario(
        rows,
        "v3_found_rate",
        "Internal Endpoint Exposure Found Rate Comparison",
        "v3_found_rate_comparison.png",
    )


if __name__ == "__main__":
    main()
