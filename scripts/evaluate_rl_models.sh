#!/usr/bin/env bash
set -e

BASE_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$BASE_DIR"

# INI DIA OBATNYA AGAR MODULE 'rl' TERBACA:
export PYTHONPATH="$BASE_DIR"

source .venv/bin/activate

mkdir -p results/evaluation/best_attack_paths
mkdir -p evidence/10_rl_evaluation

EVAL_EPISODES="${RL_EVAL_EPISODES:-50}"
MAX_STEPS=12

echo "========================================"
echo "FINAL RL EVALUATION PIPELINE"
echo "========================================"
echo "Evaluation episodes : $EVAL_EPISODES"
echo "Max steps : $MAX_STEPS"
echo "========================================"

echo
echo "=== Python Compile Check ==="
python -m py_compile rl/env_microservices.py
python -m py_compile rl/evaluate_rl_models.py
echo "[OK] Python files compiled"

echo
echo "========================================"
echo "DQN EVALUATION - SCENARIO A"
echo "========================================"
./scripts/set_scenario.sh a | tee evidence/10_rl_evaluation/set_scenario_a_for_dqn.txt

python rl/evaluate_rl_models.py \
 --algorithm DQN \
 --scenario scenario_a \
 --model-path models/dqn/dqn_scenario_a.zip \
 --episodes "$EVAL_EPISODES" \
 --max-steps "$MAX_STEPS" \
 --seed 3101 \
 --output-csv results/evaluation/dqn_evaluation_scenario_a.csv \
 --best-attack-path-output results/evaluation/best_attack_paths/dqn_best_attack_path_scenario_a.txt \
 | tee evidence/10_rl_evaluation/dqn_evaluation_scenario_a_output.txt

echo
echo "========================================"
echo "DQN EVALUATION - SCENARIO B"
echo "========================================"
./scripts/set_scenario.sh b | tee evidence/10_rl_evaluation/set_scenario_b_for_dqn.txt

python rl/evaluate_rl_models.py \
 --algorithm DQN \
 --scenario scenario_b \
 --model-path models/dqn/dqn_scenario_b.zip \
 --episodes "$EVAL_EPISODES" \
 --max-steps "$MAX_STEPS" \
 --seed 3102 \
 --output-csv results/evaluation/dqn_evaluation_scenario_b.csv \
 --best-attack-path-output results/evaluation/best_attack_paths/dqn_best_attack_path_scenario_b.txt \
 | tee evidence/10_rl_evaluation/dqn_evaluation_scenario_b_output.txt

echo
echo "========================================"
echo "PPO EVALUATION - SCENARIO A"
echo "========================================"
./scripts/set_scenario.sh a | tee evidence/10_rl_evaluation/set_scenario_a_for_ppo.txt

python rl/evaluate_rl_models.py \
 --algorithm PPO \
 --scenario scenario_a \
 --model-path models/ppo/ppo_scenario_a.zip \
 --episodes "$EVAL_EPISODES" \
 --max-steps "$MAX_STEPS" \
 --seed 3201 \
 --output-csv results/evaluation/ppo_evaluation_scenario_a.csv \
 --best-attack-path-output results/evaluation/best_attack_paths/ppo_best_attack_path_scenario_a.txt \
 | tee evidence/10_rl_evaluation/ppo_evaluation_scenario_a_output.txt

echo
echo "========================================"
echo "PPO EVALUATION - SCENARIO B"
echo "========================================"
./scripts/set_scenario.sh b | tee evidence/10_rl_evaluation/set_scenario_b_for_ppo.txt

python rl/evaluate_rl_models.py \
 --algorithm PPO \
 --scenario scenario_b \
 --model-path models/ppo/ppo_scenario_b.zip \
 --episodes "$EVAL_EPISODES" \
 --max-steps "$MAX_STEPS" \
 --seed 3202 \
 --output-csv results/evaluation/ppo_evaluation_scenario_b.csv \
 --best-attack-path-output results/evaluation/best_attack_paths/ppo_best_attack_path_scenario_b.txt \
 | tee evidence/10_rl_evaluation/ppo_evaluation_scenario_b_output.txt

echo
echo "=== Reset to Scenario A ==="
./scripts/set_scenario.sh a | tee evidence/10_rl_evaluation/final_reset_to_scenario_a.txt

echo
echo "=== Copy Evaluation CSV and Best Paths to Evidence ==="
cp results/evaluation/*.csv evidence/10_rl_evaluation/
cp results/evaluation/best_attack_paths/*.txt evidence/10_rl_evaluation/

echo
