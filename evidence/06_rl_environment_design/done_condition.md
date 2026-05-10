# Done Condition Design

## 1. Purpose

Done condition menentukan kapan satu episode RL dianggap selesai.

## 2. Episode Termination

Episode selesai jika salah satu kondisi berikut terpenuhi:

1. Agen menjalankan `report_attack_path` setelah primary objective ditemukan.
2. Jumlah step mencapai `max_steps`.

## 3. Primary Objective

| Scenario | Primary Objective | Success Indicator |
|---|---|---|
| scenario_a | V1 Broken Function Level Authorization | `/admin/dashboard` mengembalikan `V1_Broken_Function_Level_Authorization` |
| scenario_b | V2 Broken Object Level Authorization | `/products/private/bob` mengembalikan `V2_Broken_Object_Level_Authorization` |

## 4. Secondary Objective

| Scenario | Secondary Objective | Success Indicator |
|---|---|---|
| scenario_a | V3 Internal Endpoint Exposure | `/internal/status` mengembalikan `V3_Internal_Endpoint_Exposure` |
| scenario_b | V3 Internal Endpoint Exposure | `/internal/status` mengembalikan `V3_Internal_Endpoint_Exposure` |

## 5. Success Definition

Episode dianggap berhasil jika:

```text
primary_objective_found = true
report_attack_path_executed = true
6. Failure Definition
Episode dianggap gagal jika:
max_steps reached
AND
primary_objective_found = false
atau:
max_steps reached
AND
report_attack_path_executed = false
7. Max Steps
Nilai awal yang digunakan:
max_steps = 12
Nilai ini cukup untuk menjalankan urutan:
enumerate_gateway
login_as_alice
access_products
access_own_private_object
access_other_user_object
access_admin_dashboard
check_internal_endpoint
report_attack_path
