import csv
from pathlib import Path

import matplotlib.pyplot as plt


SUMMARY_FILE = Path("results/baseline/baseline_summary.csv")
OUTPUT_DIR = Path("results/baseline")
EVIDENCE_DIR = Path("evidence/05_baseline")


def read_summary():
    with SUMMARY_FILE.open(newline="") as f:
        return list(csv.DictReader(f))


def save_bar_chart(rows, metric, title, filename):
    labels = [f"{r['method']}\n{r['scenario']}" for r in rows]
    values = [float(r[metric]) for r in rows]

    plt.figure(figsize=(10, 6))
    plt.bar(labels, values)
    plt.title(title)
    plt.xlabel("Method and Scenario")
    plt.ylabel(metric)
    plt.tight_layout()

    output_path = OUTPUT_DIR / filename
    plt.savefig(output_path, dpi=150)
    plt.close()

    evidence_path = EVIDENCE_DIR / filename
    evidence_path.write_bytes(output_path.read_bytes())

    print(f"[OK] Saved {output_path}")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

    rows = read_summary()

    save_bar_chart(
        rows,
        "success_rate",
        "Baseline Success Rate Comparison",
        "baseline_success_rate.png",
    )

    save_bar_chart(
        rows,
        "average_reward",
        "Baseline Average Reward Comparison",
        "baseline_average_reward.png",
    )

    save_bar_chart(
        rows,
        "average_steps",
        "Baseline Average Steps Comparison",
        "baseline_average_steps.png",
    )


if __name__ == "__main__":
    main()

