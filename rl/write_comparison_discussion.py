import csv
from pathlib import Path


COMPARISON_TABLE = Path("results/comparison/comparison_table.csv")
WINNER_TABLE = Path("results/comparison/scenario_winner_summary.csv")
OUTPUT = Path("results/comparison/discussion_draft.md")
EVIDENCE_OUTPUT = Path("evidence/11_experiment_comparison/discussion_draft.md")


def read_csv(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def find_row(rows, method, scenario):
    for row in rows:
        if row["method"] == method and row["scenario"] == scenario:
            return row
    return None


def main():
    rows = read_csv(COMPARISON_TABLE)
    winners = read_csv(WINNER_TABLE)

    lines = []

    lines.append("# Discussion Draft - Experiment Comparison")
    lines.append("")
    lines.append("## 1. Overview")
    lines.append("")
    lines.append("Eksperimen membandingkan empat metode, yaitu Random Agent, Rule-Based Agent, DQN, dan PPO. Random Agent dan Rule-Based Agent digunakan sebagai baseline, sedangkan DQN dan PPO digunakan sebagai pendekatan Reinforcement Learning.")
    lines.append("")
    lines.append("Evaluasi dilakukan pada dua skenario. Scenario A menguji Broken Function Level Authorization dan Internal Endpoint Exposure. Scenario B menguji Broken Object Level Authorization dan Internal Endpoint Exposure.")
    lines.append("")

    for scenario in ["Scenario A", "Scenario B"]:
        lines.append(f"## 2. {scenario} Analysis")
        lines.append("")

        scenario_rows = [row for row in rows if row["scenario"] == scenario]

        lines.append("| Method | Success Rate | Failure Rate | Average Reward | Average Steps |")
        lines.append("|---|---:|---:|---:|---:|")

        for row in scenario_rows:
            lines.append(
                f"| {row['method']} | {row['success_rate']} | {row['failure_rate']} | "
                f"{row['average_reward']} | {row['average_steps']} |"
            )

        best_success = max(scenario_rows, key=lambda r: float(r["success_rate"]))
        best_reward = max(scenario_rows, key=lambda r: float(r["average_reward"]))
        best_steps = min(scenario_rows, key=lambda r: float(r["average_steps"]))

        lines.append("")
        lines.append(f"Pada {scenario}, metode dengan success rate tertinggi adalah **{best_success['method']}** dengan nilai **{best_success['success_rate']}**.")
        lines.append(f"Metode dengan average reward tertinggi adalah **{best_reward['method']}** dengan nilai **{best_reward['average_reward']}**.")
        lines.append(f"Metode dengan average steps terendah adalah **{best_steps['method']}** dengan nilai **{best_steps['average_steps']}**.")
        lines.append("")
        lines.append("Interpretasi ini menunjukkan hubungan antara efektivitas dan efisiensi. Success rate menunjukkan kemampuan menemukan objective, sedangkan average steps menunjukkan efisiensi jalur pengujian.")
        lines.append("")

    lines.append("## 3. Baseline vs Reinforcement Learning")
    lines.append("")
    lines.append("Random Agent merepresentasikan pendekatan tanpa strategi. Jika Random Agent memiliki success rate rendah atau reward tidak stabil, maka hal tersebut menunjukkan bahwa pemilihan aksi acak tidak cukup andal untuk menemukan attack path secara konsisten.")
    lines.append("")
    lines.append("Rule-Based Agent merepresentasikan checklist manual. Jika Rule-Based Agent memiliki performa tinggi, hal tersebut wajar karena urutan aksinya sudah dirancang berdasarkan expected attack path. Namun, pendekatan ini tidak adaptif terhadap perubahan skenario.")
    lines.append("")
    lines.append("DQN dan PPO merepresentasikan pendekatan pembelajaran. Jika salah satu algoritma RL mencapai success rate tinggi, maka dapat disimpulkan bahwa agen berhasil mempelajari strategi pengujian berdasarkan reward dan interaksi dengan environment.")
    lines.append("")
    lines.append("## 4. DQN vs PPO")
    lines.append("")
    lines.append("DQN merupakan algoritma value-based yang cocok untuk action space diskrit. PPO merupakan algoritma policy-based yang umumnya lebih stabil pada banyak lingkungan RL. Dalam eksperimen ini, keduanya diuji pada environment yang sama agar perbandingan tetap adil.")
    lines.append("")
    lines.append("Perbedaan hasil antara DQN dan PPO dapat dipengaruhi oleh jumlah timesteps, reward sparsity, eksplorasi, dan kompleksitas urutan aksi yang harus dipelajari oleh agen.")
    lines.append("")
    lines.append("## 5. Research Interpretation")
    lines.append("")
    lines.append("Hasil perbandingan ini menunjukkan bahwa proyek tidak berhenti pada vulnerability assessment biasa. Eksperimen ini melibatkan framework development, algorithm comparison, dan experimental evaluation, sehingga sesuai dengan karakter Research-Level Ethical Hacking.")
    lines.append("")
    lines.append("## 6. Limitations")
    lines.append("")
    lines.append("Eksperimen ini masih memiliki beberapa keterbatasan. Pertama, mini-lab masih bersifat sintetik dan ringan. Kedua, jumlah timesteps training dibatasi oleh resource VM. Ketiga, reward function masih sederhana sehingga hasil RL dapat dipengaruhi oleh reward sparsity. Keempat, action space masih berupa aksi tingkat tinggi, bukan eksploitasi teknis detail.")
    lines.append("")
    lines.append("## 7. Future Work")
    lines.append("")
    lines.append("Pengembangan selanjutnya dapat menambahkan lebih banyak service, variasi vulnerability, dynamic scenario switching, reward shaping yang lebih detail, dan integrasi dengan tools security testing seperti OWASP ZAP dalam mode terkontrol.")
    lines.append("")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT.open("w") as f:
        f.write("\n".join(lines))

    EVIDENCE_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    EVIDENCE_OUTPUT.write_bytes(OUTPUT.read_bytes())

    print(f"[OK] Discussion draft saved to {OUTPUT}")
    print(f"[OK] Copied to {EVIDENCE_OUTPUT}")


if __name__ == "__main__":
    main()
