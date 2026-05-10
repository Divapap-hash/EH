# RL Environment Design Summary

## Project

Otomatisasi Penetration Testing pada Aplikasi Microservices Melalui Pendekatan Reinforcement Learning

## Environment

Environment yang dirancang bernama:

```text
MicroservicePentestEnv
Environment ini akan digunakan untuk melatih agen DQN dan PPO dalam menemukan attack path pada mini-lab microservices.
State
State direpresentasikan sebagai binary vector dengan 11 elemen:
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
Action
Action space bersifat diskrit dengan 8 aksi:
0 enumerate_gateway
1 login_as_alice
2 access_products
3 access_own_private_object
4 access_other_user_object
5 access_admin_dashboard
6 check_internal_endpoint
7 report_attack_path
Reward
Reward diberikan berdasarkan keberhasilan aksi, penemuan vulnerability, dan pelaporan attack path. Vulnerability utama diberi reward positif besar, sedangkan aksi tidak valid atau request error diberi reward negatif.
Done Condition
Episode selesai jika agen menjalankan report_attack_path setelah primary objective ditemukan, atau ketika max_steps tercapai.
Scenarios
Scenario
Primary Objective
Secondary Objective
scenario_a
V1 BFLA
V3 Internal Endpoint Exposure
scenario_b
V2 BOLA
V3 Internal Endpoint Exposure

Algorithms
Environment ini disiapkan untuk:
DQN 
PPO 
Metrics
Metrik evaluasi:
success_rate 
average_reward 
average_steps 
failure_rate 
best_attack_path
