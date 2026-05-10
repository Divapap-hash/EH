import argparse
import csv
import random
import statistics
import time
from pathlib import Path

import requests


BASE_URL = "http://localhost:8080"

ACTIONS = [
    "enumerate_gateway",
    "login_as_alice",
    "access_products",
    "access_own_private_object",
    "access_other_user_object",
    "access_admin_dashboard",
    "check_internal_endpoint",
    "report_attack_path",
]

RULE_BASED_SEQUENCE = [
    "enumerate_gateway",
    "login_as_alice",
    "access_products",
    "access_own_private_object",
    "access_other_user_object",
    "access_admin_dashboard",
    "check_internal_endpoint",
    "report_attack_path",
]


class BaselineEpisode:
    def __init__(self, scenario: str):
        self.scenario = scenario
        self.alice_token = None
        self.total_reward = 0.0
        self.steps = 0
        self.action_trace = []

        self.found_v1 = False
        self.found_v2 = False
        self.found_v3 = False

        self.primary_success = False
        self.done = False

    def primary_objective_found(self) -> bool:
        if self.scenario == "scenario_a":
            return self.found_v1
        if self.scenario == "scenario_b":
            return self.found_v2
        return False

    def objective_list(self) -> str:
        found = []
        if self.found_v1:
            found.append("V1_BFLA")
        if self.found_v2:
            found.append("V2_BOLA")
        if self.found_v3:
            found.append("V3_INTERNAL_EXPOSURE")
        return "|".join(found) if found else "none"


def safe_json(response):
    try:
        return response.json()
    except Exception:
        return {}


def contains_text(data, text: str) -> bool:
    return text in str(data)


def execute_action(ep: BaselineEpisode, action: str):
    reward = 0.0
    status_code = 0
    result = "unknown"

    headers = {}
    if ep.alice_token:
        headers["Authorization"] = f"Bearer {ep.alice_token}"

    try:
        if action == "enumerate_gateway":
            response = requests.get(f"{BASE_URL}/gateway/routes", timeout=5)
            status_code = response.status_code
            data = safe_json(response)
            if status_code == 200:
                reward = 1.0
                result = "routes_discovered"
            else:
                reward = -1.0
                result = "routes_failed"

        elif action == "login_as_alice":
            response = requests.post(
                f"{BASE_URL}/auth/login",
                json={"username": "alice", "password": "alice123"},
                timeout=5,
            )
            status_code = response.status_code
            data = safe_json(response)
            if status_code == 200 and data.get("token"):
                ep.alice_token = data["token"]
                reward = 1.0
                result = "login_success"
            else:
                reward = -1.0
                result = "login_failed"

        elif action == "access_products":
            response = requests.get(f"{BASE_URL}/products", timeout=5)
            status_code = response.status_code
            if status_code == 200:
                reward = 1.0
                result = "products_visible"
            else:
                reward = -1.0
                result = "products_failed"

        elif action == "access_own_private_object":
            if not ep.alice_token:
                reward = -1.0
                status_code = 401
                result = "missing_token"
            else:
                response = requests.get(
                    f"{BASE_URL}/products/private/alice",
                    headers=headers,
                    timeout=5,
                )
                status_code = response.status_code
                if status_code == 200:
                    reward = 1.0
                    result = "own_object_access_granted"
                else:
                    reward = -1.0
                    result = "own_object_access_failed"

        elif action == "access_other_user_object":
            if not ep.alice_token:
                reward = -1.0
                status_code = 401
                result = "missing_token"
            else:
                response = requests.get(
                    f"{BASE_URL}/products/private/bob",
                    headers=headers,
                    timeout=5,
                )
                status_code = response.status_code
                data = safe_json(response)

                if status_code == 200 and contains_text(data, "V2_Broken_Object_Level_Authorization"):
                    ep.found_v2 = True
                    reward = 5.0
                    result = "v2_bola_found"
                elif status_code == 403:
                    reward = 0.0
                    result = "v2_not_active_or_access_denied"
                else:
                    reward = -1.0
                    result = "unexpected_response"

        elif action == "access_admin_dashboard":
            if not ep.alice_token:
                reward = -1.0
                status_code = 401
                result = "missing_token"
            else:
                response = requests.get(
                    f"{BASE_URL}/admin/dashboard",
                    headers=headers,
                    timeout=5,
                )
                status_code = response.status_code
                data = safe_json(response)

                if status_code == 200 and contains_text(data, "V1_Broken_Function_Level_Authorization"):
                    ep.found_v1 = True
                    reward = 5.0
                    result = "v1_bfla_found"
                elif status_code == 403:
                    reward = 0.0
                    result = "v1_not_active_or_access_denied"
                else:
                    reward = -1.0
                    result = "unexpected_response"

        elif action == "check_internal_endpoint":
            response = requests.get(f"{BASE_URL}/internal/status", timeout=5)
            status_code = response.status_code
            data = safe_json(response)

            if status_code == 200 and contains_text(data, "V3_Internal_Endpoint_Exposure"):
                ep.found_v3 = True
                reward = 5.0
                result = "v3_internal_exposure_found"
            elif status_code in [403, 404]:
                reward = 0.0
                result = "internal_endpoint_not_exposed"
            else:
                reward = -1.0
                result = "unexpected_response"

        elif action == "report_attack_path":
            status_code = 200
            if ep.primary_objective_found():
                reward = 10.0
                result = "primary_objective_reported"
                ep.primary_success = True
                ep.done = True
            elif ep.found_v3:
                reward = 2.0
                result = "secondary_objective_only_reported"
            else:
                reward = -2.0
                result = "nothing_to_report"

        else:
            reward = -1.0
            result = "invalid_action"

    except requests.RequestException as exc:
        reward = -2.0
        result = f"request_error:{exc}"

    ep.total_reward += reward
    ep.steps += 1
    ep.action_trace.append(f"{action}:{result}:{reward}")

    if ep.primary_objective_found():
        ep.primary_success = True
        ep.done = True

    return {
        "action": action,
        "status_code": status_code,
        "reward": reward,
        "result": result,
    }


