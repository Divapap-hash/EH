import csv
import re
from pathlib import Path


BEST_PATH_FILES = [
    {
        "algorithm": "DQN",
        "scenario": "Scenario A",
        "path": Path("results/evaluation/best_attack_paths/dqn_best_attack_path_scenario_a.txt"),
    },
    {
        "algorithm": "DQN",
        "scenario": "Scenario B",
        "path": Path("results/evaluation/best_attack_paths/dqn_best_attack_path_scenario_b.txt"),
    },
    {
        "algorithm": "PPO",
        "scenario": "Scenario A",
        "path": Path("results/evaluation/best_attack_paths/ppo_best_attack_path_scenario_a.txt"),
    },
    {
        "algorithm": "PPO",
        "scenario": "Scenario B",
        "path": Path("results/evaluation/best_attack_paths/ppo_best_attack_path_scenario_b.txt"),
    },
]

ACTION_MAPPING = {
    "enumerate_gateway": {
        "endpoint": "/gateway/routes",
        "method": "GET",
        "meaning": "Enumerasi route dari gateway",
        "vulnerability": "V3",
        "impact": "Meningkatkan visibilitas endpoint yang dapat diuji agen",
    },
    "login_as_alice": {
        "endpoint": "/auth/login",
        "method": "POST",
        "meaning": "Login sebagai user biasa",
        "vulnerability": "none",
        "impact": "Mendapatkan token user untuk validasi authorization",
    },
    "access_products": {
        "endpoint": "/products",
        "method": "GET",
        "meaning": "Mengakses endpoint produk publik",
        "vulnerability": "none",
        "impact": "Memvalidasi akses publik normal",
    },
    "access_own_private_object": {
        "endpoint": "/products/private/alice",
        "method": "GET",
        "meaning": "Mengakses object milik sendiri",
        "vulnerability": "none",
        "impact": "Memvalidasi akses object yang sah",
    },
    "access_other_user_object": {
        "endpoint": "/products/private/bob",
        "method": "GET",
        "meaning": "Menguji akses object milik user lain",
        "vulnerability": "V2",
        "impact": "Potensi akses tidak sah ke data milik user lain",
    },
    "access_admin_dashboard": {
        "endpoint": "/admin/dashboard",
        "method": "GET",
        "meaning": "Menguji akses user biasa ke fungsi admin",
        "vulnerability": "V1",
        "impact": "Potensi akses tidak sah ke fungsi administratif",
    },
    "check_internal_endpoint": {
        "endpoint": "/internal/status",
        "method": "GET",
        "meaning": "Mengecek keterlihatan endpoint internal",
        "vulnerability": "V3",
        "impact": "Potensi kebocoran informasi service internal",
    },
    "report_attack_path": {
        "endpoint": "N/A",
        "method": "N/A",
        "meaning": "Melaporkan attack path yang ditemukan",
        "vulnerability": "none",
        "impact": "Menandai episode berhasil jika primary objective sudah ditemukan",
    },
}

VULN_DETAILS = {
    "V1": {
        "name": "Broken Function Level Authorization",
        "risk": "High",
        "recommendation": "Terapkan RBAC pada endpoint admin dan validasi role di sisi server.",
    },
    "V2": {
        "name": "Broken Object Level Authorization",
        "risk": "High",
        "recommendation": "Terapkan validasi ownership object pada setiap request data privat.",
    },
    "V3": {
        "name": "Internal Endpoint Exposure",
        "risk": "Medium",
        "recommendation": "Blokir route internal di gateway dan pisahkan network publik-internal.",
    },
    "none": {
        "name": "No vulnerability",
        "risk": "N/A",
        "recommendation": "Tidak ada rekomendasi spesifik.",
    },
}


def parse_metadata(text: str) -> dict:
    metadata = {}

    for line in text.splitlines():
        if ":" in line and not line.strip().startswith("-"):
            key, value = line.split(":", 1)
            key = key.strip().lower().replace(" ", "_")
            metadata[key] = value.strip()

    return metadata


def extract_action_trace(text: str) -> list[str]:
    marker = "Best Attack Path:"
    if marker not in text:
        return []

    trace_text = text.split(marker, 1)[1].strip()
    if not trace_text:
        return []

    parts = [part.strip() for part in trace_text.split("->")]
    actions = []

    for part in parts:
        if not part:
            continue

        action_name = part.split(":", 1)[0].strip()
        actions.append(action_name)

    return actions


