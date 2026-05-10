import csv
from pathlib import Path

import matplotlib.pyplot as plt


SUMMARY_FILE = Path("results/evaluation/rl_evaluation_summary.csv")
OUTPUT_DIR = Path("results/evaluation")
EVIDENCE_DIR = Path("evidence/10_rl_evaluation")


def read_summary():
    with SUMMARY_FILE.open(newline="") as f:
        return list(csv.DictReader(f))


def save_bar_chart(rows, metric, title, output_name):
    labels = [f"{row['algorithm']}\n{row['scenario']}" for row in rows]
    values = [float(row[metric]) for row in rows]

    plt.figure(figsize=(10, 6))
    plt.bar(labels, values)
    plt.title(title)
    plt.xlabel("Algorithm and Scenario")
    plt.ylabel(metric)
    plt.tight_layout()

    output_path = OUTPUT_DIR / output_name
    evidence_path = EVIDENCE_DIR / output_name

    plt.savefig(output_path, dpi=150)
    plt.close()

    evidence_path.write_bytes(output_path.read_bytes())

    print(f"[OK] Saved {output_path}")
    print(f"[OK] Copied to {evidence_path}")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

    rows = read_summary()

    save_bar_chart(
        rows,
        "success_rate",
        "DQN vs PPO Success Rate",
        "rl_success_rate_comparison.png",
    )

    save_bar_chart(
        rows,
        "average_reward",
        "DQN vs PPO Average Reward",
        "rl_average_reward_comparison.png",
    )

    save_bar_chart(
        rows,
        "average_steps",
        "DQN vs PPO Average Steps",
        "rl_average_steps_comparison.png",
    )

    save_bar_chart(
        rows,
        "failure_rate",
        "DQN vs PPO Failure Rate",
        "rl_failure_rate_comparison.png",
    )


if __name__ == "__main__":
    main()
