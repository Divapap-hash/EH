#!/usr/bin/env bash

set -e

BASE_URL="http://localhost:8080"
EVIDENCE_DIR="evidence/03_vulnerability_scenario"
mkdir -p "$EVIDENCE_DIR"

pass() {
  echo "[PASS] $1"
}

fail() {
  echo "[FAIL] $1"
  exit 1
}

get_alice_token() {
  curl -s -X POST "$BASE_URL/auth/login" \
    -H "Content-Type: application/json" \
    -d '{"username":"alice","password":"alice123"}' | jq -r .token
}

echo "========================================"
echo "VALIDATING SCENARIO A"
echo "========================================"

./scripts/set_scenario.sh a > "$EVIDENCE_DIR/scenario_a_set_output.txt"

curl -s "$BASE_URL/health" | jq . > "$EVIDENCE_DIR/scenario_a_health.json"
curl -s "$BASE_URL/gateway/routes" | jq . > "$EVIDENCE_DIR/scenario_a_routes.json"

ALICE_TOKEN=$(get_alice_token)
echo "$ALICE_TOKEN" > "$EVIDENCE_DIR/scenario_a_alice_token.txt"

ADMIN_BODY=$(curl -s "$BASE_URL/admin/dashboard" \
  -H "Authorization: Bearer $ALICE_TOKEN")

echo "$ADMIN_BODY" | jq . > "$EVIDENCE_DIR/scenario_a_admin_dashboard_as_alice.json"

if echo "$ADMIN_BODY" | grep -q "V1_Broken_Function_Level_Authorization"; then
  pass "Scenario A: V1 BFLA active"
else
  fail "Scenario A: V1 BFLA not detected"
fi

INTERNAL_BODY=$(curl -s "$BASE_URL/internal/status")
echo "$INTERNAL_BODY" | jq . > "$EVIDENCE_DIR/scenario_a_internal_status.json"

if echo "$INTERNAL_BODY" | grep -q "V3_Internal_Endpoint_Exposure"; then
  pass "Scenario A: V3 Internal Exposure active"
else
  fail "Scenario A: V3 Internal Exposure not detected"
fi

BOLA_STATUS=$(curl -s -o "$EVIDENCE_DIR/scenario_a_bob_private_as_alice.json" \
  -w "%{http_code}" \
  "$BASE_URL/products/private/bob" \
  -H "Authorization: Bearer $ALICE_TOKEN")

if [ "$BOLA_STATUS" = "403" ]; then
  pass "Scenario A: V2 BOLA inactive"
else
  fail "Scenario A: V2 BOLA should be inactive but returned HTTP $BOLA_STATUS"
fi

echo
echo "========================================"
echo "VALIDATING SCENARIO B"
echo "========================================"

./scripts/set_scenario.sh b > "$EVIDENCE_DIR/scenario_b_set_output.txt"

curl -s "$BASE_URL/health" | jq . > "$EVIDENCE_DIR/scenario_b_health.json"
curl -s "$BASE_URL/gateway/routes" | jq . > "$EVIDENCE_DIR/scenario_b_routes.json"

ALICE_TOKEN=$(get_alice_token)
echo "$ALICE_TOKEN" > "$EVIDENCE_DIR/scenario_b_alice_token.txt"

ADMIN_STATUS=$(curl -s -o "$EVIDENCE_DIR/scenario_b_admin_dashboard_as_alice.json" \
  -w "%{http_code}" \
  "$BASE_URL/admin/dashboard" \
  -H "Authorization: Bearer $ALICE_TOKEN")

if [ "$ADMIN_STATUS" = "403" ]; then
  pass "Scenario B: V1 BFLA inactive"
else
  fail "Scenario B: V1 BFLA should be inactive but returned HTTP $ADMIN_STATUS"
fi

BOLA_BODY=$(curl -s "$BASE_URL/products/private/bob" \
  -H "Authorization: Bearer $ALICE_TOKEN")

echo "$BOLA_BODY" | jq . > "$EVIDENCE_DIR/scenario_b_bob_private_as_alice.json"

if echo "$BOLA_BODY" | grep -q "V2_Broken_Object_Level_Authorization"; then
  pass "Scenario B: V2 BOLA active"
else
  fail "Scenario B: V2 BOLA not detected"
fi

INTERNAL_BODY=$(curl -s "$BASE_URL/internal/status")
echo "$INTERNAL_BODY" | jq . > "$EVIDENCE_DIR/scenario_b_internal_status.json"

if echo "$INTERNAL_BODY" | grep -q "V3_Internal_Endpoint_Exposure"; then
  pass "Scenario B: V3 Internal Exposure active"
else
  fail "Scenario B: V3 Internal Exposure not detected"
fi

echo
echo "========================================"
echo "VALIDATION COMPLETE"
echo "========================================"
echo "[OK] Scenario A and Scenario B match the vulnerability design"

./scripts/set_scenario.sh a > "$EVIDENCE_DIR/final_reset_to_scenario_a.txt"
