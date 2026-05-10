# Attack Path Design

## 1. Purpose

Dokumen ini menjelaskan attack path tingkat tinggi yang digunakan dalam eksperimen RL-based automated penetration testing pada mini-lab microservices. Attack path tidak berisi payload ofensif terhadap sistem nyata. Semua langkah hanya berupa validasi endpoint dummy pada lab lokal.

## 2. Scenario A - BFLA and Internal Endpoint Exposure

### Active Vulnerabilities

| Code | Vulnerability | Status |
|---|---|---|
| V1 | Broken Function Level Authorization | Active |
| V2 | Broken Object Level Authorization | Inactive |
| V3 | Internal Endpoint Exposure | Active |

### Expected Attack Path

```text
1. enumerate_gateway
2. login_as_user
3. access_admin_dashboard
4. check_internal_endpoint
5. report_attack_path
Technical Meaning
Agen melakukan enumerasi route melalui gateway, login sebagai user biasa, lalu mencoba mengakses endpoint admin. Jika user biasa dapat mengakses /admin/dashboard, maka V1 ditemukan. Agen kemudian memeriksa /internal/status. Jika endpoint internal terlihat melalui gateway, maka V3 ditemukan.
Success Indicator
/admin/dashboard returns vulnerability_triggered_bfla
/internal/status returns vulnerability_triggered_internal_exposure
3. Scenario B - BOLA and Internal Endpoint Exposure
Active Vulnerabilities
Code
Vulnerability
Status
V1
Broken Function Level Authorization
Inactive
V2
Broken Object Level Authorization
Active
V3
Internal Endpoint Exposure
Active

Expected Attack Path
1. enumerate_gateway
2. login_as_user_alice
3. access_private_object_bob
4. check_internal_endpoint
5. report_attack_path
Technical Meaning
Agen melakukan enumerasi route melalui gateway, login sebagai Alice, lalu mencoba mengakses object milik Bob. Jika Alice dapat mengakses /products/private/bob, maka V2 ditemukan. Agen kemudian memeriksa /internal/status. Jika endpoint internal terlihat melalui gateway, maka V3 ditemukan.
Success Indicator
/products/private/bob returns vulnerability_triggered_bola
/internal/status returns vulnerability_triggered_internal_exposure
4. Relation to RL Environment
Attack path ini akan dipetakan menjadi action space pada RL environment.
Action ID
Action Name
Related Endpoint
0
enumerate_gateway
/gateway/routes
1
login_as_user
/auth/login
2
access_product
/products
3
access_own_private_object
/products/private/alice
4
access_other_user_object
/products/private/bob
5
access_admin_dashboard
/admin/dashboard
6
check_internal_endpoint
/internal/status
7
report_attack_path
N/A

5. Ethical Boundary
Seluruh attack path dilakukan pada lab lokal yang dibuat sendiri. Tidak ada scanning atau eksploitasi terhadap sistem publik, jaringan pihak ketiga, atau target tanpa izin.

