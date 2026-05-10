import argparse
import csv
from pathlib import Path

from stable_baselines3.common.env_checker import check_env

from rl.env_microservices import MicroservicePentestEnv


def run_random_test(scenario: str, episodes: int, max_steps: int, output: str):
    env = MicroservicePentestEnv(
        scenario=scenario,
        max_steps=max_steps,
        render_mode=None,
    )

    print("[INFO] Checking Gymnasium environment compatibility...")
    check_env(env, warn=True)
    print("[OK] Environment passed SB3 check_env")

    rows = []

    for episode in range(1, episodes + 1):
        obs, info = env.reset()
        terminated = False
        truncated = False
        total_reward = 0.0

        print(f"\n=== Episode {episode} | {scenario} ===")
        print("Initial obs:", obs.astype(int).tolist())

        while not terminated and not truncated:
            action = env.action_space.sample()
            obs, reward, terminated, truncated, info = env.step(action)
            total_reward += reward

            print(
                f"step={info['step_count']} "
                f"action={info['action_name']} "
                f"result={info['result']} "
                f"reward={reward:.2f} "
                f"terminated={terminated} "
                f"truncated={truncated}"
            )

        rows.append({
            "episode": episode,
            "scenario": scenario,
            "success": int(info["success"]),
            "total_reward": round(total_reward, 4),
            "steps": info["step_count"],
            "found_v1": int(info["found_v1"]),
            "found_v2": int(info["found_v2"]),
            "found_v3": int(info["found_v3"]),
            "action_trace": " -> ".join(info["action_trace"]),
        })

        print("Final state:", info["state"])
        print("Success:", info["success"])
        print("Total reward:", round(total_reward, 4))

    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    env.close()
    print(f"\n[OK] Random environment test saved to {output_path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", choices=["scenario_a", "scenario_b"], default="scenario_a")
    parser.add_argument("--episodes", type=int, default=5)
    parser.add_argument("--max-steps", type=int, default=12)
    parser.add_argument("--output", default="results/environment_test/random_env_test.csv")
    args = parser.parse_args()

    run_random_test(
        scenario=args.scenario,
        episodes=args.episodes,
        max_steps=args.max_steps,
        output=args.output,
    )


if __name__ == "__main__":
    main()
