import csv
from pathlib import Path


BASELINE_SUMMARY = Path("results/baseline/baseline_summary.csv")
RL_SUMMARY = Path("results/evaluation/rl_evaluation_summary.csv")

OUTPUT_DIR = Path("results/comparison")
EVIDENCE_DIR = Path("evidence/11_experiment_comparison")

COMPARISON_TABLE = OUTPUT_DIR / "comparison_table.csv"
RANKED_TABLE = OUTPUT_DIR / "comparison_ranked.csv"
WINNER_TABLE = OUTPUT_DIR / "scenario_winner_summary.csv"
SUMMARY_MD = OUTPUT_DIR / "comparison_summary.md"


def read_csv(path: Path):
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict]):
    path.parent.mkdir(parents=True, exist_ok=True)

    if not rows:
        return

    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def normalize_method_name(name: str) -> str:
    value = name.strip().lower()

    if value == "random":
        return "Random Agent"

    if value == "rule_based":
        return "Rule-Based Agent"

    if value == "dqn":
        return "DQN"

    if value == "ppo":
        return "PPO"

    return name


def normalize_scenario_name(name: str) -> str:
    value = name.strip().lower()

    if value == "scenario_a":
        return "Scenario A"

    if value == "scenario_b":
        return "Scenario B"

    return name


def method_type(method: str) -> str:
    if method in ["Random Agent", "Rule-Based Agent"]:
        return "Baseline"

    if method in ["DQN", "PPO"]:
        return "Reinforcement Learning"

    return "Unknown"


def build_comparison_rows():
    rows = []

    baseline_rows = read_csv(BASELINE_SUMMARY)
    rl_rows = read_csv(RL_SUMMARY)

    for row in baseline_rows:
        method = normalize_method_name(row.get("method", row.get("agent", "")))
        scenario = normalize_scenario_name(row["scenario"])

        rows.append({
            "method": method,
            "method_type": method_type(method),
            "scenario": scenario,
            "episodes": row.get("episodes", ""),
            "success_rate": round(float(row.get("success_rate", 0)), 4),
            "failure_rate": round(1.0 - float(row.get("success_rate", 0)), 4),
            "average_reward": round(float(row.get("average_reward", 0)), 4),
            "average_steps": round(float(row.get("average_steps", 0)), 4),
            "v1_found_rate": round(float(row.get("v1_found_rate", 0)), 4),
            "v2_found_rate": round(float(row.get("v2_found_rate", 0)), 4),
            "v3_found_rate": round(float(row.get("v3_found_rate", 0)), 4),
            "notes": "baseline"
        })

    for row in rl_rows:
        method = normalize_method_name(row["algorithm"])
        scenario = normalize_scenario_name(row["scenario"])

        rows.append({
            "method": method,
            "method_type": method_type(method),
            "scenario": scenario,
            "episodes": row.get("episodes", ""),
            "success_rate": round(float(row.get("success_rate", 0)), 4),
            "failure_rate": round(float(row.get("failure_rate", 0)), 4),
            "average_reward": round(float(row.get("average_reward", 0)), 4),
            "average_steps": round(float(row.get("average_steps", 0)), 4),
            "v1_found_rate": round(float(row.get("v1_found_rate", 0)), 4),
            "v2_found_rate": round(float(row.get("v2_found_rate", 0)), 4),
            "v3_found_rate": round(float(row.get("v3_found_rate", 0)), 4),
            "notes": "rl"
        })

    method_order = {
        "Random Agent": 1,
        "Rule-Based Agent": 2,
        "DQN": 3,
        "PPO": 4,
    }

    scenario_order = {
        "Scenario A": 1,
        "Scenario B": 2,
    }

    rows = sorted(
        rows,
        key=lambda r: (
            scenario_order.get(r["scenario"], 99),
            method_order.get(r["method"], 99),
        )
    )

    return rows


def build_ranked_rows(rows: list[dict]):
    ranked_rows = []

    scenarios = sorted(set(row["scenario"] for row in rows))

    for scenario in scenarios:
        scenario_rows = [row for row in rows if row["scenario"] == scenario]

        ranked = sorted(
            scenario_rows,
            key=lambda r: (
                float(r["success_rate"]),
                float(r["average_reward"]),
                -float(r["average_steps"]),
            ),
            reverse=True,
        )

        for rank, row in enumerate(ranked, start=1):
            ranked_row = dict(row)
            ranked_row["rank"] = rank
            ranked_rows.append(ranked_row)

    return ranked_rows


def build_winner_rows(rows: list[dict]):
    winner_rows = []

    scenarios = sorted(set(row["scenario"] for row in rows))

    for scenario in scenarios:
        scenario_rows = [row for row in rows if row["scenario"] == scenario]

        best_success = max(scenario_rows, key=lambda r: float(r["success_rate"]))
        best_reward = max(scenario_rows, key=lambda r: float(r["average_reward"]))
        best_steps = min(scenario_rows, key=lambda r: float(r["average_steps"]))

        winner_rows.append({
            "scenario": scenario,
            "best_success_rate_method": best_success["method"],
            "best_success_rate": best_success["success_rate"],
            "best_average_reward_method": best_reward["method"],
            "best_average_reward": best_reward["average_reward"],
            "best_average_steps_method": best_steps["method"],
            "best_average_steps": best_steps["average_steps"],
        })

    return winner_rows