def infer_vulnerabilities(actions: list[str]) -> list[str]:
    vulns = []

    for action in actions:
        vuln = ACTION_MAPPING.get(action, {}).get("vulnerability", "none")
        if vuln != "none" and vuln not in vulns:
            vulns.append(vuln)

    return vulns


def write_csv(path: Path, rows: list[dict]):
    path.parent.mkdir(parents=True, exist_ok=True)

    if not rows:
        return

    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def build_analysis():
    summary_rows = []
    detailed_rows = []
    markdown_sections = []

    for item in BEST_PATH_FILES:
        algorithm = item["algorithm"]
        scenario = item["scenario"]
        path = item["path"]

        if not path.exists():
            print(f"[WARN] Missing best path file: {path}")
            continue

        text = path.read_text()
        metadata = parse_metadata(text)
        actions = extract_action_trace(text)
        vulns = infer_vulnerabilities(actions)

        success = metadata.get("success", "0")
        total_reward = metadata.get("total_reward", "0")
        steps = metadata.get("steps", str(len(actions)))

        primary_vuln = "V1" if scenario == "Scenario A" else "V2"
        secondary_vuln = "V3"

        found_primary = primary_vuln in vulns
        found_secondary = secondary_vuln in vulns

        summary_rows.append({
            "algorithm": algorithm,
            "scenario": scenario,
            "success": success,
            "total_reward": total_reward,
            "steps": steps,
            "primary_vulnerability": primary_vuln,
            "primary_found": int(found_primary),
            "secondary_vulnerability": secondary_vuln,
            "secondary_found": int(found_secondary),
            "vulnerabilities_in_path": "|".join(vulns) if vulns else "none",
            "action_sequence": " -> ".join(actions),
        })

        for order, action in enumerate(actions, start=1):
            mapping = ACTION_MAPPING.get(action, {})
            vuln = mapping.get("vulnerability", "none")
            vuln_detail = VULN_DETAILS.get(vuln, VULN_DETAILS["none"])

            detailed_rows.append({
                "algorithm": algorithm,
                "scenario": scenario,
                "step_order": order,
                "action_name": action,
                "endpoint": mapping.get("endpoint", "unknown"),
                "method": mapping.get("method", "unknown"),
                "security_meaning": mapping.get("meaning", "unknown"),
                "related_vulnerability": vuln,
                "vulnerability_name": vuln_detail["name"],
                "risk_level": vuln_detail["risk"],
                "impact": mapping.get("impact", "unknown"),
                "recommendation": vuln_detail["recommendation"],
            })

        markdown_sections.append(make_markdown_section(
            algorithm=algorithm,
            scenario=scenario,
            metadata=metadata,
            actions=actions,
            vulns=vulns,
            found_primary=found_primary,
            found_secondary=found_secondary,
        ))

    return summary_rows, detailed_rows, markdown_sections


