import yaml
from pathlib import Path

DEFAULT_CONFIG_PATH = Path("rl/rl_config.yaml")

def load_config(config_path=DEFAULT_CONFIG_PATH):
    path = Path(config_path)
    if not path.exists():
        return {}
    with path.open("r") as f:
        config = yaml.safe_load(f)
    return config if config else {}

def get_scenario_config(scenario, config_path=DEFAULT_CONFIG_PATH):
    return load_config(config_path).get("scenarios", {}).get(scenario, {})

def get_environment_config(config_path=DEFAULT_CONFIG_PATH):
    return load_config(config_path).get("environment", {})

def get_actions(config_path=DEFAULT_CONFIG_PATH):
    actions = load_config(config_path).get("actions", {})
    return {int(k): str(v) for k, v in actions.items()} if actions else {}

def get_states(config_path=DEFAULT_CONFIG_PATH):
    return load_config(config_path).get("states", [])

def get_rewards(config_path=DEFAULT_CONFIG_PATH):
    config = load_config(config_path)
    rewards = config.get("rewards")
    
    # Fallback yang memastikan TIDAK PERNAH None
    if not rewards:
        return {
            "route_discovered": 1.0,
            "login_success": 1.0,
            "products_visible": 1.0,
            "own_object_access_granted": 1.0,
            "v1_bfla_found": 5.0,
            "v2_bola_found": 5.0,
            "v3_internal_exposure_found": 5.0,
            "primary_objective_reported": 10.0,
            "secondary_objective_only_reported": 2.0,
            "missing_token": -1.0,
            "unexpected_response": -1.0,
            "request_error": -2.0,
            "nothing_to_report": -2.0,
            "step_penalty": -0.1
        }
        
    return {str(k): float(v) for k, v in rewards.items()}
