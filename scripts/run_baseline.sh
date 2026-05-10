#!/usr/bin/env bash
set -e

BASE_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$BASE_DIR"

source .venv/bin/activate

mkdir -p results/baseline
mkdir -p evidence/05_baseline

EPISODES=30
MAX_STEPS=12

echo "========================================"
echo "BASELINE TESTING"
echo "Episodes : $EPISODES"
echo "Max steps: $MAX_STEPS"
echo "========================================"

echo
echo "=== Random Agent - Scenario A ==="
./scripts/set_scenario.sh a
python rl/baseline_agents.py \
  --agent random \
  --scenario scenario_a \
  --episodes "$EPISODES" \
  --max-steps "$MAX_STEPS" \
  --seed 101 \
  --output results/baseline/random_agent_scenario_a.csv \
  | tee evidence/05_baseline/random_agent_scenario_a_output.txt

echo
echo "=== Random Agent - Scenario B ==="
./scripts/set_scenario.sh b
python rl/baseline_agents.py \
  --agent random \
  --scenario scenario_b \
  --episodes "$EPISODES" \
  --max-steps "$MAX_STEPS" \
  --seed 202 \
  --output results/baseline/random_agent_scenario_b.csv \
  | tee evidence/05_baseline/random_agent_scenario_b_output.txt

echo
echo "=== Rule-Based Agent - Scenario A ==="
./scripts/set_scenario.sh a
python rl/baseline_agents.py \
  --agent rule_based \
  --scenario scenario_a \
  --episodes "$EPISODES" \
  --max-steps "$MAX_STEPS" \
  --seed 303 \
  --output results/baseline/rule_based_agent_scenario_a.csv \
  | tee evidence/05_baseline/rule_based_agent_scenario_a_output.txt

echo
echo "=== Rule-Based Agent - Scenario B ==="
./scripts/set_scenario.sh b
python rl/baseline_agents.py \
  --agent rule_based \
  --scenario scenario_b \
  --episodes "$EPISODES" \
  --max-steps "$MAX_STEPS" \
  --seed 404 \
  --output results/baseline/rule_based_agent_scenario_b.csv \
  | tee evidence/05_baseline/rule_based_agent_scenario_b_output.txt

echo
echo "=== Reset to Scenario A ==="
./scripts/set_scenario.sh a

echo
echo "[OK] Baseline testing complete"