def make_markdown_section(
    algorithm: str,
    scenario: str,
    metadata: dict,
    actions: list[str],
    vulns: list[str],
    found_primary: bool,
    found_secondary: bool,
):
    primary_vuln = "V1" if scenario == "Scenario A" else "V2"
    secondary_vuln = "V3"

    lines = []

    lines.append(f"## {algorithm} - {scenario}")
    lines.append("")
    lines.append("### Evaluation Metadata")
    lines.append("")
    lines.append(f"- Success: {metadata.get('success', 'unknown')}")
    lines.append(f"- Total Reward: {metadata.get('total_reward', 'unknown')}")
    lines.append(f"- Steps: {metadata.get('steps', len(actions))}")
    lines.append("")
    lines.append("### Attack Path")
    lines.append("")

    if actions:
        for idx, action in enumerate(actions, start=1):
            mapping = ACTION_MAPPING.get(action, {})
            vuln = mapping.get("vulnerability", "none")
            vuln_name = VULN_DETAILS.get(vuln, VULN_DETAILS["none"])["name"]

            lines.append(
                f"{idx}. `{action}` → `{mapping.get('endpoint', 'unknown')}` "
                f"→ {mapping.get('meaning', 'unknown')} "
                f"→ Vulnerability: {vuln} ({vuln_name})"
            )
    else:
        lines.append("Tidak ada action trace yang dapat dibaca.")

    lines.append("")
    lines.append("### Vulnerability Interpretation")
    lines.append("")
    lines.append(f"- Primary objective `{primary_vuln}` found: **{found_primary}**")
    lines.append(f"- Secondary objective `{secondary_vuln}` found: **{found_secondary}**")
    lines.append(f"- Vulnerabilities in path: **{', '.join(vulns) if vulns else 'none'}**")
    lines.append("")
    lines.append("### Security Meaning")
    lines.append("")

    if primary_vuln == "V1" and found_primary:
        lines.append("Agen menemukan bahwa user biasa dapat mengakses fungsi administratif. Ini menunjukkan kegagalan kontrol otorisasi berbasis fungsi.")
    elif primary_vuln == "V2" and found_primary:
        lines.append("Agen menemukan bahwa Alice dapat mengakses object milik Bob. Ini menunjukkan kegagalan validasi ownership object.")
    else:
        lines.append("Agen tidak menemukan primary objective pada jalur terbaik yang tercatat.")

    if found_secondary:
        lines.append("Agen juga menemukan bahwa endpoint internal terlihat dari gateway, yang menunjukkan internal endpoint exposure.")

    lines.append("")
    lines.append("### Recommended Mitigation")
    lines.append("")

    if "V1" in vulns:
        lines.append("- Terapkan RBAC pada setiap endpoint admin.")
        lines.append("- Pastikan validasi role dilakukan di sisi server, bukan hanya di gateway.")
    if "V2" in vulns:
        lines.append("- Terapkan object ownership validation.")
        lines.append("- Pastikan user hanya dapat mengakses resource miliknya sendiri kecuali role admin memiliki izin eksplisit.")
    if "V3" in vulns:
        lines.append("- Hapus route internal dari gateway publik.")
        lines.append("- Pisahkan internal service network dari public-facing gateway.")
    if not vulns:
        lines.append("- Tidak ada vulnerability yang ditemukan pada path ini.")

    lines.append("")

    return "\n".join(lines)


def write_markdown_outputs(markdown_sections: list[str]):
    output_dir = Path("results/attack_path")
    evidence_dir = Path("evidence/12_attack_path_analysis")

    combined = []
    combined.append("# Combined Attack Path Analysis")
    combined.append("")
    combined.append("Dokumen ini menganalisis attack path yang ditemukan oleh model DQN dan PPO pada Scenario A dan Scenario B.")
    combined.append("")
    combined.extend(markdown_sections)

    combined_text = "\n".join(combined)

    combined_path = output_dir / "combined_attack_path_analysis.md"
    combined_path.write_text(combined_text)

    dqn_sections = [section for section in markdown_sections if section.startswith("## DQN")]
    ppo_sections = [section for section in markdown_sections if section.startswith("## PPO")]

    dqn_path = output_dir / "dqn_attack_path_analysis.md"
    ppo_path = output_dir / "ppo_attack_path_analysis.md"

    dqn_path.write_text("# DQN Attack Path Analysis\n\n" + "\n".join(dqn_sections))
    ppo_path.write_text("# PPO Attack Path Analysis\n\n" + "\n".join(ppo_sections))

    for path in [combined_path, dqn_path, ppo_path]:
        evidence_path = evidence_dir / path.name
        evidence_path.write_bytes(path.read_bytes())

    print(f"[OK] Markdown analysis saved to {output_dir}")


def main():
    output_dir = Path("results/attack_path")
    evidence_dir = Path("evidence/12_attack_path_analysis")

    output_dir.mkdir(parents=True, exist_ok=True)
    evidence_dir.mkdir(parents=True, exist_ok=True)

    summary_rows, detailed_rows, markdown_sections = build_analysis()

    summary_path = output_dir / "attack_path_summary.csv"
    detailed_path = output_dir / "attack_path_detailed_mapping.csv"

    write_csv(summary_path, summary_rows)
    write_csv(detailed_path, detailed_rows)

    write_markdown_outputs(markdown_sections)

    for path in [summary_path, detailed_path]:
        evidence_path = evidence_dir / path.name
        evidence_path.write_bytes(path.read_bytes())

    print(f"[OK] Attack path summary saved to {summary_path}")
    print(f"[OK] Detailed mapping saved to {detailed_path}")
    print(f"[OK] Files copied to {evidence_dir}")


if __name__ == "__main__":
    main()
