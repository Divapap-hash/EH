# Custom RL Environment Summary

## Environment Name

MicroservicePentestEnv

## Purpose

Environment ini digunakan untuk memodelkan proses penetration testing pada mini-lab microservices sebagai Reinforcement Learning problem.

## Compatibility

Environment mengikuti interface Gymnasium:

```text
reset() -> observation, info
step(action) -> observation, reward, terminated, truncated, info
Environment juga diuji menggunakan stable_baselines3.common.env_checker.check_env.
Observation Space
Observation space berbentuk binary vector:
Box(low=0, high=1, shape=(11,), dtype=float32)
State terdiri dari:
gateway_known
authenticated
products_visible
own_object_checked
other_object_checked
admin_checked
internal_checked
v1_bfla_found
v2_bola_found
v3_internal_exposure_found
report_ready
Action Space
Action space:
Discrete(8)
Daftar action:
0 enumerate_gateway
1 login_as_alice
2 access_products
3 access_own_private_object
4 access_other_user_object
5 access_admin_dashboard
6 check_internal_endpoint
7 report_attack_path
Reward
Reward diberikan untuk:
Route discovery 
Login success 
Product visibility 
Own object access 
Vulnerability discovery 
Attack path reporting 
Penalty diberikan untuk:
Missing token 
Unexpected response 
Request error 
Report without finding 
Termination
Episode terminated jika agen menjalankan report_attack_path setelah primary objective ditemukan.
Episode truncated jika jumlah step mencapai max_steps.
Scenario A Test Result
Deterministic sequence Scenario A membuktikan bahwa environment dapat menemukan:
V1 Broken Function Level Authorization
V3 Internal Endpoint Exposure
Scenario B Test Result
Deterministic sequence Scenario B membuktikan bahwa environment dapat menemukan:
V2 Broken Object Level Authorization
V3 Internal Endpoint Exposure
Evidence
File evidence utama:
scenario_a_sequence_test.csv
scenario_b_sequence_test.csv
scenario_a_random_env_test.csv
scenario_b_random_env_test.csv
test_rl_env_output.txt
