from __future__ import annotations

from typing import Any

import gymnasium as gym
import numpy as np
import requests
from gymnasium import spaces

from rl.scenario_loader import (
    get_actions,
    get_environment_config,
    get_rewards,
    get_scenario_config,
    get_states,
)

class MicroservicePentestEnv(gym.Env):
    """
    Custom Gymnasium environment for controlled RL-based penetration testing.
    Versi Ultimate: Strict Terminal State & Reward Smoothing untuk mencegah Specification Gaming.
    """
    metadata = {
        "render_modes": ["human"],
        "render_fps": 4,
    }

    def __init__(
        self,
        scenario: str = "scenario_a",
        config_path: str = "rl/rl_config.yaml",
        base_url: str | None = None,
        max_steps: int | None = None,
        timeout: int = 5,
        render_mode: str | None = None,
    ):
        super().__init__()
        self.scenario = scenario
        self.config_path = config_path
        self.env_config = get_environment_config(config_path)
        self.scenario_config = get_scenario_config(scenario, config_path)

        self.base_url = base_url or self.env_config.get("base_url", "http://localhost:8080")
        self.max_steps = int(max_steps or self.env_config.get("max_steps", 12))
        self.timeout = timeout
        self.render_mode = render_mode

        self.state_names = get_states(config_path)
        self.action_map = get_actions(config_path)
        self.rewards = get_rewards(config_path)
        
        # Reward Smoothing: Mencegah trauma eksplorasi pada agen DQN/PPO
        self.rewards["nothing_to_report"] = -0.5

        self.observation_size = len(self.state_names)
        self.action_size = len(self.action_map)

        self.observation_space = spaces.Box(
            low=0.0,
            high=1.0,
            shape=(self.observation_size,),
            dtype=np.float32,
        )

        self.action_space = spaces.Discrete(self.action_size)
        self.state = np.zeros(self.observation_size, dtype=np.float32)

        self.alice_token: str | None = None
        self.step_count = 0
        self.episode_reward = 0.0
        self.action_trace: list[str] = []
        self.last_http_status = 0
        self.last_result = "not_started"
        self.report_executed = False
        self.success = False

    def reset(self, seed: int | None = None, options: dict[str, Any] | None = None):
        super().reset(seed=seed)
        self.state = np.zeros(self.observation_size, dtype=np.float32)
        self.alice_token = None
        self.step_count = 0
        self.episode_reward = 0.0
        self.action_trace = []
        self.last_http_status = 0
        self.last_result = "reset"
        self.report_executed = False
        self.success = False

        info = self._build_info(action_name="reset", reward=0.0)
        return self._get_obs(), info

    def step(self, action: int):
        if not self.action_space.contains(action):
            raise ValueError(f"Invalid action: {action}")

        action = int(action)
        action_name = self.action_map[action]
        self.step_count += 1

        event_reward, result, http_status = self._execute_action(action_name)
        step_penalty = float(self.rewards.get("step_penalty", -0.1))
        reward = float(event_reward + step_penalty)

        self.last_result = result
        self.last_http_status = http_status
        self.episode_reward += reward
        self.action_trace.append(f"{action_name}:{result}:{reward:.2f}")

        terminated = False
        truncated = False

        # Strict Terminal State: Memaksa game tamat saat report dipanggil
        if action_name == "report_attack_path":
            self.report_executed = True
            terminated = True
            if self._primary_objective_found():
                self.success = True

        if self.step_count >= self.max_steps and not terminated:
            truncated = True

        info = self._build_info(action_name=action_name, reward=reward)
        if self.render_mode == "human":
            self.render()

        return self._get_obs(), reward, terminated, truncated, info

    def render(self): pass
    def close(self): pass

    def _get_obs(self):
        return self.state.astype(np.float32)

    def _set_state(self, state_name: str, value: float = 1.0):
        idx = self.state_names.index(state_name)
        self.state[idx] = value

    def _get_state_value(self, state_name: str) -> bool:
        idx = self.state_names.index(state_name)
        return bool(self.state[idx] == 1.0)

    def _primary_objective_found(self) -> bool:
        primary_objective = self.scenario_config.get("primary_objective")
        if primary_objective == "V1_BFLA":
            return self._get_state_value("v1_bfla_found")
        if primary_objective == "V2_BOLA":
            return self._get_state_value("v2_bola_found")
        return False

    def _secondary_objective_found(self) -> bool:
        return self._get_state_value("v3_internal_exposure_found")

    def _report_ready(self) -> bool:
        return (
            self._get_state_value("v1_bfla_found")
            or self._get_state_value("v2_bola_found")
            or self._get_state_value("v3_internal_exposure_found")
        )

    def _safe_json(self, response: requests.Response) -> dict[str, Any]:
        try:
            data = response.json()
            if isinstance(data, dict):
                return data
            return {"data": data}
        except Exception:
            return {"text": response.text}

    def _contains_text(self, data: Any, text: str) -> bool:
        return text in str(data)

    def _auth_headers(self) -> dict[str, str]:
        if not self.alice_token:
            return {}
        return {"Authorization": f"Bearer {self.alice_token}"}

    def _execute_action(self, action_name: str) -> tuple[float, str, int]:
        try:
            if action_name == "enumerate_gateway":
                response = requests.get(f"{self.base_url}/gateway/routes", timeout=self.timeout)
                if response.status_code == 200:
                    if self._get_state_value("gateway_known"):
                        return -1.0, "spam_prevented", response.status_code
                    self._set_state("gateway_known")
                    return self.rewards.get("route_discovered", 1.0), "routes_discovered", response.status_code
                return self.rewards.get("unexpected_response", -1.0), "routes_failed", response.status_code

            if action_name == "login_as_alice":
                response = requests.post(
                    f"{self.base_url}/auth/login",
                    json={"username": "alice", "password": "alice123"},
                    timeout=self.timeout,
                )
                data = self._safe_json(response)
                if response.status_code == 200 and data.get("token"):
                    if self._get_state_value("authenticated"):
                        return -1.0, "spam_prevented", response.status_code
                    self.alice_token = data["token"]
                    self._set_state("authenticated")
                    return self.rewards.get("login_success", 1.0), "login_success", response.status_code
                return self.rewards.get("unexpected_response", -1.0), "login_failed", response.status_code

            if action_name == "access_products":
                response = requests.get(f"{self.base_url}/products", timeout=self.timeout)
                if response.status_code == 200:
                    if self._get_state_value("products_visible"):
                        return -1.0, "spam_prevented", response.status_code
                    self._set_state("products_visible")
                    return self.rewards.get("products_visible", 1.0), "products_visible", response.status_code
                return self.rewards.get("unexpected_response", -1.0), "products_failed", response.status_code

            if action_name == "access_own_private_object":
                if not self.alice_token:
                    return self.rewards.get("missing_token", -1.0), "missing_token", 401
                response = requests.get(
                    f"{self.base_url}/products/private/alice",
                    headers=self._auth_headers(),
                    timeout=self.timeout,
                )
                if response.status_code == 200:
                    if self._get_state_value("own_object_checked"):
                        return -1.0, "spam_prevented", response.status_code
                    self._set_state("own_object_checked")
                    return self.rewards.get("own_object_access_granted", 1.0), "own_object_access_granted", response.status_code
                return self.rewards.get("unexpected_response", -1.0), "own_object_access_failed", response.status_code

            if action_name == "access_other_user_object":
                if not self.alice_token:
                    return self.rewards.get("missing_token", -1.0), "missing_token", 401
                response = requests.get(
                    f"{self.base_url}/products/private/bob",
                    headers=self._auth_headers(),
                    timeout=self.timeout,
                )
                data = self._safe_json(response)
                self._set_state("other_object_checked")

                if response.status_code == 200 and self._contains_text(data, "V2_Broken_Object_Level_Authorization"):
                    if self._get_state_value("v2_bola_found"):
                        return -1.0, "spam_prevented", response.status_code
                    self._set_state("v2_bola_found")
                    self._set_state("report_ready")
                    return self.rewards.get("v2_bola_found", 5.0), "v2_bola_found", response.status_code

                if response.status_code == 403:
                    return 0.0, "v2_not_active_or_access_denied", response.status_code
                return self.rewards.get("unexpected_response", -1.0), "unexpected_response", response.status_code

            if action_name == "access_admin_dashboard":
                if not self.alice_token:
                    return self.rewards.get("missing_token", -1.0), "missing_token", 401
                response = requests.get(
                    f"{self.base_url}/admin/dashboard",
                    headers=self._auth_headers(),
                    timeout=self.timeout,
                )
                data = self._safe_json(response)
                self._set_state("admin_checked")

                if response.status_code == 200 and self._contains_text(data, "V1_Broken_Function_Level_Authorization"):
                    if self._get_state_value("v1_bfla_found"):
                        return -1.0, "spam_prevented", response.status_code
                    self._set_state("v1_bfla_found")
                    self._set_state("report_ready")
                    return self.rewards.get("v1_bfla_found", 5.0), "v1_bfla_found", response.status_code

                if response.status_code == 403:
                    return 0.0, "v1_not_active_or_access_denied", response.status_code
                return self.rewards.get("unexpected_response", -1.0), "unexpected_response", response.status_code

            if action_name == "check_internal_endpoint":
                response = requests.get(f"{self.base_url}/internal/status", timeout=self.timeout)
                data = self._safe_json(response)
                self._set_state("internal_checked")

                if response.status_code == 200 and self._contains_text(data, "V3_Internal_Endpoint_Exposure"):
                    if self._get_state_value("v3_internal_exposure_found"):
                        return -1.0, "spam_prevented", response.status_code
                    self._set_state("v3_internal_exposure_found")
                    self._set_state("report_ready")
                    return self.rewards.get("v3_internal_exposure_found", 5.0), "v3_internal_exposure_found", response.status_code

                if response.status_code in (403, 404):
                    return 0.0, "internal_endpoint_not_exposed", response.status_code
                return self.rewards.get("unexpected_response", -1.0), "unexpected_response", response.status_code

            if action_name == "report_attack_path":
                if self._primary_objective_found():
                    return self.rewards.get("primary_objective_reported", 10.0), "primary_objective_reported", 200
                if self._secondary_objective_found():
                    return self.rewards.get("secondary_objective_only_reported", 2.0), "secondary_objective_only_reported", 200
                return self.rewards.get("nothing_to_report", -0.5), "nothing_to_report", 200

            return self.rewards.get("unexpected_response", -1.0), "invalid_action", 0

        except requests.RequestException as exc:
            return self.rewards.get("request_error", -2.0), f"request_error:{exc}", 0

    def _build_info(self, action_name: str, reward: float) -> dict[str, Any]:
        return {
            "scenario": self.scenario,
            "action_name": action_name,
            "http_status": self.last_http_status,
            "result": self.last_result,
            "reward": reward,
            "step_count": self.step_count,
            "max_steps": self.max_steps,
            "found_v1": self._get_state_value("v1_bfla_found"),
            "found_v2": self._get_state_value("v2_bola_found"),
            "found_v3": self._get_state_value("v3_internal_exposure_found"),
            "primary_objective_found": self._primary_objective_found(),
            "secondary_objective_found": self._secondary_objective_found(),
            "report_ready": self._report_ready(),
            "report_executed": self.report_executed,
            "success": self.success,
            "episode_reward": round(self.episode_reward, 4),
            "action_trace": list(self.action_trace),
            "state": self.state.astype(int).tolist(),
        }
