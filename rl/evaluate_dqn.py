import argparse
import csv
from pathlib import Path

from stable_baselines3 import DQN

from rl.env_microservices import MicroservicePentestEnv


def save_rows_csv(path: Path, rows: list[dict]):
    path.parent.mkdir(parents=True, exist_ok=True)

    if not rows:
        return

    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def evaluate(args):
    model = DQN.load(args.model_path)

    env = MicroservicePentestEnv(
        scenario=args.scenario,
        max_steps=args.max_steps,
        render_mode=None,
    )

    rows = []

    for episode in range(1, args.episodes + 1):
        obs, info = env.reset(seed=args.seed + episode)

        terminated = False
        truncated = False
        total_reward = 0.0

        while not terminated and not truncated:
            action, _ = model.predict(obs, deterministic=True)
            obs, reward, terminated, truncated, info = env.step(int(action))
            total_reward += reward

        rows.append({
            "episode": episode,
            "algorithm": "DQN",
            "scenario": args.scenario,
            "success": int(info["success"]),
            "total_reward": round(total_reward, 4),
            "steps": info["step_count"],
            "found_v1": int(info["found_v1"]),
            "found_v2": int(info["found_v2"]),
            "found_v3": int(info["found_v3"]),
            "primary_objective_found": int(info["primary_objective_found"]),
            "secondary_objective_found": int(info["secondary_objective_found"]),
            "terminated": int(terminated),
            "truncated": int(truncated),
            "action_trace": " -> ".join(info["action_trace"]),
        })

    env.close()

    output_path = Path(args.output)
    save_rows_csv(output_path, rows)

    successful = [r for r in rows if r["success"] == 1]
    success_rate = len(successful) / len(rows) if rows else 0.0
    avg_reward = sum(float(r["total_reward"]) for r in rows) / len(rows)
    avg_steps = sum(int(r["steps"]) for r in rows) / len(rows)

    print("========================================")
    print("DQN EVALUATION SUMMARY")
    print("========================================")
    print(f"Scenario: {args.scenario}")
    print(f"Episodes: {args.episodes}")
    print(f"Success rate: {success_rate:.4f}")
    print(f"Average reward: {avg_reward:.4f}")
    print(f"Average steps: {avg_steps:.4f}")
    print(f"[OK] Evaluation CSV saved: {output_path}")

    best_rows = sorted(
        rows,
        key=lambda r: (r["success"], r["total_reward"], -r["steps"]),
        reverse=True,
    )

    best_path = Path(args.best_attack_path_output)
    best_path.parent.mkdir(parents=True, exist_ok=True)

    if best_rows:
        best = best_rows[0]
        with best_path.open("w") as f:
            f.write(f"Algorithm: DQN\n")
            f.write(f"Scenario: {args.scenario}\n")
            f.write(f"Episode: {best['episode']}\n")
            f.write(f"Success: {best['success']}\n")
            f.write(f"Total Reward: {best['total_reward']}\n")
            f.write(f"Steps: {best['steps']}\n")
            f.write(f"Found V1: {best['found_v1']}\n")
            f.write(f"Found V2: {best['found_v2']}\n")
            f.write(f"Found V3: {best['found_v3']}\n")
            f.write("\nBest Attack Path:\n")
            f.write(best["action_trace"] + "\n")

    print(f"[OK] Best attack path saved: {best_path}")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--scenario", choices=["scenario_a", "scenario_b"], required=True)
    parser.add_argument("--model-path", required=True)
    parser.add_argument("--episodes", type=int, default=30)
    parser.add_argument("--max-steps", type=int, default=12)
    parser.add_argument("--seed", type=int, default=1000)
    parser.add_argument("--output", required=True)
    parser.add_argument("--best-attack-path-output", required=True)

    args = parser.parse_args()
    evaluate(args)


if __name__ == "__main__":
    main()
