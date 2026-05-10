import csv
from pathlib import Path


INPUT_FILES = [
    Path("results/evaluation/dqn_evaluation_scenario_a.csv"),
    Path("results/evaluation/dqn_evaluation_scenario_b.csv"),
    Path("results/evaluation/ppo_evaluation_scenario_a.csv"),
    Path("results/evaluation/ppo_evaluation_scenario_b.csv"),
]

OUTPUT = Path("results/evaluation/rl_evaluation_summary.csv")


def read_rows(path: Path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def main():
    summary_rows = []

    for path in INPUT_FILES:
        if not path.exists():
            raise FileNotFoundError(f"Missing evaluation file: {path}")

        rows = read_rows(path)

        if not rows:
            continue

        algorithm = rows[0]["algorithm"]
        scenario = rows[0]["scenario"]

        success_values = [int(r["success"]) for r in rows]
        reward_values = [float(r["total_reward"]) for r in rows]
        step_values = [int(r["steps"]) for r in rows]
        v1_values = [int(r["found_v1"]) for r in rows]
        v2_values = [int(r["found_v2"]) for r in rows]
        v3_values = [int(r["found_v3"]) for r in rows]
        terminated_values = [int(r["terminated"]) for r in rows]
        truncated_values = [int(r["truncated"]) for r in rows]

        success_rate = sum(success_values) / len(success_values)
        failure_rate = 1.0 - success_rate

        summary_rows.append({
            "algorithm": algorithm,
            "scenario": scenario,
            "episodes": len(rows),
            "success_rate": round(success_rate, 4),
            "failure_rate": round(failure_rate, 4),
            "average_reward": round(sum(reward_values) / len(reward_values), 4),
            "average_steps": round(sum(step_values) / len(step_values), 4),
            "v1_found_rate": round(sum(v1_values) / len(v1_values), 4),
            "v2_found_rate": round(sum(v2_values) / len(v2_values), 4),
            "v3_found_rate": round(sum(v3_values) / len(v3_values), 4),
            "terminated_rate": round(sum(terminated_values) / len(terminated_values), 4),
            "truncated_rate": round(sum(truncated_values) / len(truncated_values), 4),
            "best_reward": round(max(reward_values), 4),
            "worst_reward": round(min(reward_values), 4),
        })

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    print(f"[OK] RL evaluation summary saved to {OUTPUT}")
    for row in summary_rows:
        print(row)


if __name__ == "__main__":
    main()
