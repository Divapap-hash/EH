# Evidence Tahap 7 - Implementasi Custom RL Environment

Folder ini berisi bukti implementasi dan pengujian custom Gymnasium environment untuk eksperimen RL-based automated penetration testing.

## Main Files

| File | Description |
|---|---|
| test_rl_env_output.txt | Output utama pengujian environment |
| scenario_a_sequence_test_output.txt | Output deterministic sequence Scenario A |
| scenario_b_sequence_test_output.txt | Output deterministic sequence Scenario B |
| scenario_a_random_env_test_output.txt | Output random action test Scenario A |
| scenario_b_random_env_test_output.txt | Output random action test Scenario B |
| scenario_a_sequence_test.csv | CSV hasil sequence test Scenario A |
| scenario_b_sequence_test.csv | CSV hasil sequence test Scenario B |
| scenario_a_random_env_test.csv | CSV hasil random test Scenario A |
| scenario_b_random_env_test.csv | CSV hasil random test Scenario B |
| environment_summary.md | Ringkasan implementasi environment |

## Success Criteria

Environment dianggap berhasil jika:

1. File Python berhasil di-compile.
2. Environment lolos `check_env`.
3. Scenario A sequence berhasil menemukan V1 dan V3.
4. Scenario B sequence berhasil menemukan V2 dan V3.
5. CSV hasil pengujian tersimpan.
