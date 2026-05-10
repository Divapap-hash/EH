# Discussion Draft - Experiment Comparison

## 1. Overview

Eksperimen membandingkan empat metode, yaitu Random Agent, Rule-Based Agent, DQN, dan PPO. Random Agent dan Rule-Based Agent digunakan sebagai baseline, sedangkan DQN dan PPO digunakan sebagai pendekatan Reinforcement Learning.

Evaluasi dilakukan pada dua skenario. Scenario A menguji Broken Function Level Authorization dan Internal Endpoint Exposure. Scenario B menguji Broken Object Level Authorization dan Internal Endpoint Exposure.

## 2. Scenario A Analysis

| Method | Success Rate | Failure Rate | Average Reward | Average Steps |
|---|---:|---:|---:|---:|
| Random Agent | 0.1333 | 0.8667 | -10.4 | 11.4 |
| Rule-Based Agent | 0.2333 | 0.7667 | -12.5 | 10.6 |
| DQN | 1.0 | 0.0 | 23.3 | 7.0 |
| PPO | 1.0 | 0.0 | 23.3 | 7.0 |

Pada Scenario A, metode dengan success rate tertinggi adalah **DQN** dengan nilai **1.0**.
Metode dengan average reward tertinggi adalah **DQN** dengan nilai **23.3**.
Metode dengan average steps terendah adalah **DQN** dengan nilai **7.0**.

Interpretasi ini menunjukkan hubungan antara efektivitas dan efisiensi. Success rate menunjukkan kemampuan menemukan objective, sedangkan average steps menunjukkan efisiensi jalur pengujian.

## 2. Scenario B Analysis

| Method | Success Rate | Failure Rate | Average Reward | Average Steps |
|---|---:|---:|---:|---:|
| Random Agent | 0.1667 | 0.8333 | -8.2 | 11.5 |
| Rule-Based Agent | 0.1667 | 0.8333 | -15.1667 | 10.8333 |
| DQN | 1.0 | 0.0 | 23.3 | 7.0 |
| PPO | 1.0 | 0.0 | 23.3 | 7.0 |

Pada Scenario B, metode dengan success rate tertinggi adalah **DQN** dengan nilai **1.0**.
Metode dengan average reward tertinggi adalah **DQN** dengan nilai **23.3**.
Metode dengan average steps terendah adalah **DQN** dengan nilai **7.0**.

Interpretasi ini menunjukkan hubungan antara efektivitas dan efisiensi. Success rate menunjukkan kemampuan menemukan objective, sedangkan average steps menunjukkan efisiensi jalur pengujian.

## 3. Baseline vs Reinforcement Learning

Random Agent merepresentasikan pendekatan tanpa strategi. Jika Random Agent memiliki success rate rendah atau reward tidak stabil, maka hal tersebut menunjukkan bahwa pemilihan aksi acak tidak cukup andal untuk menemukan attack path secara konsisten.

Rule-Based Agent merepresentasikan checklist manual. Jika Rule-Based Agent memiliki performa tinggi, hal tersebut wajar karena urutan aksinya sudah dirancang berdasarkan expected attack path. Namun, pendekatan ini tidak adaptif terhadap perubahan skenario.

DQN dan PPO merepresentasikan pendekatan pembelajaran. Jika salah satu algoritma RL mencapai success rate tinggi, maka dapat disimpulkan bahwa agen berhasil mempelajari strategi pengujian berdasarkan reward dan interaksi dengan environment.

## 4. DQN vs PPO

DQN merupakan algoritma value-based yang cocok untuk action space diskrit. PPO merupakan algoritma policy-based yang umumnya lebih stabil pada banyak lingkungan RL. Dalam eksperimen ini, keduanya diuji pada environment yang sama agar perbandingan tetap adil.

Perbedaan hasil antara DQN dan PPO dapat dipengaruhi oleh jumlah timesteps, reward sparsity, eksplorasi, dan kompleksitas urutan aksi yang harus dipelajari oleh agen.

## 5. Research Interpretation

Hasil perbandingan ini menunjukkan bahwa proyek tidak berhenti pada vulnerability assessment biasa. Eksperimen ini melibatkan framework development, algorithm comparison, dan experimental evaluation, sehingga sesuai dengan karakter Research-Level Ethical Hacking.

## 6. Limitations

Eksperimen ini masih memiliki beberapa keterbatasan. Pertama, mini-lab masih bersifat sintetik dan ringan. Kedua, jumlah timesteps training dibatasi oleh resource VM. Ketiga, reward function masih sederhana sehingga hasil RL dapat dipengaruhi oleh reward sparsity. Keempat, action space masih berupa aksi tingkat tinggi, bukan eksploitasi teknis detail.

## 7. Future Work

Pengembangan selanjutnya dapat menambahkan lebih banyak service, variasi vulnerability, dynamic scenario switching, reward shaping yang lebih detail, dan integrasi dengan tools security testing seperti OWASP ZAP dalam mode terkontrol.
