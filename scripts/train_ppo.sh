#!/usr/bin/env bash
set -e

BASE_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$BASE_DIR"

# INI BARIS YANG PENTING UNTUK MEMPERBAIKI ERROR
export PYTHONPATH="$BASE_DIR"

source .venv/bin/activate

mkdir -p models/ppo
mkdir -p results/ppo
mkdir -p evidence/09_ppo
mkdir -p logs/ppo

TIMESTEPS="${PPO_TIMESTEPS:-10000}"
EVAL_EPISODES="${PPO_EVAL_EPISODES:-30}"
MAX_STEPS=12

echo "========================================"
echo "PPO TRAINING PIPELINE"
echo "========================================"
echo "Timesteps     : $TIMESTEPS"
echo "Eval episodes : $EVAL_EPISODES"
echo "Max steps     : $MAX_STEPS"
echo "========================================"

echo
echo "=== Python Compile Check ==="
python -m py_compile rl/env_microservices.py
python -m py_compile rl/train_ppo.py
python -m py_compile rl/evaluate_ppo.py
echo "[OK] Python files compiled"

echo
echo "========================================"
echo "TRAIN PPO - SCENARIO A"
echo "========================================"
./scripts/set_scenario.sh a | tee evidence/09_ppo/set_scenario_a_output.txt

python rl/train_ppo.py \
 --scenario scenario_a \
 --timesteps "$TIMESTEPS" \
 --max-steps "$MAX_STEPS" \
 --seed 901 \
 --model-output models/ppo/ppo_scenario_a.zip \
 --training-csv results/ppo/ppo_training_rewards_scenario_a.csv \
 --reward-curve results/ppo/ppo_reward_curve_scenario_a.png \
 --metadata-output results/ppo/ppo_metadata_scenario_a.json \
 --log-dir logs/ppo/scenario_a \
 | tee evidence/09_ppo/ppo_training_scenario_a_output.txt

python rl/evaluate_ppo.py \
 --scenario scenario_a \
 --model-path models/ppo/ppo_scenario_a.zip \
 --episodes "$EVAL_EPISODES" \
 --max-steps "$MAX_STEPS" \
 --seed 1901 \
 --output results/ppo/ppo_evaluation_scenario_a.csv \
 --best-attack-path-output results/ppo/ppo_best_attack_path_scenario_a.txt \
 | tee evidence/09_ppo/ppo_evaluation_scenario_a_output.txt

echo
echo "========================================"
echo "TRAIN PPO - SCENARIO B"
echo "========================================"
./scripts/set_scenario.sh b | tee evidence/09_ppo/set_scenario_b_output.txt

python rl/train_ppo.py \
 --scenario scenario_b \
 --timesteps "$TIMESTEPS" \
 --max-steps "$MAX_STEPS" \
 --seed 902 \
 --model-output models/ppo/ppo_scenario_b.zip \
 --training-csv results/ppo/ppo_training_rewards_scenario_b.csv \
 --reward-curve results/ppo/ppo_reward_curve_scenario_b.png \
 --metadata-output results/ppo/ppo_metadata_scenario_b.json \
 --log-dir logs/ppo/scenario_b \
 | tee evidence/09_ppo/ppo_training_scenario_b_output.txt

python rl/evaluate_ppo.py \
 --scenario scenario_b \
 --model-path models/ppo/ppo_scenario_b.zip \
 --episodes "$EVAL_EPISODES" \
 --max-steps "$MAX_STEPS" \
 --seed 1902 \
 --output results/ppo/ppo_evaluation_scenario_b.csv \
 --best-attack-path-output results/ppo/ppo_best_attack_path_scenario_b.txt \
 | tee evidence/09_ppo/ppo_evaluation_scenario_b_output.txt

echo
echo "=== Reset to Scenario A ==="
./scripts/set_scenario.sh a | tee evidence/09_ppo/final_reset_to_scenario_a.txt

echo
echo "=== Copy Results to Evidence ==="
cp models/ppo/*.zip evidence/09_ppo/ 2>/dev/null || true
cp results/ppo/*.csv evidence/09_ppo/ 2>/dev/null || true
cp results/ppo/*.png evidence/09_ppo/ 2>/dev/null || true
cp results/ppo/*.txt evidence/09_ppo/ 2>/dev/null || true
cp results/ppo/*.json evidence/09_ppo/ 2>/dev/null || true

echo
