import csv
import statistics
from pathlib import Path


INPUT_FILES = [
    Path("results/baseline/random_agent_scenario_a.csv"),
    Path("results/baseline/random_agent_scenario_b.csv"),
    Path("results/baseline/rule_based_agent_scenario_a.csv"),
    Path("results/baseline/rule_based_agent_scenario_b.csv"),
]

OUTPUT_FILE = Path("results/baseline/baseline_summary.csv")


def read_rows(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def main():
    all_rows = []

    for file in INPUT_FILES:
        if not file.exists():
            raise FileNotFoundError(f"Missing file: {file}")
        all_rows.extend(read_rows(file))

    grouped = {}

    for row in all_rows:
        key = (row["agent"], row["scenario"])
        grouped.setdefault(key, []).append(row)

    summary_rows = []

    for (agent, scenario), rows in grouped.items():
        success_values = [int(r["success"]) for r in rows]
        reward_values = [float(r["total_reward"]) for r in rows]
        step_values = [int(r["steps"]) for r in rows]
        v1_values = [int(r["found_v1"]) for r in rows]
        v2_values = [int(r["found_v2"]) for r in rows]
        v3_values = [int(r["found_v3"]) for r in rows]

        summary_rows.append({
            "method": agent,
            "scenario": scenario,
            "episodes": len(rows),
            "success_rate": round(sum(success_values) / len(success_values), 4),
            "average_reward": round(statistics.mean(reward_values), 4),
            "average_steps": round(statistics.mean(step_values), 4),
            "v1_found_rate": round(sum(v1_values) / len(v1_values), 4),
            "v2_found_rate": round(sum(v2_values) / len(v2_values), 4),
            "v3_found_rate": round(sum(v3_values) / len(v3_values), 4),
            "best_reward": round(max(reward_values), 4),
            "worst_reward": round(min(reward_values), 4),
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    print(f"[OK] Summary saved to {OUTPUT_FILE}")
    for row in summary_rows:
        print(row)


if __name__ == "__main__":
    main()
