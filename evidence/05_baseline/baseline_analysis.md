# Baseline Testing Analysis

## Purpose

Baseline testing dilakukan untuk menyediakan pembanding sebelum agen Reinforcement Learning, yaitu DQN dan PPO, dilatih. Dua baseline digunakan:

1. Random Agent
2. Rule-Based Agent

## Random Agent

Random Agent memilih aksi secara acak dari action space. Agen ini merepresentasikan pendekatan tanpa pembelajaran dan tanpa strategi. Hasil Random Agent digunakan untuk melihat performa minimum ketika agen tidak memiliki pengetahuan urutan pengujian.

## Rule-Based Agent

Rule-Based Agent mengikuti checklist tetap:

```text
enumerate_gateway
login_as_alice
access_products
access_own_private_object
access_other_user_object
access_admin_dashboard
check_internal_endpoint
report_attack_path
Agen ini merepresentasikan pendekatan manual sederhana yang mengikuti urutan pengujian statis.
Scenario A
Pada Scenario A, vulnerability utama adalah:
V1 - Broken Function Level Authorization
V3 - Internal Endpoint Exposure
Primary success ditentukan ketika agen menemukan V1, yaitu user biasa dapat mengakses endpoint admin.
Scenario B
Pada Scenario B, vulnerability utama adalah:
V2 - Broken Object Level Authorization
V3 - Internal Endpoint Exposure
Primary success ditentukan ketika agen menemukan V2, yaitu Alice dapat mengakses object milik Bob.
Metrics
Metric
Meaning
success_rate
Persentase episode yang menemukan primary objective
average_reward
Rata-rata reward per episode
average_steps
Rata-rata jumlah langkah per episode
v1_found_rate
Persentase episode yang menemukan V1
v2_found_rate
Persentase episode yang menemukan V2
v3_found_rate
Persentase episode yang menemukan V3

Expected Interpretation
Random Agent biasanya memiliki performa tidak stabil karena pemilihan aksi acak. Rule-Based Agent seharusnya lebih konsisten karena mengikuti urutan pengujian yang sudah dirancang. Pada tahap berikutnya, DQN dan PPO akan dibandingkan terhadap dua baseline ini.
