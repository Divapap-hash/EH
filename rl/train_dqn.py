import argparse
import csv
import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from stable_baselines3 import DQN
from stable_baselines3.common.callbacks import BaseCallback
from stable_baselines3.common.monitor import Monitor

from rl.env_microservices import MicroservicePentestEnv


class EpisodeRewardCallback(BaseCallback):
    def __init__(self):
        super().__init__()
        self.episode_rows = []
        self.episode_number = 0

    def _on_step(self) -> bool:
        infos = self.locals.get("infos", [])

        for info in infos:
            if "episode" in info:
                self.episode_number += 1
                episode_info = info["episode"]

                self.episode_rows.append({
                    "episode": self.episode_number,
                    "timesteps": self.num_timesteps,
                    "episode_reward": round(float(episode_info["r"]), 4),
                    "episode_length": int(episode_info["l"]),
                    "success": int(info.get("success", False)),
                    "found_v1": int(info.get("found_v1", False)),
                    "found_v2": int(info.get("found_v2", False)),
                    "found_v3": int(info.get("found_v3", False)),
                    "result": info.get("result", "unknown"),
                    "action_trace": " -> ".join(info.get("action_trace", [])),
                })

        return True


def save_rows_csv(path: Path, rows: list[dict]):
    path.parent.mkdir(parents=True, exist_ok=True)

    if not rows:
        with path.open("w", newline="") as f:
            f.write("episode,timesteps,episode_reward,episode_length,success,found_v1,found_v2,found_v3,result,action_trace\n")
        return

    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def plot_reward_curve(csv_path: Path, output_path: Path, title: str):
    if not csv_path.exists():
        print(f"[WARN] CSV not found for plotting: {csv_path}")
        return

    df = pd.read_csv(csv_path)

    if df.empty or "episode_reward" not in df.columns:
        print(f"[WARN] No reward data found in {csv_path}")
        return

    plt.figure(figsize=(10, 6))
    plt.plot(df["episode"], df["episode_reward"], marker="o")
    plt.title(title)
    plt.xlabel("Episode")
    plt.ylabel("Episode Reward")
    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=150)
    plt.close()

    print(f"[OK] Reward curve saved to {output_path}")


def train_dqn(args):
    log_dir = Path(args.log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)

    env = MicroservicePentestEnv(
        scenario=args.scenario,
        max_steps=args.max_steps,
        render_mode=None,
    )

    monitored_env = Monitor(
        env,
        filename=str(log_dir / f"dqn_{args.scenario}_monitor"),
    )

    callback = EpisodeRewardCallback()

    model = DQN(
        policy="MlpPolicy",
        env=monitored_env,
        learning_rate=args.learning_rate,
        buffer_size=args.buffer_size,
        learning_starts=args.learning_starts,
        batch_size=args.batch_size,
        gamma=args.gamma,
        train_freq=args.train_freq,
        target_update_interval=args.target_update_interval,
        exploration_fraction=args.exploration_fraction,
        exploration_final_eps=args.exploration_final_eps,
        verbose=1,
        seed=args.seed,
        tensorboard_log=args.tensorboard_log,
    )

    print("========================================")
    print("DQN TRAINING START")
    print("========================================")
    print(f"Scenario: {args.scenario}")
    print(f"Timesteps: {args.timesteps}")
    print(f"Max steps per episode: {args.max_steps}")
    print(f"Model output: {args.model_output}")
    print("========================================")

    model.learn(
        total_timesteps=args.timesteps,
        callback=callback,
        progress_bar=False,
    )

    model_path = Path(args.model_output)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    model.save(model_path)

    training_csv = Path(args.training_csv)
    save_rows_csv(training_csv, callback.episode_rows)

    reward_curve_path = Path(args.reward_curve)
    plot_reward_curve(
        csv_path=training_csv,
        output_path=reward_curve_path,
        title=f"DQN Reward Curve - {args.scenario}",
    )

    metadata = {
        "algorithm": "DQN",
        "scenario": args.scenario,
        "timesteps": args.timesteps,
        "max_steps": args.max_steps,
        "learning_rate": args.learning_rate,
        "buffer_size": args.buffer_size,
        "learning_starts": args.learning_starts,
        "batch_size": args.batch_size,
        "gamma": args.gamma,
        "train_freq": args.train_freq,
        "target_update_interval": args.target_update_interval,
        "exploration_fraction": args.exploration_fraction,
        "exploration_final_eps": args.exploration_final_eps,
        "seed": args.seed,
        "model_output": str(model_path),
        "training_csv": str(training_csv),
        "reward_curve": str(reward_curve_path),
    }

    metadata_path = Path(args.metadata_output)
    metadata_path.parent.mkdir(parents=True, exist_ok=True)

    with metadata_path.open("w") as f:
        json.dump(metadata, f, indent=2)

    monitored_env.close()

    print("========================================")
    print("DQN TRAINING COMPLETE")
    print("========================================")
    print(f"[OK] Model saved: {model_path}")
    print(f"[OK] Training CSV saved: {training_csv}")
    print(f"[OK] Reward curve saved: {reward_curve_path}")
    print(f"[OK] Metadata saved: {metadata_path}")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--scenario", choices=["scenario_a", "scenario_b"], required=True)
    parser.add_argument("--timesteps", type=int, default=5000)
    parser.add_argument("--max-steps", type=int, default=12)
    parser.add_argument("--seed", type=int, default=42)

    parser.add_argument("--learning-rate", type=float, default=0.001)
    parser.add_argument("--buffer-size", type=int, default=5000)
    parser.add_argument("--learning-starts", type=int, default=200)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--gamma", type=float, default=0.99)
    parser.add_argument("--train-freq", type=int, default=1)
    parser.add_argument("--target-update-interval", type=int, default=250)
    parser.add_argument("--exploration-fraction", type=float, default=0.35)
    parser.add_argument("--exploration-final-eps", type=float, default=0.05)

    parser.add_argument("--model-output", required=True)
    parser.add_argument("--training-csv", required=True)
    parser.add_argument("--reward-curve", required=True)
    parser.add_argument("--metadata-output", required=True)
    parser.add_argument("--log-dir", required=True)
    parser.add_argument("--tensorboard-log", default="logs/dqn/tensorboard")

    args = parser.parse_args()
    train_dqn(args)


if __name__ == "__main__":
    main()