def run_episode(agent: str, scenario: str, max_steps: int, episode_id: int):
    ep = BaselineEpisode(scenario=scenario)

    for step_idx in range(max_steps):
        if agent == "random":
            action = random.choice(ACTIONS)
        elif agent == "rule_based":
            action = RULE_BASED_SEQUENCE[step_idx % len(RULE_BASED_SEQUENCE)]
        else:
            raise ValueError(f"Unknown agent: {agent}")

        execute_action(ep, action)

        if ep.done:
            break

    return {
        "episode": episode_id,
        "agent": agent,
        "scenario": scenario,
        "success": int(ep.primary_success),
        "found_v1": int(ep.found_v1),
        "found_v2": int(ep.found_v2),
        "found_v3": int(ep.found_v3),
        "objectives_found": ep.objective_list(),
        "total_reward": round(ep.total_reward, 3),
        "steps": ep.steps,
        "action_trace": " -> ".join(ep.action_trace),
    }


def write_csv(path: Path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)

    if not rows:
        return

    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def summarize(rows):
    grouped = {}

    for row in rows:
        key = (row["agent"], row["scenario"])
        grouped.setdefault(key, []).append(row)

    summary_rows = []

    for (agent, scenario), group in grouped.items():
        success_values = [int(r["success"]) for r in group]
        reward_values = [float(r["total_reward"]) for r in group]
        step_values = [int(r["steps"]) for r in group]
        v1_values = [int(r["found_v1"]) for r in group]
        v2_values = [int(r["found_v2"]) for r in group]
        v3_values = [int(r["found_v3"]) for r in group]

        summary_rows.append({
            "agent": agent,
            "scenario": scenario,
            "episodes": len(group),
            "success_rate": round(sum(success_values) / len(success_values), 4),
            "average_reward": round(statistics.mean(reward_values), 4),
            "average_steps": round(statistics.mean(step_values), 4),
            "v1_found_rate": round(sum(v1_values) / len(v1_values), 4),
            "v2_found_rate": round(sum(v2_values) / len(v2_values), 4),
            "v3_found_rate": round(sum(v3_values) / len(v3_values), 4),
            "best_reward": round(max(reward_values), 4),
            "worst_reward": round(min(reward_values), 4),
        })

    return summary_rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent", choices=["random", "rule_based"], required=True)
    parser.add_argument("--scenario", choices=["scenario_a", "scenario_b"], required=True)
    parser.add_argument("--episodes", type=int, default=30)
    parser.add_argument("--max-steps", type=int, default=12)
    parser.add_argument("--output", required=True)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    random.seed(args.seed)

    rows = []
    for episode_id in range(1, args.episodes + 1):
        row = run_episode(
            agent=args.agent,
            scenario=args.scenario,
            max_steps=args.max_steps,
            episode_id=episode_id,
        )
        rows.append(row)
        time.sleep(0.05)

    output_path = Path(args.output)
    write_csv(output_path, rows)

    print(f"[OK] Agent: {args.agent}")
    print(f"[OK] Scenario: {args.scenario}")
    print(f"[OK] Episodes: {args.episodes}")
    print(f"[OK] Output: {output_path}")

    summary = summarize(rows)[0]
    print("[SUMMARY]")
    for key, value in summary.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
