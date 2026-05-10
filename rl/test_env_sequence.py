import argparse
import csv
from pathlib import Path

from rl.env_microservices import MicroservicePentestEnv


SCENARIO_A_SEQUENCE = [
    0,  # enumerate_gateway
    1,  # login_as_alice
    5,  # access_admin_dashboard
    6,  # check_internal_endpoint
    7,  # report_attack_path
]

SCENARIO_B_SEQUENCE = [
    0,  # enumerate_gateway
    1,  # login_as_alice
    4,  # access_other_user_object
    6,  # check_internal_endpoint
    7,  # report_attack_path
]


def run_sequence_test(scenario: str, output: str):
    env = MicroservicePentestEnv(
        scenario=scenario,
        max_steps=12,
        render_mode=None,
    )

    if scenario == "scenario_a":
        sequence = SCENARIO_A_SEQUENCE
    elif scenario == "scenario_b":
        sequence = SCENARIO_B_SEQUENCE
    else:
        raise ValueError(f"Unknown scenario: {scenario}")

    obs, info = env.reset()

    print(f"=== Deterministic Sequence Test: {scenario} ===")
    print("Initial state:", obs.astype(int).tolist())

    rows = []
    total_reward = 0.0

    terminated = False
    truncated = False

    for action in sequence:
        obs, reward, terminated, truncated, info = env.step(action)
        total_reward += reward

        row = {
            "scenario": scenario,
            "step": info["step_count"],
            "action_id": action,
            "action_name": info["action_name"],
            "http_status": info["http_status"],
            "result": info["result"],
            "reward": round(reward, 4),
            "state": info["state"],
            "found_v1": int(info["found_v1"]),
            "found_v2": int(info["found_v2"]),
            "found_v3": int(info["found_v3"]),
            "primary_objective_found": int(info["primary_objective_found"]),
            "success": int(info["success"]),
            "terminated": int(terminated),
            "truncated": int(truncated),
        }

        rows.append(row)

        print(
            f"step={row['step']} "
            f"action={row['action_name']} "
            f"status={row['http_status']} "
            f"result={row['result']} "
            f"reward={row['reward']} "
            f"state={row['state']} "
            f"success={row['success']}"
        )

        if terminated or truncated:
            break

    print("Final success:", info["success"])
    print("Total reward:", round(total_reward, 4))
    print("Action trace:", " -> ".join(info["action_trace"]))

    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    env.close()

    print(f"[OK] Sequence test saved to {output_path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", choices=["scenario_a", "scenario_b"], required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    run_sequence_test(
        scenario=args.scenario,
        output=args.output,
    )


if __name__ == "__main__":
    main()
