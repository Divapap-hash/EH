# Evidence Tahap 2 - Implementasi Mini-Lab Microservices

Folder ini berisi bukti implementasi mini-lab microservices untuk eksperimen RL-based automated penetration testing.

## Service

| Service | Description |
|---|---|
| gateway-service | Entry point utama pada port 8080 |
| auth-service | Login dummy dan token sederhana |
| product-service | Produk publik dan private object |
| admin-service | Dashboard admin dan internal endpoint |

## Scenario

### Scenario A

| Vulnerability | Status |
|---|---|
| V1 Broken Function Level Authorization | active |
| V2 Broken Object Level Authorization | inactive |
| V3 Internal Endpoint Exposure | active |

### Scenario B

| Vulnerability | Status |
|---|---|
| V1 Broken Function Level Authorization | inactive |
| V2 Broken Object Level Authorization | active |
| V3 Internal Endpoint Exposure | active |

## Evidence Files

| File | Description |
|---|---|
| docker_ps.txt | Bukti container berjalan |
| docker_compose_logs.txt | Log Docker Compose |
| healthcheck.json | Hasil health check gateway |
| gateway_routes.json | Daftar route gateway |
| login_alice.json | Hasil login user alice |
| products.json | Hasil akses produk publik |
| scenario_a_v1_bfla.json | Bukti V1 aktif pada Scenario A |
| scenario_a_v3_internal_exposure.json | Bukti V3 aktif pada Scenario A |
| scenario_a_v2_bola_inactive.txt | Bukti V2 tidak aktif pada Scenario A |
| test_lab_output.txt | Output test endpoint otomatis |
| scenario_b_test_output.txt | Output test Scenario B |
