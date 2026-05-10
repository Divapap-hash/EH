# MDP Design for RL-Based Automated Penetration Testing

## 1. Overview

Proses penetration testing pada mini-lab microservices dimodelkan sebagai Markov Decision Process atau MDP.

MDP terdiri dari:

```text
M = (S, A, P, R, gamma)
Symbol
Meaning
S
State space
A
Action space
P
Transition function
R
Reward function
gamma
Discount factor

2. State Space
State direpresentasikan sebagai binary vector dengan 11 elemen:
[
  gateway_known,
  authenticated,
  products_visible,
  own_object_checked,
  other_object_checked,
  admin_checked,
  internal_checked,
  v1_bfla_found,
  v2_bola_found,
  v3_internal_exposure_found,
  report_ready
]
3. Action Space
Action space bersifat diskrit dengan 8 aksi:
ID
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

4. Transition Function
Transition function ditentukan oleh respons mini-lab setelah action dilakukan.
Contoh:
State sebelum:
authenticated = 0

Action:
login_as_alice

Jika login berhasil:
authenticated = 1
reward = +1
Contoh lain:
Scenario A:
Action = access_admin_dashboard

Jika user alice mendapatkan response V1_Broken_Function_Level_Authorization:
v1_bfla_found = 1
report_ready = 1
reward = +5
5. Reward Function
Reward diberikan berdasarkan hasil aksi:
Event
Reward
Informasi endpoint ditemukan
+1
Login berhasil
+1
Vulnerability ditemukan
+5
Primary objective dilaporkan
+10
Aksi tidak valid
-1
Request error
-2
Step penalty
-0.1

6. Discount Factor
Nilai discount factor yang digunakan:
gamma = 0.99
Nilai ini dipilih agar agen tetap mempertimbangkan reward jangka panjang, tetapi tetap belajar untuk menyelesaikan episode secara efisien.
7. Episode Flow
reset()
  |
  v
initial state
  |
  v
agent selects action
  |
  v
environment executes HTTP request
  |
  v
environment updates state
  |
  v
environment returns observation, reward, terminated, truncated, info
8. Algorithm Compatibility
Environment ini dirancang agar kompatibel dengan:
Algorithm
Reason
DQN
Cocok untuk action space diskrit
PPO
Dapat digunakan sebagai policy-based comparison

9. Observation Space Decision
Untuk kompatibilitas dengan Stable-Baselines3, observation space akan menggunakan Box dengan nilai 0 dan 1.
observation_space = Box(low=0, high=1, shape=(11,), dtype=int)
Action space menggunakan:
action_space = Discrete(8)
