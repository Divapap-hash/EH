# Evaluation Metrics Design

## 1. Purpose

Metrik evaluasi digunakan untuk membandingkan performa Random Agent, Rule-Based Agent, DQN, dan PPO.

## 2. Main Metrics

| Metric | Formula / Meaning |
|---|---|
| success_rate | successful_episodes / total_episodes |
| average_reward | total_reward / total_episodes |
| average_steps | total_steps / total_episodes |
| failure_rate | failed_episodes / total_episodes |
| v1_found_rate | episode_with_v1_found / total_episodes |
| v2_found_rate | episode_with_v2_found / total_episodes |
| v3_found_rate | episode_with_v3_found / total_episodes |

## 3. Success Rate

Success rate menunjukkan seberapa sering agen berhasil menemukan dan melaporkan primary objective.

```text
success_rate = number_of_successful_episodes / total_episodes
4. Average Reward
Average reward menunjukkan kualitas strategi agen berdasarkan reward yang dikumpulkan.
average_reward = sum(episode_rewards) / total_episodes
5. Average Steps
Average steps menunjukkan efisiensi agen.
average_steps = sum(episode_steps) / total_episodes
Semakin kecil average steps dengan success rate tinggi, semakin efisien strategi agen.
6. Failure Rate
Failure rate menunjukkan episode yang gagal menemukan objective atau gagal melaporkan attack path.
failure_rate = failed_episodes / total_episodes
7. Best Attack Path
Best attack path adalah urutan action dengan reward tertinggi atau langkah paling efisien yang berhasil menemukan objective.
Contoh Scenario A:
enumerate_gateway
login_as_alice
access_admin_dashboard
report_attack_path
Contoh Scenario B:
enumerate_gateway
login_as_alice
access_other_user_object
report_attack_path
8. Comparison Table Format
Method
Scenario
Success Rate
Average Reward
Average Steps
Notes
Random Agent
A
...
...
...
baseline
Rule-Based Agent
A
...
...
...
checklist
DQN
A
...
...
...
RL
PPO
A
...
...
...
RL
Random Agent
B
...
...
...
baseline
Rule-Based Agent
B
...
...
...
checklist
DQN
B
...
...
...
RL
PPO
B
...
...
...
RL
EOF











