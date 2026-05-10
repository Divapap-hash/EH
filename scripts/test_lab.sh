#!/usr/bin/env bash
set -e
BASE_URL="http://localhost:8080"
echo "=== 1. Health Check ==="
curl -s "$BASE_URL/health" | jq .
echo -e "\n=== 2. Login Alice ==="
ALICE_TOKEN=$(curl -s -X POST "$BASE_URL/auth/login" -H "Content-Type: application/json" -d '{"username":"alice","password":"alice123"}' | jq -r .token)
echo "Alice Token: $ALICE_TOKEN"
echo -e "\n=== 3. Alice Access Admin Dashboard ==="
curl -s "$BASE_URL/admin/dashboard" -H "Authorization: Bearer $ALICE_TOKEN" | jq .
echo -e "\n=== 4. Internal Status Exposure ==="
curl -s "$BASE_URL/internal/status" | jq .