def make_markdown_summary(rows: list[dict], ranked_rows: list[dict], winner_rows: list[dict]):
    lines = []

    lines.append("# Experiment Comparison Summary")
    lines.append("")
    lines.append("## Purpose")
    lines.append("")
    lines.append("Tahap ini membandingkan performa Random Agent, Rule-Based Agent, DQN, dan PPO pada dua skenario vulnerability microservices.")
    lines.append("")
    lines.append("## Compared Methods")
    lines.append("")
    lines.append("| Method | Type | Description |")
    lines.append("|---|---|---|")
    lines.append("| Random Agent | Baseline | Memilih aksi secara acak |")
    lines.append("| Rule-Based Agent | Baseline | Mengikuti checklist tetap |")
    lines.append("| DQN | Reinforcement Learning | Value-based RL algorithm untuk action space diskrit |")
    lines.append("| PPO | Reinforcement Learning | Policy-based RL algorithm sebagai pembanding |")
    lines.append("")
    lines.append("## Metrics")
    lines.append("")
    lines.append("| Metric | Meaning |")
    lines.append("|---|---|")
    lines.append("| success_rate | Rasio episode yang berhasil menemukan dan melaporkan primary objective |")
    lines.append("| failure_rate | Rasio episode gagal |")
    lines.append("| average_reward | Rata-rata reward per episode |")
    lines.append("| average_steps | Rata-rata jumlah langkah per episode |")
    lines.append("| v1_found_rate | Rasio episode yang menemukan Broken Function Level Authorization |")
    lines.append("| v2_found_rate | Rasio episode yang menemukan Broken Object Level Authorization |")
    lines.append("| v3_found_rate | Rasio episode yang menemukan Internal Endpoint Exposure |")
    lines.append("")
    lines.append("## Main Comparison Table")
    lines.append("")
    lines.append("| Scenario | Method | Type | Success Rate | Failure Rate | Avg Reward | Avg Steps | Notes |")
    lines.append("|---|---|---|---:|---:|---:|---:|---|")

    for row in rows:
        lines.append(
            f"| {row['scenario']} | {row['method']} | {row['method_type']} | "
            f"{row['success_rate']} | {row['failure_rate']} | "
            f"{row['average_reward']} | {row['average_steps']} | {row['notes']} |"
        )

    lines.append("")
    lines.append("## Winner Summary")
    lines.append("")
    lines.append("| Scenario | Best Success Rate | Best Avg Reward | Best Avg Steps |")
    lines.append("|---|---|---|---|")

    for row in winner_rows:
        lines.append(
            f"| {row['scenario']} | "
            f"{row['best_success_rate_method']} ({row['best_success_rate']}) | "
            f"{row['best_average_reward_method']} ({row['best_average_reward']}) | "
            f"{row['best_average_steps_method']} ({row['best_average_steps']}) |"
        )

    lines.append("")
    lines.append("## Interpretation Guide")
    lines.append("")
    lines.append("Metode terbaik secara umum adalah metode yang memiliki success_rate tinggi, average_reward tinggi, dan average_steps rendah.")
    lines.append("")
    lines.append("Jika RL memiliki success_rate lebih tinggi dibanding Random Agent, maka agen berhasil belajar strategi yang lebih baik daripada eksplorasi acak.")
    lines.append("")
    lines.append("Jika RL memiliki average_steps lebih rendah dibanding Rule-Based Agent, maka agen tidak hanya berhasil, tetapi juga lebih efisien daripada checklist statis.")
    lines.append("")
    lines.append("Jika Rule-Based Agent lebih stabil daripada RL, hasil tersebut masih valid dan dapat dijelaskan sebagai dampak dari training timesteps yang terbatas, reward sparsity, atau kebutuhan reward shaping tambahan.")
    lines.append("")
    lines.append("## Research-Level Contribution")
    lines.append("")
    lines.append("Perbandingan ini menunjukkan bahwa proyek tidak hanya melakukan vulnerability testing, tetapi juga melakukan algorithm comparison dan experimental evaluation. Hal ini mendukung kategori Research-Level Ethical Hacking.")
    lines.append("")

    SUMMARY_MD.parent.mkdir(parents=True, exist_ok=True)

    with SUMMARY_MD.open("w") as f:
        f.write("\n".join(lines))

    print(f"[OK] Markdown summary saved to {SUMMARY_MD}")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

    comparison_rows = build_comparison_rows()
    ranked_rows = build_ranked_rows(comparison_rows)
    winner_rows = build_winner_rows(comparison_rows)

    write_csv(COMPARISON_TABLE, comparison_rows)
    write_csv(RANKED_TABLE, ranked_rows)
    write_csv(WINNER_TABLE, winner_rows)

    make_markdown_summary(comparison_rows, ranked_rows, winner_rows)

    for path in [COMPARISON_TABLE, RANKED_TABLE, WINNER_TABLE, SUMMARY_MD]:
        evidence_path = EVIDENCE_DIR / path.name
        evidence_path.write_bytes(path.read_bytes())

    print(f"[OK] Comparison table saved to {COMPARISON_TABLE}")
    print(f"[OK] Ranked table saved to {RANKED_TABLE}")
    print(f"[OK] Winner table saved to {WINNER_TABLE}")
    print(f"[OK] Files copied to {EVIDENCE_DIR}")


if __name__ == "__main__":
    main()
