# Experiment Comparison Summary

## Purpose

Tahap ini membandingkan performa Random Agent, Rule-Based Agent, DQN, dan PPO pada dua skenario vulnerability microservices.

## Compared Methods

| Method | Type | Description |
|---|---|---|
| Random Agent | Baseline | Memilih aksi secara acak |
| Rule-Based Agent | Baseline | Mengikuti checklist tetap |
| DQN | Reinforcement Learning | Value-based RL algorithm untuk action space diskrit |
| PPO | Reinforcement Learning | Policy-based RL algorithm sebagai pembanding |

## Metrics

| Metric | Meaning |
|---|---|
| success_rate | Rasio episode yang berhasil menemukan dan melaporkan primary objective |
| failure_rate | Rasio episode gagal |
| average_reward | Rata-rata reward per episode |
| average_steps | Rata-rata jumlah langkah per episode |
| v1_found_rate | Rasio episode yang menemukan Broken Function Level Authorization |
| v2_found_rate | Rasio episode yang menemukan Broken Object Level Authorization |
| v3_found_rate | Rasio episode yang menemukan Internal Endpoint Exposure |

## Main Comparison Table

| Scenario | Method | Type | Success Rate | Failure Rate | Avg Reward | Avg Steps | Notes |
|---|---|---|---:|---:|---:|---:|---|
| Scenario A | Random Agent | Baseline | 0.1333 | 0.8667 | -10.4 | 11.4 | baseline |
| Scenario A | Rule-Based Agent | Baseline | 0.2333 | 0.7667 | -12.5 | 10.6 | baseline |
| Scenario A | DQN | Reinforcement Learning | 1.0 | 0.0 | 23.3 | 7.0 | rl |
| Scenario A | PPO | Reinforcement Learning | 1.0 | 0.0 | 23.3 | 7.0 | rl |
| Scenario B | Random Agent | Baseline | 0.1667 | 0.8333 | -8.2 | 11.5 | baseline |
| Scenario B | Rule-Based Agent | Baseline | 0.1667 | 0.8333 | -15.1667 | 10.8333 | baseline |
| Scenario B | DQN | Reinforcement Learning | 1.0 | 0.0 | 23.3 | 7.0 | rl |
| Scenario B | PPO | Reinforcement Learning | 1.0 | 0.0 | 23.3 | 7.0 | rl |

## Winner Summary

| Scenario | Best Success Rate | Best Avg Reward | Best Avg Steps |
|---|---|---|---|
| Scenario A | DQN (1.0) | DQN (23.3) | DQN (7.0) |
| Scenario B | DQN (1.0) | DQN (23.3) | DQN (7.0) |

## Interpretation Guide

Metode terbaik secara umum adalah metode yang memiliki success_rate tinggi, average_reward tinggi, dan average_steps rendah.

Jika RL memiliki success_rate lebih tinggi dibanding Random Agent, maka agen berhasil belajar strategi yang lebih baik daripada eksplorasi acak.

Jika RL memiliki average_steps lebih rendah dibanding Rule-Based Agent, maka agen tidak hanya berhasil, tetapi juga lebih efisien daripada checklist statis.

Jika Rule-Based Agent lebih stabil daripada RL, hasil tersebut masih valid dan dapat dijelaskan sebagai dampak dari training timesteps yang terbatas, reward sparsity, atau kebutuhan reward shaping tambahan.

## Research-Level Contribution

Perbandingan ini menunjukkan bahwa proyek tidak hanya melakukan vulnerability testing, tetapi juga melakukan algorithm comparison dan experimental evaluation. Hal ini mendukung kategori Research-Level Ethical Hacking.
