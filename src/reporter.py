def generate_report(password: str, score_data: dict, vectors: list) -> str:
    risk = score_data["risk_score"]

    if risk >= 80:
        level = "High Risk"
    elif risk >= 50:
        level = "Medium Risk"
    else:
        level = "Low Risk"

    report = []
    report.append(f"Password Strength Analysis for: {password}")
    report.append(f"Risk Score: {risk}/100 ({level})")
    report.append(f"Entropy: {score_data['entropy']:.1f} bits")
    report.append(f"Estimated Crack Time: {score_data['crack_time']}")

    if vectors:
        report.append("Predicted Attack Vectors:")
        for v in vectors:
            report.append(f" - {v}")
    else:
        report.append("Predicted Attack Vectors: None detected")

    report.append(
        "Recommendations: Use long, unique passwords with mixed case, numbers, and symbols."
    )

    return "\n".join(report)
