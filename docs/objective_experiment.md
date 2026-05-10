# Experiment Objective

## 1. Main Objective
Penelitian ini bertujuan untuk mengevaluasi kemampuan Reinforcement Learning dalam mengotomatisasi proses penetration testing pada mini-lab microservices.

## 2. Specific Objectives
Tujuan spesifik eksperimen adalah:
1. Merancang mini-lab microservices yang aman, legal, dan terkontrol.
2. Menentukan vulnerability scenario yang relevan dengan keamanan API dan microservices.
3. Memodelkan proses penetration testing sebagai Reinforcement Learning environment.
4. Melatih agen DQN untuk menemukan attack path.
5. Melatih agen PPO untuk menemukan attack path.
6. Membandingkan performa DQN dan PPO terhadap baseline Random Agent dan Rule-Based Agent.
7. Menganalisis attack path yang ditemukan oleh agen.
8. Memberikan rekomendasi mitigasi keamanan berdasarkan temuan eksperimen.

## 3. Baseline Methods
Dua baseline digunakan sebagai pembanding:
| Method | Description |
|---|---|
| Random Agent | Agen memilih aksi secara acak |
| Rule-Based Agent | Agen mengikuti urutan checklist tetap |

## 4. RL Algorithms
Dua algoritma RL yang dibandingkan:
| Algorithm | Type | Reason |
|---|---|---|
| DQN | Value-based | Cocok untuk action space diskrit |
| PPO | Policy-based | Stabil dan umum digunakan pada eksperimen RL |

## 5. Evaluation Metrics
| Metric | Description |
|---|---|
| Success Rate | Persentase episode yang berhasil menemukan objective |
| Average Reward | Rata-rata reward selama evaluasi |
| Average Steps | Rata-rata jumlah langkah sampai objective ditemukan |
| Failure Rate | Persentase episode gagal |
| Objective Found | Vulnerability objective yang berhasil ditemukan |
| Best Attack Path | Urutan aksi terbaik yang ditemukan agen |

## 6. Expected Scientific Contribution
Kontribusi eksperimen ini adalah pengembangan framework ringan untuk menguji pendekatan RL dalam automated penetration testing pada lingkungan microservices. Eksperimen ini menunjukkan bagaimana proses ethical hacking dapat dimodelkan sebagai masalah pengambilan keputusan sekuensial dan dievaluasi secara kuantitatif.
