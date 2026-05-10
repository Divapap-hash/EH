#!/usr/bin/env bash
set -e

BASE_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$BASE_DIR"
export PYTHONPATH="$BASE_DIR"

source .venv/bin/activate

mkdir -p models/dqn
mkdir -p results/dqn
mkdir -p evidence/08_dqn
mkdir -p logs/dqn

TIMESTEPS="${DQN_TIMESTEPS:-5000}"
EVAL_EPISODES="${DQN_EVAL_EPISODES:-30}"
MAX_STEPS=12

echo "========================================"
echo "DQN TRAINING PIPELINE"
echo "========================================"
echo "Timesteps : $TIMESTEPS"
echo "Eval episodes : $EVAL_EPISODES"
echo "Max steps : $MAX_STEPS"
echo "========================================"

echo
echo "=== Python Compile Check ==="
python -m py_compile rl/env_microservices.py
python -m py_compile rl/train_dqn.py
python -m py_compile rl/evaluate_dqn.py
echo "[OK] Python files compiled"

echo
echo "========================================"
echo "TRAIN DQN - SCENARIO A"
echo "========================================"
./scripts/set_scenario.sh a | tee evidence/08_dqn/set_scenario_a_output.txt

# PERUBAHAN PENTING DI SINI:
# exploration-fraction naik dari 0.35 ke 0.8 (eksplorasi 80% waktu)
# exploration-final-eps naik dari 0.05 ke 0.2 (20% peluang acak di akhir)

python rl/train_dqn.py \
 --scenario scenario_a \
 --timesteps "$TIMESTEPS" \
 --max-steps "$MAX_STEPS" \
 --seed 801 \
 --learning-rate 0.001 \
 --buffer-size 10000 \
 --learning-starts 500 \
 --batch-size 64 \
 --gamma 0.99 \
 --train-freq 1 \
 --target-update-interval 500 \
 --exploration-fraction 0.8 \
 --exploration-final-eps 0.2 \
 --model-output models/dqn/dqn_scenario_a.zip \
 --training-csv results/dqn/dqn_training_rewards_scenario_a.csv \
 --reward-curve results/dqn/dqn_reward_curve_scenario_a.png \
 --metadata-output results/dqn/dqn_metadata_scenario_a.json \
 --log-dir logs/dqn/scenario_a \
 | tee evidence/08_dqn/dqn_training_scenario_a_output.txt

python rl/evaluate_dqn.py \
 --scenario scenario_a \
 --model-path models/dqn/dqn_scenario_a.zip \
 --episodes "$EVAL_EPISODES" \
 --max-steps "$MAX_STEPS" \
 --seed 1801 \
 --output results/dqn/dqn_evaluation_scenario_a.csv \
 --best-attack-path-output results/dqn/dqn_best_attack_path_scenario_a.txt \
 | tee evidence/08_dqn/dqn_evaluation_scenario_a_output.txt

echo
echo "========================================"
echo "TRAIN DQN - SCENARIO B"
echo "========================================"
./scripts/set_scenario.sh b | tee evidence/08_dqn/set_scenario_b_output.txt

python rl/train_dqn.py \
 --scenario scenario_b \
 --timesteps "$TIMESTEPS" \
 --max-steps "$MAX_STEPS" \
 --seed 802 \
 --learning-rate 0.001 \
 --buffer-size 10000 \
 --learning-starts 500 \
 --batch-size 64 \
 --gamma 0.99 \
 --train-freq 1 \
 --target-update-interval 500 \
 --exploration-fraction 0.8 \
 --exploration-final-eps 0.2 \
 --model-output models/dqn/dqn_scenario_b.zip \
 --training-csv results/dqn/dqn_training_rewards_scenario_b.csv \
 --reward-curve results/dqn/dqn_reward_curve_scenario_b.png \
 --metadata-output results/dqn/dqn_metadata_scenario_b.json \
 --log-dir logs/dqn/scenario_b \
 | tee evidence/08_dqn/dqn_training_scenario_b_output.txt

python rl/evaluate_dqn.py \
 --scenario scenario_b \
 --model-path models/dqn/dqn_scenario_b.zip \
 --episodes "$EVAL_EPISODES" \
 --max-steps "$MAX_STEPS" \
 --seed 1802 \
 --output results/dqn/dqn_evaluation_scenario_b.csv \
 --best-attack-path-output results/dqn/dqn_best_attack_path_scenario_b.txt \
 | tee evidence/08_dqn/dqn_evaluation_scenario_b_output.txt

echo
echo "=== Reset to Scenario A ==="
./scripts/set_scenario.sh a | tee evidence/08_dqn/final_reset_to_scenario_a.txt

echo
echo "=== Copy Results to Evidence ==="
cp models/dqn/*.zip evidence/08_dqn/ 2>/dev/null || true
cp results/dqn/*.csv evidence/08_dqn/ 2>/dev/null || true
cp results/dqn/*.png evidence/08_dqn/ 2>/dev/null || true
cp results/dqn/*.txt evidence/08_dqn/ 2>/dev/null || true
cp results/dqn/*.json evidence/08_dqn/ 2>/dev/null || true

echo
