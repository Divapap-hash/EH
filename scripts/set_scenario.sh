#!/usr/bin/env bash
set -e
SCENARIO="$1"
if [ "$SCENARIO" = "a" ] || [ "$SCENARIO" = "scenario_a" ]; then
  cat > .env <<'ENVEOF'
SCENARIO_NAME=scenario_a
BFLA_ENABLED=true
BOLA_ENABLED=false
INTERNAL_EXPOSURE_ENABLED=true
ENVEOF
  echo "[OK] Scenario A aktif: V1=true, V2=false, V3=true"
elif [ "$SCENARIO" = "b" ] || [ "$SCENARIO" = "scenario_b" ]; then
  cat > .env <<'ENVEOF'
SCENARIO_NAME=scenario_b
BFLA_ENABLED=false
BOLA_ENABLED=true
INTERNAL_EXPOSURE_ENABLED=true
ENVEOF
  echo "[OK] Scenario B aktif: V1=false, V2=true, V3=true"
fi
echo "[INFO] Recreating containers..."
docker compose up -d --build --force-recreate
echo "[INFO] Waiting 5 seconds for services to boot..."
sleep 5
