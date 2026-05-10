# RL Environment Specification

## 1. Environment Name

```text
MicroservicePentestEnv
2. Purpose
Environment ini digunakan untuk melatih dan mengevaluasi agen Reinforcement Learning dalam menemukan attack path pada mini-lab microservices.
3. Base URL
http://localhost:8080
4. Supported Scenarios
Scenario
Description
scenario_a
V1 BFLA active, V2 BOLA inactive, V3 Internal Exposure active
scenario_b
V1 BFLA inactive, V2 BOLA active, V3 Internal Exposure active

5. Observation Space
Observation berbentuk vector binary 11 elemen:
shape = (11,)
value = 0 or 1
State order:
Index
State
0
gateway_known
1
authenticated
2
products_visible
3
own_object_checked
4
other_object_checked
5
admin_checked
6
internal_checked
7
v1_bfla_found
8
v2_bola_found
9
v3_internal_exposure_found
10
report_ready

6. Action Space
Action space berbentuk diskrit:
Discrete(8)
Action ID
Action
0
enumerate_gateway
1
login_as_alice
2
access_products
3
access_own_private_object
4
access_other_user_object
5
access_admin_dashboard
6
check_internal_endpoint
7
report_attack_path

7. Reward Rules
Condition
Reward
route discovered
+1
login success
+1
products visible
+1
own object access granted
+1
V1 found
+5
V2 found
+5
V3 found
+5
primary objective reported
+10
secondary objective only reported
+2
missing token
-1
unexpected response
-1
request error
-2
nothing to report
-2
step penalty
-0.1

8. Termination
Episode terminated jika:
report_attack_path executed after primary objective found
Episode truncated jika:
step_count >= max_steps
9. Max Steps
Default:
max_steps = 12
10. Info Dictionary
Setiap step akan mengembalikan info:
{
  "scenario": "scenario_a",
  "action_name": "access_admin_dashboard",
  "http_status": 200,
  "result": "v1_bfla_found",
  "found_v1": true,
  "found_v2": false,
  "found_v3": false,
  "step_count": 4
}
11. Evaluation Metrics
Metrik evaluasi:
success_rate 
average_reward 
average_steps 
failure_rate 
v1_found_rate 
v2_found_rate 
v3_found_rate 
best_attack_path 
12. Implementation Files for Next Stage
Pada Tahap 7, environment akan diimplementasikan ke file:
rl/env_microservices.py
rl/test_env.py
rl/scenario_loader.py
rl/rl_config.yaml
