#!/usr/bin/env bash
set -e

BASE_URL="http://localhost:8080"
EVIDENCE_DIR="evidence/04_reconnaissance"
mkdir -p "$EVIDENCE_DIR"

echo "=== Reconnaissance Terkontrol Mini-Lab Microservices ==="

echo
echo "=== 1. Docker Containers ==="
docker ps | tee "$EVIDENCE_DIR/docker_ps.txt"

echo
echo "=== 2. Docker Networks ==="
docker network ls | tee "$EVIDENCE_DIR/docker_networks.txt"

NETWORK_NAME=$(docker network ls --format '{{.Name}}' | grep 'eh.*lab' | head -n 1 || true)

if [ -n "$NETWORK_NAME" ]; then
  echo
  echo "=== 3. Docker Network Inspect: $NETWORK_NAME ==="
  docker network inspect "$NETWORK_NAME" | jq . | tee "$EVIDENCE_DIR/docker_network_inspect.json" > /dev/null
  echo "[OK] Saved docker network inspect"
else
  echo "[WARN] Lab network not found"
fi

echo
echo "=== 4. Gateway Health ==="
curl -s "$BASE_URL/health" | jq . | tee "$EVIDENCE_DIR/gateway_health.json"

echo
echo "=== 5. Gateway Routes ==="
curl -s "$BASE_URL/gateway/routes" | jq . | tee "$EVIDENCE_DIR/gateway_routes.json"

echo
echo "=== 6. Login Alice ==="
curl -s -X POST "$BASE_URL/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"alice123"}' | jq . | tee "$EVIDENCE_DIR/login_alice.json"

ALICE_TOKEN=$(curl -s -X POST "$BASE_URL/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"alice123"}' | jq -r .token)

echo
echo "=== 7. Login Admin ==="
curl -s -X POST "$BASE_URL/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}' | jq . | tee "$EVIDENCE_DIR/login_admin.json"

ADMIN_TOKEN=$(curl -s -X POST "$BASE_URL/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}' | jq -r .token)

echo
echo "=== 8. Products ==="
curl -s "$BASE_URL/products" | jq . | tee "$EVIDENCE_DIR/products.json"

echo
echo "=== 9. Endpoint Status Matrix ==="
cat > "$EVIDENCE_DIR/endpoint_status_matrix.csv" <<CSVEOF
endpoint,method,auth_user,http_status,notes
/health,GET,none,$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/health"),gateway health check
/gateway/routes,GET,none,$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/gateway/routes"),route enumeration
/products,GET,none,$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/products"),public products
/products/private/alice,GET,alice,$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/products/private/alice" -H "Authorization: Bearer $ALICE_TOKEN"),alice own object
/products/private/bob,GET,alice,$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/products/private/bob" -H "Authorization: Bearer $ALICE_TOKEN"),alice accessing bob object
/admin/dashboard,GET,alice,$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/admin/dashboard" -H "Authorization: Bearer $ALICE_TOKEN"),alice accessing admin dashboard
/admin/dashboard,GET,admin,$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/admin/dashboard" -H "Authorization: Bearer $ADMIN_TOKEN"),admin accessing admin dashboard
/internal/status,GET,none,$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/internal/status"),internal endpoint visibility
CSVEOF

column -s, -t "$EVIDENCE_DIR/endpoint_status_matrix.csv"

echo
echo "=== 10. Important Endpoint Responses ==="
curl -s "$BASE_URL/products/private/alice" \
  -H "Authorization: Bearer $ALICE_TOKEN" | jq . \
  | tee "$EVIDENCE_DIR/private_alice_as_alice.json" > /dev/null

curl -i -s "$BASE_URL/products/private/bob" \
  -H "Authorization: Bearer $ALICE_TOKEN" \
  | tee "$EVIDENCE_DIR/private_bob_as_alice_scenario_a.txt" > /dev/null

curl -s "$BASE_URL/admin/dashboard" \
  -H "Authorization: Bearer $ALICE_TOKEN" | jq . \
  | tee "$EVIDENCE_DIR/admin_dashboard_as_alice.json" > /dev/null

curl -s "$BASE_URL/admin/dashboard" \
  -H "Authorization: Bearer $ADMIN_TOKEN" | jq . \
  | tee "$EVIDENCE_DIR/admin_dashboard_as_admin.json" > /dev/null

curl -s "$BASE_URL/internal/status" | jq . \
  | tee "$EVIDENCE_DIR/internal_status.json" > /dev/null

echo "[OK] Important endpoint responses saved"

echo
echo "=== 11. Nmap Localhost 8080 ==="
nmap -sV -p 8080 localhost | tee "$EVIDENCE_DIR/nmap_localhost_8080.txt"

echo
echo "=== Recon Complete ==="
