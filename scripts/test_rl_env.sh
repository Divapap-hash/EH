#!/usr/bin/env bash
set -e

BASE_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$BASE_DIR"
export PYTHONPATH="$BASE_DIR"

source .venv/bin/activate

mkdir -p results/environment_test
mkdir -p evidence/07_custom_rl_environment

echo "========================================"
echo "CUSTOM RL ENVIRONMENT TEST"
echo "========================================"

echo
echo "=== Python Compile Check ==="
python -m py_compile rl/scenario_loader.py
python -m py_compile rl/env_microservices.py
python -m py_compile rl/test_env.py
python -m py_compile rl/test_env_sequence.py
echo "[OK] Python files compiled"

echo
echo "=== Scenario A Setup ==="
./scripts/set_scenario.sh a | tee evidence/07_custom_rl_environment/set_scenario_a_output.txt
echo "[INFO] Menunggu 120 detik agar FastAPI siap merespons..."
sleep 120

echo
echo "=== Scenario A Deterministic Sequence Test ==="
python rl/test_env_sequence.py \
 --scenario scenario_a \
 --output results/environment_test/scenario_a_sequence_test.csv \
 | tee evidence/07_custom_rl_environment/scenario_a_sequence_test_output.txt

echo
echo "=== Scenario A Random Environment Test ==="
python rl/test_env.py \
 --scenario scenario_a \
 --episodes 5 \
 --max-steps 12 \
 --output results/environment_test/scenario_a_random_env_test.csv \
 | tee evidence/07_custom_rl_environment/scenario_a_random_env_test_output.txt

echo
echo "=== Scenario B Setup ==="
./scripts/set_scenario.sh b | tee evidence/07_custom_rl_environment/set_scenario_b_output.txt
echo "[INFO] Menunggu 120 detik agar FastAPI siap merespons..."
sleep 120

echo
echo "=== Scenario B Deterministic Sequence Test ==="
python rl/test_env_sequence.py \
 --scenario scenario_b \
 --output results/environment_test/scenario_b_sequence_test.csv \
 | tee evidence/07_custom_rl_environment/scenario_b_sequence_test_output.txt

echo
echo "=== Scenario B Random Environment Test ==="
python rl/test_env.py \
 --scenario scenario_b \
 --episodes 5 \
 --max-steps 12 \
 --output results/environment_test/scenario_b_random_env_test.csv \
 | tee evidence/07_custom_rl_environment/scenario_b_random_env_test_output.txt

echo
echo "=== Copy CSV Results to Evidence ==="
cp results/environment_test/*.csv evidence/07_custom_rl_environment/

echo
echo "=== Reset to Scenario A ==="
./scripts/set_scenario.sh a | tee evidence/07_custom_rl_environment/final_reset_to_scenario_a.txt

echo
echo "[OK] Custom RL environment test complete"
